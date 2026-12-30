"""Pre-specified statistics: family-clustered paired bootstrap CIs, family-level
sign-flip permutation p-values, Holm correction, micro and macro (per-score) means."""
from __future__ import annotations
import random
from collections import defaultdict


def _num(x):
    if x in (None, "", "None"):
        return None
    return float(x)


def family_diffs(rows_a, rows_b, key):
    """Align on (family, variant); return {family: mean(a - b)} over aligned cases."""
    a = {(r["family"], r["variant"]): _num(r[key]) for r in rows_a}
    b = {(r["family"], r["variant"]): _num(r[key]) for r in rows_b}
    per = defaultdict(list)
    for k in set(a) & set(b):
        if a[k] is not None and b[k] is not None:
            per[k[0]].append(a[k] - b[k])
    return {f: sum(v) / len(v) for f, v in per.items()}, sum(len(v) for v in per.values())


def paired_effect(rows_a, rows_b, key, n_boot=2000, n_perm=10000, seed=0):
    """Case-weighted mean difference, family-clustered bootstrap 95% CI, and a
    two-sided sign-flip permutation p-value on family-level differences."""
    a = {(r["family"], r["variant"]): _num(r[key]) for r in rows_a}
    b = {(r["family"], r["variant"]): _num(r[key]) for r in rows_b}
    by = defaultdict(list)
    for k in set(a) & set(b):
        if a[k] is not None and b[k] is not None:
            by[k[0]].append(a[k] - b[k])
    fams = sorted(by)
    if not fams:
        return {"diff": None, "lo": None, "hi": None, "p": None, "n_cases": 0, "n_families": 0}
    tot = lambda fs: sum(sum(by[f]) for f in fs) / sum(len(by[f]) for f in fs)
    est = tot(fams)
    rng = random.Random(seed)
    boots = sorted(tot([rng.choice(fams) for _ in fams]) for _ in range(n_boot))
    sums = [sum(by[f]) for f in fams]
    n = sum(len(by[f]) for f in fams)
    obs = abs(sum(sums))
    hits = sum(1 for _ in range(n_perm)
               if abs(sum(s if rng.random() < 0.5 else -s for s in sums)) >= obs - 1e-12)
    return {"diff": est, "lo": boots[int(0.025 * n_boot)], "hi": boots[int(0.975 * n_boot) - 1],
            "p": (hits + 1) / (n_perm + 1), "n_cases": n, "n_families": len(fams)}


def holm(pvals: dict) -> dict:
    """Holm-adjusted p-values for a family of tests {name: p}."""
    items = sorted((p, k) for k, p in pvals.items() if p is not None)
    m, out, running = len(items), {}, 0.0
    for i, (p, k) in enumerate(items):
        running = max(running, min(1.0, (m - i) * p))
        out[k] = running
    return out


def micro_macro(rows, key, by="rule"):
    vals = [(_num(r[key]), r[by]) for r in rows if _num(r[key]) is not None]
    if not vals:
        return None, None
    micro = sum(v for v, _ in vals) / len(vals)
    g = defaultdict(list)
    for v, k in vals:
        g[k].append(v)
    macro = sum(sum(x) / len(x) for x in g.values()) / len(g)
    return micro, macro


# ---------------------------------------------------------------- v2.2 A12: repeated runs
ALLCASE_KEYS = ("g1_valid", "g3_recall", "g4_attr_sem", "g4_attr_strict")
METRIC_KEYS = ("exact", "false_det", "sound", "abstain", "spurious", "cat_exact", "cat_false_det", "size",
               "parse_ok", "ev_recall", "ev_precision", "strict_attribution", "strict_attribution_sem",
               "joint_correct", "joint_correct_sem", "req_correct", "req_correct_sem", "tp_identity",
               "tp_episode", "tp_timing", "event_timing", "truncated", "output_tokens", "n_obs",
               "dropped_quote", "dropped_value", "dropped_unit", "dropped_var", "dropped_timepoint_ref") + ALLCASE_KEYS


def add_allcase(r):
    """v2.2.1 (A16): gate metrics on the 'every expected case' basis, set PER REPEAT before averaging.
    An invalid or missing extraction contributes 0 to recall and attribution in that repeat. (In v2.2
    None values were dropped while averaging repeats, so a case with one invalid repeat kept the
    attribution of its valid repeats - the G4 bug.) A valid extraction with no recovered fact has no
    attribution (None: not applicable); recall already scores it 0."""
    if "parse_ok" not in r or r.get("route") not in (None, "", "extract"):
        return r
    ok = _num(r.get("parse_ok")) == 1.0
    r = dict(r)
    r["g1_valid"] = 1.0 if ok else 0.0
    rec = _num(r.get("ev_recall"))
    r["g3_recall"] = rec if ok and rec is not None else (0.0 if not ok else None)
    for src, dst in (("strict_attribution_sem", "g4_attr_sem"), ("strict_attribution", "g4_attr_strict")):
        v = _num(r.get(src))
        r[dst] = v if ok else 0.0
    return r


def collapse_reps(rows, by=("model", "method", "family", "variant")):
    """Repeated runs are repeated measurements of the same case, not new observations: average every
    metric within (model, method, case) first; inference then clusters by family as before.
    All-case gate metrics are fixed per repeat BEFORE averaging (add_allcase)."""
    groups = defaultdict(list)
    for r in rows:
        r = add_allcase(r)
        groups[tuple(r[k] for k in by)].append(r)
    out = []
    for _, rs in groups.items():
        row = dict(rs[0])
        row["n_reps"] = len(rs)
        for k in METRIC_KEYS:
            vals = [_num(r.get(k)) for r in rs if _num(r.get(k)) is not None]
            row[k] = (sum(vals) / len(vals)) if vals else None
        out.append(row)
    return out


def rep_agreement(rows):
    """Share of cases whose predicted score set is identical in every repeat (cases with >= 2 reps)."""
    groups = defaultdict(set)
    counts = defaultdict(int)
    for r in rows:
        k = (r["model"], r["method"], r["family"], r["variant"])
        groups[k].add(r.get("pred"))
        counts[k] += 1
    keys = [k for k in groups if counts[k] >= 2]
    return (sum(1 for k in keys if len(groups[k]) == 1) / len(keys)) if keys else None, len(keys)


def cluster_mean_ci(rows, key, n_boot=2000, seed=0):
    """Case-weighted mean of `key` with a family-clustered bootstrap 95% CI."""
    by = defaultdict(list)
    for r in rows:
        v = _num(r.get(key))
        if v is not None:
            by[r["family"]].append(v)
    fams = sorted(by)
    if not fams:
        return None, None, None
    tot = lambda fs: sum(sum(by[f]) for f in fs) / sum(len(by[f]) for f in fs)
    rng = random.Random(seed)
    boots = sorted(tot([rng.choice(fams) for _ in fams]) for _ in range(n_boot))
    return tot(fams), boots[int(0.025 * n_boot)], boots[int(0.975 * n_boot) - 1]



# ---------------------------------------------------------------- v2.3 A23: rare-event intervals
# (supersedes v2.2.1 A20; the v2.2.1 code is archived in archive/v2.2.1/)
#
# Two estimands are distinguished and always reported together:
#   case-weighted  theta_C = share of evaluable cases with the event (unit = case; the estimand of
#                  T1, M3 and the false-determinate hypotheses);
#   family-level   theta_F = share of families with >= 1 event (unit = family = independent unit).
# theta_F has an exact Clopper-Pearson interval on integer family counts. theta_C has clustered
# cases; its interval is Clopper-Pearson on the design-effect-ceiling effective sample size, i.e.
# the variance the case-weighted estimator has when every case of a family is identical
# (rho = 1): n* = (sum m_f)^2 / sum m_f^2 (Kish effective number of clusters; = number of
# families when families are equal-sized, which reproduces the v2.2.1 A20 bound). No ICC is
# estimated, so the bound is monotone in events and never the degenerate bootstrap [0, 0].
# Paired differences use a paired interval, never upper(A) - estimate(B) (which is not a
# confidence bound for the difference): Newcombe's hybrid score interval for paired proportions
# (method 10) on the family-level indicators (exact counts) and, for the case-weighted difference
# with < 5 discordant families, on case-weighted proportions with the same rho = 1 effective n.
# With >= 5 discordant families the case-weighted difference uses the family-clustered bootstrap.
# p-values: family-level sign-flip permutation, enumerated exactly when <= 16 families differ.
from scipy.stats import beta as _beta, norm as _norm      # CPU analysis dependency (requirements-cpu.txt)


def _beta_ppf(q, a, b):
    return float(_beta.ppf(q, a, b))


def icc_binary(by_family):
    """One-way ANOVA intra-cluster correlation for a binary outcome; None if not estimable."""
    k = len(by_family)
    n = sum(len(v) for v in by_family.values())
    if k < 2 or n <= k:
        return None
    p = sum(sum(v) for v in by_family.values()) / n
    if p in (0.0, 1.0):
        return None
    msb = sum(len(v) * (sum(v) / len(v) - p) ** 2 for v in by_family.values()) / (k - 1)
    msw = sum(sum((x - sum(v) / len(v)) ** 2 for x in v) for v in by_family.values()) / (n - k)
    m0 = (n - sum(len(v) ** 2 for v in by_family.values()) / n) / (k - 1)
    den = msb + (m0 - 1) * msw
    return None if den <= 0 else (msb - msw) / den


def _cp(p, n_eff, level):
    """Clopper-Pearson for proportion p with (possibly non-integer) effective sample size n_eff."""
    x = p * n_eff
    a = 1 - level
    lo = 0.0 if x <= 0 else _beta_ppf(a / 2, x, n_eff - x + 1)
    hi = 1.0 if x >= n_eff else _beta_ppf(1 - a / 2, x + 1, n_eff - x)
    return lo, hi


def kish_clusters(by_family):
    """Effective sample size of a case-weighted mean when within-family correlation is 1."""
    n = sum(len(v) for v in by_family.values())
    return n * n / sum(len(v) ** 2 for v in by_family.values()) if n else 0.0


def _by_family(rows, key):
    by = defaultdict(list)
    for r in rows:
        v = _num(r.get(key))
        if v is not None:
            by[r["family"]].append(v)
    return by


def rare_rate_ci(rows, key="false_det", level=0.95):
    """Rare binary rate (T1, M3), v2.3 A23. Returns the case-weighted estimand (est, lo, hi: primary)
    and the family-level estimand (fam_est, fam_lo, fam_hi), plus the secondary Kish-ICC interval
    (lo_icc, hi_icc; reported only, non-monotone). Per-case values that are fractions (means over
    repeats) are used as they are; a family has an event if any of its values is > 0."""
    by = _by_family(rows, key)
    n = sum(len(v) for v in by.values())
    if n == 0:
        return {"est": None, "lo": None, "hi": None, "events": 0, "n": 0, "families": 0, "n_eff": None,
                "rho": None, "rho_used": None, "lo_icc": None, "hi_icc": None, "fam_events": 0,
                "fam_est": None, "fam_lo": None, "fam_hi": None}
    k = len(by)
    e = sum(sum(v) for v in by.values())
    p = e / n
    n_star = kish_clusters(by)
    lo, hi = _cp(p, n_star, level)
    fe = sum(1 for v in by.values() if any(x > 0 for x in v))
    flo, fhi = _cp(fe / k, float(k), level)
    rho = icc_binary(by)
    rho_icc = 1.0 if rho is None else min(1.0, max(0.0, rho))
    lo_i, hi_i = _cp(p, n / (1 + (n / k - 1) * rho_icc), level)
    return {"est": p, "lo": lo, "hi": hi, "events": e, "n": n, "families": k, "n_eff": n_star,
            "rho": rho, "rho_used": 1.0, "lo_icc": lo_i, "hi_icc": hi_i,
            "fam_events": fe, "fam_est": fe / k, "fam_lo": flo, "fam_hi": fhi}


def wilson(p, n, level=0.95):
    if n <= 0:
        return 0.0, 1.0
    z = float(_norm.ppf(1 - (1 - level) / 2))
    c = p + z * z / (2 * n)
    h = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5)
    d = 1 + z * z / n
    return max(0.0, (c - h) / d), min(1.0, (c + h) / d)


def newcombe_paired(p1, p2, phi, n, level=0.95):
    """Newcombe (1998, Stat Med 17:2635, method 10) hybrid score interval for p1 - p2 from paired
    data: Wilson limits of each margin combined with the correlation phi of the paired indicators."""
    l1, u1 = wilson(p1, n, level)
    l2, u2 = wilson(p2, n, level)
    d = p1 - p2
    lo = d - max(0.0, (p1 - l1) ** 2 - 2 * phi * (p1 - l1) * (u2 - p2) + (u2 - p2) ** 2) ** 0.5
    hi = d + max(0.0, (u1 - p1) ** 2 - 2 * phi * (u1 - p1) * (p2 - l2) + (p2 - l2) ** 2) ** 0.5
    return max(-1.0, lo), min(1.0, hi)


def _phi(xs, ys):
    n = len(xs)
    if n < 2:
        return 0.0
    mx, my = sum(xs) / n, sum(ys) / n
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    return 0.0 if sxx <= 0 or syy <= 0 else sxy / (sxx * syy) ** 0.5


def signflip_p(sums, n_perm=10000, seed=0, exact_max=16):
    """Two-sided family-level sign-flip permutation p-value for sum(sums) = 0. Exact enumeration
    when at most `exact_max` families have a non-zero difference (families with 0 do not change the
    statistic), otherwise Monte Carlo with the (hits + 1) / (n_perm + 1) correction."""
    nz = [s for s in sums if abs(s) > 1e-12]
    obs = abs(sum(nz))
    if not nz:
        return 1.0
    if len(nz) <= exact_max:
        from itertools import product
        hits = sum(1 for signs in product((1, -1), repeat=len(nz))
                   if abs(sum(g * s for g, s in zip(signs, nz))) >= obs - 1e-12)
        return hits / 2 ** len(nz)
    rng = random.Random(seed)
    hits = sum(1 for _ in range(n_perm) if abs(sum(s if rng.random() < 0.5 else -s for s in nz)) >= obs - 1e-12)
    return (hits + 1) / (n_perm + 1)


def paired_rare(rows_a, rows_b, key="false_det", min_discordant_families=5, level=0.95):
    """Paired difference A - B of a rare binary rate (H1a, H1b, H5-falsedet, M2), v2.3 A23.

    Case-weighted difference (primary): family-clustered bootstrap CI when >= 5 families contain a
    discordant case; otherwise Newcombe method 10 on the case-weighted proportions with the rho = 1
    effective sample size (kish_clusters) and the case-level correlation of the paired values.
    p-value: family-level sign-flip permutation (exact when <= 16 families differ); it always
    enters Holm. With few discordant families the smallest attainable p is large, so such a test
    cannot be declared significant; this is reported, not hidden.
    Family-level difference (reported): Newcombe method 10 on the per-family any-event indicators."""
    a = {(r["family"], r["variant"]): _num(r[key]) for r in rows_a}
    b = {(r["family"], r["variant"]): _num(r[key]) for r in rows_b}
    ks = sorted(k for k in set(a) & set(b) if a[k] is not None and b[k] is not None)
    if not ks:
        return {"diff": None, "lo": None, "hi": None, "p": None, "n_cases": 0, "n_families": 0,
                "method": "no data", "discordant": 0, "discordant_families": 0}
    fam = defaultdict(list)
    for k in ks:
        fam[k[0]].append(k)
    disc = sum(1 for k in ks if a[k] != b[k])
    disc_f = sum(1 for f, kk in fam.items() if any(a[k] != b[k] for k in kk))
    sums = [sum(a[k] - b[k] for k in kk) for f, kk in sorted(fam.items())]
    p = signflip_p(sums)
    xa, xb = [a[k] for k in ks], [b[k] for k in ks]
    pa, pb = sum(xa) / len(ks), sum(xb) / len(ks)
    ia = [1.0 if any(a[k] > 0 for k in kk) else 0.0 for f, kk in sorted(fam.items())]
    ib = [1.0 if any(b[k] > 0 for k in kk) else 0.0 for f, kk in sorted(fam.items())]
    nf = len(fam)
    flo, fhi = newcombe_paired(sum(ia) / nf, sum(ib) / nf, _phi(ia, ib), nf, level)
    out = {"n_cases": len(ks), "n_families": nf, "discordant": disc, "discordant_families": disc_f, "p": p,
           "est_a": pa, "est_b": pb, "fam_diff": (sum(ia) - sum(ib)) / nf, "fam_lo": flo, "fam_hi": fhi,
           "fam_events_a": int(sum(ia)), "fam_events_b": int(sum(ib))}
    if disc_f >= min_discordant_families:
        sel_a = [r for r in rows_a if (r["family"], r["variant"]) in set(ks)]
        sel_b = [r for r in rows_b if (r["family"], r["variant"]) in set(ks)]
        bo = paired_effect(sel_a, sel_b, key)
        out.update(diff=bo["diff"], lo=bo["lo"], hi=bo["hi"], method="bootstrap")
        return out
    by = defaultdict(list)
    for k in ks:
        by[k[0]].append(1)
    n_star = kish_clusters(by)
    lo, hi = newcombe_paired(pa, pb, _phi(xa, xb), n_star, level)
    out.update(diff=pa - pb, lo=lo, hi=hi, method="newcombe-rho1")
    return out
