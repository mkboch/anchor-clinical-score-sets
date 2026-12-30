"""ANCHOR-H: the pre-specified hardened variant (v2.3 amendment A24; SECONDARY analysis only).

ANCHOR-H consumes the same extraction output as ANCHOR (the same raw text of the same repeat). It never
changes the primary method: parse_extract, execute_anchor and every primary comparison are untouched.
It adds three deterministic safeguards, each motivated by a Pilot 2 false-determinate mechanism
(PILOT2_REPORT.md §9), designed after Pilot 2 and therefore evaluated only as a secondary analysis:

  H-1  SOFA rejected observations. An observation of a SOFA organ variable that the parser (or H-2)
       rejects is not silently discarded: if it may lie inside a scoring window (its timepoint is in
       the window, or its time is unknown), the documented values no longer certify that window's
       worst value (assumption A-window), so the organ's points in that window range from the worst
       documented points up to the maximum (all points if nothing valid is documented).
  H-2  Variable-specific quote support and negation scope. A kept observation must quote a term
       naming its variable (lexicon below, written from the variable definitions in RULE_AUDIT.md,
       not from notes). A boolean false value needs the term inside a negation scope (cue before the
       term, or after it, in the same clause) or a variable-specific normal-state term; a boolean true
       value needs a term outside any negation scope. Failing observations are dropped (as the parser
       drops unsupported values) and counted.
  H-3  Conventional scoring timepoint. When the question explicitly names the score's conventional
       timepoint (frozen question templates, e.g. "at its standard timepoint, admission" or "at
       emergency department presentation"), the frozen semantics fix it as the earliest
       current-episode timepoint. If the extracted requested timepoint is another timepoint, the
       mismatch is not resolved in either direction: the score set is the union over both.

H-1 and H-3 only widen score sets. H-2 removes statements, which usually widens a set (a variable
becomes undocumented) but can narrow it when the removed statement was the only conflicting one.

Matched evidence (A25): the hardened evidence E_H = parsed evidence minus H-2 drops. B2-marginal-H uses
E_H with H-1 and H-3; B5-llm-executor-H receives E_H in the frozen B5 prompt (route executor_h). H-1 and
H-3 are executor semantics that the frozen B5 prompt cannot express; this asymmetry is reported.
"""
from __future__ import annotations
import hashlib
import json
import re

from .executor import (Anchor, Evidence, Result, _status, minkowski, _admissible, _var_options, _undated,
                       _anchor_map)
from .llm_io import parse_extract, first_json, evidence_json
from .rules import RULES, WINDOW

VERSION = "ANCHOR-H 1.1 (v2.3 A24; lexicon 1.1)"

# ------------------------------------------------------------------ H-2 lexicon (from variable definitions)
_I = re.I
TERMS = {
    "confusion": r"confus|disorient|altered mental|mental status|\bAMS\b|delirium|delirious|encephalopath|obtunded"
                 r"|not (fully |well )?oriented",
    "bun": r"\bBUN\b|urea",
    "resp_rate": r"\bRR\b|respirat|\bresp\b|breath|tachypn",
    "bp": r"\bBP\b|blood pressure|mm ?Hg|systolic|diastolic|hypotens",
    "age": r"year|\byrs?\b|\by/?o\b|\baged?\b",
    "hr": r"\bHR\b|heart rate|pulse|tachycard|bradycard|\bbpm\b|beats",
    "spo2": r"SpO2|SaO2|\bO2\b|oxygen|saturat|\bsats?\b|pulse ox|room air|\bRA\b",
    "leg_swelling": r"swell|swollen|edema|oedema|asymmetr|symmetr|circumference|enlarg",
    "hemoptysis": r"h(a)?emoptysis|coughing (up )?blood|blood[- ]?(tinged|streaked)|bloody sputum",
    "recent_surgery_trauma": r"surg|operat|ectomy|plasty|otomy|repair|fixation|replacement|trauma|injur|fractur"
                             r"|accident|collision|fall|anesthe|anaesthe|procedure",
    "prior_vte": r"\bDVT\b|\bPE\b|\bVTE\b|deep vein|deep venous|pulmonary embol|thrombo|\bclot",
    "hormone_use": r"hormon|estrogen|oestrogen|estradiol|contracept|\bOCPs?\b|birth control|\bHRT\b|the pill",
    "dvt_signs": r"\bDVT\b|deep vein|calf|leg|swell|swollen|tender|edema|oedema|thrombo|Homan",
    "pe_most_likely": r"\bPE\b|pulmonary embol|diagnos|likely|differential|alternative|suspic|suspect|concern|consider",
    "immobilization_surgery": r"immobil|bed ?rest|bed-?bound|confined to bed|\bcast\b|splint|non-?weight"
                              r"|surg|operat|ectomy|plasty|otomy|repair|fixation|replacement|procedure",
    "malignancy": r"cancer|malignan|carcinom|tumou?r|lymphoma|leuk(a)?emia|metasta|oncolog|chemo|radiat"
                  r"|neoplas|sarcoma|myeloma|melanoma|palliat",
    "chf": r"heart failure|\bCHF\b|\bHF\b|HFrEF|HFpEF|cardiomyopath|ejection fraction|\bL?V?EF\b|LV (systolic )?dysfunction",
    "hypertension": r"hypertens|\bHTN\b|high blood pressure|antihypertensive",
    "diabetes": r"diabet|\bDM\b|\bT[12]DM\b|IDDM|NIDDM|insulin|metformin|A1c",
    "stroke_tia_te": r"stroke|\bCVA\b|\bTIA\b|transient isch(a)?emic|thromboembol|embol|cerebr",
    "vascular_disease": r"\bMI\b|myocardial infarct|heart attack|\bN?STEMI\b|\bPAD\b|peripheral (arter|vascul)"
                        r"|claudication|aortic|atheroscl|athero|plaque|\bCAD\b|coronary|vascular disease",
    "sex": r".",                                   # already checked lexically by support_check
    "temp": r"temp|°|fever|febrile|\bT\s*[:=]?\s*\d|degree",
    "cough": r"cough",
    "tender_nodes": r"node|lymph|adenopath|cervical|gland",
    "tonsillar_exudate": r"tonsil|exudat|pharyn",
    "pf": r"PaO2|FiO2|P/F|\bPF\b|P:F|oxygenation|ratio",
    "platelets": r"platelet|\bPLTs?\b",
    "bilirubin": r"bili",
    "cardio": r"\bMAP\b|mean arterial|mean pressure|pressor|norepinephrine|noradrenaline|dopamine|dobutamine"
              r"|epinephrine|adrenaline|vasopressin|mm ?Hg",
    "gcs": r"\bGCS\b|Glasgow|coma scale",
    "renal": r"creat|urine|\bUO\b|\bUOP\b",
}
# variable-specific normal-state terms that support a FALSE value without a negation cue
NORMAL = {
    "confusion": r"\boriented\b|\balert\b|\bA ?& ?Ox?\s*[34]|\bAOx?\s*[34]|lucid|mentation (is )?(normal|intact|at baseline)"
                 r"|cognitively intact",
    "leg_swelling": r"\bsymmetric(al)?\b|\bequal\b",
    "dvt_signs": r"\bsymmetric(al)?\b|non-?tender|\bsoft\b",
    "pe_most_likely": r"alternative|unlikely|less likely|more likely|another diagnosis|other diagnosis|better explain",
    "hypertension": r"normotens",
    "tender_nodes": r"non-?tender|normal|unremarkable",
    "tonsillar_exudate": r"normal|unremarkable|not enlarged|non-?exudative",
    "malignancy": r"remission|cured|no evidence of disease|\bNED\b|completed (treatment|therapy|chemo)",
    "hormone_use": r"stopped|discontinued|ceased|\boff\b|no longer",
}
NEG_PRE = re.compile(r"\b(no|not|denies|denied|deny|denying|without|negative for|free of|absence of|absent|never|"
                     r"none|nor|neither|ruled out|rules out|no evidence of|no history of|no hx of|no signs? of|"
                     r"stopped|discontinued|ceased|off)\b", _I)
NEG_POST = re.compile(r"\b(absent|negative|denied|not present|ruled out|resolved|stopped|discontinued|none|"
                      r"not seen|not noted|not reported|not found|in remission)\b", _I)
TERM_END = re.compile(r"[.;!?]|\bbut\b|\bhowever\b|\balthough\b|\bthough\b|\bexcept\b|\baside from\b|"
                      r"\bapart from\b|\byet\b|\bwhich\b|\bwho\b|\bwhereas\b", _I)
POST_WINDOW = 40          # characters after a term within which a post-negation cue applies
# pseudo-negation (NegEx): a cue that negates the documentation, not the finding. Added in lexicon 1.1
# after the dev review of Pilot 2 outputs ("(time not documented): cough" is a positive finding).
PSEUDO = re.compile(r"(?:not|never|no)\s+(?:documented|recorded|stated|known|given|specified|available|dated|timed"
                    r"|charted|noted when)\b|no (?:change|increase|decrease|further)\b", _I)


def _negated(q, s, e):
    """Is the term at q[s:e] inside a negation scope (same clause)?"""
    for m in NEG_PRE.finditer(q, 0, s):
        if PSEUDO.match(q, m.start()):
            continue
        if not TERM_END.search(q, m.end(), s):
            return True
    for m in NEG_POST.finditer(q, e, min(len(q), e + POST_WINDOW)):
        if not TERM_END.search(q, e, m.start()):
            return True
    return False


def h2_check(var, raw, quote):
    """Returns None if the observation is supported, else 'support' (variable not named) or
    'negation' (polarity not supported by negation scope)."""
    q = quote or ""
    mentions = [(m.start(), m.end()) for m in re.finditer(TERMS[var.name], q, _I)]
    normal = [(m.start(), m.end()) for m in re.finditer(NORMAL[var.name], q, _I)] if var.name in NORMAL else []
    if var.kind != "bool":
        return None if mentions else "support"
    if not mentions and not (normal and not raw):
        return "support"
    neg = [_negated(q, s, e) for s, e in mentions]
    if raw:
        return None if mentions and not all(neg) else "negation"
    if any(neg) or any(not _negated(q, s, e) for s, e in normal):
        return None
    return "negation"


# ------------------------------------------------------------------ H-1 SOFA rejections
ALIASES = {"map": "cardio", "vasopressor": "cardio", "vasopressors": "cardio", "creatinine": "renal",
           "urine_output": "renal", "urine": "renal", "pao2_fio2": "pf", "pf_ratio": "pf", "p/f": "pf",
           "platelet": "platelets", "plt": "platelets", "bili": "bilirubin", "glasgow": "gcs"}


def _sofa_var(name, names):
    if not isinstance(name, str):
        return None
    n = name.strip().lower()
    if n in names:
        return n
    head = re.split(r"[.\[ ]", n)[0]
    if head in names:
        return head
    return ALIASES.get(n) or ALIASES.get(head)


def _obs_time(o, amap):
    tp = o.get("timepoint") if isinstance(o, dict) else None
    a = amap.get(str(tp)) if tp is not None else None
    return (a.time_h, a.episode) if a else (None, "current")       # unknown time: may be in any window


def harden(case, text):
    """Parse one extraction exactly as ANCHOR does, then apply H-2 and collect H-1 rejections.
    Returns (ev, ev_h, info) with ev None when the extraction is invalid (then ANCHOR-H is invalid)."""
    ev, audit = parse_extract(case, text)
    info = {"h_drop_support": 0, "h_drop_negation": 0, "h_sofa_rejected": 0, "h_sofa_unmapped": 0,
            "h_sofa_open": 0, "h_tp_mismatch": 0, "rejected": {}}
    if ev is None:
        return None, None, info
    rule = RULES[case["rule"]]
    amap = _anchor_map(ev)
    keep = []
    for o in ev.obs:
        why = h2_check(rule.var(o.var), o.raw, o.quote)
        if why:
            info["h_drop_" + why] += 1
            if rule.window_h > 0:
                t = amap[o.anchor] if o.anchor in amap else None
                info["rejected"].setdefault(o.var, []).append((t.time_h, t.episode) if t else (None, "current"))
        else:
            keep.append(o)
    ev_h = Evidence(ev.anchors, keep, ev.requested, ev.task)
    if rule.window_h > 0:                      # H-1: parser rejections of SOFA observations
        obj = first_json(text)
        names = {v.name for v in rule.vars}
        base = {"timepoints": obj.get("timepoints"), "requested_timepoint": None}
        for o in obj.get("observations") or []:
            sub = json.dumps(dict(base, observations=[o]))
            _, a1 = parse_extract(case, sub)
            if a1.get("parse_ok") and a1.get("n_obs", 0) == 1:
                continue                       # kept by the parser
            var = _sofa_var(o.get("variable") if isinstance(o, dict) else None, names)
            if var is None:
                info["h_sofa_unmapped"] += 1
                continue
            info["h_sofa_rejected"] += 1
            info["rejected"].setdefault(var, []).append(_obs_time(o, amap))
    return ev, ev_h, info


# ------------------------------------------------------------------ H-3 conventional timepoint
CONVENTIONAL = {
    "CURB-65": "emergency department presentation", "PERC": "emergency department presentation",
    "Wells PE": "emergency department presentation", "CHA2DS2-VASc": "admission",
    "McIsaac (modified Centor)": "the initial clinic visit", "SOFA": "(?:the first 24 hours of )?ICU admission",
}


def names_conventional(rule_name, question):
    """True iff the question explicitly names the score's conventional timepoint (frozen templates)."""
    ph = CONVENTIONAL.get(rule_name)
    return bool(ph and re.search(r"\bat (?:its standard timepoint, )?" + ph + r"\?\s*$", question or "", _I))


def h3_anchors(rule, ev, case):
    """Admissible scoring anchors for ANCHOR-H: the frozen ones, plus the earliest current-episode
    timepoint when the question names the conventional timepoint and the extraction requested another."""
    adm = _admissible(rule, ev)
    if adm is None or ev.requested is None or not names_conventional(rule.name, case.get("question")):
        return adm, False
    cur = [a for a in ev.anchors if a.episode == "current"]
    if not cur:
        return adm, False
    first = min(cur, key=lambda a: a.time_h)
    if first.id == ev.requested:
        return adm, False
    return adm + [first], True


# ------------------------------------------------------------------ executors
def _opened(rule, var, anchor, rejected):
    if rule.window_h <= 0 or var.scope != WINDOW or anchor.episode != "current":
        return False
    lo, hi = anchor.time_h, anchor.time_h + rule.window_h
    return any(ep == "current" and (t is None or lo <= t < hi) for t, ep in rejected.get(var.name, ()))


def _options_h(rule, var, ev, anchor, und, rejected):
    opts = _var_options(rule, var, ev, anchor, und, "unknown")
    if _opened(rule, var, anchor, rejected):
        floor = min(opts)
        for p in var.options:
            if p >= floor:
                opts.setdefault(p, ("<undocumented: rejected observation in window (H-1)>",))
        return opts, True
    return opts, False


def execute_anchor_h(case, ev_h, info):
    rule = RULES[case["rule"]]
    adm, mismatch = h3_anchors(rule, ev_h, case)
    if adm is None:
        return Result("invalid", note="requested anchor not in evidence")
    info["h_tp_mismatch"] = int(mismatch)
    und = _undated(rule, ev_h)
    per, wit, opened = {}, {}, 0
    for a in adm:
        sets = []
        for v in rule.vars:
            o, op = _options_h(rule, v, ev_h, a, und, info["rejected"])
            opened += op
            sets.append((v.name, sorted(o.items())))
        worlds = minkowski(sets)
        per[a.id] = frozenset(worlds)
        for s, w in worlds.items():
            wit.setdefault(s, (a.id, w))
    info["h_sofa_open"] = opened
    scores = frozenset().union(*per.values())
    return Result(_status(scores), scores, per, wit)


def execute_marginal_h(case, ev_h, info):
    """B2-marginal-H: the B2 relaxation on the same hardened inputs (E_H, H-1, H-3)."""
    rule = RULES[case["rule"]]
    adm, _ = h3_anchors(rule, ev_h, case)
    if adm is None:
        return Result("invalid", note="requested anchor not in evidence")
    und = _undated(rule, ev_h)
    union = {v.name: set() for v in rule.vars}
    for a in adm:
        for v in rule.vars:
            union[v.name] |= set(_options_h(rule, v, ev_h, a, und, info["rejected"])[0])
    reach = minkowski([(k, sorted(s)) for k, s in union.items()])
    return Result(_status(frozenset(reach)), frozenset(reach))


def evidence_sha(ev):
    """Identity of the evidence a B5 prompt is built from (A25 matched-evidence check)."""
    return None if ev is None else hashlib.sha256(evidence_json(ev).encode("utf-8")).hexdigest()
