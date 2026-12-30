"""Independent imperative score functions (oracle B).

Written separately from rules.py, from the published criteria, as whole-score
functions over a complete raw-value dict. Used to cross-check oracle A and to
compute gold answers by brute force. Returns points in the rule's integer units.
"""


def curb65(d):
    s = 0
    if d["confusion"]:
        s += 1
    if d["bun"] > 19:              # urea > 7 mmol/L
        s += 1
    if d["resp_rate"] >= 30:
        s += 1
    sbp, dbp = d["bp"]
    if sbp < 90 or dbp <= 60:
        s += 1
    if d["age"] >= 65:
        s += 1
    return s


def perc(d):
    crit = [d["age"] >= 50, d["hr"] >= 100, d["spo2"] < 95, d["leg_swelling"], d["hemoptysis"],
            d["recent_surgery_trauma"], d["prior_vte"], d["hormone_use"]]
    return sum(1 for c in crit if c)


def wells_pe(d):                    # returns 2 x Wells points
    pts = 0.0
    pts += 3.0 if d["dvt_signs"] else 0
    pts += 3.0 if d["pe_most_likely"] else 0
    pts += 1.5 if d["hr"] > 100 else 0
    pts += 1.5 if d["immobilization_surgery"] else 0
    pts += 1.5 if d["prior_vte"] else 0
    pts += 1.0 if d["hemoptysis"] else 0
    pts += 1.0 if d["malignancy"] else 0
    return int(round(pts * 2))


def cha2ds2vasc(d):
    age = d["age"]
    age_pts = 2 if age >= 75 else (1 if 65 <= age <= 74 else 0)
    return (int(d["chf"]) + int(d["hypertension"]) + age_pts + int(d["diabetes"])
            + 2 * int(d["stroke_tia_te"]) + int(d["vascular_disease"]) + (1 if d["sex"] == "F" else 0))


def mcisaac(d):
    s = 0
    s += 1 if d["temp"] > 38.0 else 0
    s += 0 if d["cough"] else 1
    s += 1 if d["tender_nodes"] else 0
    s += 1 if d["tonsillar_exudate"] else 0
    a = d["age"]
    if a < 3:
        raise ValueError("McIsaac score not defined under age 3")
    if 3 <= a <= 14:
        s += 1
    elif a >= 45:
        s -= 1
    return s


def sofa(d):
    pf, vent = d["pf"]
    if vent and pf < 100:
        r = 4
    elif vent and pf < 200:
        r = 3
    elif pf < 300:
        r = 2
    elif pf < 400:
        r = 1
    else:
        r = 0
    p = d["platelets"]
    c = 4 if p < 20 else 3 if p < 50 else 2 if p < 100 else 1 if p < 150 else 0
    b = d["bilirubin"]
    l = 4 if b >= 12 else 3 if b >= 6 else 2 if b >= 2 else 1 if b >= 1.2 else 0
    mp, pressor = d["cardio"]
    cv = {"dopa>15|ne>0.1": 4, "dopa>5|ne<=0.1": 3, "dopa<=5|dobutamine": 2}.get(pressor, 1 if mp < 70 else 0)
    g = d["gcs"]
    n = 0 if g == 15 else 1 if g >= 13 else 2 if g >= 10 else 3 if g >= 6 else 4
    kind, val = d["renal"]                     # creatinine (mg/dL) or 24-h urine output (mL/day)
    if kind == "creatinine":
        k = 4 if val >= 5 else 3 if val >= 3.5 else 2 if val >= 2 else 1 if val >= 1.2 else 0
    else:
        k = 4 if val < 200 else 3 if val < 500 else 0
    return r + c + l + cv + n + k


SCORERS = {"CURB-65": curb65, "PERC": perc, "Wells PE": wells_pe, "CHA2DS2-VASc": cha2ds2vasc,
           "McIsaac (modified Centor)": mcisaac, "SOFA": sofa}
