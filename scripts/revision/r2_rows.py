"""REVISION R1 Round 2: R2-A2, A3, A4, A5, A10 from the archived per-case rows (post hoc, descriptive).
DEFINITIONS.md Round 2. CPU only, read-only.

    python -I scripts/revision/r2_rows.py
"""
from __future__ import annotations

import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import stats_rev as S  # noqa: E402

HEADER = "# REVISION R1 Round 2 — post hoc analysis of archived outputs (descriptive)"
M = {"ANCHOR": "ANCHOR", "ANCHOR-H": "ANCHOR-H", "B0": "B0-direct", "B1": "B1-LLM-normal", "B2": "B2-marginal",
     "B5": "B5-llm-executor"}
INV = {v: k for k, v in M.items()}


def flag(r, k):
    return int(float(r[k] or 0))


def pset(r):
    return C.parse_set(r["pred"]) if r["output"] == "ok" else None


# ------------------------------------------------------------------ pure helpers (toy-tested)
def subset_check(pairs):
    """pairs: [(P_anchor, P_b2, gold)] valid nonempty. -> violations, b2 singletons, narrowed-to-singleton exact/FD."""
    viol = b2s = nar_ex = nar_fd = 0
    for a, b, g in pairs:
        if not a <= b:
            viol += 1
            continue                       # a violation is reported, never classified further
        if len(b) == 1:
            b2s += 1
        elif len(a) == 1:
            if a == g:
                nar_ex += 1
            else:
                nar_fd += 1
    return {"violations": viol, "b2_singleton": b2s, "narrowed_singleton_exact": nar_ex,
            "narrowed_singleton_fd": nar_fd}


def fd_decomposition(pairs):
    """pairs: [(fd_anchor, fd_b0, in_subset)] -> counts a (ANCHOR FD only), b (B0 FD only), net in/out shares."""
    out = Counter()
    for fa, fb, ins in pairs:
        key = "in" if ins else "out"
        if fa and not fb:
            out["a_" + key] += 1
        if fb and not fa:
            out["b_" + key] += 1
    net_in = out["b_in"] - out["a_in"]
    net_out = out["b_out"] - out["a_out"]
    tot = net_in + net_out
    return {"a_in": out["a_in"], "b_in": out["b_in"], "a_out": out["a_out"], "b_out": out["b_out"],
            "net_in": net_in, "net_out": net_out, "net_total": tot,
            "share_out": net_out / tot if tot else None}


def singleton_profile(items):
    """items: [(P or None, abstain_flag, gold)] -> singleton/FD decomposition (R2-A5)."""
    n = len(items)
    c = Counter()
    for p, ab, g in items:
        if p is None:
            c["abstain" if ab else "invalid"] += 1
            continue
        if len(p) == 1:
            c["singleton"] += 1
            if p != g:
                c["fd"] += 1
                if len(g) == 1:
                    c["fd_wrong_det"] += 1
                elif p <= g:
                    c["fd_amb_inside"] += 1
                else:
                    c["fd_amb_outside"] += 1
    return {"n": n, "singleton": c["singleton"], "singleton_rate": c["singleton"] / n if n else None,
            "fd": c["fd"], "fd_share_of_singletons": c["fd"] / c["singleton"] if c["singleton"] else None,
            "fd_wrong_det": c["fd_wrong_det"], "fd_amb_inside": c["fd_amb_inside"],
            "fd_amb_outside": c["fd_amb_outside"], "invalid": c["invalid"], "abstain": c["abstain"]}


def rare(k, n):
    return f"{k}/{n:,} ({100 * k / n:.3f}%)" if n else ""


# ------------------------------------------------------------------ analyses
def load(split):
    rows = C.load_rows(split, rep="0", methods=set(M.values()))
    cases = C.load_cases(split)
    by = defaultdict(dict)                 # (model, method) -> {(family, variant): row}
    for r in rows:
        by[(r["model"], r["method"])][(r["family"], r["variant"])] = r
    return rows, cases, by


def a2(cases, by):
    cell = {k: (bool(c["strata"]["coupling_exposed"]), bool(c["strata"]["timepoint_dependent"])) for k, c in cases.items()}
    jobs, meta, levels = [], [], []
    for m in C.CONFIGS:
        A = by[(m, "ANCHOR")]
        for E in (True, False):
            for T in (True, False):
                ks = [k for k, v in cell.items() if v == (E, T)]
                fams = len({k[0] for k in ks})
                lv = {"config": m, "exposed": int(E), "timepoint_dependent": int(T), "cases": len(ks), "families": fams}
                for lab in ("ANCHOR", "B0", "B2", "B5"):
                    R = by[(m, M[lab])]
                    for key in ("exact", "false_det"):
                        lv[f"{lab}_{key}"] = sum(flag(R[k], key) for k in ks) / len(ks) if ks else None
                levels.append(lv)
                for comp in ("B0", "B2", "B5"):
                    for key in ("exact", "false_det"):
                        jobs.append(([A[k] for k in ks], [by[(m, M[comp])][k] for k in ks], key))
                        meta.append({"config": m, "cell": f"E{int(E)}T{int(T)}", "comparison": f"ANCHOR-{comp}",
                                     "metric": key})
        for sub, comp, key, sel in (("non-exposed", "B2", "exact", lambda k: not cell[k][0]),
                                    ("non-timepoint-dependent", "B0", "false_det", lambda k: not cell[k][1]),
                                    ("all", "B0", "false_det", lambda k: True),
                                    ("all", "B2", "exact", lambda k: True)):
            ks = [k for k in cell if sel(k)]
            jobs.append(([A[k] for k in ks], [by[(m, M[comp])][k] for k in ks], key))
            meta.append({"config": m, "cell": sub, "comparison": f"ANCHOR-{comp}", "metric": key})
    res = S.pmap(S.paired, jobs)
    diffs = [{**mt, **{k: r[k] for k in ("diff", "lo", "hi", "p", "n_cases", "n_families", "discordant")}}
             for mt, r in zip(meta, res)]
    dec = []
    for m in C.CONFIGS:
        A, B = by[(m, "ANCHOR")], by[(m, "B0-direct")]
        d = fd_decomposition([(flag(A[k], "false_det"), flag(B[k], "false_det"), cell[k][1]) for k in cell])
        dec.append({"config": m, **d})
    return levels, diffs, dec


def a3(split, cases, by):
    out = []
    for m in C.CONFIGS:
        A, B = by[(m, "ANCHOR")], by[(m, "B2-marginal")]
        pairs = []
        for k in cases:
            pa, pb = pset(A[k]), pset(B[k])
            if pa and pb:
                pairs.append((pa, pb, frozenset(float(x) for x in cases[k]["gold"])))
        sc = subset_check(pairs)
        fd_a = sum(flag(A[k], "false_det") for k in cases)
        fd_b = sum(flag(B[k], "false_det") for k in cases)
        same_ev = sum(1 for k in cases if A[k]["ev_sha"] == B[k]["ev_sha"])
        out.append({"split": split, "config": m, "pairs_valid": len(pairs), "same_evidence_hash": same_ev,
                    **sc, "fd_anchor": fd_a, "fd_b2": fd_b, "n": len(cases)})
    return out


def a4(split, cases, by):
    out = []
    rules = sorted({c["rule"] for c in cases.values()})
    for m in C.CONFIGS:
        for lab in ("ANCHOR", "ANCHOR-H", "B0", "B2", "B5"):
            R = by[(m, M[lab])]
            for rule in rules + ["ALL"]:
                ks = [k for k, c in cases.items() if rule == "ALL" or c["rule"] == rule]
                sing = sum(1 for k in ks if (p := pset(R[k])) is not None and len(p) == 1)
                inval = sum(1 for k in ks if pset(R[k]) is None)
                out.append({"split": split, "config": m, "method": lab, "rule": rule, "n": len(ks),
                            "exact": sum(flag(R[k], "exact") for k in ks) / len(ks),
                            "containment": sum(flag(R[k], "sound") for k in ks) / len(ks),
                            "singleton_rate": sing / len(ks), "fd_count": sum(flag(R[k], "false_det") for k in ks),
                            "invalid_count": inval})
    return out


def a5(split, cases, by):
    out = []
    for m in C.CONFIGS:
        for lab in ("ANCHOR", "ANCHOR-H", "B0", "B1", "B2", "B5"):
            R = by[(m, M[lab])]
            ks = [k for k in cases if lab != "B1" or R[k].get("applicable", "1") == "1"]
            items = [(pset(R[k]), flag(R[k], "abstain"), frozenset(float(x) for x in cases[k]["gold"])) for k in ks]
            prof = singleton_profile(items)
            amb = [k for k in ks if len(cases[k]["gold"]) > 1]
            amb_used = sum(1 for k in amb if pset(R[k]) is not None)
            out.append({"split": split, "config": m, "method": lab, **prof,
                        "fd_rate_print": rare(prof["fd"], prof["n"]),
                        "amb_gold_total": len(amb), "amb_gold_excluded_invalid": len(amb) - amb_used,
                        "amb_gold_used": amb_used})
    return out


def initial(c):
    if c["task"] == "convention":
        return True
    if c["task"] == "requested":
        cur = [a for a in c["anchors"] if a["episode"] == "current"]
        return c["requested"] == min(cur, key=lambda a: a["time_h"])["id"]
    return False


def a10(cases, by):
    jobs, meta, counts = [], [], []
    for rule in ("PERC", "Wells PE"):
        later = [k for k, c in cases.items() if c["rule"] == rule and not initial(c)]
        for task in ("requested", "all"):
            ks = [k for k in later if cases[k]["task"] == task]
            counts.append({"rule": rule, "task": task, "cases": len(ks), "later_total": len(later)})
            for m in C.CONFIGS:
                A = by[(m, "ANCHOR")]
                for comp, key in (("B0", "false_det"), ("B5", "exact"), ("B5", "false_det")):
                    jobs.append(([A[k] for k in ks], [by[(m, M[comp])][k] for k in ks], key))
                    meta.append({"rule": rule, "task": task, "config": m, "comparison": f"ANCHOR-{comp}", "metric": key})
    res = S.pmap(S.paired, jobs)
    return counts, [{**mt, **{k: r[k] for k in ("diff", "lo", "hi", "p", "n_cases", "n_families")}}
                    for mt, r in zip(meta, res)]


def main():
    out = {}
    nat_rows, nat_cases, nat_by = load("test")
    lv, df, dec = a2(nat_cases, nat_by)
    out["PH_A2_levels.csv"], out["PH_A2_diffs.csv"], out["PH_A2_fd_events.csv"] = lv, df, dec
    a3r, a4r, a5r = [], [], []
    for split in ("test", "test_hard", "test_stress"):
        rows, cases, by = (nat_rows, nat_cases, nat_by) if split == "test" else load(split)
        a3r += a3(split, cases, by)
        if split != "test_stress":
            a4r += a4(split, cases, by)
        a5r += a5(split, cases, by)
    out["PH_A3_subset.csv"], out["PH_A4_per_rule.csv"], out["PH_A5_singletons.csv"] = a3r, a4r, a5r
    cnt, a10r = a10(nat_cases, nat_by)
    out["PH_A10_later_counts.csv"], out["PH_A10_later.csv"] = cnt, a10r
    paths = []
    for name, rows in out.items():
        paths.append(C.write_csv(C.OUT / name, rows, list(rows[0]), header=HEADER))
    # checks reported in the log
    viol = sum(r["violations"] for r in a3r)
    fd85 = sum(r["fd_count"] for r in a4r if r["split"] == "test" and r["method"] == "ANCHOR" and r["rule"] == "ALL")
    fd_sc = sum(r["fd_count"] for r in a4r if r["split"] == "test" and r["method"] == "ANCHOR"
                and r["rule"] in ("SOFA", "CHA2DS2-VASc"))
    later = {(c["rule"]): c["later_total"] for c in cnt}
    msg = f"A3 subset violations {viol}; A4 ANCHOR natural FD {fd85}, SOFA+CHA2DS2-VASc {fd_sc}; A10 later {later}"
    C.log_step("python -I scripts/revision/r2_rows.py", [C.ROWS[s] for s in C.ROWS], paths, msg)
    print(msg)
    return 1 if viol else 0


if __name__ == "__main__":
    sys.exit(main())
