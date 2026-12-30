"""REVISION R1 A8: T1 estimand quotes and coverage simulation of the case-weighted Clopper–Pearson-on-n*
interval and the family-level any-event interval (post hoc). DEFINITIONS.md A8 (+ dated amendment).

    python -I scripts/revision/a8_coverage.py
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.special import betaln
from scipy.stats import beta as _beta, binom

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

RATES = (0.002, 0.005, 0.01, 0.02, 0.03)
ICCS = (0.0, 0.05, 0.2, 0.5, 0.9)
REPS = 10_000


def cp_vec(x, n, level=0.95):
    """Clopper–Pearson with possibly non-integer x and n (frozen anchorcalc.stats._cp formula), vectorized."""
    a = 1 - level
    x = np.asarray(x, float)
    lo = np.where(x <= 0, 0.0, _beta.ppf(a / 2, np.maximum(x, 1e-300), n - x + 1))
    hi = np.where(x >= n, 1.0, _beta.ppf(1 - a / 2, x + 1, np.maximum(n - x, 1e-300)))
    return lo, hi


def family_true(pi, rho, sizes, weighted):
    sizes = np.asarray(sizes, float)
    if rho == 0:
        q = 1 - (1 - pi) ** sizes
    elif rho >= 1:
        q = np.full_like(sizes, pi)
    else:
        s = 1 / rho - 1
        a, b = pi * s, (1 - pi) * s
        q = 1 - np.exp(betaln(a, b + sizes) - betaln(a, b))
    return float((q * sizes).sum() / sizes.sum()) if weighted else float(q.mean())


def simulate(sizes, pi, rho, reps, rng):
    """Returns dict of coverages for one grid cell."""
    sizes = np.asarray(sizes, int)
    F, n = len(sizes), int(sizes.sum())
    n_star = n * n / float((sizes ** 2).sum())
    if rho == 0:
        pf = np.full((reps, F), pi)
    elif rho >= 1:
        pf = (rng.random((reps, F)) < pi).astype(float)
    else:
        s = 1 / rho - 1
        pf = rng.beta(pi * s, (1 - pi) * s, size=(reps, F))
    ev = rng.binomial(np.broadcast_to(sizes, (reps, F)), pf)
    phat = ev.sum(axis=1) / n
    lo, hi = cp_vec(phat * n_star, n_star)
    fam = (ev > 0).sum(axis=1)
    flo, fhi = cp_vec(fam, float(F))
    tu, tw = family_true(pi, rho, sizes, False), family_true(pi, rho, sizes, True)
    return {"case_two_sided": float(np.mean((lo <= pi) & (pi <= hi))), "case_upper": float(np.mean(pi <= hi)),
            "fam_two_sided_unweighted": float(np.mean((flo <= tu) & (tu <= fhi))),
            "fam_upper_unweighted": float(np.mean(tu <= fhi)),
            "fam_two_sided_weighted": float(np.mean((flo <= tw) & (tw <= fhi))),
            "fam_upper_weighted": float(np.mean(tw <= fhi)),
            "fam_true_unweighted": tu, "fam_true_weighted": tw, "n_star": n_star,
            "mean_upper_case": float(hi.mean()), "mc_se": float(np.sqrt(0.95 * 0.05 / reps))}


def closed_form_rho1(F, pi, level=0.95):
    """Exact coverage of the case-weighted CP-on-n* interval for equal family sizes and rho = 1
    (n* = F, x = number of event families K ~ Bin(F, pi))."""
    ks = np.arange(F + 1)
    lo, hi = cp_vec(ks, float(F), level)
    w = binom.pmf(ks, F, pi)
    return float(w[(lo <= pi) & (pi <= hi)].sum()), float(w[pi <= hi].sum())


def quotes():
    text = (C.ROOT / "PROTOCOL_v2.3.md").read_text(encoding="utf-8").splitlines()
    want = ("| T1 |", "*case-weighted* θ_C", "*family-level* θ_F", "Single rates: θ_F", "the ρ = 1 effective sample size n*",
            "families when families are equal-sized", "T1 is evaluated on θ_C", "**Repeats (A29).**",
            "repeats 1 and 2 (their Pilot 2", "ANCHOR exact per repeat", "(false-determinate in any repeat)", "Holm family.")
    out = []
    for i, line in enumerate(text, 1):
        if any(w in line for w in want):
            out.append((i, line))
    return out


def main():
    sizes = list(Counter(json.loads(x)["family"] for x in open(C.DATA / "test.jsonl", encoding="utf-8")).values())
    rng = np.random.default_rng(C.SEED)
    rows = []
    for pi in RATES:
        for rho in ICCS:
            rows.append({"rate": pi, "icc": rho, **simulate(sizes, pi, rho, REPS, rng)})
    p1 = C.write_csv(C.OUT / "A8_coverage.csv", rows, list(rows[0].keys()))
    Q = quotes()
    T = ["## A8. T1 estimand (verbatim protocol quotes; no reinterpretation)", "",
         "Source: `PROTOCOL_v2.3.md` (frozen, v2.3-final-freeze). Line numbers in brackets.", ""]
    T += [f"> [{i}] {line}" for i, line in Q]
    T += ["", "Reading aid (not a reinterpretation): T1 is evaluated on the case-weighted θ_C, repeat 0; the "
          "'false-determinate in any repeat' quantity is listed among the A29 repeat-sensitivity reports, and "
          "'Nothing from repeats 1–2 enters a primary verdict or a Holm family'."]
    p2 = C.write_text(C.OUT / "A8_t1_estimand.md", "\n".join(T))
    L = ["## A8. Coverage of the T1 intervals (post hoc simulation)", "",
         f"Natural-test family sizes ({len(sizes)} families; sizes {dict(Counter(sizes))}; n* = {rows[0]['n_star']:.1f}). "
         f"Beta-binomial family model; {REPS:,} replicates per cell; numpy seed {C.SEED}; Monte Carlo SE of a 0.95 "
         f"coverage ≈ {rows[0]['mc_se']:.4f}. Upper-bound coverage = P(true rate ≤ upper 95% limit), the quantity T1 uses.", "",
         "| true rate | ICC | case-weighted two-sided | case-weighted upper | mean upper limit | family-level two-sided "
         "(θ_F, unweighted) | family-level upper (θ_F) | family-level two-sided (size-weighted, as first defined) |",
         "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| {r['rate']} | {r['icc']} | {r['case_two_sided']:.4f} | {r['case_upper']:.4f} | {r['mean_upper_case']:.4f} | "
                 f"{r['fam_two_sided_unweighted']:.4f} | {r['fam_upper_unweighted']:.4f} | {r['fam_two_sided_weighted']:.4f} |")
    cf = closed_form_rho1(360, 0.01)
    L += ["", f"Closed-form reference (equal sizes, ICC = 1, 360 families, rate 0.01): two-sided {cf[0]:.4f}, upper {cf[1]:.4f}."]
    p3 = C.write_text(C.OUT / "A8_coverage.md", "\n".join(L))
    print("\n".join(T[-14:]))
    print("\n".join(L))
    C.log_step("python -I scripts/revision/a8_coverage.py", [C.DATA / "test.jsonl", C.ROOT / "PROTOCOL_v2.3.md"],
               [p1, p2, p3], "A8 coverage simulation and T1 quotes")


if __name__ == "__main__":
    main()
