"""Declarative rule registry (oracle A).

Each variable maps a raw documented value to integer points through an explicit
cut-point table, and declares its *time scope*:

  INDEX       value measured at the scoring timepoint t (e.g. "at presentation")
  WINDOW      worst (max points) over [t, t + window) (SOFA: first 24 h)
  EVER_BEFORE an event at any time <= t (prior VTE, prior stroke, diabetes)
  LOOKBACK    an event within [t - L, t] (surgery/trauma within 4 weeks)
  PRIOR_TO_EPISODE  an event before the current episode began (v2.2, A1): "prior/previous
              DVT or PE" in PERC and Wells. At a current-episode timepoint, an event diagnosed
              during the episode does not count. Operational assumption (no source states it
              explicitly); the EVER_BEFORE reading is kept as a sensitivity registry.
  ACTIVE_AT   a status that holds at t and can start or stop (hormone use, active cancer)
  AS_OF       patient constant at t (age, sex; age drift within an episode is ignored)

Points are integers. Wells PE uses half points, so it is stored in units of 0.5
(scale=2). All rules here are additive, so a score set is the Minkowski sum of
per-variable point sets.

Rule versions and thresholds must be re-audited against the primary papers and
the MedCalc-Bench Verified implementation before any model run (Stage 0).
"""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Callable

INDEX, WINDOW, EVER, LOOKBACK, ACTIVE, ASOF = "INDEX", "WINDOW", "EVER_BEFORE", "LOOKBACK", "ACTIVE_AT", "AS_OF"
PRIOR = "PRIOR_TO_EPISODE"   # v2.2 amendment A1: an event before the current episode began
HISTORY_SCOPES = (EVER, PRIOR, LOOKBACK, ACTIVE)
EVENT_SCOPES = (EVER, PRIOR, LOOKBACK)
DEMO = ASOF                      # backward-compatible alias
WEEK = 168.0


@dataclass(frozen=True)
class Var:
    name: str
    scope: str
    kind: str                      # bool | num | bp | pf | cardio | sex
    points: Callable[[Any], int]   # raw value -> points
    options: tuple[int, ...]       # every point value the variable can take
    reps: tuple[Any, ...]          # one representative raw value per region (for brute force)
    normal: Any                    # raw value used by the "missing = normal" policy
    lookback_h: float = 0.0        # LOOKBACK window length L in hours


@dataclass(frozen=True)
class Rule:
    name: str
    citation: str
    vars: tuple[Var, ...]
    scale: int = 1                 # displayed score = points / scale
    window_h: float = 0.0          # for WINDOW variables
    bands: tuple[tuple[int, int, str], ...] = ()   # inclusive point ranges -> category
    index_label: str = "at presentation"

    def var(self, name: str) -> Var:
        for v in self.vars:
            if v.name == name:
                return v
        raise KeyError(name)

    def category(self, pts: int) -> str | None:
        for lo, hi, lab in self.bands:
            if lo <= pts <= hi:
                return lab
        return None


def _b(name, scope, pts, normal=False, lookback_h=0.0):
    return Var(name, scope, "bool", lambda x, p=pts: p if x else 0,
               tuple(sorted({0, pts})), (False, True), normal, lookback_h)


def _cut(name, scope, table, reps, normal, kind="num"):
    """table: list of (predicate, points) evaluated in order; first match wins."""
    def f(x, t=table):
        for pred, p in t:
            if pred(x):
                return p
        raise ValueError(f"{name}: no region for {x}")
    opts = tuple(sorted({f(r) for r in reps}))
    return Var(name, scope, kind, f, opts, tuple(reps), normal)


# ---------------------------------------------------------------- CURB-65
CURB65 = Rule(
    "CURB-65", "Lim WS et al. Thorax 2003;58:377-382",
    (
        _b("confusion", INDEX, 1),
        _cut("bun", INDEX, [(lambda x: x > 19, 1), (lambda x: True, 0)], (14, 28), 12),
        _cut("resp_rate", INDEX, [(lambda x: x >= 30, 1), (lambda x: True, 0)], (18, 32), 16),
        _cut("bp", INDEX, [(lambda x: x[0] < 90 or x[1] <= 60, 1), (lambda x: True, 0)],
             ((124, 78), (84, 70), (110, 56)), (120, 80), kind="bp"),
        _cut("age", ASOF, [(lambda x: x >= 65, 1), (lambda x: True, 0)], (50, 72), None),
    ),
    bands=((0, 1, "low"), (2, 2, "moderate"), (3, 5, "high")),
)

# ---------------------------------------------------------------- PERC
PERC = Rule(
    "PERC", "Kline JA et al. J Thromb Haemost 2004;2:1247-1255",
    (
        _cut("age", ASOF, [(lambda x: x >= 50, 1), (lambda x: True, 0)], (38, 61), None),
        _cut("hr", INDEX, [(lambda x: x >= 100, 1), (lambda x: True, 0)], (84, 112), 78),
        _cut("spo2", INDEX, [(lambda x: x < 95, 1), (lambda x: True, 0)], (98, 91), 98),
        _b("leg_swelling", INDEX, 1),
        _b("hemoptysis", INDEX, 1),
        _b("recent_surgery_trauma", LOOKBACK, 1, lookback_h=4 * WEEK),
        _b("prior_vte", PRIOR, 1),
        _b("hormone_use", ACTIVE, 1),
    ),
    bands=((0, 0, "PERC negative"), (1, 8, "PERC positive")),
)

# ---------------------------------------------------------------- Wells PE (units of 0.5)
WELLS_PE = Rule(
    "Wells PE", "Wells PS et al. Thromb Haemost 2000;83:416-420",
    (
        _b("dvt_signs", INDEX, 6),
        _b("pe_most_likely", INDEX, 6),
        _cut("hr", INDEX, [(lambda x: x > 100, 3), (lambda x: True, 0)], (88, 116), 78),
        _b("immobilization_surgery", LOOKBACK, 3, lookback_h=4 * WEEK),
        _b("prior_vte", PRIOR, 3),
        _b("hemoptysis", INDEX, 2),
        _b("malignancy", ACTIVE, 2),
    ),
    scale=2,
    bands=((0, 3, "low"), (4, 12, "moderate"), (13, 25, "high")),   # <2, 2-6, >6 points
)

# ---------------------------------------------------------------- CHA2DS2-VASc
CHA2DS2VASC = Rule(
    "CHA2DS2-VASc", "Lip GYH et al. Chest 2010;137:263-272",
    (
        _b("chf", EVER, 1),
        _b("hypertension", EVER, 1),
        _cut("age", ASOF, [(lambda x: x >= 75, 2), (lambda x: x >= 65, 1), (lambda x: True, 0)],
             (55, 70, 81), None),
        _b("diabetes", EVER, 1),
        _b("stroke_tia_te", EVER, 2),
        _b("vascular_disease", EVER, 1),
        Var("sex", ASOF, "sex", lambda x: 1 if x == "F" else 0, (0, 1), ("M", "F"), None),
    ),
)

# ---------------------------------------------------------------- McIsaac (modified Centor)
MCISAAC = Rule(
    "McIsaac (modified Centor)", "McIsaac WJ et al. CMAJ 1998;158:75-83",
    (
        _cut("temp", INDEX, [(lambda x: x > 38.0, 1), (lambda x: True, 0)], (37.2, 38.6), 36.8),
        Var("cough", INDEX, "bool", lambda x: 0 if x else 1, (0, 1), (False, True), True),
        _b("tender_nodes", INDEX, 1),
        _b("tonsillar_exudate", INDEX, 1),
        _cut("age", ASOF, [(lambda x: x >= 45, -1), (lambda x: x >= 15, 0), (lambda x: x >= 3, 1)],
             (9, 30, 52), None),   # age < 3 raises ValueError: no points defined (rule not applicable)
    ),
    bands=((-1, 1, "<=1"), (2, 3, "2-3"), (4, 5, ">=4")),
)

# ---------------------------------------------------------------- SOFA (worst value in 24 h)
_PRESSORS = ("none", "dopa<=5|dobutamine", "dopa>5|ne<=0.1", "dopa>15|ne>0.1")
SOFA = Rule(
    "SOFA", "Vincent JL et al. Intensive Care Med 1996;22:707-710",
    (
        _cut("pf", WINDOW, [
            (lambda x: x[0] < 100 and x[1], 4), (lambda x: x[0] < 200 and x[1], 3),
            (lambda x: x[0] < 300, 2), (lambda x: x[0] < 400, 1), (lambda x: True, 0)],
            ((450, False), (350, False), (250, False), (150, True), (80, True), (150, False)),
            (450, False), kind="pf"),
        _cut("platelets", WINDOW, [(lambda x: x < 20, 4), (lambda x: x < 50, 3), (lambda x: x < 100, 2),
                                   (lambda x: x < 150, 1), (lambda x: True, 0)],
             (210, 120, 70, 35, 12), 210),
        _cut("bilirubin", WINDOW, [(lambda x: x >= 12, 4), (lambda x: x >= 6, 3), (lambda x: x >= 2, 2),
                                   (lambda x: x >= 1.2, 1), (lambda x: True, 0)],
             (0.7, 1.5, 3.4, 8.1, 13.0), 0.7),
        _cut("cardio", WINDOW, [
            (lambda x: x[1] == _PRESSORS[3], 4), (lambda x: x[1] == _PRESSORS[2], 3),
            (lambda x: x[1] == _PRESSORS[1], 2), (lambda x: x[0] < 70, 1), (lambda x: True, 0)],
            ((82, "none"), (64, "none"), (66, _PRESSORS[1]), (61, _PRESSORS[2]), (58, _PRESSORS[3])),
            (82, "none"), kind="cardio"),
        _cut("gcs", WINDOW, [(lambda x: x < 6, 4), (lambda x: x <= 9, 3), (lambda x: x <= 12, 2),
                             (lambda x: x <= 14, 1), (lambda x: True, 0)],
             (15, 14, 11, 7, 4), 15),
        _cut("renal", WINDOW, [
            (lambda x: x[0] == "creatinine" and x[1] >= 5.0, 4), (lambda x: x[0] == "urine_output" and x[1] < 200, 4),
            (lambda x: x[0] == "creatinine" and x[1] >= 3.5, 3), (lambda x: x[0] == "urine_output" and x[1] < 500, 3),
            (lambda x: x[0] == "creatinine" and x[1] >= 2.0, 2), (lambda x: x[0] == "creatinine" and x[1] >= 1.2, 1),
            (lambda x: x[0] in ("creatinine", "urine_output"), 0)],
            (("creatinine", 0.8), ("creatinine", 1.6), ("creatinine", 2.6), ("creatinine", 4.1),
             ("creatinine", 5.6), ("urine_output", 900), ("urine_output", 420), ("urine_output", 150)),
            ("creatinine", 0.8), kind="renal"),
    ),
    window_h=24.0, index_label="in the first 24 hours of ICU admission",
)

RULES: dict[str, Rule] = {r.name: r for r in (CURB65, PERC, WELLS_PE, CHA2DS2VASC, MCISAAC, SOFA)}
PRESSORS = _PRESSORS


def _sofa_medcalc_boundaries(rule):
    """Sensitivity only (external set, E5/E6): reproduce MedCalc-Bench Verified's SOFA boundaries:
    creatinine exactly 5.0 -> 3 points; ventilated P/F in [199, 200) -> 0 points (their gap)."""
    import dataclasses
    renal, pf = rule.var("renal"), rule.var("pf")

    def renal_pts(x, base=renal.points):
        if x[0] == "creatinine" and x[1] == 5.0:
            return 3
        return base(x)

    def pf_pts(x, base=pf.points):
        if x[1] and 199 <= x[0] < 200:
            return 0
        return base(x)
    vars_ = tuple(dataclasses.replace(v, points=renal_pts) if v.name == "renal" else
                  dataclasses.replace(v, points=pf_pts) if v.name == "pf" else v for v in rule.vars)
    return dataclasses.replace(rule, vars=vars_)


def make_registry(prior_vte: str = "episode", sofa_boundaries: str = "mdcalc") -> dict[str, Rule]:
    """prior_vte: 'episode' (primary, A1) or 'ever' (v2.1 reading; sensitivity analysis).
    sofa_boundaries: 'mdcalc' (primary) or 'medcalc' (external sensitivity, E5/E6)."""
    import dataclasses
    out = {}
    for name, rule in RULES.items():
        if prior_vte == "ever" and name in ("PERC", "Wells PE"):
            rule = dataclasses.replace(rule, vars=tuple(
                dataclasses.replace(v, scope=EVER) if v.name == "prior_vte" else v for v in rule.vars))
        if sofa_boundaries == "medcalc" and name == "SOFA":
            rule = _sofa_medcalc_boundaries(rule)
        out[name] = rule
    return out


RULES_EVER = make_registry(prior_vte="ever")             # sensitivity registry for A1
