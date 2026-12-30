"""REVISION R1 A3: set width and singleton collapse (post hoc, descriptive). DEFINITIONS.md A3.

    python -I scripts/revision/a3_width.py            # tables (env_cpu)
    env_rev/bin/python -I scripts/revision/a3_plot.py  # figure
"""
from __future__ import annotations

import csv
import math
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import stats_rev as S  # noqa: E402

METHODS = {"ANCHOR": "ANCHOR", "ANCHOR-H": "ANCHOR-H", "B0": "B0-direct", "B1": "B1-LLM-normal",
           "B2": "B2-marginal", "B3": "B3-first-bounds", "B4": "B4-abstain", "B5": "B5-llm-executor"}
SPLITS = ("test", "test_hard", "test_stress")


def nearest_rank(xs, q):
    xs = sorted(xs)
    return xs[max(0, math.ceil(q * len(xs)) - 1)] if xs else None


def width_stats(pairs, n_total):
    """pairs: [(P, G)] valid predictions; n_total includes invalid/abstain."""
    sizes = [len(p) for p, _ in pairs]
    amb = [(p, g) for p, g in pairs if len(g) > 1]
    m = lambda xs: sum(xs) / len(xs) if xs else None
    return {"n": n_total, "valid": len(pairs), "invalid_rate": (n_total - len(pairs)) / n_total if n_total else None,
            "mean_size": m(sizes), "mean_excess": m([len(p - g) for p, g in pairs]),
            "mean_missed": m([len(g - p) for p, g in pairs]), "median_size": nearest_rank(sizes, 0.5),
            "p90_size": nearest_rank(sizes, 0.9), "singleton": m([int(len(p) == 1) for p, _ in pairs]),
            "n_gold_amb": len(amb), "collapse_given_amb": m([int(len(p) == 1) for p, _ in amb])}


def main():
    out = []
    for split in SPLITS:
        cases = C.load_cases(split)
        rows = C.load_rows(split, rep="0", methods=set(METHODS.values()))
        grp = defaultdict(lambda: {"pairs": [], "n": 0, "exact": []})
        for r in rows:
            if r.get("applicable", "1") == "0":
                continue
            g = frozenset(float(x) for x in cases[(r["family"], r["variant"])]["gold"])
            p = C.parse_set(r["pred"]) if r["output"] == "ok" else None
            for det in ("ALL", "gold determinate" if len(g) == 1 else "gold ambiguous"):
                d = grp[(r["model"], r["method"], det)]
                d["n"] += 1
                d["exact"].append(float(r["exact"] or 0))
                if p:
                    d["pairs"].append((p, g))
        for (m, meth, det), d in sorted(grp.items()):
            label = next(k for k, v in METHODS.items() if v == meth)
            out.append({"split": split, "config": m, "method": label, "stratum": det,
                        "exact": sum(d["exact"]) / len(d["exact"]), **width_stats(d["pairs"], d["n"])})
    fields = ["split", "config", "method", "stratum", "n", "valid", "invalid_rate", "exact", "mean_size", "mean_excess",
              "mean_missed", "median_size", "p90_size", "singleton", "n_gold_amb", "collapse_given_amb"]
    p1 = C.write_csv(C.OUT / "A3_width.csv", out, fields)
    # external, unknown-aware and singleton routes
    ext = []
    cols = {"ANCHOR (unknown-aware)": "anchor_v23_unknown", "ANCHOR-D (unknown-aware)": "anchor_d_unknown",
            "original B0 (unknown-aware)": "b0_v23", "B0-C registry": "b0c_normal", "B0-C MedCalc": "b0c_medcalc"}
    with open(C.EXT_CASES, newline="", encoding="utf-8") as fh:
        er = list(csv.DictReader(fh))
    for m in C.CONFIGS:
        rs = [r for r in er if r["configuration"] == m]
        for lab, col in cols.items():
            sets = [(C.parse_set(r[col]), float(r["official"])) for r in rs]
            val = [(s, o) for s, o in sets if s]
            ext.append({"config": m, "method": lab, "n": len(rs), "valid": len(val),
                        "mean_size": sum(len(s) for s, _ in val) / len(val) if val else None,
                        "singleton": sum(len(s) == 1 for s, _ in val) / len(val) if val else None,
                        "containment": sum(o in s for s, o in val) / len(rs),
                        "exact": sum(s == frozenset({o}) for s, o in val) / len(rs)})
    p2 = C.write_csv(C.OUT / "A3_width_external.csv", ext,
                     ["config", "method", "n", "valid", "mean_size", "singleton", "containment", "exact"])
    f = S.fmt
    L = ["## A3. Set width and singleton collapse (post hoc, descriptive)", "",
         "Width statistics over valid predictions (invalid/abstain rate shown); exactness counts invalid as 0. "
         "Collapse = P(|P| = 1 | |G| > 1): how often a method returns a single score when the gold set is ambiguous. "
         "Repeat 0; B1 applicable cases only (it is a single-value method by design).", ""]
    for split in SPLITS:
        L += [f"### {split}: all cases", "",
              "| configuration | method | exact | mean |P| | excess |P\\G| | missed |G\\P| | median / p90 |P| | singleton | "
              "collapse given |G|>1 (n) | invalid |", "|---|---|---|---|---|---|---|---|---|---|"]
        for r in out:
            if r["split"] != split or r["stratum"] != "ALL" or r["method"] not in ("ANCHOR", "ANCHOR-H", "B0", "B2", "B5", "B1"):
                continue
            L.append(f"| {C.SHORT[r['config']]} | {r['method']} | {f(r['exact'])} | {f(r['mean_size'], 2)} | "
                     f"{f(r['mean_excess'], 2)} | {f(r['mean_missed'], 2)} | {r['median_size']} / {r['p90_size']} | "
                     f"{f(r['singleton'])} | {f(r['collapse_given_amb'])} ({r['n_gold_amb']}) | {f(r['invalid_rate'])} |")
        L.append("")
    L += ["### External (120 MedCalc cases; single official label, so no collapse rate)", "",
          "| configuration | method | valid | mean |P| | singleton | label containment | exact |", "|---|---|---|---|---|---|---|"]
    for r in ext:
        L.append(f"| {C.SHORT[r['config']]} | {r['method']} | {r['valid']}/{r['n']} | {f(r['mean_size'], 2)} | "
                 f"{f(r['singleton'])} | {f(r['containment'])} | {f(r['exact'])} |")
    L += ["", "Full table (all methods incl. B3/B4, strata gold determinate / ambiguous): `A3_width.csv`; external: "
          "`A3_width_external.csv`; figure: `A3_width.pdf`."]
    p3 = C.write_text(C.OUT / "A3_width.md", "\n".join(L))
    print("\n".join(L[:30]))
    C.log_step("python -I scripts/revision/a3_width.py", [C.ROWS[s] for s in SPLITS] + [C.EXT_CASES], [p1, p2, p3],
               "A3 width tables computed")


if __name__ == "__main__":
    main()
