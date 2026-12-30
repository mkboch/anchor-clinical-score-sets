"""REVISION R1 statistics wrappers around the FROZEN anchorcalc.stats functions (seed 20261228).

No new statistical method is introduced: cluster bootstrap = frozen cluster_mean_ci / paired_effect,
permutation = frozen signflip_p (exact enumeration when <= 16 families differ).
"""
from __future__ import annotations

import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
from anchorcalc.stats import cluster_mean_ci, paired_effect, signflip_p, holm  # noqa: E402,F401


def mean_ci(rows, key):
    """Case-weighted mean with family-bootstrap 95% CI. rows: dicts with 'family' and key (num or str)."""
    est, lo, hi = cluster_mean_ci(rows, key, n_boot=C.N_BOOT, seed=C.SEED)
    n = sum(1 for r in rows if r.get(key) not in (None, "", "None"))
    return {"est": est, "lo": lo, "hi": hi, "n": n, "families": len({r["family"] for r in rows})}


def _aligned(rows_a, rows_b, key):
    num = lambda x: None if x in (None, "", "None") else float(x)
    a = {(r["family"], r["variant"]): num(r.get(key)) for r in rows_a}
    b = {(r["family"], r["variant"]): num(r.get(key)) for r in rows_b}
    return {k: (a[k], b[k]) for k in set(a) & set(b) if a[k] is not None and b[k] is not None}


def paired(rows_a, rows_b, key):
    """A - B: case-weighted difference, family-bootstrap CI (frozen paired_effect, seed), two-sided
    family sign-flip p (frozen signflip_p, exact if <= 16 discordant families), discordant counts."""
    al = _aligned(rows_a, rows_b, key)
    if not al:
        return {"diff": None, "lo": None, "hi": None, "p": None, "n_cases": 0, "n_families": 0,
                "discordant": 0, "discordant_families": 0, "est_a": None, "est_b": None}
    keep = set(al)
    pe = paired_effect([r for r in rows_a if (r["family"], r["variant"]) in keep],
                       [r for r in rows_b if (r["family"], r["variant"]) in keep],
                       key, n_boot=C.N_BOOT, n_perm=1, seed=C.SEED)
    fam = defaultdict(float)
    disc_f = set()
    for (f, _), (x, y) in al.items():
        fam[f] += x - y
        if x != y:
            disc_f.add(f)
    p = signflip_p([fam[f] for f in sorted(fam)], n_perm=C.N_PERM, seed=C.SEED)
    n = len(al)
    return {"diff": pe["diff"], "lo": pe["lo"], "hi": pe["hi"], "p": p, "n_cases": n, "n_families": len(fam),
            "discordant": sum(1 for x, y in al.values() if x != y), "discordant_families": len(disc_f),
            "est_a": sum(x for x, _ in al.values()) / n, "est_b": sum(y for _, y in al.values()) / n}


def ratio_ci(rows, num_key, den_key, n_boot=None, seed=None):
    """Bootstrap CI of (mean(den) - mean(num)) / mean(den) over families (relative reduction)."""
    n_boot = n_boot or C.N_BOOT
    by = defaultdict(lambda: [0.0, 0.0, 0])
    for r in rows:
        b = by[r["family"]]
        b[0] += float(r[num_key]); b[1] += float(r[den_key]); b[2] += 1
    fams = sorted(by)
    tot = lambda fs: (sum(by[f][0] for f in fs), sum(by[f][1] for f in fs))
    a, d = tot(fams)
    est = None if d == 0 else (d - a) / d
    rng = random.Random(seed if seed is not None else C.SEED)
    boots, dropped = [], 0
    for _ in range(n_boot):
        a_, d_ = tot([rng.choice(fams) for _ in fams])
        if d_ == 0:
            dropped += 1
            continue
        boots.append((d_ - a_) / d_)
    boots.sort()
    if not boots:
        return {"est": est, "lo": None, "hi": None, "dropped": dropped}
    k = len(boots)
    return {"est": est, "lo": boots[int(0.025 * k)], "hi": boots[max(0, int(0.975 * k) - 1)], "dropped": dropped}


def fmt(x, d=3):
    return "n/a" if x is None else f"{x:.{d}f}"


WORKERS = 24   # bounded so other users' jobs on the shared server are not crowded out


def _call(args):
    fn, a = args
    return fn(*a)


def pmap(fn, arglist, workers=WORKERS):
    """Parallel map of fn(*args) over arglist (results in order). Each call uses the fixed seed, so
    results are identical to a serial run."""
    from concurrent.futures import ProcessPoolExecutor
    if len(arglist) < 4:
        return [fn(*a) for a in arglist]
    with ProcessPoolExecutor(max_workers=workers) as ex:
        return list(ex.map(_call, [(fn, a) for a in arglist], chunksize=1))
