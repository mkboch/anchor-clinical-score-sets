"""REVISION R1 Phase 0: reconcile five manuscript headline numbers against the archived row files.

Stops (exit code 2) if any number differs from the manuscript at the reported precision.
Also checks that the archived `exact` flag equals [parse(pred) == set(gold)] for every valid row,
so later revision analyses can rebuild sets from `pred` and the frozen case gold.

    python -I scripts/revision/r0_reconcile.py
"""
from __future__ import annotations

import csv
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

MANUSCRIPT = {   # value ranges as printed in the abstract / Results
    "natural ANCHOR exact": (0.896, 0.962, 3),
    "H1a (ANCHOR - B0 FD)": (-0.117, -0.035, 3),
    "H2 (ANCHOR - B2 exact, coupling-exposed)": (0.838, 0.992, 3),
    "onset subgroup ANCHOR exact (215 cases)": (0.163, 0.516, 3),
    "external frozen ANCHOR (both profiles)": (64, 77, 0),
    "external B0-C (both profiles)": (97, 110, 0),
}


def mean(xs):
    return sum(xs) / len(xs) if xs else None


def paired_mean_diff(ra, rb, key):
    a = {(r["family"], r["variant"]): float(r[key]) for r in ra if r[key] not in ("", None)}
    b = {(r["family"], r["variant"]): float(r[key]) for r in rb if r[key] not in ("", None)}
    ks = set(a) & set(b)
    return mean([a[k] - b[k] for k in ks]), len(ks)


def main():
    rows = C.load_rows("test", rep="0", methods={"ANCHOR", "B0-direct", "B2-marginal"})
    cases = C.load_cases("test")
    by = defaultdict(list)
    for r in rows:
        by[(r["model"], r["method"])].append(r)
    got = defaultdict(list)
    L = ["## Phase 0 reconciliation (natural test, repeat 0; external post-study case file)", "",
         "| configuration | ANCHOR exact | H1a diff | H2 diff | onset n | onset exact |", "|---|---|---|---|---|---|"]
    for m in C.CONFIGS:
        a, b0, b2 = by[(m, "ANCHOR")], by[(m, "B0-direct")], by[(m, "B2-marginal")]
        ex = mean([float(r["exact"]) for r in a])
        h1a, _ = paired_mean_diff(a, b0, "false_det")
        ce = lambda rs: [r for r in rs if r["coupling_exposed"] == "1"]
        h2, n2 = paired_mean_diff(ce(a), ce(b2), "exact")
        on = [r for r in a if r["in_episode_onset"] == "1"]
        oe = mean([float(r["exact"]) for r in on])
        got["natural ANCHOR exact"].append(ex)
        got["H1a (ANCHOR - B0 FD)"].append(h1a)
        got["H2 (ANCHOR - B2 exact, coupling-exposed)"].append(h2)
        got["onset subgroup ANCHOR exact (215 cases)"].append(oe)
        L.append(f"| {C.SHORT[m]} | {ex:.3f} | {h1a:.3f} | {h2:.3f} (n={n2}) | {len(on)} | {oe:.3f} |")
    # consistency: archived exact == [pred == gold]
    bad = n = 0
    for r in rows:
        if r["output"] != "ok":
            continue
        p = C.parse_set(r["pred"])
        if p is None:
            continue
        g = frozenset(float(x) for x in cases[(r["family"], r["variant"])]["gold"])
        n += 1
        bad += int((p == g) != (r["exact"] == "1"))
    L += ["", f"Consistency: archived `exact` equals [parse(pred) == case gold] in {n - bad}/{n} valid rows "
          f"(ANCHOR, B0, B2; repeat 0).", ""]
    # external
    ext = defaultdict(lambda: defaultdict(int))
    with open(C.EXT_CASES, newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            off = float(r["official"])
            for col in ("anchor_v23_normal", "anchor_v23_medcalc", "b0c_normal", "b0c_medcalc"):
                s = C.parse_set(r[col])
                ext[r["configuration"]][col] += int(s == frozenset({off}))
    L += ["| configuration | ANCHOR registry | ANCHOR MedCalc | B0-C registry | B0-C MedCalc |", "|---|---|---|---|---|"]
    for m in C.CONFIGS:
        e = ext[m]
        L.append(f"| {C.SHORT[m]} | {e['anchor_v23_normal']} | {e['anchor_v23_medcalc']} | {e['b0c_normal']} | "
                 f"{e['b0c_medcalc']} |")
        got["external frozen ANCHOR (both profiles)"] += [e["anchor_v23_normal"], e["anchor_v23_medcalc"]]
        got["external B0-C (both profiles)"] += [e["b0c_normal"], e["b0c_medcalc"]]
    L += ["", "| headline | manuscript | recomputed | match |", "|---|---|---|---|"]
    ok_all = bad == 0
    for k, (lo, hi, d) in MANUSCRIPT.items():
        v = got[k]
        rlo, rhi = round(min(v), d), round(max(v), d)
        ok = (rlo == lo and rhi == hi)
        ok_all &= ok
        fmt = (lambda x: f"{x:.{d}f}") if d else (lambda x: f"{int(x)}")
        L.append(f"| {k} | {fmt(lo)} to {fmt(hi)} | {fmt(rlo)} to {fmt(rhi)} | {'yes' if ok else '**NO**'} |")
    onset_n = {len([r for r in by[(m, 'ANCHOR')] if r['in_episode_onset'] == '1']) for m in C.CONFIGS}
    ok_all &= onset_n == {215}
    L += ["", f"Onset subgroup size per configuration: {sorted(onset_n)} (manuscript: 215).", "",
          f"**Reconciliation: {'PASS' if ok_all else 'FAIL — stop and report'}**"]
    out = C.write_text(C.OUT / "R0_reconciliation.md", "\n".join(L))
    print("\n".join(L))
    C.log_step("python -I scripts/revision/r0_reconcile.py", [C.ROWS["test"], C.DATA / "test.jsonl", C.EXT_CASES],
               [out], f"reconciliation {'PASS' if ok_all else 'FAIL'}")
    sys.exit(0 if ok_all else 2)


if __name__ == "__main__":
    main()
