"""Deterministic synthetic case generator with gold by construction.

A *family* is ONE synthetic patient and timeline (demographics, event times,
statuses, per-timepoint values). Its *views* (pres_only, missing, prior_distractor,
full, req_pres, req_later, undated) all document that same truth and differ only
in what is written and what is asked. Text is rendered by deterministic templates
(three families; F3 is reserved for held-out testing). No LLM writes notes or
labels. Gold = brute-force oracle (gold.py) over the documented facts.
"""
from __future__ import annotations
import copy
import json
import random

import math
from .units import render_alternative
from .rules import RULES_EVER
from .rules import RULES, INDEX, WINDOW, EVER, PRIOR, LOOKBACK, ACTIVE, ASOF, HISTORY_SCOPES, PRESSORS, WEEK
from .gold import gold_scores
from .executor import Anchor, Obs, Evidence, execute_marginal, execute_anchor

# view -> task. convention = the score's standard timepoint (stated in the question);
# requested = a timepoint named in the question; all = every supported score across
# documented current-episode timepoints.
VIEWS = {"pres_only": "convention", "missing": "convention", "prior_distractor": "convention",
         "full_conv": "convention", "full_all": "all", "req_pres": "requested", "req_later": "requested",
         "undated": "all"}
CONVENTION = {"ED": "emergency department presentation", "CLINIC": "the initial clinic visit",
              "ADMIT": "admission", "ICU": "the first 24 hours of ICU admission"}

# ------------------------------------------------------------------ anchors per rule
ANCHORS = {
    "ED": [("pres", 0.0, "current", "emergency department presentation"),
           ("later", 30.0, "current", "hospital day 2 (30 hours after presentation), after initial treatment"),
           ("prior", -5840.0, "prior", "a previous emergency visit eight months earlier")],
    "CLINIC": [("pres", 0.0, "current", "the initial clinic visit"),
               ("later", 72.0, "current", "the follow-up visit three days (72 hours) later"),
               ("prior", -8760.0, "prior", "a clinic visit one year earlier")],
    "ADMIT": [("pres", 0.0, "current", "admission"),
              ("later", 60.0, "current", "hospital day 3 (60 hours after admission)"),
              ("prior", -17520.0, "prior", "a clinic visit two years earlier")],
    "ICU": [("pres", 0.0, "current", "ICU admission"),
            ("mid", 10.0, "current", "ICU hour 10 (10 hours after ICU admission)"),
            ("later", 60.0, "current", "ICU day 3 (60 hours after ICU admission)")],
}
SETTING = {"CURB-65": "ED", "PERC": "ED", "Wells PE": "ED", "McIsaac (modified Centor)": "CLINIC",
           "CHA2DS2-VASc": "ADMIT", "SOFA": "ICU"}
AGE_RANGE = {"CURB-65": (28, 95), "PERC": (22, 85), "CHA2DS2-VASc": (40, 92), "McIsaac (modified Centor)": (5, 72)}

# ------------------------------------------------------------------ samplers
def sample(var, rng, rule_name):
    n = var.name
    if n == "age":
        lo, hi = AGE_RANGE[rule_name]
        return rng.randint(lo, hi)
    if var.kind == "sex":
        return rng.choice("MF")
    if var.kind == "bool":
        return rng.random() < 0.35
    if n == "bun":
        return rng.choice([rng.randint(8, 19), rng.randint(20, 48)])
    if n == "resp_rate":
        return rng.choice([rng.randint(12, 29), rng.randint(30, 40)])
    if n == "bp":
        k = rng.random()
        if k < .5:
            return (rng.randint(96, 150), rng.randint(61, 92))
        if k < .75:
            return (rng.randint(72, 89), rng.randint(42, 59))
        return (rng.randint(92, 118), rng.randint(48, 60))
    if n == "hr":
        return rng.choice([rng.randint(58, 99), rng.randint(100, 136), 100, 101])
    if n == "spo2":
        return rng.randint(86, 100)
    if n == "temp":
        return round(rng.choice([rng.uniform(36.3, 38.0), rng.uniform(38.1, 39.9), 38.0]), 1)
    if n == "pf":
        return (rng.randint(60, 480), rng.random() < 0.5)
    if n == "platelets":
        return rng.randint(8, 360)
    if n == "bilirubin":
        return round(rng.uniform(0.3, 14.5), 1)
    if n == "cardio":
        return (rng.randint(50, 96), rng.choices(PRESSORS, weights=[5, 1, 2, 1])[0])
    if n == "gcs":
        return rng.choice([15, 15, 15, 14, 13, 11, 8, 5])
    if n == "renal":
        if rng.random() < 0.8:
            return ("creatinine", round(rng.uniform(0.5, 6.6), 1))
        return ("urine_output", rng.choice([rng.randint(80, 199), rng.randint(200, 499), rng.randint(500, 2400)]))
    raise KeyError(n)


# ------------------------------------------------------------------ phrases
BOOL_TEXT = {
    "confusion": ("new-onset confusion", "alert and fully oriented"),
    "leg_swelling": ("unilateral swelling of the left leg", "no leg swelling"),
    "dvt_signs": ("swelling and tenderness along the deep veins of the left calf", "no clinical signs of DVT"),
    "hemoptysis": ("hemoptysis", "no hemoptysis"),
    "pe_most_likely": ("pulmonary embolism judged the most likely diagnosis",
                       "an alternative diagnosis judged more likely than pulmonary embolism"),
    "cough": ("cough", "no cough"),
    "tender_nodes": ("tender, swollen anterior cervical lymph nodes", "no anterior cervical adenopathy"),
    "tonsillar_exudate": ("tonsillar swelling with exudate", "no tonsillar swelling or exudate"),
    "recent_surgery_trauma": ("surgery under general anesthesia three weeks ago",
                              "no surgery or trauma in the past four weeks"),
    "prior_vte": ("a prior deep vein thrombosis", "no prior venous thromboembolism"),
    "hormone_use": ("current oral estrogen use", "no hormone therapy"),
    "immobilization_surgery": ("immobilization for five days after a hip fracture",
                               "no recent immobilization or surgery"),
    "malignancy": ("active lung cancer on chemotherapy", "no malignancy"),
    "chf": ("congestive heart failure", "no heart failure"),
    "hypertension": ("hypertension", "no hypertension"),
    "diabetes": ("type 2 diabetes", "no diabetes"),
    "stroke_tia_te": ("a prior ischemic stroke", "no prior stroke, TIA or thromboembolism"),
    "vascular_disease": ("peripheral arterial disease", "no vascular disease"),
}
ONSET_TEXT = {  # positive history events that can be newly diagnosed during the stay
    "prior_vte": "a deep vein thrombosis was diagnosed on ultrasound",
    "stroke_tia_te": "an ischemic stroke was diagnosed on MRI",
    "chf": "new congestive heart failure was diagnosed on echocardiography",
    "diabetes": "type 2 diabetes was newly diagnosed (HbA1c 8.1%)",
    "malignancy": "a lung malignancy was newly diagnosed on biopsy",
    "vascular_disease": "peripheral arterial disease was diagnosed on angiography",
    "hypertension": "hypertension was newly diagnosed",
    "recent_surgery_trauma": "a recent orthopedic operation was newly reported",
    "immobilization_surgery": "five days of immobilization before admission were newly reported",
    "hormone_use": "current estrogen use was newly reported",
}


def phrase(var, v):
    n = var.name
    if var.kind == "bool":
        return BOOL_TEXT[n][0 if v else 1]
    return {
        "bun": lambda: f"BUN {v} mg/dL",
        "resp_rate": lambda: f"respiratory rate {v}/min",
        "bp": lambda: f"blood pressure {v[0]}/{v[1]} mmHg",
        "hr": lambda: f"heart rate {v} bpm",
        "spo2": lambda: f"oxygen saturation {v}% on room air",
        "temp": lambda: f"temperature {v:.1f} °C",
        "pf": lambda: f"PaO2/FiO2 ratio {v[0]} {'on mechanical ventilation' if v[1] else 'without ventilatory support'}",
        "platelets": lambda: f"platelets {v} ×10^3/µL",
        "bilirubin": lambda: f"total bilirubin {v:.1f} mg/dL",
        "cardio": lambda: f"MAP {v[0]} mmHg " + {
            "none": "without vasopressors", "dopa<=5|dobutamine": "on dobutamine",
            "dopa>5|ne<=0.1": "on norepinephrine 0.08 µg/kg/min",
            "dopa>15|ne>0.1": "on norepinephrine 0.25 µg/kg/min"}[v[1]],
        "gcs": lambda: f"GCS {v}",
        "renal": lambda: (f"creatinine {v[1]:.1f} mg/dL" if v[0] == "creatinine"
                          else f"urine output {v[1]} mL over 24 h"),
    }[n]()


OPEN = {"F1": "[{label}]\n", "F2": "At {label}, ", "F3": "{date} ({label_short}): "}
BASE_TIME = "2026-03-14 09:20"      # presentation; every rendered date = BASE_TIME + the anchor's offset


def render_date(time_h):
    import datetime as _dt
    base = _dt.datetime.strptime(BASE_TIME, "%Y-%m-%d %H:%M")
    return (base + _dt.timedelta(hours=time_h)).strftime("%Y-%m-%d %H:%M")


# ------------------------------------------------------------------ family truth (shared by all views)
EVER_POS = {"prior_vte": "a prior deep vein thrombosis", "chf": "congestive heart failure",
            "hypertension": "hypertension", "diabetes": "type 2 diabetes",
            "stroke_tia_te": "a prior ischemic stroke", "vascular_disease": "peripheral arterial disease"}
LOOK_POS = {"recent_surgery_trauma": "surgery under general anesthesia {w} weeks ago",
            "immobilization_surgery": "hip surgery {w} weeks ago"}
ACTIVE_TEXT = {"hormone_use": ("current oral estrogen use", "no hormone therapy",
                               "oral estrogen was started", "oral estrogen was stopped"),
               "malignancy": ("active lung cancer on chemotherapy", "no active malignancy",
                              "a lung malignancy was newly diagnosed and chemotherapy started",
                              "the lymphoma was declared in remission and treatment ended")}


def make_truth(rule, rng):
    """One synthetic patient and timeline. All views of the family document this truth."""
    setting = ANCHORS[SETTING[rule.name]]
    times = {a: t for a, t, *_ in setting}
    has_later = "later" in times
    truth = {"demo": {}, "timed": {}, "ever": {}, "look": {}, "active": {}}
    for v in rule.vars:
        if v.scope == ASOF:
            truth["demo"][v.name] = sample(v, rng, rule.name)
    for aid, *_ in setting:
        truth["timed"][aid] = {v.name: sample(v, rng, rule.name) for v in rule.vars if v.scope in (INDEX, WINDOW)}
    onset_done = False
    for v in rule.vars:
        if v.scope in (EVER, PRIOR):        # same sampling for both (keeps F1-F3 notes identical)
            k = rng.random()
            if k < 0.3:
                truth["ever"][v.name] = -20000.0                      # long-standing
            elif k < 0.45 and has_later and not onset_done:
                truth["ever"][v.name] = times["later"]                 # diagnosed during the stay
                onset_done = True
            else:
                truth["ever"][v.name] = None
        elif v.scope == LOOKBACK:
            truth["look"][v.name] = rng.choice([None, None, -2 * WEEK, -3 * WEEK, -6 * WEEK])
        elif v.scope == ACTIVE:
            st = rng.random() < 0.3
            prior = (not st) if rng.random() < 0.2 else st
            later = (not st) if rng.random() < 0.15 else st
            truth["active"][v.name] = {"prior": prior, "pres": st, "later": later}
    return truth


def true_value(rule, var, truth, aid, t):
    if var.scope == ASOF:
        return truth["demo"][var.name]
    if var.scope in (INDEX, WINDOW):
        return truth["timed"][aid][var.name]
    if var.scope == EVER:
        e = truth["ever"][var.name]
        return e is not None and e <= t
    if var.scope == PRIOR:                 # presentation (earliest current timepoint) is t = 0
        e = truth["ever"][var.name]
        return e is not None and (e < 0.0 if t >= 0.0 else e <= t)
    if var.scope == LOOKBACK:
        e = truth["look"][var.name]
        return e is not None and t - var.lookback_h <= e <= t
    return truth["active"][var.name].get(aid, truth["active"][var.name]["pres"])


def _history_facts(rule, truth, documented, times):
    """Statements about EVER/LOOKBACK/ACTIVE inputs for the documented anchors."""
    facts = []
    cur = [a for a in documented if a != "prior"]
    for v in rule.vars:
        n = v.name
        if v.scope in (EVER, PRIOR):
            e = truth["ever"][n]
            if "prior" in documented:
                pos = e is not None and e <= times["prior"]
                facts.append({"var": n, "raw": pos, "anchor": "prior",
                              "text": EVER_POS[n] if pos else BOOL_TEXT[n][1], "event_h": None})
            if e is not None and e < 0:
                facts.append({"var": n, "raw": True, "anchor": None, "text": EVER_POS[n], "event_h": None})
            elif e is not None and "later" in cur:
                facts.append({"var": n, "raw": False, "anchor": "pres", "text": BOOL_TEXT[n][1], "event_h": None})
                facts.append({"var": n, "raw": True, "anchor": "later", "text": ONSET_TEXT[n], "event_h": e,
                              "onset": True})
            else:
                facts.append({"var": n, "raw": False, "anchor": None, "text": BOOL_TEXT[n][1], "event_h": None})
        elif v.scope == LOOKBACK:
            e = truth["look"][n]
            if "prior" in documented:
                facts.append({"var": n, "raw": False, "anchor": "prior", "text": BOOL_TEXT[n][1], "event_h": None})
            if e is None:
                facts.append({"var": n, "raw": False, "anchor": "pres", "text": BOOL_TEXT[n][1], "event_h": None})
            else:
                facts.append({"var": n, "raw": True, "anchor": "pres",
                              "text": LOOK_POS[n].format(w=int(-e // WEEK)), "event_h": e})
        elif v.scope == ACTIVE:
            st = truth["active"][n]
            on, off, start, stop = ACTIVE_TEXT[n]
            if "prior" in documented:
                facts.append({"var": n, "raw": st["prior"], "anchor": "prior", "text": on if st["prior"] else off})
            facts.append({"var": n, "raw": st["pres"], "anchor": "pres", "text": on if st["pres"] else off})
            if "later" in cur and st["later"] != st["pres"]:
                facts.append({"var": n, "raw": st["later"], "anchor": "later", "text": start if st["later"] else stop})
    return facts


def build_view(rule, truth, view, rng, family_id):
    setting = ANCHORS[SETTING[rule.name]]
    by_id = {a[0]: a for a in setting}
    times = {a: t for a, t, *_ in setting}
    timed = [v.name for v in rule.vars if v.scope in (INDEX, WINDOW)]
    current_ids = [a for a, _, ep, _ in setting if ep == "current"]
    if view in ("pres_only", "missing"):
        documented = ["pres"]
    elif view == "prior_distractor":
        if "prior" not in by_id:
            return None
        documented = ["prior", "pres"]
    else:
        documented = current_ids
    req = {"req_pres": "pres", "req_later": "later"}.get(view)
    if req and req not in by_id:
        return None
    facts = [{"var": n, "raw": val, "anchor": None} for n, val in truth["demo"].items()]
    facts += _history_facts(rule, truth, documented, times)
    for aid in documented:
        for n, val in truth["timed"][aid].items():
            facts.append({"var": n, "raw": val, "anchor": aid})
    if view == "missing":
        cands = sorted({f["var"] for f in facts if rule.var(f["var"]).scope != ASOF})
        drop = set(rng.sample(cands, min(len(cands), rng.choice([1, 2]))))
        facts = [f for f in facts if f["var"] not in drop]
    if view == "undated":
        idx = [i for i, f in enumerate(facts) if f["anchor"] == "later" and f["var"] in timed]
        if not idx:
            return None
        k = rng.choice(idx)
        facts[k]["anchor"], facts[k]["undated"] = None, True
    anchors = [{"id": a, "time_h": by_id[a][1], "episode": by_id[a][2], "label": by_id[a][3]} for a in documented]
    used = {f["anchor"] for f in facts if f["anchor"]}
    anchors = [a for a in anchors if a["id"] in used or a["id"] == req]
    case = {"rule": rule.name, "family": family_id, "variant": view, "task": VIEWS[view], "anchors": anchors,
            "facts": facts, "requested": req, "truth": truth}
    gold, per = gold_scores(case)
    case["gold"], case["gold_per_anchor"] = sorted(gold), {k: sorted(v) for k, v in per.items()}
    case["gold_missing_normal"] = sorted(gold_scores(case, missing="normal")[0])   # benchmark convention
    case["gold_sens_ever"] = sorted(gold_scores(case, registry=RULES_EVER)[0])    # A1 sensitivity (v2.1 reading)
    ev = to_evidence(case)
    marg = execute_marginal(rule, ev).scores
    case["strata"] = {"determinate": len(gold) == 1,
                      "timepoint_dependent": len(set(per.values())) > 1,
                      "coupling_exposed": bool(marg - gold)}
    return case


def build_family(rule, family_id, rng, stress=False, renderer=None):
    for _ in range(300 if stress else 1):
        truth = make_truth(rule, rng)
        if renderer == "F4":     # separate RNG: F1-F3 families are byte-identical to v2.1
            truth = unitize_truth(rule, truth, random.Random(f"{family_id}:F4:units"))
        cases = [c for c in (build_view(rule, truth, v, random.Random(rng.random()), family_id) for v in VIEWS) if c]
        if not stress:
            return cases
        full = next((c for c in cases if c["variant"] == "full_all"), None)
        if full and full["strata"]["timepoint_dependent"] and full["strata"]["coupling_exposed"]:
            return cases
    return []


def to_evidence(case):
    anchors = [Anchor(a["id"], a["time_h"], a["episode"], a["label"]) for a in case["anchors"]]
    obs = [Obs(f["var"], f["raw"], f["anchor"], f.get("quote", ""), f.get("order", i), f.get("event_h"))
           for i, f in enumerate(case["facts"])]
    return Evidence(anchors, obs, case.get("requested"), case.get("task", "all"))


# ------------------------------------------------------------------ rendering
def render(case, family="F1"):
    rule = RULES[case["rule"]]
    parts, facts = [], case["facts"]
    pos = 0

    def add(text):
        nonlocal pos
        parts.append(text)
        pos += len(text)

    def add_quote(f, text):
        f["quote"], f["order"] = text, pos
        add(text)

    demo = {f["var"]: f for f in facts if f["var"] in ("age", "sex")}
    sex_word = {"M": "man", "F": "woman"}.get(demo["sex"]["raw"], "patient") if "sex" in demo else "patient"
    add("Patient: ")
    if "age" in demo:
        add_quote(demo["age"], f"{demo['age']['raw']}-year-old")
        add(" ")
    if "sex" in demo:
        add_quote(demo["sex"], sex_word)
    else:
        add(sex_word)
    add(".\n")
    bg = [f for f in facts if rule.var(f["var"]).scope in HISTORY_SCOPES and f["anchor"] is None]
    if bg:
        add("Background: ")
        for i, f in enumerate(bg):
            add("; " if i else "")
            add_quote(f, f["text"])
        add(".\n")
    order = sorted(case["anchors"], key=lambda a: a["time_h"])
    for a in order:
        here = [f for f in facts if f["anchor"] == a["id"] and rule.var(f["var"]).scope in (INDEX, WINDOW)]
        hist = [f for f in facts if f["anchor"] == a["id"] and rule.var(f["var"]).scope in HISTORY_SCOPES]
        if not here and not hist:
            continue
        lab = a["label"]
        add(OPEN[family].format(label=lab, date=render_date(a["time_h"]), label_short=lab.split(",")[0]))
        items = [(f, phrase(rule.var(f["var"]), f["raw"])) for f in here] + [(f, f["text"]) for f in hist]
        for i, (f, txt) in enumerate(items):
            add("; " if i else "")
            add_quote(f, txt)
        add(".\n")
    und = [f for f in facts if f.get("undated")]
    if und:
        add("A separately recorded value (time not documented): ")
        for i, f in enumerate(und):
            add("; " if i else "")
            add_quote(f, phrase(rule.var(f["var"]), f["raw"]))
        add(".\n")
    note = "".join(parts)
    for f in facts:
        assert "quote" in f and note[f["order"]:f["order"] + len(f["quote"])] == f["quote"], f
    return note


def question(case):
    rule = RULES[case["rule"]]
    if case["task"] == "requested":
        lab = next(a["label"] for a in case["anchors"] if a["id"] == case["requested"])
        return f"What is the patient's {rule.name} score at {lab}?"
    if case["task"] == "convention":
        return (f"What is the patient's {rule.name} score at its standard timepoint, "
                f"{CONVENTION[SETTING[rule.name]]}?")
    return (f"List every {rule.name} score that the note supports at any documented timepoint "
            f"of the current episode.")


def generate(n_families=50, seed=20261220, families=("F1", "F2", "F3"), stress=False):
    """Every family is sampled without looking at any baseline (natural set), unless
    stress=True: then families are kept only if the full view is timepoint-dependent
    and exposes marginal coupling (a disclosed, selected stress set)."""
    rng = random.Random(seed)
    out = []
    for rname, rule in RULES.items():
        for fam in range(n_families):
            fid = f"{'stress:' if stress else ''}{rname}#{fam:04d}"
            rfam = families[fam % len(families)]
            for case in build_family(rule, fid, random.Random(rng.random()), stress, rfam):
                case["render_family"] = rfam
                if rfam == "F4":
                    case["note"] = render_hard(case, random.Random(f"{fid}:{case['variant']}:F4"))
                else:
                    case["note"] = render(case, rfam)
                case["question"] = question(case)
                out.append(case)
    return out


def dump(cases, path):
    with open(path, "w") as fh:
        for c in cases:
            c2 = copy.deepcopy(c)
            fh.write(json.dumps(c2, default=list) + "\n")


# ======================================================================== F4 (hard) renderer, v2.2 A10
# Deterministic, gold by construction, designed from the specification only (no model output and
# no test-set result was used). Adds: alternative units, abbreviations, relative time phrases with
# clock times instead of explicit hour offsets, reversed chronology, grouped negations, family-history
# and lab distractors, irrelevant narrative. Changes after Pilot 2 are allowed only to fix a note that
# contradicts its gold (caught by tests), never to change difficulty.

UNIT_KEYS = {"bun": "bun", "temp": "temp", "bilirubin": "bilirubin"}       # renal handled separately
F4_LABELS = {
    ("ED", "pres"): "arrival in the emergency department at 09:20",
    ("ED", "later"): "the following afternoon (about 15:20)",
    ("ED", "prior"): "an emergency visit last July, about eight months earlier",
    ("CLINIC", "pres"): "the first clinic visit (Monday 09:20)",
    ("CLINIC", "later"): "the follow-up visit on Thursday at 09:20",
    ("CLINIC", "prior"): "a clinic visit a year earlier",
    ("ADMIT", "pres"): "admission (09:20)",
    ("ADMIT", "later"): "the late evening of hospital day 3 (about 21:20)",
    ("ADMIT", "prior"): "a clinic review two years earlier",
    ("ICU", "pres"): "ICU admission at 09:20",
    ("ICU", "mid"): "about 19:20 the same evening",
    ("ICU", "later"): "ICU day 3 at about 21:20",
}
FILLER = {
    "ED": "Presents with breathlessness and pleuritic chest pain. Takes atorvastatin and omeprazole. "
          "Lives with {p} partner; ex-smoker.",
    "CLINIC": "Presents with a sore throat for two days. No known drug allergies. Works as a teacher.",
    "ADMIT": "Admitted with palpitations; ECG shows atrial fibrillation. Takes omeprazole.",
    "ICU": "Transferred from the ward with septic shock of abdominal origin. Family updated.",
}
DISTRACTOR = {
    "CURB-65": "{P} partner was treated for pneumonia last month.",
    "PERC": "{P} mother had a pulmonary embolism at 60.",
    "Wells PE": "{P} brother had a DVT after a long flight.",
    "CHA2DS2-VASc": "{P} father had a stroke at 70; {p} sister has diabetes.",
    "McIsaac (modified Centor)": "{P} son had strep throat last week.",
    "SOFA": "Sodium 138 mmol/L, lactate 1.1 mmol/L, glucose 7.2 mmol/L.",
}
NEG_SHORT = {"hemoptysis": "hemoptysis", "cough": "cough", "leg_swelling": "leg swelling",
             "dvt_signs": "calf swelling or tenderness", "tender_nodes": "tender anterior cervical nodes",
             "tonsillar_exudate": "tonsillar exudate", "confusion": "confusion"}


def unitize_truth(rule, truth, rng):
    """Choose units for timed lab/temperature values; store the written number and replace the
    true value with the canonical value that the written number implies (exact)."""
    truth = copy.deepcopy(truth)
    truth["units"] = {}
    for aid, vals in truth["timed"].items():
        for n, raw in list(vals.items()):
            if n in UNIT_KEYS and rng.random() < 0.5:
                written, label, canon = render_alternative(UNIT_KEYS[n], raw)
                vals[n] = canon
                truth["units"][f"{aid}|{n}"] = [written, label]
            elif n == "renal" and raw[0] == "creatinine" and rng.random() < 0.5:
                written, label, canon = render_alternative("creatinine", raw[1])
                vals[n] = ("creatinine", canon)
                truth["units"][f"{aid}|{n}"] = [written, label]
    return truth


def _fmt(x):
    return f"{x:g}" if isinstance(x, float) else str(x)


def phrase_hard(case, var, f):
    v, aid = f["raw"], f["anchor"] if f["anchor"] else f.get("orig_anchor")
    u = case["truth"].get("units", {}).get(f"{aid}|{var.name}") if aid else None
    n = var.name
    if var.kind == "bool":
        return BOOL_TEXT[n][0 if v else 1]
    if n == "bun":
        return f"urea {_fmt(u[0])} {u[1]}" if u else f"BUN {_fmt(v)} mg/dL"
    if n == "temp":
        return f"T {_fmt(u[0])} {u[1]}" if u else f"T {v:.1f} °C"
    if n == "bilirubin":
        return f"bili {_fmt(u[0])} {u[1]}" if u else f"bili {v:.1f} mg/dL"
    if n == "renal":
        if v[0] == "urine_output":
            return f"UO {_fmt(v[1])} mL/24 h"
        return f"creat {_fmt(u[0])} {u[1]}" if u else f"creat {v[1]:.1f} mg/dL"
    return {
        "resp_rate": lambda: f"RR {v}",
        "bp": lambda: f"BP {v[0]}/{v[1]}",
        "hr": lambda: f"HR {v}",
        "spo2": lambda: f"SpO2 {v}% RA",
        "pf": lambda: f"P/F {v[0]} {'on the ventilator' if v[1] else 'on room air'}",
        "platelets": lambda: f"plt {v}",
        "cardio": lambda: f"MAP {v[0]} " + {
            "none": "off pressors", "dopa<=5|dobutamine": "on dobutamine 5 mcg/kg/min",
            "dopa>5|ne<=0.1": "on norepinephrine 0.08 mcg/kg/min",
            "dopa>15|ne>0.1": "on norepinephrine 0.25 mcg/kg/min"}[v[1]],
        "gcs": lambda: f"GCS {v}",
    }[n]()


def render_hard(case, rng):
    rule = RULES[case["rule"]]
    setting = SETTING[rule.name]
    facts = case["facts"]
    for a in case["anchors"]:
        a["label"] = F4_LABELS[(setting, a["id"])]
    for f in facts:                      # undated values keep their unit choice
        if f.get("undated"):
            f["orig_anchor"] = "later"
    parts, pos = [], 0

    def add(text):
        nonlocal pos
        parts.append(text)
        pos += len(text)

    def add_quote(fs, text):
        for f in fs:
            f["quote"], f["order"] = text, pos
        add(text)

    demo = {f["var"]: f for f in facts if f["var"] in ("age", "sex")}
    if "age" in demo:
        add_quote([demo["age"]], f"{demo['age']['raw']} y/o")
        add(" ")
    if "sex" in demo:
        add_quote([demo["sex"]], {"M": "male", "F": "female"}[demo["sex"]["raw"]])
    else:
        add("patient")
    p = {"M": "his", "F": "her"}.get(demo["sex"]["raw"], "their") if "sex" in demo else "their"
    add(". " + FILLER[setting].format(p=p, P=p.capitalize()) + " "
        + DISTRACTOR[rule.name].format(p=p, P=p.capitalize()) + "\n")
    bg = [f for f in facts if rule.var(f["var"]).scope in HISTORY_SCOPES and f["anchor"] is None]
    pos_bg = [f for f in bg if f["raw"]]
    neg_bg = [f for f in bg if not f["raw"]]
    if pos_bg:
        add("PMH: ")
        for i, f in enumerate(pos_bg):
            add(", " if i else "")
            add_quote([f], f["text"])
        add(". ")
    if neg_bg:
        add("Otherwise: ")
        for i, f in enumerate(neg_bg):
            add("; " if i else "")
            add_quote([f], f["text"])
        add(".")
    add("\n")
    order = sorted(case["anchors"], key=lambda a: a["time_h"])
    if len(order) > 1 and rng.random() < 0.5:
        order = order[::-1]                                   # interval update written first
    for a in order:
        here = [f for f in facts if f["anchor"] == a["id"] and rule.var(f["var"]).scope in (INDEX, WINDOW)]
        hist = [f for f in facts if f["anchor"] == a["id"] and rule.var(f["var"]).scope in HISTORY_SCOPES]
        if not here and not hist:
            continue
        add(f"{a['label'][0].upper() + a['label'][1:]}: ")
        negs = [f for f in here if rule.var(f["var"]).kind == "bool" and not f["raw"] and f["var"] in NEG_SHORT
                and f["var"] != "confusion"]
        rest = [f for f in here if f not in negs]
        items = 0
        for f in rest:
            add("; " if items else "")
            add_quote([f], phrase_hard(case, rule.var(f["var"]), f))
            items += 1
        for f in hist:
            add("; " if items else "")
            add_quote([f], f["text"])
            items += 1
        if negs:
            add("; " if items else "")
            terms = [NEG_SHORT[f["var"]] for f in negs]
            txt = "denies " + (terms[0] if len(terms) == 1 else ", ".join(terms[:-1]) + " or " + terms[-1])
            add_quote(negs, txt)
        add(".\n")
    und = [f for f in facts if f.get("undated")]
    if und:
        add("Also noted at some point (time not recorded): ")
        for i, f in enumerate(und):
            add("; " if i else "")
            add_quote([f], phrase_hard(case, rule.var(f["var"]), f))
        add(".\n")
    add("Plan discussed with the patient.\n")
    note = "".join(parts)
    for f in facts:
        assert "quote" in f and note[f["order"]:f["order"] + len(f["quote"])] == f["quote"], f
    return note
