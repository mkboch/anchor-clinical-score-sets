"""REVISION R1 A4: breakdown by temporal scope of the timepoint-varying criterion groups (post hoc,
descriptive). DEFINITIONS.md A4. Uses the frozen gold machinery read-only.

    python -I scripts/revision/a4_scope.py
"""
from __future__ import annotations

import sys
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import stats_rev as S  # noqa: E402
from anchorcalc.gold import _scoring_anchors, _raw_candidates  # noqa: E402  (frozen, read-only use)
from anchorcalc.rules import RULES, INDEX, WINDOW  # noqa: E402

SPLITS = ("test", "test_hard", "test_stress")
HYP = {"H2": ("exact", "B2-marginal", "coupling_exposed"), "H2b": ("exact", "B0-direct", "timepoint_dependent"),
       "H5-exact": ("exact", "B5-llm-executor", None), "H5-falsedet": ("false_det", "B5-llm-executor", None)}


def group_points(case, rule, var, anchor):
    """Admissible point set of one criterion group at one scoring anchor (union over undated assignments)."""
    timed = {v.name for v in rule.vars if v.scope in (INDEX, WINDOW)}
    undated = [f for f in case["facts"] if f["anchor"] is None and f["var"] in timed]
    pts = set()
    for bits in product([0, 1], repeat=len(undated)):
        assigned = [f for f, b in zip(undated, bits) if b]
        cand = _raw_candidates(case, rule, var, anchor, assigned, "unknown")
        if isinstance(cand, tuple):                       # ("WORST", raws): worst value in the window
            pts.add(max(var.points(x) for x in cand[1]))
        else:
            pts.update(var.points(x) for x in cand)
    return frozenset(pts)


def scope_tag(case):
    rule = RULES[case["rule"]]
    anchors = _scoring_anchors(case, rule)
    if len(anchors) < 2:
        return "none", ()
    varying = []
    for v in rule.vars:
        sets = {group_points(case, rule, v, a) for a in anchors}
        if len(sets) > 1:
            varying.append(v)
    if not varying:
        return "none", ()
    return "+".join(sorted({v.scope for v in varying})), tuple(sorted(v.name for v in varying))


def main():
    out, tagrows = [], []
    for split in SPLITS:
        cases = C.load_cases(split)
        tags = {k: scope_tag(c) for k, c in cases.items()}
        cnt = Counter(t for t, _ in tags.values())
        fams = defaultdict(set)
        for k, (t, _) in tags.items():
            fams[t].add(k[0])
        small = sorted(t for t in cnt if cnt[t] < 30 or len(fams[t]) < 15)
        final = {k: ("other" if t in small else t) for k, (t, _) in tags.items()}
        for t in sorted(cnt):
            tagrows.append({"split": split, "tag": t, "cases": cnt[t], "families": len(fams[t]),
                            "pooled_into_other": int(t in small),
                            "timepoint_dependent": sum(1 for k, c in cases.items() if tags[k][0] == t
                                                       and c["strata"]["timepoint_dependent"]),
                            "variables": ";".join(sorted({v for k, (tt, vs) in tags.items() if tt == t for v in vs}))})
        rows = C.load_rows(split, rep="0", methods={"ANCHOR", "B0-direct", "B2-marginal", "B5-llm-executor"})
        for r in rows:
            k = (r["family"], r["variant"])
            r["scope_tag"], r["view"], r["tasktype"] = final[k], r["variant"], r["task"]
        jobs = []
        for dim in ("scope_tag", "view", "tasktype"):
            for t in sorted({r[dim] for r in rows}):
                sel = [r for r in rows if r[dim] == t]
                for m in C.CONFIGS:
                    a = [r for r in sel if r["model"] == m and r["method"] == "ANCHOR"]
                    for key in ("exact", "false_det"):
                        jobs.append(("level", (split, dim, t, m, "ANCHOR", key), S.mean_ci, (a, key)))
                        b0 = [r for r in sel if r["model"] == m and r["method"] == "B0-direct"]
                        jobs.append(("level", (split, dim, t, m, "B0", key), S.mean_ci, (b0, key)))
                    for h, (key, comp, st) in HYP.items():
                        f = (lambda r: True) if st is None else (lambda r, s=st: r[s] == "1")
                        aa = [r for r in a if f(r)]
                        bb = [r for r in sel if r["model"] == m and r["method"] == comp and f(r)]
                        jobs.append(("contrast", (split, dim, t, m, h, key), S.paired, (aa, bb, key)))
        res = S.pmap(lambda_dispatch, [(fn, args) for _, _, fn, args in jobs])
        for (kind, meta, _, _), r in zip(jobs, res):
            split_, dim, t, m, what, key = meta
            if kind == "level":
                out.append({"split": split_, "dimension": dim, "tag": t, "config": m, "quantity": f"{what} {key}",
                            "est": r["est"], "lo": r["lo"], "hi": r["hi"], "n_cases": r["n"], "n_families": r["families"]})
            else:
                out.append({"split": split_, "dimension": dim, "tag": t, "config": m, "quantity": what,
                            "est": r["diff"], "lo": r["lo"], "hi": r["hi"], "p": r["p"], "n_cases": r["n_cases"],
                            "n_families": r["n_families"], "discordant_families": r["discordant_families"]})
    p1 = C.write_csv(C.OUT / "A4_scope_strata.csv", out,
                     ["split", "dimension", "tag", "config", "quantity", "est", "lo", "hi", "p", "n_cases",
                      "n_families", "discordant_families"])
    p2 = C.write_csv(C.OUT / "A4_scope_tags.csv", tagrows,
                     ["split", "tag", "cases", "families", "pooled_into_other", "timepoint_dependent", "variables"])
    f = S.fmt
    L = ["## A4. Breakdown by temporal scope (post hoc, descriptive)", "",
         "Scope tag = scopes of the criterion groups whose gold admissible points differ across the gold scoring "
         "anchors (frozen gold machinery); 'none' = no varying group (includes every single-anchor case). Tags with "
         "< 30 cases or < 15 families are pooled into 'other'. Repeat 0; bootstrap 95% CIs, raw permutation p.", "",
         "### Tags", "", "| split | tag | cases | families | timepoint-dependent | pooled into other | varying variables |",
         "|---|---|---|---|---|---|---|"]
    for t in tagrows:
        L.append(f"| {t['split']} | {t['tag']} | {t['cases']} | {t['families']} | {t['timepoint_dependent']} | "
                 f"{'yes' if t['pooled_into_other'] else 'no'} | {t['variables']} |")
    for split in SPLITS:
        L += ["", f"### {split}: ANCHOR exactness and paired effects by scope tag", "",
              "| tag | config | ANCHOR exact | B0 exact | H2 (vs B2, coupling) | H2b (vs B0, tp-dep.) | H5-exact | H5-falsedet |",
              "|---|---|---|---|---|---|---|---|"]
        sel = [r for r in out if r["split"] == split and r["dimension"] == "scope_tag"]
        for t in sorted({r["tag"] for r in sel}):
            for m in C.CONFIGS:
                g = {r["quantity"]: r for r in sel if r["tag"] == t and r["config"] == m}
                c = lambda q: ("—" if not g[q]["n_cases"] else
                               f"{f(g[q]['est'])} [{f(g[q]['lo'])}, {f(g[q]['hi'])}] (n={g[q]['n_cases']})")
                L.append(f"| {t} | {C.SHORT[m]} | {f(g['ANCHOR exact']['est'])} | {f(g['B0 exact']['est'])} | {c('H2')} | "
                         f"{c('H2b')} | {c('H5-exact')} | {c('H5-falsedet')} |")
    L += ["", "View-type and task-type breakdowns: `A4_scope_strata.csv` (dimension = view / tasktype)."]
    p3 = C.write_text(C.OUT / "A4_scope_strata.md", "\n".join(L))
    print("\n".join(L[:40]))
    C.log_step("python -I scripts/revision/a4_scope.py", [C.ROWS[s] for s in SPLITS] + [C.DATA / f"{s}.jsonl" for s in SPLITS],
               [p1, p2, p3], "A4 scope strata computed")


def lambda_dispatch(fn, args):
    return fn(*args)


if __name__ == "__main__":
    main()
