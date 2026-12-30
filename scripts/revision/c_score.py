"""REVISION R1 Phase C: scoring and the PRESPECIFIED analysis of the stronger direct baselines
(PROTOCOL_REVISION_R1.md §5-§6). Secondary analyses, frozen after the original results were known.

    python -I scripts/revision/c_score.py --runs runs_rev --out results/revision/C_stronger_b0

Coverage is checked before scoring (every case in every file, every SC seed, no duplicates or unknown ids);
any gap stops the script. ANCHOR rows are the archived frozen rows (repeat 0).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import c_prompts as P  # noqa: E402
from anchorcalc.executor import Result  # noqa: E402
from anchorcalc.llm_io import parse_direct  # noqa: E402
from anchorcalc.metrics import case_metrics  # noqa: E402
from anchorcalc.rules import RULES  # noqa: E402
from anchorcalc.stats import paired_effect, paired_rare, holm, micro_macro  # noqa: E402

HEADER_C = "# REVISION R1 — new runs under revision freeze {h} (Phase C)"
METHODS = ("B0-FS", "B0-SC-union", "B0-SC-majority")
HYP = {  # name: (metric, comparator, stratum, direction) ; ANCHOR is always method A
    "H1a-FS": ("false_det", "B0-FS", None, "lower"),
    "H1a-SC-union": ("false_det", "B0-SC-union", None, "lower"),
    "H1a-SC-majority": ("false_det", "B0-SC-majority", None, "lower"),
    "H2b-FS": ("exact", "B0-FS", "timepoint_dependent", "higher"),
    "H2b-SC-union": ("exact", "B0-SC-union", "timepoint_dependent", "higher"),
    "H2b-SC-majority": ("exact", "B0-SC-majority", "timepoint_dependent", "higher"),
}


def read_checked(path, ids):
    if not path.exists():
        raise SystemExit(f"COVERAGE: missing file {path}")
    out = {}
    for n, line in enumerate(open(path, encoding="utf-8"), 1):
        r = json.loads(line)
        if r["id"] in out:
            raise SystemExit(f"COVERAGE: duplicate {r['id']} in {path}:{n}")
        if r["id"] not in ids:
            raise SystemExit(f"COVERAGE: unknown id {r['id']} in {path}:{n}")
        out[r["id"]] = r
    missing = [i for i in ids if i not in out]
    if missing:
        raise SystemExit(f"COVERAGE: {len(missing)} cases missing in {path} (first {missing[:3]})")
    return out


def to_result(sset):
    return Result("determinate" if len(sset) == 1 else "ambiguous", sset) if sset else Result("invalid")


def pred(res):
    return "|".join(str(x) for x in sorted(res.scores)) if res.status not in ("invalid", "abstain") else res.status


def score_split(runs, cases_path, model):
    cases = [json.loads(x) for x in open(cases_path, encoding="utf-8")]
    split = Path(cases_path).stem
    ids = [f'{c["family"]}|{c["variant"]}' for c in cases]
    d = Path(runs) / model
    fs = read_checked(d / f"{split}.direct_fs.r0.jsonl", set(ids))
    sc = {s: read_checked(d / f"{split}.direct_sc.s{s}.r0.jsonl", set(ids)) for s in P.SC_SEEDS}
    rows = []
    for c, cid in zip(cases, ids):
        rule = RULES[c["rule"]]
        st = c.get("strata", {})
        base = {"model": model, "split": split, "family": c["family"], "variant": c["variant"], "rule": c["rule"],
                "task": c["task"], "timepoint_dependent": str(int(st.get("timepoint_dependent", False))),
                "coupling_exposed": str(int(st.get("coupling_exposed", False))),
                "determinate": str(int(st.get("determinate", False)))}
        parse = lambda rec: parse_direct(rec["text"], rule.scale) if rec.get("text") is not None else None
        results = {"B0-FS": to_result(parse(fs[cid]))}
        samples = [parse(sc[s][cid]) for s in P.SC_SEEDS]
        results["B0-SC-union"] = to_result(P.aggregate_union(samples))
        results["B0-SC-majority"] = to_result(P.aggregate_majority(samples))
        trunc = {"B0-FS": int(fs[cid].get("finish_reason") == "length"),
                 "B0-SC-union": sum(int(sc[s][cid].get("finish_reason") == "length") for s in P.SC_SEEDS)}
        trunc["B0-SC-majority"] = trunc["B0-SC-union"]
        valid_samples = sum(1 for x in samples if x)
        for m, res in results.items():
            rows.append(dict(base, method=m, pred=pred(res), truncated=trunc[m], valid_samples=valid_samples,
                             **{k: (None if v is None else str(v)) for k, v in case_metrics(c["rule"], c["gold"], res).items()}))
    return rows


def hyp_table(new_rows, anchor_rows, split):
    out = []
    for h, (key, comp, stratum, direction) in HYP.items():
        res = {}
        for m in C.CONFIGS:
            sel = lambda rs: [r for r in rs if r["model"] == m and (stratum is None or r.get(stratum) == "1")]
            ra = sel([r for r in anchor_rows if r["method"] == "ANCHOR"])
            rb = sel([r for r in new_rows if r["method"] == comp])
            if ra and rb:
                res[m] = paired_rare(ra, rb, key) if key == "false_det" else paired_effect(ra, rb, key)
        adj = holm({m: r["p"] for m, r in res.items()})
        for m, r in res.items():
            if split == "test":
                ok = (r["hi"] < 0) if direction == "lower" else (r["lo"] > 0)
                verdict = "supported" if ok and adj.get(m, 1) < 0.05 else "not supported"
            else:
                verdict = "descriptive"
            out.append({"split": split, "hypothesis": h, "config": m, "metric": key, "comparator": comp,
                        "stratum": stratum or "all", "diff": r["diff"], "lo": r["lo"], "hi": r["hi"],
                        "interval": r.get("method", "bootstrap"), "p_raw": r["p"], "p_holm": adj.get(m),
                        "n_cases": r["n_cases"], "n_families": r["n_families"],
                        "discordant_families": r.get("discordant_families", ""), "verdict": verdict})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default=str(C.ROOT / "runs_rev"))
    ap.add_argument("--out", default=str(C.OUT / "C_stronger_b0"))
    a = ap.parse_args()
    import rev_freeze
    h = rev_freeze.verify(strict=True)
    header = HEADER_C.format(h=h)
    out = Path(a.out)
    all_rows, hyps, levels = [], [], []
    for split in ("test", "test_hard", "test_stress"):
        new = [r for m in C.CONFIGS for r in score_split(a.runs, C.DATA / f"{split}.jsonl", m)]
        anchor = C.load_rows(split, rep="0", methods={"ANCHOR", "B0-direct"})
        all_rows += new
        hyps += hyp_table(new, anchor, split)
        for m in C.CONFIGS:
            for meth in ("ANCHOR", "B0-direct") + METHODS:
                rs = [r for r in (anchor if meth in ("ANCHOR", "B0-direct") else new) if r["model"] == m and r["method"] == meth]
                levels.append({"split": split, "config": m, "method": meth, "n": len(rs),
                               "exact": micro_macro(rs, "exact")[0], "false_det": micro_macro(rs, "false_det")[0],
                               "sound": micro_macro(rs, "sound")[0], "invalid": micro_macro(rs, "abstain")[0]})
    fields = sorted({k for r in all_rows for k in r})
    p1 = C.write_csv(out / "C_rows.csv", all_rows, fields, header=header)
    p2 = C.write_csv(out / "C_hypotheses.csv", hyps, list(hyps[0].keys()), header=header)
    p3 = C.write_csv(out / "C_levels.csv", levels, list(levels[0].keys()), header=header)
    f = lambda x, d=3: "n/a" if x is None else f"{x:.{d}f}"
    L = [header, "", "## Phase C report: stronger direct baselines (prespecified secondary analyses, frozen after the "
         "original results were known; the original confirmatory results stand unchanged)", ""]
    for split in ("test", "test_hard", "test_stress"):
        L += [f"### {split}{' (analysis set)' if split == 'test' else ' (descriptive)'}", "",
              "| hypothesis | config | diff [95% CI] | raw p | Holm p | discordant fam. | verdict |", "|---|---|---|---|---|---|---|"]
        for r in hyps:
            if r["split"] == split:
                L.append(f"| {r['hypothesis']} | {C.SHORT[r['config']]} | {f(r['diff'])} [{f(r['lo'])}, {f(r['hi'])}] | "
                         f"{f(r['p_raw'], 4)} | {f(r['p_holm'], 4)} | {r['discordant_families']} | {r['verdict']} |")
        L += ["", "| config | method | exact | FD | sound | invalid |", "|---|---|---|---|---|---|"]
        for r in levels:
            if r["split"] == split:
                L.append(f"| {C.SHORT[r['config']]} | {r['method']} | {f(r['exact'])} | {f(r['false_det'])} | {f(r['sound'])} | {f(r['invalid'])} |")
        L.append("")
    p4 = C.write_text(out / "C_report.md", "\n".join(L), header=header)
    C.log_step(f"python -I scripts/revision/c_score.py --runs {a.runs}", [], [p1, p2, p3, p4], "Phase C scored and analysed")
    print("\n".join(L))


if __name__ == "__main__":
    main()
