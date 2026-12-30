"""REVISION R1 A5: in-episode-onset decomposition, oracle check, exploratory ANCHOR-onset (post hoc).
DEFINITIONS.md A5. Archived extractions only; no model calls.

    python -I scripts/revision/a5_onset.py
"""
from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import stats_rev as S  # noqa: E402
from anchorcalc.executor import Result, execute_anchor  # noqa: E402
from anchorcalc.generator import to_evidence  # noqa: E402
from anchorcalc.llm_io import parse_extract  # noqa: E402
from anchorcalc.metrics import case_metrics, _event_tol  # noqa: E402
from anchorcalc.rules import RULES, EVENT_SCOPES  # noqa: E402
from anchorcalc_revision.onset_executor import execute_anchor_onset  # noqa: E402

SPLITS = ("test", "test_hard", "test_stress")
RUNS = C.HOME / "ANCHOR_v2.2" / "full" / "runs"
CLASSES = ("a event time correct", "b event time wrong", "c status, no event time", "d variable missed", "e other")


def onset_facts(case):
    cur = [a["time_h"] for a in case["anchors"] if a["episode"] == "current"]
    if not cur:
        return []
    scoped = {v.name for v in RULES[case["rule"]].vars if v.scope in EVENT_SCOPES}
    fs = [f for f in case["facts"] if f["var"] in scoped and f.get("raw") and f.get("event_h") is not None
          and f["event_h"] >= min(cur)]
    return sorted(fs, key=lambda f: f["order"])


def classify(case, ev):
    """DEFINITIONS A5 classification of the first onset fact."""
    f = onset_facts(case)[0]
    if ev is None:
        return CLASSES[4]
    pos = [o for o in ev.obs if o.var == f["var"] and bool(o.raw)]
    if not pos:
        return CLASSES[3]
    anchors = {a["id"]: a for a in case["anchors"]}
    cur0 = min(a["time_h"] for a in case["anchors"] if a["episode"] == "current")
    doc = anchors[f["anchor"]]["time_h"] if f["anchor"] else cur0
    timed = [o for o in pos if o.event_h is not None]
    if any(abs(o.event_h - f["event_h"]) <= _event_tol(doc, f["event_h"]) for o in timed):
        return CLASSES[0]
    if timed:
        return CLASSES[1]
    return CLASSES[2]


def safe(fn, *a):
    try:
        return fn(*a)
    except (ValueError, KeyError, TypeError):
        return Result("invalid", note="executor_error")


def pred(res):
    return "|".join(str(x) for x in sorted(res.scores)) if res.status not in ("invalid", "abstain") else res.status


def work(split, model):
    """Parse every archived extraction of one split x configuration; frozen and onset execution."""
    cases = [json.loads(x) for x in open(C.DATA / f"{split}.jsonl", encoding="utf-8")]
    recs = {}
    path = RUNS / model / f"{split}.extract.r0.jsonl"
    for line in open(path, encoding="utf-8"):
        r = json.loads(line)
        recs[r["id"]] = r
    out = []
    for c in cases:
        cid = f'{c["family"]}|{c["variant"]}'
        rec = recs.get(cid)
        text = rec["text"] if rec and not rec.get("skipped") else None
        ev = parse_extract(c, text)[0] if text is not None else None
        rule = RULES[c["rule"]]
        rf = safe(execute_anchor, rule, ev) if ev else Result("invalid")
        ro = safe(execute_anchor_onset, rule, ev) if ev else Result("invalid")
        m_on = case_metrics(c["rule"], c["gold"], ro)
        m_on_ever = case_metrics(c["rule"], c["gold_sens_ever"], ro)
        onset = bool(onset_facts(c))
        out.append({"split": split, "config": model, "family": c["family"], "variant": c["variant"], "rule": c["rule"],
                    "onset": int(onset), "onset_class": classify(c, ev) if onset else "",
                    "pred_frozen_recomputed": pred(rf), "pred_onset": pred(ro),
                    "onset_exact": m_on["exact"], "onset_false_det": m_on["false_det"],
                    "onset_exact_ever": m_on_ever["exact"], "onset_false_det_ever": m_on_ever["false_det"]})
    return out


def main():
    # 1) oracle check on gold evidence (frozen executor)
    oracle = []
    for split in SPLITS:
        for c in C.load_cases(split).values():
            if onset_facts(c):
                res = execute_anchor(RULES[c["rule"]], to_evidence(c))
                oracle.append((split, res.scores == frozenset(c["gold"])))
    oc = Counter(oracle)
    o_ok = all(ok for _, ok in oracle)
    L = ["## A5. In-episode-onset subgroup (post hoc; ANCHOR-onset is exploratory, designed after seeing the "
         "subgroup result)", "", "### Oracle check (frozen executor on gold evidence, onset cases)", "",
         "| split | onset cases | exact |", "|---|---|---|"]
    for split in SPLITS:
        n = sum(1 for s, _ in oracle if s == split)
        k = sum(1 for s, ok in oracle if s == split and ok)
        L.append(f"| {split} | {n} | {k}/{n} = {k / n:.3f} |")
    L += ["", f"Oracle exactness 1.000 on every onset case: **{'yes' if o_ok else 'NO — stop and report'}**.", ""]
    if not o_ok:
        C.write_text(C.OUT / "A5_onset_decomposition.md", "\n".join(L))
        print("\n".join(L))
        sys.exit(2)
    # 2) parse archived extractions, frozen recompute, onset executor
    res = S.pmap(work, [(s, m) for s in SPLITS for m in C.CONFIGS])
    allrows = [r for chunk in res for r in chunk]
    arch = {}
    for split in SPLITS:
        for r in C.load_rows(split, rep="0", methods={"ANCHOR", "ANCHOR@ever"}):
            arch[(split, r["model"], r["method"], r["family"], r["variant"])] = r
    mism = 0
    for r in allrows:
        a = arch[(r["split"], r["config"], "ANCHOR", r["family"], r["variant"])]
        r["anchor_pred"], r["anchor_exact"], r["anchor_false_det"] = a["pred"], int(a["exact"] or 0), int(a["false_det"] or 0)
        e = arch[(r["split"], r["config"], "ANCHOR@ever", r["family"], r["variant"])]
        r["anchor_ever_exact"], r["anchor_ever_false_det"] = int(e["exact"] or 0), int(e["false_det"] or 0)
        mism += int(r["pred_frozen_recomputed"] != a["pred"])
    L += [f"Reproduction check: frozen executor on re-parsed archived extractions equals the archived ANCHOR "
          f"prediction in {len(allrows) - mism}/{len(allrows)} case × configuration rows.", ""]
    fields = ["split", "config", "family", "variant", "rule", "onset", "onset_class", "anchor_pred", "anchor_exact",
              "anchor_false_det", "pred_onset", "onset_exact", "onset_false_det", "onset_exact_ever",
              "onset_false_det_ever", "anchor_ever_exact", "anchor_ever_false_det"]
    pc = C.write_csv(C.OUT / "A5_case_level.csv", allrows, fields)
    # decomposition table
    dec = []
    L += ["### Failure decomposition of the onset variable (first onset fact; classes a–e as defined)", "",
          "| split | configuration | n | a: event time correct | b: event time wrong | c: status, no event time | "
          "d: variable missed | e: other (invalid) | ANCHOR exact |", "|---|---|---|---|---|---|---|---|---|"]
    for split in SPLITS:
        for m in C.CONFIGS:
            rs = [r for r in allrows if r["split"] == split and r["config"] == m and r["onset"]]
            cnt = Counter(r["onset_class"] for r in rs)
            ex_by = {k: (sum(r["anchor_exact"] for r in rs if r["onset_class"] == k), cnt[k]) for k in CLASSES}
            for k in CLASSES:
                dec.append({"split": split, "config": m, "class": k, "cases": cnt[k],
                            "anchor_exact": ex_by[k][0], "anchor_not_exact": cnt[k] - ex_by[k][0]})
            cell = lambda k: f"{cnt[k]} ({ex_by[k][0]} exact)"
            L.append(f"| {split} | {C.SHORT[m]} | {len(rs)} | " + " | ".join(cell(k) for k in CLASSES) +
                     f" | {sum(r['anchor_exact'] for r in rs) / len(rs):.3f} |")
    pd = C.write_csv(C.OUT / "A5_onset_decomposition.csv", dec,
                     ["split", "config", "class", "cases", "anchor_exact", "anchor_not_exact"])
    L += ["", "Cells: cases in the class (of which ANCHOR exact). Event-time tolerance = frozen max(24 h, 15% of lag)."]
    pmd = C.write_text(C.OUT / "A5_onset_decomposition.md", "\n".join(L))
    # ANCHOR-onset evaluation
    ev_rows = []
    M = ["## A5. ANCHOR-onset (post hoc EXPLORATORY executor; designed after seeing the subgroup result; never "
         "replaces the frozen executor)", "",
         "Same archived extractions as frozen ANCHOR, repeat 0. Primary gold = `gold`; ever-before gold = "
         "`gold_sens_ever`. ANCHOR@ever = archived frozen run with the ever-before registry.", ""]
    for split in SPLITS:
        M += [f"### {split}", "", "| configuration | subset | n | ANCHOR exact | ANCHOR-onset exact | ANCHOR FD | "
              "ANCHOR-onset FD | ANCHOR-onset exact vs ever gold | ANCHOR@ever exact vs ever gold | changed preds |",
              "|---|---|---|---|---|---|---|---|---|---|"]
        for m in C.CONFIGS:
            for sub, flt in (("onset subgroup", lambda r: r["onset"] == 1), ("outside subgroup", lambda r: r["onset"] == 0),
                             ("all cases", lambda r: True)):
                rs = [r for r in allrows if r["split"] == split and r["config"] == m and flt(r)]
                mean = lambda k: sum(r[k] for r in rs) / len(rs)
                ch = sum(r["pred_onset"] != r["anchor_pred"] for r in rs)
                rec = {"split": split, "config": m, "subset": sub, "n": len(rs), "anchor_exact": mean("anchor_exact"),
                       "onset_exact": mean("onset_exact"), "anchor_fd": mean("anchor_false_det"),
                       "onset_fd": mean("onset_false_det"), "onset_exact_ever": mean("onset_exact_ever"),
                       "anchor_ever_exact": mean("anchor_ever_exact"), "changed": ch}
                ev_rows.append(rec)
                M.append(f"| {C.SHORT[m]} | {sub} | {len(rs)} | {rec['anchor_exact']:.3f} | {rec['onset_exact']:.3f} | "
                         f"{rec['anchor_fd']:.3f} | {rec['onset_fd']:.3f} | {rec['onset_exact_ever']:.3f} | "
                         f"{rec['anchor_ever_exact']:.3f} | {ch} |")
        M.append("")
    # paired onset vs frozen on natural, subgroup and all (descriptive)
    M += ["### Paired ANCHOR-onset − frozen ANCHOR (natural test; descriptive; bootstrap CI, raw p)", "",
          "| configuration | subset | exact diff [95% CI] | p | FD diff [95% CI] | p |", "|---|---|---|---|---|---|"]
    jobs = []
    for m in C.CONFIGS:
        for sub, flt in (("onset subgroup", lambda r: r["onset"] == 1), ("all cases", lambda r: True)):
            rs = [r for r in allrows if r["split"] == "test" and r["config"] == m and flt(r)]
            a = [{"family": r["family"], "variant": r["variant"], "x": r["onset_exact"], "y": r["onset_false_det"]} for r in rs]
            b = [{"family": r["family"], "variant": r["variant"], "x": r["anchor_exact"], "y": r["anchor_false_det"]} for r in rs]
            jobs.append(((m, sub), a, b))
    res2 = S.pmap(S.paired, [(a, b, k) for _, a, b in jobs for k in ("x", "y")])
    for i, ((m, sub), _, _) in enumerate(jobs):
        x, y = res2[2 * i], res2[2 * i + 1]
        f = S.fmt
        M.append(f"| {C.SHORT[m]} | {sub} | {f(x['diff'])} [{f(x['lo'])}, {f(x['hi'])}] | {f(x['p'], 4)} | "
                 f"{f(y['diff'])} [{f(y['lo'])}, {f(y['hi'])}] | {f(y['p'], 4)} |")
    pe = C.write_csv(C.OUT / "A5_anchor_onset.csv", ev_rows,
                     ["split", "config", "subset", "n", "anchor_exact", "onset_exact", "anchor_fd", "onset_fd",
                      "onset_exact_ever", "anchor_ever_exact", "changed"])
    pem = C.write_text(C.OUT / "A5_anchor_onset.md", "\n".join(M))
    print("\n".join(L))
    print("\n".join(M))
    C.log_step("python -I scripts/revision/a5_onset.py", [C.DATA / f"{s}.jsonl" for s in SPLITS],
               [pc, pd, pmd, pe, pem], f"A5: oracle {'1.000' if o_ok else 'FAIL'}; reproduction "
               f"{len(allrows) - mism}/{len(allrows)}; decomposition and ANCHOR-onset computed")


if __name__ == "__main__":
    main()
