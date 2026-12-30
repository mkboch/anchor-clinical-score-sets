"""REVISION R1 Phase C reporting (author condition, 2026-12-28; definition C-R in DEFINITIONS.md): coverage check
before scoring, and truncation / invalid-output rates per split x configuration x route. Descriptive only; uses the
frozen coverage check (c_score.read_checked), parser (anchorcalc.llm_io.parse_direct) and aggregations (c_prompts).

    python -I scripts/revision/c_rates.py --coverage-only     # step 1: every case, every file, every seed; stops on a gap
    python -I scripts/revision/c_rates.py                     # step 2: rates -> results/revision/C_stronger_b0/C_rates.{csv,md}
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import c_prompts as P  # noqa: E402
import c_score as S  # noqa: E402
from anchorcalc.llm_io import parse_direct  # noqa: E402
from anchorcalc.rules import RULES  # noqa: E402

SPLITS = ("test", "test_hard", "test_stress")


def load(runs, cases_path, model):
    """Coverage-checked raw outputs: (cases, ids, fs, {seed: sc})."""
    cases = [json.loads(x) for x in open(cases_path, encoding="utf-8")]
    split = Path(cases_path).stem
    ids = [f'{c["family"]}|{c["variant"]}' for c in cases]
    d = Path(runs) / model
    fs = S.read_checked(d / f"{split}.direct_fs.r0.jsonl", set(ids))
    sc = {s: S.read_checked(d / f"{split}.direct_sc.s{s}.r0.jsonl", set(ids)) for s in P.SC_SEEDS}
    return cases, ids, fs, sc


def parsed(rec, scale):
    return parse_direct(rec["text"], scale) if rec.get("text") is not None else None


def rates(runs, cases_path, model):
    cases, ids, fs, sc = load(runs, cases_path, model)
    split = Path(cases_path).stem
    n = len(cases)
    cnt = {"direct_fs": [0, 0, n]}
    for s in P.SC_SEEDS:
        cnt[f"direct_sc s{s}"] = [0, 0, n]
    agg_inv = {"B0-FS": 0, "B0-SC-union": 0, "B0-SC-majority": 0}
    for c, cid in zip(cases, ids):
        scale = RULES[c["rule"]].scale
        pf = parsed(fs[cid], scale)
        cnt["direct_fs"][0] += fs[cid].get("finish_reason") == "length"
        cnt["direct_fs"][1] += not pf
        agg_inv["B0-FS"] += not pf
        samples = []
        for s in P.SC_SEEDS:
            r = sc[s][cid]
            p = parsed(r, scale)
            samples.append(p)
            cnt[f"direct_sc s{s}"][0] += r.get("finish_reason") == "length"
            cnt[f"direct_sc s{s}"][1] += not p
        agg_inv["B0-SC-union"] += not P.aggregate_union(samples)
        agg_inv["B0-SC-majority"] += not P.aggregate_majority(samples)
    pooled = [sum(cnt[f"direct_sc s{s}"][i] for s in P.SC_SEEDS) for i in (0, 1)] + [n * len(P.SC_SEEDS)]
    cnt["direct_sc pooled"] = pooled
    out = []
    for route, (t, inv, den) in cnt.items():
        out.append({"split": split, "config": model, "level": "raw output", "route": route, "n": den,
                    "truncated": t, "truncation_rate": t / den, "invalid": inv, "invalid_rate": inv / den})
    for m, inv in agg_inv.items():
        out.append({"split": split, "config": model, "level": "aggregated method", "route": m, "n": n,
                    "truncated": "", "truncation_rate": "", "invalid": inv, "invalid_rate": inv / n})
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default=str(C.ROOT / "runs_rev"))
    ap.add_argument("--out", default=str(C.OUT / "C_stronger_b0"))
    ap.add_argument("--coverage-only", action="store_true")
    ap.add_argument("--configs", nargs="+", default=list(C.CONFIGS))
    ap.add_argument("--splits", nargs="+", default=list(SPLITS))
    a = ap.parse_args(argv)
    import rev_freeze
    h = rev_freeze.verify(strict=True)
    header = S.HEADER_C.format(h=h)
    if a.coverage_only:
        lines = []
        for split in a.splits:
            for m in a.configs:
                cases, ids, fs, sc = load(a.runs, C.DATA / f"{split}.jsonl", m)
                lines.append(f"{split} {m}: {len(ids)} cases; direct_fs {len(fs)}; "
                             + "; ".join(f"direct_sc s{s} {len(sc[s])}" for s in P.SC_SEEDS))
        msg = "COVERAGE OK (every case in every file, every seed, no duplicate or unknown id)\n" + "\n".join(lines)
        print(msg)
        C.log_step("python -I scripts/revision/c_rates.py --coverage-only", [], [], msg.splitlines()[0])
        return 0
    rows = [r for split in a.splits for m in a.configs for r in rates(a.runs, C.DATA / f"{split}.jsonl", m)]
    out = Path(a.out)
    p1 = C.write_csv(out / "C_rates.csv", rows, list(rows[0].keys()), header=header)
    f = lambda x: "" if x == "" else f"{x:.4f}"
    L = [header, "", "## Phase C truncation and invalid-output rates (definition C-R; descriptive; caps unchanged)", "",
         "| split | config | level | route / method | n | truncated | truncation rate | invalid | invalid rate |",
         "|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| {r['split']} | {C.SHORT[r['config']]} | {r['level']} | {r['route']} | {r['n']} | {r['truncated']} | "
                 f"{f(r['truncation_rate'])} | {r['invalid']} | {f(r['invalid_rate'])} |")
    p2 = C.write_text(out / "C_rates.md", "\n".join(L), header=header)
    C.log_step("python -I scripts/revision/c_rates.py", [], [p1, p2], "Phase C truncation/invalid rates written")
    print("\n".join(L))
    return 0


if __name__ == "__main__":
    sys.exit(main())
