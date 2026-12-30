"""REVISION R1 Round 2: R2-A6 (bounds gaps), A7 (worked example), A8 (onset classes), A9 (external partition),
A11 (Wells wording counts). Post hoc, descriptive. DEFINITIONS.md Round 2. CPU only, read-only.

    python -I scripts/revision/r2_gold.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
from a1_bands import bands  # noqa: E402
from anchorcalc.executor import execute_anchor, execute_marginal  # noqa: E402
from anchorcalc.llm_io import parse_extract  # noqa: E402
from anchorcalc.rules import RULES  # noqa: E402

HEADER = "# REVISION R1 Round 2 — post hoc analysis of archived outputs (descriptive)"
RUNS = C.HOME / "ANCHOR_v2.2" / "full" / "runs"
GLIMMER = "muse-glimmer-1.5-30b"


# ------------------------------------------------------------------ pure helpers (toy-tested)
def attainable(rule):
    tot = {0}
    for v in RULES[rule].vars:
        tot = {t + o for t in tot for o in v.options}
    return tot


def gaps(gold, grid=None):
    """gold: sorted ints. -> (non_contiguous, interval set). grid None = every integer."""
    lo, hi = min(gold), max(gold)
    full = {v for v in range(lo, hi + 1) if grid is None or v in grid}
    return bool(full - set(gold)), full


def partition(pred, label):
    if pred is None:
        return "invalid/abstained"
    if len(pred) == 1:
        return "exact singleton" if label in pred else "wrong singleton"
    return "multiple incl. label" if label in pred else "multiple excl. label"


def onset_class(case, f):
    anchors = {a["id"]: a["time_h"] for a in case["anchors"]}
    t = anchors.get(f["anchor"])
    text = f.get("text", f.get("quote", "")).lower()
    diag = "diagnos" in text
    if t is not None and f.get("event_h") is not None and abs(f["event_h"] - t) > 1e-9:
        return "a explicit event time"
    if diag and t is not None and f.get("event_h") is not None:
        return "b diagnosis at an assessment"
    neg = any(g["var"] == f["var"] and g.get("raw") is False and g is not f for g in case["facts"])
    if not diag and neg:
        return "c status change only"
    return "d not separable"


TIE = re.compile(r"equally likely|as likely as|equally probable", re.I)
THREE = re.compile(r"\b(3|three)[- ]days?\b|\b72 ?h(ours)?\b", re.I)


# ------------------------------------------------------------------ analyses
def a6():
    rows = []
    for split in ("test", "test_hard", "test_stress"):
        cases = C.load_cases(split).values()
        for rule in sorted({c["rule"] for c in cases}):
            grid = attainable(rule)
            cs = [c for c in cases if c["rule"] == rule]
            r = {"split": split, "rule": rule, "cases": len(cs), "multi_valued": 0, "noncontig_int": 0,
                 "noncontig_attainable": 0, "band_change_int": "", "band_change_attainable": ""}
            banded = bool(RULES[rule].bands)
            bc_i = bc_a = 0
            for c in cs:
                g = sorted(int(round(x)) for x in c["gold"])
                if len(g) > 1:
                    r["multi_valued"] += 1
                nci, fi = gaps(g)
                nca, fa = gaps(g, grid)
                r["noncontig_int"] += nci
                r["noncontig_attainable"] += nca
                if banded:
                    bg = bands(rule, frozenset(g))
                    bc_i += bands(rule, frozenset(fi)) != bg
                    bc_a += bands(rule, frozenset(fa)) != bg
            if banded:
                r["band_change_int"], r["band_change_attainable"] = bc_i, bc_a
            rows.append(r)
    return rows


def a8():
    out = []
    a5 = defaultdict(dict)
    with open(C.OUT / "A5_case_level.csv", encoding="utf-8") as fh:
        for r in csv.DictReader(l for l in fh if not l.startswith("#")):
            a5[(r["split"], r["config"])][(r["family"], r["variant"])] = r
    classes = Counter()
    for split in ("test", "test_hard", "test_stress"):
        cases = C.load_cases(split)
        rows = C.load_rows(split, rep="0", methods={"ANCHOR", "B0-direct"})
        by = defaultdict(dict)
        for r in rows:
            by[(r["model"], r["method"])][(r["family"], r["variant"])] = r
        cls = {}
        for k, c in cases.items():
            fs = [f for f in c["facts"] if f.get("onset")]
            if fs:
                cls[k] = onset_class(c, fs[0])
                classes[(split, cls[k])] += 1
        for m in C.CONFIGS:
            for cl in sorted(set(cls.values())):
                ks = [k for k, v in cls.items() if v == cl]
                A, B, O = by[(m, "ANCHOR")], by[(m, "B0-direct")], a5[(split, m)]
                mean = lambda d, f: sum(float(d[k][f] or 0) for k in ks) / len(ks)
                out.append({"split": split, "config": m, "class": cl, "cases": len(ks),
                            "anchor_exact": mean(A, "exact"), "anchor_fd": mean(A, "false_det"),
                            "anchor_onset_exact": mean(O, "onset_exact"), "anchor_onset_fd": mean(O, "onset_false_det"),
                            "b0_exact": mean(B, "exact"), "b0_fd": mean(B, "false_det")})
    # S37: distinct cases among the 210 configuration-case observations with event time within tolerance
    dist = set()
    obs = 0
    for (split, m), d in a5.items():
        if split != "test":
            continue
        for k, r in d.items():
            if r["onset"] == "1" and r["onset_class"].startswith("a "):
                obs += 1
                dist.add(k)
    return out, classes, obs, len(dist)


def a9():
    rows = []
    with open(C.EXT_CASES, newline="", encoding="utf-8") as fh:
        er = list(csv.DictReader(fh))
    for m in C.CONFIGS:
        rs = [r for r in er if r["configuration"] == m]
        for prof, ca, cb in (("registry", "anchor_v23_normal", "b0c_normal"), ("MedCalc", "anchor_v23_medcalc", "b0c_medcalc")):
            cnt = Counter()
            for r in rs:
                lab = float(r["official"])
                b = C.parse_set(r[cb])
                bok = "B0-C correct" if b == frozenset({lab}) else "B0-C incorrect"
                cnt[(partition(C.parse_set(r[ca]), lab), bok)] += 1
            for (part, bok), n in sorted(cnt.items()):
                rows.append({"config": m, "profile": prof, "anchor_output": part, "b0c": bok, "count": n})
    return rows


def a11():
    rows = []
    for split in ("test", "test_hard", "test_stress"):
        cs = [c for c in C.load_cases(split).values() if c["rule"] == "Wells PE"]
        tie = sum(bool(TIE.search(c["note"])) or any(TIE.search(f.get("text", f["quote"])) for f in c["facts"]) for c in cs)
        three = sum(bool(THREE.search(c["note"])) or any(THREE.search(f.get("text", f["quote"])) for f in c["facts"]) for c in cs)
        rows.append({"split": split, "wells_cases": len(cs), "tied_likelihood_statements": tie, "exactly_three_days": three})
    return rows


def a7():
    cases = C.load_cases("test")
    rows = C.load_rows("test", rep="0", methods={"ANCHOR", "B2-marginal"})
    by = defaultdict(dict)
    for r in rows:
        if r["model"] == GLIMMER:
            by[r["method"]][(r["family"], r["variant"])] = r
    pick, why = None, ""
    for k in sorted(cases):
        c = cases[k]
        if not c["strata"]["coupling_exposed"] or by["ANCHOR"][k]["exact"] != "1":
            continue
        g = sorted(int(round(x)) for x in c["gold"])
        pa, pb = C.parse_set(by["ANCHOR"][k]["pred"]), C.parse_set(by["B2-marginal"][k]["pred"])
        if gaps(g)[0] or (pb and pa and (pb - pa)):
            pick, why = k, ("non-contiguous gold" if gaps(g)[0] else "") + (" and " if gaps(g)[0] and pb - pa else "") + \
                ("B2-only total" if pb and pa and pb - pa else "")
            break
    c = cases[pick]
    rec = None
    for line in open(RUNS / GLIMMER / "test.extract.r0.jsonl", encoding="utf-8"):
        r = json.loads(line)
        if r["id"] == f'{c["family"]}|{c["variant"]}':
            rec = r
            break
    ev, audit = parse_extract(c, rec["text"])
    rule = RULES[c["rule"]]
    res_a, res_b = execute_anchor(rule, ev), execute_marginal(rule, ev)
    sc = rule.scale
    fmt = lambda s: ", ".join(f"{x / sc:g}" for x in sorted(s))
    def src(var, pts):
        """Assessments whose accepted observation of `var` gives `pts` points (patient constants: 'constant')."""
        hits = []
        for o in ev.obs:
            if o.var == var:
                try:
                    if rule.var(var).points(o.raw) == pts:
                        hits.append(o.anchor or "constant")
                except (TypeError, ValueError):
                    pass
        return ", ".join(sorted(set(hits))) or "no accepted observation (free)"
    L = ["## Worked audit example (synthetic natural-test case; configuration Glimmer, repeat 0)", "",
         f"Selected by a fixed rule: the first natural-test case by (family, variant) that is coupling-exposed, "
         f"Glimmer ANCHOR exact, and has {why}: **{c['family']} | {c['variant']}** ({c['rule']}).", "",
         "### Note", "", "```", c["note"].strip(), "```", "", f"**Question.** {c['question']}", "",
         "### Assessment times extracted (accepted)", ""]
    for a in ev.anchors:
        L.append(f"- `{a.id}`: {getattr(a, 'label', '')} — t = {a.time_h:g} h, episode {a.episode}")
    L += ["", "### Accepted facts (quote, value, assigned assessment)", ""]
    for o in ev.obs:
        L.append(f"- {o.var} = {o.raw!r} at " + (f"`{o.anchor}`" if o.anchor else "patient constant") + (f", event at {o.event_h:g} h" if getattr(o, 'event_h', None) is not None else "")
                 + f" — \"{getattr(o, 'quote', '')}\"")
    L += ["", "### Rejected or dropped items", ""]
    drops = {k: v for k, v in audit.items() if k.startswith("dropped") and v}
    L.append(f"- Frozen validator audit: {drops if drops else 'no extracted item was rejected for this case'}.")
    L += ["", "### Per-assessment score sets (ANCHOR)", ""]
    for aid, s in res_a.per_anchor.items():
        L.append(f"- `{aid}`: {{{fmt(s)}}}")
    L += ["", f"**ANCHOR set:** {{{fmt(res_a.scores)}}} (gold {{{fmt(int(round(x)) for x in c['gold'])}}}).", "",
          "**One witness per score:**", ""]
    for score, (aid, w) in sorted(res_a.witnesses.items()):
        parts = "; ".join(f"{v}: {d['points'] if isinstance(d, dict) else d}" for v, d in sorted(w.items()))
        L.append(f"- {score / sc:g} at `{aid}` — {parts}")
    only = sorted(set(res_b.scores) - set(res_a.scores))
    L += ["", f"**B2 (marginal) set:** {{{fmt(res_b.scores)}}}; totals only B2 produces: {{{fmt(only)}}}.", ""]
    if only and res_b.witnesses.get(only[0]):
        w = res_b.witnesses[only[0]]
        w = w[1] if isinstance(w, tuple) else w
        L.append(f"Witness for B2-only total {only[0] / sc:g} (combines values from different assessments):")
        for v, d in sorted(w.items()):
            pts = d["points"] if isinstance(d, dict) else d
            L.append(f"- {v}: {pts} point(s), from {src(v, pts)}")
    free = [v.name for v in rule.vars if v.name not in {o.var for o in ev.obs}]
    L += ["", f"**Variables left free (no accepted evidence):** {', '.join(free) if free else 'none'}."]
    return "\n".join(L) + "\n", pick


def main():
    out = {"PH_A6_gaps.csv": a6(), "PH_A9_external_partition.csv": a9(), "PH_A11_wells_wording.csv": a11()}
    a8r, classes, obs, dist = a8()
    out["PH_A8_onset_classes.csv"] = a8r
    paths = [C.write_csv(C.OUT / n, r, list(r[0]), header=HEADER) for n, r in out.items()]
    summ = [{"split": sp, "class": cl, "cases": n} for (sp, cl), n in sorted(classes.items())]
    summ.append({"split": "test", "class": "S37 event-time-within-tolerance observations", "cases": obs})
    summ.append({"split": "test", "class": "S37 distinct cases among those observations", "cases": dist})
    paths.append(C.write_csv(C.OUT / "PH_A8_summary.csv", summ, ["split", "class", "cases"], header=HEADER))
    md, pick = a7()
    paths.append(C.write_text(C.OUT / "PH_A7_example.md", md, header=HEADER))
    msg = (f"A8 classes {dict(classes)}; S37 class-a observations {obs} over {dist} distinct cases; A7 case {pick}")
    C.log_step("python -I scripts/revision/r2_gold.py", [], paths, msg)
    print(msg)
    print(md)


if __name__ == "__main__":
    main()
