"""REVISION R1 Phase C runner: new routes direct_fs (B0-FS) and direct_sc (B0-SC), added ALONGSIDE the frozen
routes (scripts/run_vllm.py is not modified). Same model registry and engine settings as the frozen runs.

GPU runs require (i) the v2.3 freeze to verify, (ii) REVISION_FREEZE.json to verify and (iii) its stage to be
"approved" (set only by the author with `rev_freeze.py approve --by`). Outputs never overwrite: an existing file
needs --rerun, which archives it under superseded/<timestamp>/ and logs RERUNS.log.

    python -I scripts/revision/run_vllm_rev.py --model gpt-oss-120b --cases data/test.jsonl --routes direct_fs direct_sc --out runs_rev --gpu-mem-util 0.93
    python -I scripts/revision/run_vllm_rev.py --model mock-oracle --cases data/pilot2.jsonl --out /tmp/rr --no-freeze-check

Files: <out>/<model>/<split>.direct_fs.r0.jsonl and <split>.direct_sc.s<seed>.r0.jsonl (seeds 0-4), each with
a .meta.json.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import sys
import time
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import c_prompts as P  # noqa: E402
from anchorcalc.rules import RULES  # noqa: E402

ROUTES = ("direct_fs", "direct_sc")


def i_d(c):
    return f'{c["family"]}|{c["variant"]}'


def files_for(outdir, split, route):
    if route == "direct_sc":
        return [(s, outdir / f"{split}.direct_sc.s{s}.r0.jsonl") for s in P.SC_SEEDS]
    return [(None, outdir / f"{split}.direct_fs.r0.jsonl")]


def mock_text(case):
    g = P._fmt(case["gold"], RULES[case["rule"]].scale)
    return json.dumps({"status": "determinate" if len(g) == 1 else "ambiguous", "possible_scores": g})


def engine_cfg(config, model, gpu_mem_util):
    """Model registry entry with the GPU-memory override applied as in frozen scripts/run_vllm.py (--gpu-mem-util).
    The frozen v2.3 runs passed --gpu-mem-util 0.93 (server_tools/full_run.sh); Phase C passes the same value."""
    cfg = dict(yaml.safe_load(open(config))["models"][model])
    if gpu_mem_util is not None:
        cfg["gpu_memory_utilization"] = gpu_mem_util
    return cfg


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--config", default=str(ROOT / "configs/models.yaml"))
    ap.add_argument("--cases", required=True)
    ap.add_argument("--routes", nargs="+", default=list(ROUTES), choices=ROUTES)
    ap.add_argument("--out", default="runs_rev")
    ap.add_argument("--rerun", action="store_true")
    ap.add_argument("--no-freeze-check", action="store_true", help="mock/smoke only; never for revision runs")
    ap.add_argument("--limit", type=int, help="smoke tests only (refused with the freeze check)")
    ap.add_argument("--gpu-mem-util", type=float,
                    help="override gpu_memory_utilization (as frozen run_vllm.py); required for GPU runs: 0.93")
    a = ap.parse_args(argv)
    if a.model != "mock-oracle" and a.gpu_mem_util is None:
        raise SystemExit("GPU runs need --gpu-mem-util (0.93, as in the frozen v2.3 runs)")
    cases = [json.loads(x) for x in open(a.cases, encoding="utf-8")]
    if a.limit:
        if not a.no_freeze_check:
            raise SystemExit("--limit is for smoke tests only: revision runs cover every case")
        cases = cases[:a.limit]
    split = Path(a.cases).stem
    if split not in ("test", "test_hard", "test_stress") and not a.no_freeze_check:
        raise SystemExit("revision runs are prespecified for test, test_hard and test_stress only")
    outdir = Path(a.out) / a.model
    outdir.mkdir(parents=True, exist_ok=True)
    freeze = rev = None
    if not a.no_freeze_check:
        from freeze import verify, require_final        # frozen scripts/freeze.py
        freeze = verify(ROOT / "FREEZE_FINAL.json", strict=True)
        require_final(ROOT / "FREEZE_FINAL.json")
        import rev_freeze
        rev = rev_freeze.verify(strict=True)
        rev_freeze.require_approved()
    for route in a.routes:
        for _, fn in files_for(outdir, split, route):
            old = [p for p in (fn, fn.with_suffix(".meta.json")) if p.exists()]
            if old and not a.rerun:
                raise SystemExit(f"{old[0]} exists; pass --rerun to archive it under superseded/ and run again")
            if old:
                stamp = time.strftime("%Y%m%dT%H%M%S")
                keep = outdir / "superseded" / stamp
                keep.mkdir(parents=True, exist_ok=True)
                for p in old:
                    p.rename(keep / p.name)
                with open(outdir / "RERUNS.log", "a") as fh:
                    fh.write(f"{stamp} {split} {route}: archived {[p.name for p in old]} -> superseded/{stamp}/\n")
    if a.model == "mock-oracle":
        for route in a.routes:
            for seed, fn in files_for(outdir, split, route):
                with open(fn, "w") as fh:
                    for c in cases:
                        fh.write(json.dumps({"id": i_d(c), "route": route, "seed": seed, "text": mock_text(c),
                                             "prompt_tokens": 0, "output_tokens": 0}) + "\n")
                fn.with_suffix(".meta.json").write_text(json.dumps({"model": a.model, "route": route, "seed": seed,
                                                                    "n": len(cases), "revision_freeze": rev}))
        print("mock outputs written to", outdir)
        return outdir
    cfg = engine_cfg(a.config, a.model, a.gpu_mem_util)
    import vllm, torch, transformers          # GPU server only
    from vllm import LLM, SamplingParams
    llm = LLM(model=cfg["hf_id"], revision=cfg.get("revision"), tensor_parallel_size=cfg.get("tp", 1),
              dtype=cfg.get("dtype", "auto"), quantization=cfg.get("quantization"),
              max_model_len=cfg.get("max_model_len", 32768), trust_remote_code=cfg.get("trust_remote_code", False),
              gpu_memory_utilization=cfg.get("gpu_memory_utilization", 0.90), seed=0,
              **({"load_format": cfg["load_format"]} if cfg.get("load_format") else {}),
              **({"max_num_seqs": cfg["max_num_seqs"]} if cfg.get("max_num_seqs") else {}))
    meta = {"model": a.model, "hf_id": cfg["hf_id"], "revision": cfg.get("revision"), "settings": cfg,
            "host": platform.node(), "started": time.strftime("%Y-%m-%dT%H:%M:%S"),
            "versions": {"vllm": vllm.__version__, "torch": torch.__version__,
                         "transformers": transformers.__version__, "python": platform.python_version()},
            "cases_file": str(a.cases), "cuda_visible_devices": os.environ.get("CUDA_VISIBLE_DEVICES"),
            "rep": 0, "freeze_sha256": freeze, "revision_freeze_sha256": rev}
    for route in a.routes:
        msgs = [P.direct_fs_messages(c) if route == "direct_fs" else P.direct_sc_messages(c) for c in cases]
        for seed, fn in files_for(outdir, split, route):
            if route == "direct_sc":
                sp = SamplingParams(temperature=P.SC_TEMPERATURE, top_p=P.SC_TOP_P,
                                    max_tokens=cfg.get("max_tokens", 8192), seed=seed)
            else:   # same settings as the frozen B0 route (temperature 0, top-p 1, seed = repeat 0)
                sp = SamplingParams(temperature=cfg.get("temperature", 0.0), top_p=cfg.get("top_p", 1.0),
                                    max_tokens=cfg.get("max_tokens", 8192), seed=0)
            t0 = time.time()
            outs = llm.chat(msgs, sp, chat_template_kwargs=cfg.get("chat_template_kwargs") or {})
            dt = time.time() - t0
            with open(fn, "w") as fh:
                for c, o in zip(cases, outs):
                    g = o.outputs[0]
                    fh.write(json.dumps({"id": i_d(c), "route": route, "seed": seed, "text": g.text,
                                         "finish_reason": g.finish_reason, "prompt_tokens": len(o.prompt_token_ids or []),
                                         "output_tokens": len(g.token_ids or [])}) + "\n")
            fn.with_suffix(".meta.json").write_text(json.dumps(dict(meta, route=route, seed=seed, n=len(cases),
                                                                    sampling={"temperature": sp.temperature, "top_p": sp.top_p,
                                                                              "seed": seed}, wall_s=dt), indent=2))
            print(f"{a.model} {route} seed {seed}: {len(cases)} calls in {dt:.0f}s")
    return outdir


if __name__ == "__main__":
    main()
