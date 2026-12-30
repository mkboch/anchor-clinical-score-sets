"""REVISION R1 A7: external comparison uncertainty (EXPLORATORY: post-study, previously inspected data).
DEFINITIONS.md A7.

    python -I scripts/revision/a7_external.py            # tables (env_cpu)
    env_rev/bin/python -I scripts/revision/a7_plot.py     # Figure 4 with CIs
"""
from __future__ import annotations

import csv
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import stats_rev as S  # noqa: E402
from scipy.stats import beta, binom  # noqa: E402
from anchorcalc.stats import wilson  # noqa: E402

COLS = {  # method -> (registry column, MedCalc column)
    "ANCHOR": ("anchor_v23_normal", "anchor_v23_medcalc"), "B1": ("b1_v23_normal", "b1_v23_medcalc"),
    "ANCHOR-D": ("anchor_d_normal", "anchor_d_medcalc"), "B1-D": ("b1_d_normal", "b1_d_medcalc"),
    "B0-C": ("b0c_normal", "b0c_medcalc"), "original B0": ("b0_v23", "b0_v23")}
PAIRS = (("ANCHOR", "B0-C"), ("ANCHOR-D", "B0-C"), ("ANCHOR", "B1"))


def clopper_pearson(k, n, level=0.95):
    a = 1 - level
    lo = 0.0 if k == 0 else float(beta.ppf(a / 2, k, n - k + 1))
    hi = 1.0 if k == n else float(beta.ppf(1 - a / 2, k + 1, n - k))
    return lo, hi


def mcnemar_exact(b, c):
    """Two-sided exact McNemar (binomial on discordant pairs) and two-sided mid-p."""
    n = b + c
    if n == 0:
        return 1.0, 1.0
    k = min(b, c)
    p = min(1.0, 2 * float(binom.cdf(k, n, 0.5)))
    mid = min(1.0, 2 * (float(binom.cdf(k, n, 0.5)) - 0.5 * float(binom.pmf(k, n, 0.5))))
    return p, mid


def main():
    with open(C.EXT_CASES, newline="", encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    exact = defaultdict(dict)   # (config, profile, method) -> {case_id: 0/1}
    calc = {}
    for r in rows:
        off = frozenset({float(r["official"])})
        calc[r["case_id"]] = r["calculator"]
        for meth, (cn, cm) in COLS.items():
            for prof, col in (("registry", cn), ("MedCalc", cm)):
                exact[(r["configuration"], prof, meth)][r["case_id"]] = int(C.parse_set(r[col]) == off)
    counts, tests, percalc = [], [], []
    for m in C.CONFIGS:
        for prof in ("registry", "MedCalc"):
            for meth in COLS:
                e = exact[(m, prof, meth)]
                k, n = sum(e.values()), len(e)
                lo, hi = clopper_pearson(k, n)
                counts.append({"config": m, "profile": prof, "method": meth, "exact": k, "n": n, "rate": k / n,
                               "cp_lo": lo, "cp_hi": hi})
                byc = defaultdict(list)
                for cid, v in e.items():
                    byc[calc[cid]].append(v)
                for cal, vs in sorted(byc.items()):
                    wl, wh = wilson(sum(vs) / len(vs), len(vs))
                    percalc.append({"config": m, "profile": prof, "method": meth, "calculator": cal, "exact": sum(vs),
                                    "n": len(vs), "wilson_lo": wl, "wilson_hi": wh})
            for x, y in PAIRS:
                ex, ey = exact[(m, prof, x)], exact[(m, prof, y)]
                b = sum(1 for cid in ex if ex[cid] == 1 and ey[cid] == 0)
                c = sum(1 for cid in ex if ex[cid] == 0 and ey[cid] == 1)
                p, mid = mcnemar_exact(b, c)
                tests.append({"config": m, "profile": prof, "comparison": f"{x} vs {y}", "exact_first": sum(ex.values()),
                              "exact_second": sum(ey.values()), "b_first_only": b, "c_second_only": c,
                              "p_exact_two_sided": p, "p_mid": mid})
    p1 = C.write_csv(C.OUT / "A7_external_counts.csv", counts, ["config", "profile", "method", "exact", "n", "rate", "cp_lo", "cp_hi"])
    p2 = C.write_csv(C.OUT / "A7_external_tests.csv", tests, ["config", "profile", "comparison", "exact_first", "exact_second",
                                                              "b_first_only", "c_second_only", "p_exact_two_sided", "p_mid"])
    p3 = C.write_csv(C.OUT / "A7_external_per_calculator.csv", percalc,
                     ["config", "profile", "method", "calculator", "exact", "n", "wilson_lo", "wilson_hi"])
    f = S.fmt
    L = ["## A7. External comparison uncertainty (EXPLORATORY: post-study analysis of previously inspected cases)", "",
         "120 MedCalc-Bench Verified cases per configuration; exact = predicted set equals {official label}. "
         "Clopper–Pearson 95% CIs; exact two-sided McNemar on discordant cases (b = first method only exact, "
         "c = second only), mid-p also shown. 'original B0' is the unknown-aware singleton match (same in both profiles).", "",
         "### Counts with Clopper–Pearson 95% CI", "", "| configuration | profile | " + " | ".join(COLS) + " |",
         "|---|---|" + "---|" * len(COLS)]
    idx = {(r["config"], r["profile"], r["method"]): r for r in counts}
    for m in C.CONFIGS:
        for prof in ("registry", "MedCalc"):
            L.append(f"| {C.SHORT[m]} | {prof} | " + " | ".join(
                f"{idx[(m, prof, x)]['exact']} [{idx[(m, prof, x)]['cp_lo'] * 120:.0f}–{idx[(m, prof, x)]['cp_hi'] * 120:.0f}]"
                for x in COLS) + " |")
    L += ["", "Bracketed values are the CI limits expressed as counts of 120.", "",
          "### Exact McNemar tests", "", "| configuration | profile | comparison | exact (first / second) | b | c | p exact | mid-p |",
          "|---|---|---|---|---|---|---|---|"]
    for t in tests:
        L.append(f"| {C.SHORT[t['config']]} | {t['profile']} | {t['comparison']} | {t['exact_first']} / {t['exact_second']} | "
                 f"{t['b_first_only']} | {t['c_second_only']} | {t['p_exact_two_sided']:.2g} | {t['p_mid']:.2g} |")
    L += ["", "Per-calculator Wilson CIs (n = 20 each): `A7_external_per_calculator.csv`. Figure: `fig4_with_ci.pdf`."]
    p4 = C.write_text(C.OUT / "A7_external_tests.md", "\n".join(L))
    print("\n".join(L))
    C.log_step("python -I scripts/revision/a7_external.py", [C.EXT_CASES], [p1, p2, p3, p4], "A7 external CIs and McNemar computed")


if __name__ == "__main__":
    main()
