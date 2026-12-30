"""REVISION R1 C-W: A3 width statistics for the Phase C baselines (post hoc, descriptive). DEFINITIONS.md C-W.

    python -I scripts/revision/c_width.py      # env_cpu; writes results/revision/C_width.csv

Reuses a3_width.width_stats unchanged. ANCHOR and B0 rows are copied unchanged from A3_width.csv so that one file
holds all five methods of the Phase C figure and Discussion.
"""
from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import a3_width as A3  # noqa: E402
import common as C  # noqa: E402

HEADER = "# REVISION R1 — post hoc analysis of Phase C outputs (definition C-W; descriptive)"
C_ROWS = C.OUT / "C_stronger_b0" / "C_rows.csv"
PHASE_C = ("B0-FS", "B0-SC-union", "B0-SC-majority")
FIELDS = ["split", "config", "method", "stratum", "n", "valid", "invalid_rate", "exact", "mean_size", "mean_excess",
          "mean_missed", "median_size", "p90_size", "singleton", "n_gold_amb", "collapse_given_amb"]


def stats(rows, cases_by_split):
    grp = defaultdict(lambda: {"pairs": [], "n": 0, "exact": []})
    for r in rows:
        if r["method"] not in PHASE_C:
            continue
        g = frozenset(float(x) for x in cases_by_split[r["split"]][(r["family"], r["variant"])]["gold"])
        p = C.parse_set(r["pred"])
        for det in ("ALL", "gold determinate" if len(g) == 1 else "gold ambiguous"):
            d = grp[(r["split"], r["model"], r["method"], det)]
            d["n"] += 1
            d["exact"].append(float(r["exact"] or 0))
            if p:
                d["pairs"].append((p, g))
    return [{"split": s, "config": m, "method": meth, "stratum": det,
             "exact": sum(d["exact"]) / len(d["exact"]), **A3.width_stats(d["pairs"], d["n"])}
            for (s, m, meth, det), d in sorted(grp.items())]


def main():
    rows = C.read_csv(C_ROWS)
    cases = {s: C.load_cases(s) for s in sorted({r["split"] for r in rows})}
    out = [r for r in C.read_csv(C.OUT / "A3_width.csv") if r["method"] in ("ANCHOR", "B0")]
    out += stats(rows, cases)
    p = C.write_csv(C.OUT / "C_width.csv", out, FIELDS, header=HEADER)
    C.log_step("python -I scripts/revision/c_width.py", [C_ROWS, C.OUT / "A3_width.csv"], [p],
               f"C-W width rows: {len(out)}")


if __name__ == "__main__":
    main()
