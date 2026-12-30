"""Prompts and strict parsing for the three LLM routes.

  extract  (ANCHOR, B2, B3, B4 share this one output): timepoints + time-anchored observations
  point    (B1-LLM): one value per variable, as in MedCalc-Bench-style extraction
  direct   (B0): open-book direct answer with an explicit possible-score set
"""
from __future__ import annotations
import json
import math
import re
from typing import Any

from .executor import Anchor, Evidence, Obs
from .rules import RULES, INDEX, WINDOW, EVER, PRIOR, LOOKBACK, ACTIVE, ASOF, PRESSORS
from .units import classify, to_canonical, ALT_TOKEN

VAR_DOC = {
    "confusion": "new mental confusion (boolean)",
    "bun": "blood urea nitrogen, mg/dL (number)",
    "resp_rate": "respiratory rate, breaths/min (number)",
    "bp": 'blood pressure, {"systolic": number, "diastolic": number} in mmHg',
    "age": "age in years (number)",
    "hr": "heart rate, beats/min (number)",
    "spo2": "oxygen saturation on room air, % (number)",
    "leg_swelling": "unilateral leg swelling (boolean)",
    "hemoptysis": "hemoptysis (boolean)",
    "recent_surgery_trauma": "surgery or trauma requiring general anesthesia (event occurred: boolean; give its timing)",
    "prior_vte": ("any documented DVT or PE, before OR during the current episode (event occurred: boolean). "
                  "Report every documented occurrence, including a DVT or PE diagnosed during this episode, "
                  "with its timepoint and timing; the scoring code decides which events count as prior"),
    "hormone_use": "current exogenous estrogen/hormone use (boolean)",
    "dvt_signs": "clinical signs/symptoms of DVT (boolean)",
    "pe_most_likely": "PE is the #1 diagnosis or equally likely (boolean)",
    "immobilization_surgery": "immobilization >=3 days or surgery (event occurred: boolean; give its timing)",
    "malignancy": "malignancy with treatment within 6 months or palliative (status; boolean)",
    "chf": "congestive heart failure (boolean)",
    "hypertension": "hypertension (boolean)",
    "diabetes": "diabetes mellitus (boolean)",
    "stroke_tia_te": "prior stroke, TIA or thromboembolism (boolean)",
    "vascular_disease": "vascular disease: prior MI, PAD or aortic plaque (boolean)",
    "sex": '"M" or "F"',
    "temp": "temperature, °C (number)",
    "cough": "cough present (boolean)",
    "tender_nodes": "tender/swollen anterior cervical nodes (boolean)",
    "tonsillar_exudate": "tonsillar swelling or exudate (boolean)",
    "pf": 'PaO2/FiO2, {"ratio": number, "ventilated": boolean (mechanical ventilation or CPAP)}',
    "platelets": "platelets, x10^3/µL (number)",
    "bilirubin": "total bilirubin, mg/dL (number)",
    "cardio": '{"map": number, "vasopressor": one of ' + json.dumps(list(PRESSORS)) + "}",
    "gcs": "Glasgow Coma Scale (number)",
    "renal": '{"measure": "creatinine" (mg/dL) or "urine_output" (mL per 24 h), "value": number}',
}
SCOPE_DOC = {INDEX: "value measured at a specific timepoint",
             WINDOW: "value measured at a timepoint (the worst value in 24 h is used)",
             EVER: "past event; timepoint = when it is documented; add event_hours_before_timepoint if the note dates the event",
             PRIOR: ("event before or during the current episode; report every documented occurrence with the timepoint "
                     "where it is documented; add event_hours_before_timepoint if the note dates the event"),
             LOOKBACK: "event within a recent period; timepoint = when documented; add event_hours_before_timepoint (e.g. 3 weeks ago = 504)",
             ACTIVE: "status that can start or stop (true = active); timepoint = when that status is documented",
             ASOF: "patient constant; timepoint null"}

EXTRACT_SYS = ("You extract evidence from clinical notes for a fixed clinical score. You never compute "
               "the score. You copy every quote exactly from the note. Output JSON only.")

EXTRACT_TMPL = """Score: {rule}
Question: {question}

Variables to extract:
{vars}

Instructions:
1. List every distinct clinical timepoint/encounter in the note as "timepoints". For each give an id
   ("T1", "T2", ...), a short label, "episode": "current" for the present illness/admission or
   "prior" for an earlier, separate encounter, and "hours" = hours relative to the first current
   timepoint (0 for it; negative for earlier ones; your best estimate from the note). Every timepoint
   must have a numeric "hours". Never create a timepoint for a value whose time the note does not
   state: give such observations "timepoint": null instead.
2. If the question names a timepoint, or asks for the score at its standard timepoint, you must set
   "requested_timepoint" to the id of that timepoint (null only if the note describes no such
   timepoint). If the question asks for every supported score, set it to null.
3. For every mention of a variable, add one observation with "variable", "value", "timepoint"
   (id, or null if the note does not say when it was recorded), and "quote" (an exact substring
   of the note that supports it). Record explicit negatives (e.g. "denies hemoptysis") as false.
   If a variable is never mentioned, do not invent it. For past or recent events whose timing the
   note states, add "event_hours_before_timepoint" (hours before the observation's timepoint).
   Timepoint ids must be unique.
4. Copy numbers exactly as written in the note and give the unit as written in "unit" (for example
   "mg/dL", "mmol/L", "µmol/L", "°C", "°F"); do not convert units yourself.
5. Use the variable names exactly as listed. Composite variables keep one object as their value;
   never split them into sub-variables such as "pf.ratio" or "cardio.map". Value formats:
   {{"variable": "bp", "value": {{"systolic": 85, "diastolic": 58}}}}
   {{"variable": "pf", "value": {{"ratio": 180, "ventilated": true}}}}
   {{"variable": "cardio", "value": {{"map": 64, "vasopressor": "dopa>5|ne<=0.1"}}}}
   {{"variable": "renal", "value": {{"measure": "creatinine", "value": 150, "unit": "µmol/L"}}}}
   {{"variable": "temp", "value": 101.5, "unit": "°F"}}

Return JSON:
{{"timepoints": [{{"id": "T1", "label": "...", "episode": "current", "hours": 0}}],
  "requested_timepoint": null,
  "observations": [{{"variable": "...", "value": ..., "unit": null, "timepoint": "T1", "quote": "...",
                    "event_hours_before_timepoint": null}}]}}

Note:
\"\"\"
{note}
\"\"\""""

POINT_TMPL = """Score: {rule}
Question: {question}

Variables:
{vars}

For each variable, give the single value that should be used to answer the question, with an exact
supporting quote from the note. Use null if the note does not document it. Copy numbers exactly as
written and give their unit as written in "unit"; do not convert. Composite variables use the formats
{{"systolic", "diastolic"}}, {{"ratio", "ventilated"}}, {{"map", "vasopressor"}}, {{"measure", "value", "unit"}}.
Return JSON: {{"values": {{"<variable>": {{"value": ..., "unit": null, "quote": "..."}} or null}}}}

Note:
\"\"\"
{note}
\"\"\""""

DIRECT_TMPL = """Score: {rule}
{semantics}
- Values recorded without a stated time may belong to any current-episode timepoint or to none.
- Convert values written in other units (urea mmol/L, °F, µmol/L) before applying thresholds.

Question: {question}

If the note supports more than one possible score (for example because the timepoint is unclear or a
value is missing), list every possible score.
Return JSON: {{"status": "determinate" | "ambiguous", "possible_scores": [numbers]}}

Note:
\"\"\"
{note}
\"\"\""""

CRITERIA = {
    "CURB-65": "Confusion +1; BUN >19 mg/dL +1; RR >=30 +1; SBP <90 or DBP <=60 +1; age >=65 +1.",
    "PERC": "One point each: age >=50; HR >=100; SaO2 <95%; unilateral leg swelling; hemoptysis; "
            "surgery/trauma within 4 weeks; prior PE/DVT; hormone use. Report the count.",
    "Wells PE": "DVT signs 3; PE #1 diagnosis or equally likely 3; HR >100 1.5; immobilization >=3 d or surgery within "
                "4 weeks 1.5; prior PE/DVT 1.5; hemoptysis 1; malignancy with treatment within 6 months or palliative 1.",
    "CHA2DS2-VASc": "CHF 1; hypertension 1; age >=75 2; diabetes 1; stroke/TIA/TE 2; vascular disease 1; "
                    "age 65-74 1; female 1.",
    "McIsaac (modified Centor)": "Temp >38 °C 1; absence of cough 1; tender/swollen anterior cervical "
                                 "nodes 1; tonsillar swelling or exudate 1; age 3-14 +1, 15-44 0, >=45 -1.",
    "SOFA": "Worst value in the first 24 h for each organ: PaO2/FiO2 (>=400 0; <400 1; <300 2; <200 with "
            "ventilation 3; <100 with ventilation 4); platelets (>=150 0; <150 1; <100 2; <50 3; <20 4); "
            "bilirubin (<1.2 0; 1.2-1.9 1; 2.0-5.9 2; 6.0-11.9 3; >=12 4); cardiovascular (MAP >=70 0; "
            "MAP <70 1; dopamine <=5 or dobutamine 2; dopamine >5 or norepinephrine <=0.1 3; dopamine >15 "
            "or norepinephrine >0.1 4); GCS (15 0; 13-14 1; 10-12 2; 6-9 3; <6 4); creatinine (<1.2 0; "
            "1.2-1.9 1; 2.0-3.4 2; 3.5-4.9 or urine output <500 mL/day 3; >=5 or urine output <200 mL/day 4).",
}


POINT_DOC = {  # the point route asks for the criterion itself at the scoring timepoint
    "prior_vte": ("DVT or PE diagnosed before the current episode began (boolean); a DVT or PE diagnosed "
                  "during this episode does not count"),
    "recent_surgery_trauma": "surgery or trauma requiring general anesthesia within the past 4 weeks (boolean)",
    "immobilization_surgery": "immobilization >=3 days or surgery within the previous 4 weeks (boolean)",
}


def _vars_block(rule, route="extract"):
    if route == "point":
        return "\n".join(f'- "{v.name}": {POINT_DOC.get(v.name, VAR_DOC[v.name])}' for v in rule.vars)
    return "\n".join(f'- "{v.name}": {VAR_DOC[v.name]} [{SCOPE_DOC[v.scope]}]' for v in rule.vars)


def prompts(case: dict) -> dict[str, list[dict]]:
    rule = RULES[case["rule"]]
    common = dict(rule=rule.name, question=case["question"], note=case["note"], vars=_vars_block(rule))
    point = dict(common, vars=_vars_block(rule, "point"))
    return {
        "extract": [{"role": "system", "content": EXTRACT_SYS},
                    {"role": "user", "content": EXTRACT_TMPL.format(**common)}],
        "point": [{"role": "system", "content": EXTRACT_SYS},
                  {"role": "user", "content": POINT_TMPL.format(**point)}],
        "direct": [{"role": "user", "content": DIRECT_TMPL.format(semantics=rule_semantics(case), **common)}],
    }


# ------------------------------------------------------------------ parsing
def first_json(text: str) -> Any:
    """Parse the last complete top-level JSON object in a model response
    (reasoning models may print text before the answer)."""
    text = re.sub(r"<think>.*?</think>", "", text or "", flags=re.S)
    dec = json.JSONDecoder()
    found, i = None, 0
    while True:
        i = text.find("{", i)
        if i < 0:
            return found
        try:
            obj, end = dec.raw_decode(text, i)
            found, i = obj, end          # keep the last complete top-level object
        except json.JSONDecodeError:
            i += 1


def _finite(x):
    x = float(x)
    if not math.isfinite(x):
        raise ValueError("non-finite")
    return x


def coerce(var, v):
    k = var.kind
    if v is None:
        return None
    if k == "bool":
        if isinstance(v, bool):
            return v
        if isinstance(v, str) and v.lower() in ("true", "yes", "present"):
            return True
        if isinstance(v, str) and v.lower() in ("false", "no", "absent"):
            return False
        return None
    if k == "num":
        return _finite(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else None
    if k == "sex":
        return v if v in ("M", "F") else None
    if k == "bp" and isinstance(v, dict):
        return (_finite(v["systolic"]), _finite(v["diastolic"]))
    if k == "pf" and isinstance(v, dict) and isinstance(v.get("ventilated"), bool):
        return (_finite(v["ratio"]), v["ventilated"])
    if k == "cardio" and isinstance(v, dict) and v.get("vasopressor") in PRESSORS:
        return (_finite(v["map"]), v["vasopressor"])
    if k == "renal" and isinstance(v, dict) and v.get("measure") in ("creatinine", "urine_output"):
        return (v["measure"], _finite(v["value"]))          # unit handled by normalize_units()
    return None


_NUM = re.compile(r"-?\d+(?:\.\d+)?")
_BAD_UNIT = {}          # v2.2 A8: unit handling moved to normalize_units() (units.py)
_NEG = re.compile(r"\b(no|not|denies|denied|without|absent|negative for|stopped|ended|remission|resolved)\b", re.I)
_DRUG = re.compile(r"norepinephrine|noradrenaline|dopamine|dobutamine|epinephrine|adrenaline|vasopressin", re.I)


def support_check(var, raw, quote):
    """Lexical check that the quote supports the value. Returns (hard_ok, flag).
    hard_ok=False -> drop. Numbers, blood pressure, sex, units: hard checks.
    Boolean polarity: lexical negation cues are unreliable, so mismatch is only flagged."""
    k, q = var.kind, quote
    nums = [float(x) for x in _NUM.findall(q)]
    has = lambda x: any(abs(n - x) < 1e-6 for n in nums)
    if var.name in _BAD_UNIT and re.search(_BAD_UNIT[var.name], q, re.I):
        return False, "unit"
    if k == "num":
        return (True, None) if has(raw) else (False, "value")
    if k == "bp":
        m = re.search(r"(\d+)\s*/\s*(\d+)", q)
        return (True, None) if m and (float(m[1]), float(m[2])) == tuple(raw) else (False, "value")
    if k == "pf":
        return (True, None) if has(raw[0]) else (False, "value")
    if k == "renal":
        if not has(raw[1]):
            return False, "value"
        ok = re.search(r"creat", q, re.I) if raw[0] == "creatinine" else re.search(r"urine|\bUO\b", q, re.I)
        return (True, None) if ok else (False, "value")
    if k == "cardio":
        if not has(raw[0]):
            return False, "value"
        drug = bool(_DRUG.search(q))
        return (True, None) if drug == (raw[1] != "none") else (False, "value")
    if k == "sex":
        f = re.search(r"\b(woman|female|girl|lady)\b", q, re.I)
        m = re.search(r"\b(man|male|boy|gentleman)\b", q, re.I)
        return (True, None) if (raw == "F" and f) or (raw == "M" and m and not f) else (False, "value")
    if k == "bool":
        neg = bool(_NEG.search(q))
        return True, ("polarity" if neg == bool(raw) else None)
    return True, None


def normalize_units(var, raw, unit, quote):
    """v2.2 A8. Returns (canonical raw, None) or (None, 'unit'). The claimed unit must agree with
    the quote: an alternative-unit token in the quote needs that unit claimed, and a claimed
    alternative unit needs its token in the quote. Unknown units are rejected."""
    if var.name in ("bun", "temp", "bilirubin"):
        key, val = var.name, raw
    elif var.name == "renal" and raw[0] == "creatinine":
        key, val = "creatinine", raw[1]
    else:
        return raw, None
    kind = classify(key, unit)
    alt_in_quote = bool(re.search(ALT_TOKEN[key], quote, re.I))
    if kind is None or (kind == "canonical" and alt_in_quote) or (kind == "alternative" and not alt_in_quote):
        return None, "unit"
    canon = to_canonical(key, val, unit)
    return (("creatinine", canon) if key == "creatinine" else canon), None


def parse_extract(case: dict, text: str):
    """Return (Evidence or None, audit dict). Unverifiable observations are dropped
    and counted, never silently repaired. Levels checked here: JSON structure,
    unique timepoint ids, quote existence, lexical value support, units. Temporal
    attribution and completeness can only be measured against generator gold."""
    rule, note = RULES[case["rule"]], case["note"]
    audit = {"parse_ok": False, "reason": None, "n_obs": 0, "dropped_quote": 0, "dropped_value": 0,
             "dropped_unit": 0, "dropped_var": 0, "dropped_timepoint_ref": 0, "dropped_event": 0,
             "flag_polarity": 0, "bad_requested": 0}
    obj = first_json(text)
    if not isinstance(obj, dict) or not isinstance(obj.get("observations"), list) \
            or not isinstance(obj.get("timepoints"), list):
        audit["reason"] = "malformed"            # both keys required; empty objects are rejected
        return None, audit
    anchors, seen = [], set()
    for t in obj.get("timepoints") or []:
        if not isinstance(t, dict) or "id" not in t:
            audit["reason"] = "malformed_timepoint"
            return None, audit
        tid = str(t["id"])
        if tid in seen:
            audit["reason"] = "duplicate_timepoint"
            return None, audit
        seen.add(tid)
        try:
            hours = _finite(t["hours"])
        except (KeyError, TypeError, ValueError):
            audit["reason"] = "malformed_timepoint"   # hours required and finite
            return None, audit
        if t.get("episode") not in ("current", "prior"):
            audit["reason"] = "malformed_timepoint"
            return None, audit
        anchors.append(Anchor(tid, hours, t["episode"], str(t.get("label", ""))))
    amap = {a.id: a for a in anchors}
    cur = [a.time_h for a in anchors if a.episode == "current"]
    cur0 = min(cur) if cur else 0.0
    names = {v.name for v in rule.vars}
    obs = []
    for o in obj.get("observations") or []:
        if not isinstance(o, dict) or o.get("variable") not in names:
            audit["dropped_var"] += 1
            continue
        q = o.get("quote") if isinstance(o.get("quote"), str) else ""
        if not q or q not in note:
            audit["dropped_quote"] += 1
            continue
        tp = o.get("timepoint")
        if tp is not None and str(tp) not in amap:
            audit["dropped_timepoint_ref"] += 1
            continue
        tp = None if tp is None else str(tp)
        var = rule.var(o["variable"])
        try:
            raw = coerce(var, o.get("value"))
        except (KeyError, TypeError, ValueError):
            raw = None
        if raw is None:
            audit["dropped_value"] += 1
            continue
        ok, flag = support_check(var, raw, q)            # checks the number as written
        if not ok:
            audit["dropped_unit" if flag == "unit" else "dropped_value"] += 1
            continue
        unit = o.get("unit")
        if var.name == "renal" and isinstance(o.get("value"), dict):
            unit = o["value"].get("unit", unit)
        raw, uflag = normalize_units(var, raw, unit, q)
        if uflag:
            audit["dropped_unit"] += 1
            continue
        if flag == "polarity":
            audit["flag_polarity"] += 1
        event_h = None
        eb = o.get("event_hours_before_timepoint")
        if eb is not None and var.scope in (EVER, PRIOR, LOOKBACK) and raw:
            try:
                eb = _finite(eb)
                assert eb >= 0
                event_h = (amap[tp].time_h if tp else cur0) - eb
            except (TypeError, ValueError, AssertionError):
                audit["dropped_event"] += 1
                continue
        obs.append(Obs(var.name, raw, tp, q, note.find(q), event_h))
    req = obj.get("requested_timepoint")
    if req is not None and str(req) not in amap:
        audit["bad_requested"] = 1
        req = None
    audit.update(parse_ok=True, n_obs=len(obs), n_timepoints=len(anchors))
    return Evidence(anchors, obs, None if req is None else str(req), case.get("task", "all")), audit


def parse_point(case: dict, text: str):
    rule, note = RULES[case["rule"]], case["note"]
    obj = first_json(text)
    if not isinstance(obj, dict) or not isinstance(obj.get("values"), dict):
        return None
    obs = []
    for name, item in obj["values"].items():
        if name not in {v.name for v in rule.vars} or not isinstance(item, dict):
            continue
        q = item.get("quote") or ""
        if q and q not in note:
            continue
        try:
            raw = coerce(rule.var(name), item.get("value"))
        except (KeyError, TypeError, ValueError):
            raw = None
        if raw is not None and (not q or support_check(rule.var(name), raw, q)[0]):
            unit = item.get("unit")
            if name == "renal" and isinstance(item.get("value"), dict):
                unit = item["value"].get("unit", unit)
            raw, uflag = normalize_units(rule.var(name), raw, unit, q)
            if uflag is None:
                obs.append(Obs(name, raw, None, q, note.find(q) if q else 0))
    return Evidence([], obs, None, case.get("task", "all"))


def parse_direct(text: str, scale: int = 1):
    obj = first_json(text)
    if not isinstance(obj, dict):
        return None
    try:
        return frozenset(int(round(float(s) * scale)) for s in obj.get("possible_scores") or [])
    except (TypeError, ValueError):
        return None


# ======================================================================== B5 LLM executor (v2.2 A6)
EXEC_SCOPE = {
    INDEX: "value recorded at the scoring timepoint",
    WINDOW: "worst value over the 24 hours starting at the scoring timepoint",
    EVER: "true if the event happened at or before the scoring timepoint",
    PRIOR: "true only if the event happened before the current episode began",
    LOOKBACK: "true if the event happened within the 4 weeks before the scoring timepoint",
    ACTIVE: "true if the status holds at the scoring timepoint (statuses persist until a documented change)",
    ASOF: "patient constant",
}
TASK_RULE = {
    "requested": "Score only at the timepoint the question names.",
    "convention": "Score at the timepoint the question names; if it names none, at the earliest current-episode "
                  "timepoint (the score's standard timepoint).",
    "all": "List every score supported at any current-episode timepoint that carries a timed value "
           "(for SOFA: every 24-hour window starting at such a timepoint and not inside an earlier window).",
}
SEMANTICS_TMPL = """Scoring criteria:
{criteria}

Time semantics of each variable:
{scopes}

Rules:
- {task_rule}
- History statements without a stated time count as documented at the earliest current-episode timepoint.
- During the current episode, new events and status changes are always documented with their time.{d1}
- When statements conflict, consider every consistent combination.
- A variable that is never documented is unknown and may take any of its possible values (unknown is
  not normal)."""
D1_LINE = ("\n- \"Prior\" DVT or PE counts only events before the current episode began; a DVT or PE diagnosed "
           "during this episode does not count.")


def rule_semantics(case: dict) -> str:
    """v2.2.1 (A17): the identical rule definitions, time semantics and declared assumptions (incl. D1)
    given to B0 (direct) and B5 (executor)."""
    rule = RULES[case["rule"]]
    return SEMANTICS_TMPL.format(
        criteria=CRITERIA[rule.name], task_rule=TASK_RULE[case.get("task", "all")],
        scopes="\n".join(f'- "{v.name}": {EXEC_SCOPE[v.scope]}' for v in rule.vars),
        d1=D1_LINE if any(v.scope == PRIOR for v in rule.vars) else "")


EXECUTOR_TMPL = """Score: {rule}
{semantics}
- Observations with "timepoint": null were recorded at an unknown time; each may belong to any
  current-episode timepoint or to none.
- "requested_timepoint" identifies the timepoint the question names (null if none was identified).
- "event_hours" is the absolute time of a past event (hours, same clock as the timepoints).
- Values are already in canonical units (BUN mg/dL, temperature °C, creatinine and bilirubin mg/dL).

Question: {question}

Evidence (already extracted and verified; use nothing else):
{evidence}

Return JSON: {{"status": "determinate" | "ambiguous", "possible_scores": [numbers]}}"""


def evidence_json(ev) -> str:
    """Serialize exactly the Evidence object ANCHOR executes on (after parsing and verification)."""
    def val(x):
        return list(x) if isinstance(x, tuple) else x
    return json.dumps({
        "timepoints": [{"id": a.id, "label": a.label, "episode": a.episode, "hours": a.time_h} for a in ev.anchors],
        "requested_timepoint": ev.requested,
        "observations": [{"variable": o.var, "value": val(o.raw), "timepoint": o.anchor, "quote": o.quote,
                          "event_hours": o.event_h} for o in ev.obs]}, ensure_ascii=False, indent=1)


def executor_prompt(case: dict, ev) -> list[dict]:
    rule = RULES[case["rule"]]
    return [{"role": "user", "content": EXECUTOR_TMPL.format(
        rule=rule.name, semantics=rule_semantics(case), question=case["question"], evidence=evidence_json(ev))}]
