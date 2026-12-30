"""Run the LLM routes with vLLM (offline, local weights) or a CPU mock.

GPU server:
    python -I scripts/run_vllm.py --model qwen4-35b-a3b --cases data/dev.jsonl --routes extract point direct \
        --out runs/ --limit 120
CPU pipeline check (no LLM; returns the generator's gold evidence as JSON):
    python -I scripts/run_vllm.py --model mock-oracle --cases data/dev.jsonl --out runs/

Output: runs/<model>/<split>.<route>.jsonl with raw text, token counts, timing, and settings.

v2.3: frozen runs verify FREEZE_FINAL.json and require its stage to be "final" (set only by the
investigators with `freeze.py approve`). Route executor_h (A25) runs B5 on the hardened evidence E_H
of this repeat's extraction: a new call only where E_H differs from the primary evidence; otherwise
the record points to the executor output on the identical evidence ("reused"). Every executor and
executor_h record stores evidence_sha256, which score_runs.py re-derives and checks.
"""
import argparse
import json
import platform
import sys
import time
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
from anchorcalc.llm_io import prompts, executor_prompt, parse_extract   # noqa: E402
from anchorcalc.hardened import harden, evidence_sha                    # noqa: E402
from anchorcalc.rules import RULES               # noqa: E402


def load(path, limit=None):
    rows = [json.loads(l) for l in open(path)]
    return rows[:limit] if limit else rows


def _written(case, f):
    """F4 notes may write a value in an alternative unit: return (number as written, unit)."""
    units = case.get("truth", {}).get("units", {})
    aid = f["anchor"] or f.get("orig_anchor")
    u = units.get(f"{aid}|{f['var']}") if aid else None
    return (u[0], u[1]) if u else (None, None)


def _raw_json(var, raw):
    k = var.kind
    if k == "bp":
        return {"systolic": raw[0], "diastolic": raw[1]}
    if k == "pf":
        return {"ratio": raw[0], "ventilated": raw[1]}
    if k == "cardio":
        return {"map": raw[0], "vasopressor": raw[1]}
    if k == "renal":
        return {"measure": raw[0], "value": raw[1]}
    return raw


def _before(case, f):
    if f.get("event_h") is None:
        return None
    a = next((x for x in case["anchors"] if x["id"] == f["anchor"]), None)
    cur = [x["time_h"] for x in case["anchors"] if x["episode"] == "current"]
    doc = a["time_h"] if a else (min(cur) if cur else 0.0)
    return doc - f["event_h"]


def mock_answer(case, route):
    """Perfect extractor built from generator metadata: isolates parser/scoring bugs."""
    rule = RULES[case["rule"]]
    tid = {a["id"]: f"T{i+1}" for i, a in enumerate(case["anchors"])}
    if route == "extract":
        obs = []
        for f in case["facts"]:
            val, unit = _raw_json(rule.var(f["var"]), f["raw"]), None
            w, wu = _written(case, f)
            if w is not None:
                if f["var"] == "renal":
                    val = {"measure": "creatinine", "value": w, "unit": wu}
                else:
                    val, unit = w, wu
            obs.append({"variable": f["var"], "value": val, "unit": unit, "timepoint": tid.get(f["anchor"]),
                        "quote": f["quote"], "event_hours_before_timepoint": _before(case, f)})
        return json.dumps({
            "timepoints": [{"id": tid[a["id"]], "label": a["label"], "episode": a["episode"],
                            "hours": a["time_h"]} for a in case["anchors"]],
            "requested_timepoint": tid.get(case["requested"]) if case["requested"] else None,
            "observations": obs})
    if route == "point":
        vals = {}
        for f in case["facts"]:
            v = rule.var(f["var"])
            raw = f["raw"]
            if v.scope == "LOOKBACK" and raw and f.get("event_h") is not None:   # criterion, not occurrence
                b = _before(case, f)
                raw = 0 <= b <= v.lookback_h
            item = {"value": _raw_json(v, raw), "quote": f["quote"]}
            w, wu = _written(case, f)
            if w is not None:
                item = ({"value": {"measure": "creatinine", "value": w, "unit": wu}, "quote": f["quote"]}
                        if f["var"] == "renal" else {"value": w, "unit": wu, "quote": f["quote"]})
            vals.setdefault(f["var"], item)
        return json.dumps({"values": vals})
    g = [s / rule.scale for s in case["gold"]]
    return json.dumps({"status": "determinate" if len(g) == 1 else "ambiguous", "possible_scores": g})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--config", default=str(ROOT / "configs/models.yaml"))
    ap.add_argument("--cases", required=True)
    ap.add_argument("--routes", nargs="+", default=["extract", "point", "direct", "executor"],
                    help="executor (B5) must come after extract: it reads this run's extraction; "
                         "executor_h (B5-H, v2.3) must come after executor")
    ap.add_argument("--rep", type=int, default=0, help="repeat index; outputs <split>.<route>.r<rep>.jsonl")
    ap.add_argument("--no-freeze-check", action="store_true", help="smoke tests only; never for pilot/test runs")
    ap.add_argument("--rerun", action="store_true",
                    help="v2.2.1 (A18): an existing output for this model/split/route/rep is moved to "
                         "<run dir>/superseded/<timestamp>/ (never deleted) and the rerun is logged in RERUNS.log")
    ap.add_argument("--out", default="runs")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--ids", nargs="*", help="only these case ids (family|variant); for smoke tests")
    ap.add_argument("--ids-file", help="file with one case id per line (ids contain spaces)")
    ap.add_argument("--tag", default=None, help="run-name suffix, e.g. an effort level (runs/<model>[@tag])")
    ap.add_argument("--tp", type=int, help="override tensor_parallel_size")
    ap.add_argument("--gpu-mem-util", type=float, help="override gpu_memory_utilization")
    ap.add_argument("--max-model-len", type=int, help="override max_model_len")
    ap.add_argument("--load-format", help="override vLLM load_format (e.g. safetensors)")
    ap.add_argument("--chat-kwargs", default=None, help="JSON override for chat_template_kwargs")
    a = ap.parse_args()
    cases = load(a.cases, a.limit)
    if a.ids_file:
        a.ids = [l.strip() for l in open(a.ids_file) if l.strip()]
    if a.ids:
        want = set(a.ids)
        cases = [c for c in cases if i_d(c) in want]
        assert len(cases) == len(want), "unknown case id"
    split = Path(a.cases).stem
    outdir = Path(a.out) / (a.model + (f"@{a.tag}" if a.tag else ""))
    outdir.mkdir(parents=True, exist_ok=True)
    freeze = None
    if not a.no_freeze_check:
        from freeze import verify, require_final      # scripts/freeze.py
        freeze = verify(ROOT / "FREEZE_FINAL.json", strict=True)
        require_final(ROOT / "FREEZE_FINAL.json")
    fname = lambda route: outdir / f"{split}.{route}.r{a.rep}.jsonl"
    if not a.no_freeze_check and (a.ids or a.ids_file or a.limit):
        raise SystemExit("--ids/--ids-file/--limit are for smoke tests only: frozen runs cover every case (A18)")
    if ("extract" in a.routes and "executor" not in a.routes
            and (outdir / f"{split}.executor.r{a.rep}.jsonl").exists()):
        raise SystemExit("re-running extract would leave B5 (executor) built on a superseded extraction: "
                         "include the executor route in the same run")
    if (("extract" in a.routes or "executor" in a.routes) and "executor_h" not in a.routes
            and (outdir / f"{split}.executor_h.r{a.rep}.jsonl").exists()):
        raise SystemExit("re-running extract/executor would leave B5-H (executor_h) built on superseded outputs: "
                         "include the executor_h route in the same run")
    if "executor_h" in a.routes and "executor" not in a.routes and not (outdir / f"{split}.executor.r{a.rep}.jsonl").exists():
        raise SystemExit("executor_h needs this repeat's executor output (reused where the evidence is identical)")
    for route in a.routes:                    # A18: never overwrite raw outputs
        old = [p for p in (fname(route), outdir / f"{split}.{route}.r{a.rep}.meta.json") if p.exists()]
        if old and not a.rerun:
            raise SystemExit(f"{old[0]} exists; pass --rerun to archive it under superseded/ and run again")
        if old:
            stamp = time.strftime("%Y%m%dT%H%M%S")
            keep = outdir / "superseded" / stamp
            keep.mkdir(parents=True, exist_ok=True)
            for p in old:
                p.rename(keep / p.name)
            with open(outdir / "RERUNS.log", "a") as fh:
                fh.write(f"{stamp} {split} {route} rep {a.rep}: archived {[p.name for p in old]} -> superseded/{stamp}/\n")
    route_cases = lambda route: [c for c in cases if not (route == "point" and c.get("task") == "all")]

    shas = {}

    def executor_msgs(route_cs, hardened=False):
        """B5: the same parsed, verified Evidence ANCHOR executes on; no note text. With hardened=True
        (B5-H, A25): the hardened evidence E_H; cases whose E_H equals the primary evidence are returned
        in `reused` (the executor output on the identical evidence is used, no new call)."""
        ex = {json.loads(l)["id"]: json.loads(l)["text"] for l in open(fname("extract"))}
        msgs, keep, skipped, reused = [], [], [], []
        for c in route_cs:
            if i_d(c) not in ex:
                skipped.append(c)
                continue
            ev, evh, _ = harden(c, ex[i_d(c)])
            if ev is None:
                skipped.append(c)
                continue
            if hardened and evidence_sha(evh) == evidence_sha(ev):
                reused.append(c)
                shas[i_d(c)] = evidence_sha(evh)
                continue
            use = evh if hardened else ev
            shas[i_d(c)] = evidence_sha(use)
            msgs.append(executor_prompt(c, use))
            keep.append(c)
        return msgs, keep, skipped, reused

    if a.model == "mock-oracle":
        from anchorcalc.executor import execute_anchor
        for route in a.routes:
            with open(fname(route), "w") as fh:
                if route in ("executor", "executor_h"):
                    msgs, keep, skipped, reused = executor_msgs(route_cases(route), route == "executor_h")
                    ex = {json.loads(l)["id"]: json.loads(l)["text"] for l in open(fname("extract"))}
                    for c in keep:
                        ev, evh, _ = harden(c, ex[i_d(c)])
                        r = execute_anchor(RULES[c["rule"]], evh if route == "executor_h" else ev)
                        txt = json.dumps({"possible_scores": [x / RULES[c["rule"]].scale for x in sorted(r.scores)]})
                        fh.write(json.dumps({"id": i_d(c), "route": route, "text": txt,
                                             "evidence_sha256": shas[i_d(c)]}) + "\n")
                    for c in reused:
                        fh.write(json.dumps({"id": i_d(c), "route": route, "reused": "executor",
                                             "evidence_sha256": shas[i_d(c)]}) + "\n")
                    for c in skipped:
                        fh.write(json.dumps({"id": i_d(c), "route": route, "text": "", "skipped": "no_valid_evidence"}) + "\n")
                    continue
                for c in route_cases(route):
                    fh.write(json.dumps({"id": i_d(c), "route": route, "text": mock_answer(c, route),
                                         "prompt_tokens": 0, "output_tokens": 0}) + "\n")
        print("mock outputs written to", outdir)
        return

    cfg = dict(yaml.safe_load(open(a.config))["models"][a.model])
    for k, v in (("tp", a.tp), ("gpu_memory_utilization", a.gpu_mem_util), ("max_model_len", a.max_model_len),
                 ("load_format", a.load_format)):
        if v is not None:
            cfg[k] = v
    if a.chat_kwargs is not None:
        cfg["chat_template_kwargs"] = json.loads(a.chat_kwargs)
    import vllm, torch, transformers      # imported only on the GPU server
    from vllm import LLM, SamplingParams
    llm = LLM(model=cfg["hf_id"], revision=cfg.get("revision"), tensor_parallel_size=cfg.get("tp", 1),
              dtype=cfg.get("dtype", "auto"), quantization=cfg.get("quantization"),
              max_model_len=cfg.get("max_model_len", 32768), trust_remote_code=cfg.get("trust_remote_code", False),
              gpu_memory_utilization=cfg.get("gpu_memory_utilization", 0.90), seed=0,
              **({"load_format": cfg["load_format"]} if cfg.get("load_format") else {}),
              **({"max_num_seqs": cfg["max_num_seqs"]} if cfg.get("max_num_seqs") else {}))
    sp = SamplingParams(temperature=cfg.get("temperature", 0.0), top_p=cfg.get("top_p", 1.0),
                        max_tokens=cfg.get("max_tokens", 8192), seed=a.rep)
    meta = {"model": a.model, "hf_id": cfg["hf_id"], "revision": cfg.get("revision"), "settings": cfg,
            "host": platform.node(), "started": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "versions": {"vllm": vllm.__version__, "torch": torch.__version__,
                         "transformers": transformers.__version__, "python": platform.python_version()},
            "cases_file": str(a.cases), "case_ids": [i_d(c) for c in cases] if a.ids else None,
            "cuda_visible_devices": __import__("os").environ.get("CUDA_VISIBLE_DEVICES"),
            "rep": a.rep, "freeze_sha256": freeze}
    for route in a.routes:
        rcs, skipped, reused = route_cases(route), [], []
        if route in ("executor", "executor_h"):
            msgs, rcs, skipped, reused = executor_msgs(rcs, route == "executor_h")
        else:
            msgs = [prompts(c)[route] for c in rcs]
        t0 = time.time()
        outs = llm.chat(msgs, sp, chat_template_kwargs=cfg.get("chat_template_kwargs") or {}) if msgs else []
        dt = time.time() - t0
        with open(fname(route), "w") as fh:
            for c in skipped:
                fh.write(json.dumps({"id": i_d(c), "route": route, "text": "", "skipped": "no_valid_evidence"}) + "\n")
            for c in reused:
                fh.write(json.dumps({"id": i_d(c), "route": route, "reused": "executor",
                                     "evidence_sha256": shas[i_d(c)]}) + "\n")
            for c, o in zip(rcs, outs):
                g = o.outputs[0]
                rec = {"id": i_d(c), "route": route, "text": g.text, "finish_reason": g.finish_reason,
                       "prompt_tokens": len(o.prompt_token_ids or []), "output_tokens": len(g.token_ids or [])}
                if route in ("executor", "executor_h"):
                    rec["evidence_sha256"] = shas[i_d(c)]
                fh.write(json.dumps(rec) + "\n")
        (outdir / f"{split}.{route}.r{a.rep}.meta.json").write_text(json.dumps(
            dict(meta, route=route, n=len(rcs), n_skipped=len(skipped), n_reused=len(reused), wall_s=dt), indent=2))
        print(f"{a.model} {route} rep {a.rep}: {len(rcs)} calls ({len(skipped)} skipped, {len(reused)} reused) in {dt:.0f}s")


def i_d(c):
    return f'{c["family"]}|{c["variant"]}'


if __name__ == "__main__":
    main()
