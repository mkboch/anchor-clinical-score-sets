"""OPTIONAL external component: MIMIC-IV structured records (credentialed access only).

Separate from all free-text claims. Requires PhysioNet credentialing, the MIMIC-IV
data use agreement, and local models only: never send MIMIC data or derived notes
to an external API or a public repository.

What it does (SOFA, first 24 h of the ICU stay):
  A. Rule validation, no LLM: timestamped measurements -> ANCHOR evidence ->
     SOFA at ICU admission (24-h window, missing = normal), compared with the
     MIT-LCP mimic-code `first_day_sofa` concept (an independent published
     implementation). Per-organ agreement is reported.
  B. End-to-end: the same measurements are rendered to a deterministic text note
     with timestamps; run_vllm.py + score as usual against the same reference.

Inputs (CSV, produced on your side; sql/mimic_sofa_inputs.sql is a TEMPLATE to
check against your mimic-code version before use):
  first_day_sofa.csv : stay_id, sofa, respiration, coagulation, liver, cardiovascular, cns, renal
  events.csv         : stay_id, hours (from ICU intime), measure, value, value2
     measure in {pf (value=ratio, value2=ventilated 0/1), platelets, bilirubin,
                 cardio (value=MAP, value2=vasopressor class), gcs,
                 creatinine, urine_output_24h}
     vasopressor class in {none, dopa<=5|dobutamine, dopa>5|ne<=0.1, dopa>15|ne>0.1}

    python -I scripts/mimic_structured.py validate --events events.csv --ref first_day_sofa.csv
    python -I scripts/mimic_structured.py build --events events.csv --ref first_day_sofa.csv --out data/mimic_sofa.jsonl
"""
import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from anchorcalc.executor import Anchor, Evidence, Obs, execute_anchor   # noqa: E402
from anchorcalc.generator import phrase                                  # noqa: E402
from anchorcalc.rules import RULES                                       # noqa: E402

SOFA = RULES["SOFA"]
ORGANS = {"pf": "respiration", "platelets": "coagulation", "bilirubin": "liver", "cardio": "cardiovascular",
          "gcs": "cns", "renal": "renal"}


def load_events(path, max_hours=72.0):
    stays = defaultdict(list)
    for r in csv.DictReader(open(path)):
        h = float(r["hours"])
        if 0 <= h <= max_hours:
            stays[r["stay_id"]].append((h, r["measure"], r["value"], r.get("value2", "")))
    return stays


def to_raw(measure, value, value2):
    if measure == "pf":
        return "pf", (float(value), value2 in ("1", "true", "True"))
    if measure == "cardio":
        return "cardio", (float(value), value2 or "none")
    if measure == "creatinine":
        return "renal", ("creatinine", float(value))
    if measure == "urine_output_24h":
        return "renal", ("urine_output", float(value))
    if measure == "gcs":
        return "gcs", int(float(value))
    return measure, float(value)


def build_case(stay_id, events):
    """Each distinct measurement hour is a timepoint; ICU admission (hour 0) anchors the window."""
    hours = sorted({0.0} | {round(h, 1) for h, *_ in events})
    anchors = [{"id": f"h{h:g}", "time_h": h, "episode": "current",
                "label": "ICU admission" if h == 0 else f"ICU hour {h:g}"} for h in hours]
    facts, lines = [], []
    by_h = defaultdict(list)
    for h, m, v, v2 in events:
        var, raw = to_raw(m, v, v2)
        by_h[round(h, 1)].append((var, raw))
    pos = 0
    note = "ICU course (structured data rendered to text).\n"
    for h in hours:
        if not by_h.get(h):
            continue
        head = f"ICU hour {h:g}: " if h else "ICU admission: "
        note += head
        for i, (var, raw) in enumerate(by_h[h]):
            if i:
                note += "; "
            q = phrase(SOFA.var(var), raw)
            facts.append({"var": var, "raw": raw, "anchor": f"h{h:g}", "quote": q, "order": len(note)})
            note += q
        note += ".\n"
    return {"rule": "SOFA", "family": f"mimic:{stay_id}", "variant": "mimic_first24h", "task": "requested",
            "requested": "h0", "anchors": anchors, "facts": facts, "note": note,
            "question": "What is the patient's SOFA score in the first 24 hours of ICU admission (ICU admission = hour 0)?"}


def evidence(case):
    return Evidence([Anchor(a["id"], a["time_h"], a["episode"], a["label"]) for a in case["anchors"]],
                    [Obs(f["var"], tuple(f["raw"]) if isinstance(f["raw"], list) else f["raw"], f["anchor"],
                         f["quote"], f["order"]) for f in case["facts"]], case["requested"], case["task"])


def validate(a):
    stays = load_events(a.events)
    ref = {r["stay_id"]: r for r in csv.DictReader(open(a.ref))}
    k, organ = Counter(), Counter()
    for sid, ev_rows in stays.items():
        if sid not in ref:
            continue
        case = build_case(sid, ev_rows)
        r = execute_anchor(SOFA, evidence(case), missing="normal")
        k["n"] += 1
        total = int(float(ref[sid]["sofa"]))
        k["total_agree"] += r.scores == {total}
        if len(r.scores) == 1:
            w = r.witnesses[next(iter(r.scores))][1]
            for var, col in ORGANS.items():
                organ[col] += w[var]["points"] == int(float(ref[sid][col] or 0))
    n = k["n"] or 1
    print(f"stays={k['n']}  total SOFA agreement={k['total_agree'] / n:.3f}")
    for col, v in organ.items():
        print(f"  {col:15s} agreement={v / n:.3f}")


def build(a):
    stays = load_events(a.events)
    ref = {r["stay_id"]: r for r in csv.DictReader(open(a.ref))}
    with open(a.out, "w") as fh:
        for sid, ev_rows in stays.items():
            if sid in ref:
                c = build_case(sid, ev_rows)
                c["gold_missing_normal"] = [int(float(ref[sid]["sofa"]))]
                c["gold"] = c["gold_missing_normal"]
                fh.write(json.dumps(c) + "\n")
    print("wrote", a.out, "(keep on the credentialed machine)")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("validate", "build"):
        p = sub.add_parser(name)
        p.add_argument("--events", required=True)
        p.add_argument("--ref", required=True)
        if name == "build":
            p.add_argument("--out", required=True)
    a = ap.parse_args()
    validate(a) if a.cmd == "validate" else build(a)


if __name__ == "__main__":
    main()
