"""Score LLM runs into one row per (model, rep, case, method).

Every expected case is accounted for: a missing output, parse failure, skipped B5 call or executor
error is an 'invalid' row, never a silently skipped one. Exceptions, by design (v2.2 A5):
B1 (point route) is NOT APPLICABLE to task 'all' - a single-value method cannot list several
scores - so those rows carry applicable=0 and no metrics; every comparison with B1 uses the
identical subset of applicable cases (stats.paired_effect aligns on case ids and drops None).

Methods
  extract route  -> ANCHOR, B2-marginal, B3-first-bounds, B4-abstain (same parsed evidence)
                    ANCHOR@normal (vs gold_missing_normal), ANCHOR@ever (A1 sensitivity, vs gold_sens_ever)
  point route    -> B1-LLM-normal, B1-LLM-bounds, B1-LLM-normal@normal
  direct route   -> B0-direct
  executor route -> B5-llm-executor (same parsed evidence as ANCHOR, rule text + time semantics)
v2.3 secondary analysis (A24/A25; the primary methods above are unchanged):
  extract route  -> ANCHOR-H (hardened variant, anchorcalc/hardened.py), B2-marginal-H (B2 on the same
                    hardened inputs)
  executor_h     -> B5-llm-executor-H: B5 on the hardened evidence E_H (only scored if the route was run)
Matched-evidence check (A25): a B5 / B5-H record that carries `evidence_sha256` must match the sha256 of
the evidence re-derived here from the same repeat's extraction; any mismatch is a hard error.
Stratum (A26, descriptive): in_episode_onset = a gold event fact (EVER/PRIOR/LOOKBACK) dated at or
after the start of the current episode (e.g. a condition newly diagnosed during the stay).

    python -I scripts/score_runs.py --cases data/pilot2.jsonl --runs runs --out results/pilot2
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from anchorcalc.executor import (Result, execute_anchor, execute_marginal, execute_point,  # noqa: E402
                                 execute_abstain_on_conflict)
from anchorcalc.llm_io import parse_extract, parse_point, parse_direct   # noqa: E402
from anchorcalc.metrics import case_metrics, extraction_quality          # noqa: E402
from anchorcalc.rules import RULES, RULES_EVER, EVENT_SCOPES             # noqa: E402
from anchorcalc.hardened import harden, execute_anchor_h, execute_marginal_h, evidence_sha   # noqa: E402

EXTRACT_METHODS = {
    "ANCHOR": lambda r, e: execute_anchor(r, e),
    "B2-marginal": lambda r, e: execute_marginal(r, e),
    "B3-first-bounds": lambda r, e: execute_point(r, e, "first", "unknown"),
    "B4-abstain": execute_abstain_on_conflict,
}
ROUTES = ("extract", "point", "direct", "executor")
OPTIONAL_ROUTES = ("executor_h",)          # v2.3 A25: scored and covered when the file exists
H_KEYS = ("h_drop_support", "h_drop_negation", "h_sofa_rejected", "h_sofa_unmapped", "h_sofa_open", "h_tp_mismatch")
AUDIT_KEYS = ("dropped_quote", "dropped_value", "dropped_unit", "dropped_var", "dropped_timepoint_ref",
              "dropped_event", "flag_polarity", "n_obs", "bad_requested")
NA = {k: None for k in ("exact", "false_det", "sound", "abstain", "spurious", "det_correct", "cat_exact",
                        "cat_false_det", "size")}


def read(path, valid_ids):
    """v2.2.1 (A18): duplicate or unknown case ids are a hard error, never silently resolved."""
    if not path.exists():
        return None
    out = {}
    for n, l in enumerate(open(path), 1):
        rec = json.loads(l)
        if rec["id"] in out:
            raise SystemExit(f"DUPLICATE output for {rec['id']} in {path} (line {n}); refusing to score")
        if rec["id"] not in valid_ids:
            raise SystemExit(f"UNKNOWN case id {rec['id']} in {path}; refusing to score")
        out[rec["id"]] = rec
    return out


def safe(fn, *a):
    try:
        return fn(*a)
    except (ValueError, KeyError, TypeError):
        return Result("invalid", note="executor_error")


def in_episode_onset(c):
    cur = [a["time_h"] for a in c.get("anchors", []) if a.get("episode") == "current"]
    if not cur:
        return 0
    rule = RULES[c["rule"]]
    scoped = {v.name for v in rule.vars if v.scope in EVENT_SCOPES}
    return int(any(f["var"] in scoped and f.get("raw") and f.get("event_h") is not None and f["event_h"] >= min(cur)
                   for f in c.get("facts", [])))


def pred(res):
    return "|".join(str(x) for x in sorted(res.scores)) if res.status not in ("invalid", "abstain") else res.status


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases", required=True)
    ap.add_argument("--runs", default="runs")
    ap.add_argument("--out", default="results")
    a = ap.parse_args()
    cases = [json.loads(l) for l in open(a.cases)]
    split = Path(a.cases).stem
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    rows, coverage, full_cov = [], {}, {}
    for mdir in sorted(p for p in Path(a.runs).iterdir() if p.is_dir()):
        reps = sorted({int(m.group(1)) for p in mdir.glob(f"{split}.*.r*.jsonl")
                       if (m := re.search(r"\.r(\d+)\.jsonl$", p.name))})
        for rep in reps:
            valid_ids = {f'{c["family"]}|{c["variant"]}' for c in cases}
            outs = {r: read(mdir / f"{split}.{r}.r{rep}.jsonl", valid_ids) for r in ROUTES + OPTIONAL_ROUTES}
            cov = coverage.setdefault((mdir.name, rep), {})
            for r in ROUTES + tuple(x for x in OPTIONAL_ROUTES if outs[x] is not None):
                expected = [f'{c["family"]}|{c["variant"]}' for c in cases if not (r == "point" and c.get("task") == "all")]
                got = outs[r] or {}
                full_cov.setdefault(mdir.name, {}).setdefault(str(rep), {})[r] = {
                    "file_present": outs[r] is not None, "expected": len(expected),
                    "present": sum(1 for i in expected if i in got),
                    "missing_first": [i for i in expected if i not in got][:5],
                    "skipped_no_valid_evidence": sum(1 for v in got.values() if v.get("skipped"))}
            for c in cases:
                cid = f'{c["family"]}|{c["variant"]}'
                rule = RULES[c["rule"]]
                st = c.get("strata", {})
                base = dict(model=mdir.name, rep=rep, rule=c["rule"], variant=c["variant"], task=c.get("task"),
                            family=c["family"], set=c.get("split", split), render=c.get("render_family"),
                            stress=int(c.get("split", "") == "test_stress"),
                            determinate=int(st.get("determinate", False)),
                            timepoint_dependent=int(st.get("timepoint_dependent", False)),
                            coupling_exposed=int(st.get("coupling_exposed", False)),
                            in_episode_onset=in_episode_onset(c))
                ev_cache = {}
                for route in ROUTES + OPTIONAL_ROUTES:
                    if outs[route] is None:
                        continue                                     # route not run for this model
                    if route == "point" and c.get("task") == "all":   # B1 not applicable (A5)
                        for m in ("B1-LLM-normal", "B1-LLM-bounds", "B1-LLM-normal@normal"):
                            rows.append(dict(base, method=m, route=route, applicable=0, output="not_applicable",
                                             **NA))
                        continue
                    rec = outs[route].get(cid)
                    if route == "executor_h" and rec and rec.get("reused") == "executor":
                        src = (outs["executor"] or {}).get(cid)
                        if not src or src.get("skipped"):
                            raise SystemExit(f"executor_h record for {cid} reuses a missing executor output")
                        rec = dict(src, route="executor_h", evidence_sha256=rec.get("evidence_sha256"),
                                   reused="executor")
                    status = "ok" if rec and not rec.get("skipped") else (
                        rec.get("skipped") if rec else "missing_output")
                    cov[(route, status)] = cov.get((route, status), 0) + 1
                    trunc = int(bool(rec) and rec.get("finish_reason") == "length")
                    tok = (rec or {}).get("output_tokens", 0)
                    common = dict(base, route=route, applicable=1, output=status, truncated=trunc, output_tokens=tok)
                    text = rec["text"] if rec and status == "ok" else None
                    if route == "extract":
                        ev, audit = parse_extract(c, text) if text is not None else (None, {"parse_ok": False})
                        xq = extraction_quality(c, ev) if c.get("facts") else {}
                        extra = dict(parse_ok=int(bool(audit.get("parse_ok"))), parse_reason=audit.get("reason"),
                                     **{k: audit.get(k, 0) for k in AUDIT_KEYS})
                        for name, fn in EXTRACT_METHODS.items():
                            res = safe(fn, rule, ev) if ev else Result("invalid")
                            rows.append(dict(common, method=name, pred=pred(res), **extra, **xq,
                                             **case_metrics(c["rule"], c["gold"], res)))
                        # v2.3 A24/A25: hardened secondary variant on the same extraction text
                        _, evh, hinfo = harden(c, text) if text is not None else (None, None, None)
                        ev_cache.update(ev=evidence_sha(ev), ev_h=evidence_sha(evh))
                        hx = dict(ev_sha=ev_cache["ev"], ev_h_sha=ev_cache["ev_h"],
                                  ev_h_differs=None if evh is None else int(ev_cache["ev"] != ev_cache["ev_h"]))
                        for name, fn in (("ANCHOR-H", execute_anchor_h), ("B2-marginal-H", execute_marginal_h)):
                            res = safe(fn, c, evh, hinfo) if evh is not None else Result("invalid")
                            rows.append(dict(common, method=name, pred=pred(res), **extra, **xq, **hx,
                                             **({k: hinfo[k] for k in H_KEYS} if hinfo else {}),
                                             **case_metrics(c["rule"], c["gold"], res)))
                        if "gold_missing_normal" in c:
                            res = safe(execute_anchor, rule, ev, "normal") if ev else Result("invalid")
                            rows.append(dict(common, method="ANCHOR@normal", pred=pred(res), **extra,
                                             **case_metrics(c["rule"], c["gold_missing_normal"], res)))
                        if "gold_sens_ever" in c:
                            res = safe(execute_anchor, RULES_EVER[c["rule"]], ev) if ev else Result("invalid")
                            rows.append(dict(common, method="ANCHOR@ever", pred=pred(res), **extra,
                                             **case_metrics(c["rule"], c["gold_sens_ever"], res)))
                    elif route == "point":
                        ev = parse_point(c, text) if text is not None else None
                        for name, miss, gold in (("B1-LLM-normal", "normal", c["gold"]),
                                                 ("B1-LLM-bounds", "unknown", c["gold"]),
                                                 ("B1-LLM-normal@normal", "normal", c.get("gold_missing_normal"))):
                            if gold is None:
                                continue
                            res = safe(execute_point, rule, ev, "first", miss) if ev else Result("invalid")
                            rows.append(dict(common, method=name, pred=pred(res), parse_ok=int(ev is not None),
                                             **case_metrics(c["rule"], gold, res)))
                    else:
                        sset = parse_direct(text, rule.scale) if text is not None else None
                        res = Result("determinate" if len(sset) == 1 else "ambiguous", sset) if sset else Result("invalid")
                        name = {"direct": "B0-direct", "executor": "B5-llm-executor",
                                "executor_h": "B5-llm-executor-H"}[route]
                        if route != "direct" and rec and rec.get("evidence_sha256"):      # A25 matched evidence
                            want = ev_cache.get("ev" if route == "executor" else "ev_h")
                            if rec["evidence_sha256"] != want:
                                raise SystemExit(f"EVIDENCE MISMATCH {route} {cid} rep {rep}: B5 prompt evidence "
                                                 f"{rec['evidence_sha256'][:12]} != re-derived {str(want)[:12]}")
                        common["evidence_verified"] = int(bool(rec and rec.get("evidence_sha256")))
                        rows.append(dict(common, method=name, pred=pred(res), parse_ok=int(bool(sset)),
                                         **case_metrics(c["rule"], c["gold"], res)))
    if not rows:
        print("no runs found")
        return
    keys = sorted({k for r in rows for k in r})
    path = out / f"llm_rows.{split}.csv"
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)
    (out / f"coverage.{split}.json").write_text(json.dumps(full_cov, indent=1))
    for (m, rep), cov in sorted(coverage.items()):
        print(f"{m} rep {rep}:", {f"{r}:{s}": n for (r, s), n in sorted(cov.items())},
              f"cases: {len(cases)} (point route expects {sum(1 for c in cases if c.get('task') != 'all')})")
    print("rows ->", path)


if __name__ == "__main__":
    main()
