"""Anchor-coherent exact execution (proposed) and matched baselines.

Evidence model
--------------
Anchor  a documented timepoint: id, time in hours, episode ("current" | "prior").
Obs     one documented value: variable, raw value, anchor id (or None = time not stated),
        exact quote, text order.

Semantics (proposed, ANCHOR)
----------------------------
A *world* fixes (i) the scoring anchor a among admissible current-episode anchors
(or the requested one), (ii) for each undated INDEX/WINDOW observation whether it
belongs to a's scope, and (iii) one alternative for every variable with conflicting
evidence in that scope. Undocumented variables range over their full point domain
(unknown is not normal). The output is the exact set of scores over all worlds,
with one witness world per score and the per-anchor score table.

Every rule here is additive, so within a fixed (a, assignment) the variables are
independent and the score set is an exact Minkowski sum.
"""
from __future__ import annotations
from dataclasses import dataclass, field
from itertools import product
from typing import Any, Iterable, Optional

from .rules import Rule, INDEX, WINDOW, EVER, PRIOR, LOOKBACK, ACTIVE, ASOF, HISTORY_SCOPES
from .temporal import Stmt, event_values, status_values, INF

MAX_UNDATED = 10

# v2.2 A9 (finding E2): missing-value profiles. 'normal' = registry defaults; 'medcalc' = MedCalc-Bench
# Verified's defaults (external benchmark only): an unstated cough counts as absent (+1 in McIsaac).
MISSING_OVERRIDES = {"medcalc": {("McIsaac (modified Centor)", "cough"): False}}


def default_value(rule_name, var, missing):
    """Value assumed for an undocumented input, or None when it stays unknown."""
    if missing not in ("normal", "medcalc") or var.normal is None:
        return None
    return MISSING_OVERRIDES.get(missing, {}).get((rule_name, var.name), var.normal)


@dataclass(frozen=True)
class Anchor:
    id: str
    time_h: float
    episode: str = "current"       # current | prior
    label: str = ""


@dataclass(frozen=True)
class Obs:
    var: str
    raw: Any
    anchor: Optional[str]
    quote: str = ""
    order: int = 0
    event_h: Optional[float] = None    # known event time for EVER_BEFORE / LOOKBACK positives


@dataclass
class Evidence:
    anchors: list[Anchor]
    obs: list[Obs]
    requested: Optional[str] = None
    task: str = "all"          # requested | convention | all  (convention = earliest current timepoint)


@dataclass
class Result:
    status: str                                   # determinate | ambiguous | abstain | invalid
    scores: frozenset = frozenset()
    per_anchor: dict = field(default_factory=dict)
    witnesses: dict = field(default_factory=dict)
    note: str = ""

    def categories(self, rule: Rule):
        return frozenset(rule.category(s) for s in self.scores)


def _status(scores) -> str:
    return "determinate" if len(scores) == 1 else ("ambiguous" if scores else "invalid")


def minkowski(option_sets):
    """Exact sum set with one witness per reachable sum. Options are ints or
    (points, evidence) pairs; a witness maps each variable to {points, evidence}."""
    reach = {0: {}}
    for name, opts in option_sets:
        nxt = {}
        for s, w in reach.items():
            for o in opts:
                p, prov = (o if isinstance(o, tuple) else (o, None))
                if s + p not in nxt:
                    w2 = dict(w)
                    w2[name] = {"points": p, "evidence": prov}
                    nxt[s + p] = w2
        reach = nxt
    return reach


# ------------------------------------------------------------------ helpers
def _anchor_map(ev: Evidence):
    return {a.id: a for a in ev.anchors}


def _admissible(rule: Rule, ev: Evidence):
    amap = _anchor_map(ev)
    if ev.requested is not None:
        return [amap[ev.requested]] if ev.requested in amap else None
    cur = [a for a in ev.anchors if a.episode == "current"]
    if ev.task == "convention":
        return [min(cur, key=lambda a: a.time_h)] if cur else [Anchor("__implicit__", 0.0)]
    timed_vars = {v.name for v in rule.vars if v.scope in (INDEX, WINDOW)}
    used = {o.anchor for o in ev.obs if o.anchor is not None}
    if timed_vars:
        used = {o.anchor for o in ev.obs if o.anchor is not None and o.var in timed_vars}
    cand = sorted([a for a in cur if a.id in used], key=lambda a: a.time_h)
    if not cand:
        cand = sorted(cur, key=lambda a: a.time_h) or [Anchor("__implicit__", 0.0)]
    if rule.window_h > 0:      # scoring windows start at anchors not inside an earlier window
        starts = []
        for a in cand:
            if not starts or a.time_h >= starts[-1].time_h + rule.window_h:
                starts.append(a)
        cand = starts
    return cand


def _episode_bounds(ev):
    cur = [a.time_h for a in ev.anchors if a.episode == "current"]
    return (min(cur), max(cur)) if cur else (0.0, 0.0)


def _temporal_options(var, obs, anchor, ev, missing, closed=True, rule_name=""):
    """Returns {points: evidence}; evidence = quotes of every statement considered."""
    amap = _anchor_map(ev)
    cur0, cur_end = _episode_bounds(ev)
    stmts = []
    for o in obs:
        a = amap.get(o.anchor)
        doc = a.time_h if a else cur0                    # undated -> documented at presentation
        stmts.append(Stmt(bool(o.raw), doc, o.event_h if o.raw else None, a is None or a.episode == "current"))
    cited = tuple(o.quote for o in obs) or ("<undocumented>",)
    if not stmts and default_value(rule_name, var, missing) is not None:
        return {var.points(default_value(rule_name, var, missing)): ("<undocumented: assumed normal>",)}
    t = anchor.time_h
    if var.scope == ACTIVE:
        vals = status_values(stmts, t, anchor.episode == "current", cur0, closed)
    else:
        L = INF if var.scope in (EVER, PRIOR) else var.lookback_h
        vals = event_values(stmts, t, L, cur0, cur_end, closed, episode_bound=var.scope == PRIOR)
    return {var.points(v): cited for v in vals}


def _options_for(rule, var, anchor, ev, assigned, missing, closed=True):
    """{points: evidence quotes} for one variable at one scoring anchor."""
    amap = _anchor_map(ev)
    mine = [o for o in ev.obs if o.var == var.name]
    undoc = ("<undocumented>",)
    if var.scope == ASOF:
        out = {}
        for o in mine:
            out.setdefault(var.points(o.raw), (o.quote,))
        return out or {p: undoc for p in var.options}
    if var.scope in HISTORY_SCOPES:
        return _temporal_options(var, mine, anchor, ev, missing, closed, rule.name)
    extra = [o for o in assigned if o.var == var.name]
    if var.scope == INDEX:
        here = [o for o in mine if o.anchor == anchor.id] + extra
        if here:
            out = {}
            for o in here:
                out.setdefault(var.points(o.raw), (o.quote,))
            return out
    else:  # WINDOW: worst value in [t, t + W)
        lo, hi = anchor.time_h, anchor.time_h + rule.window_h
        here = [o for o in mine if o.anchor in amap and amap[o.anchor].episode == "current"
                and lo <= amap[o.anchor].time_h < hi] + extra
        if here:
            worst = max(here, key=lambda o: var.points(o.raw))
            return {var.points(worst.raw): tuple(o.quote for o in here)}
    if default_value(rule.name, var, missing) is not None:
        return {var.points(default_value(rule.name, var, missing)): ("<undocumented: assumed normal>",)}
    return {p: undoc for p in var.options}


def _var_options(rule, var, ev, anchor, undated, missing, closed=True):
    """Union over every in/out assignment of this variable's undated observations.
    Assignments of different variables are independent within one scoring anchor,
    so per-variable unions combined by Minkowski sum are exact."""
    mine = [o for o in undated if o.var == var.name]
    if len(mine) > MAX_UNDATED:
        raise ValueError("too many undated observations for exact enumeration")
    opts = {}
    for mask in product((False, True), repeat=len(mine)):
        for p, prov in _options_for(rule, var, anchor, ev, [o for o, m in zip(mine, mask) if m],
                                    missing, closed).items():
            opts.setdefault(p, prov)
    return opts


def _undated(rule, ev):
    timed = {v.name for v in rule.vars if v.scope in (INDEX, WINDOW)}
    return [o for o in ev.obs if o.anchor is None and o.var in timed]


def _anchor_worlds(rule, ev, anchor, missing, closed=True):
    """Exact score set (with witnesses) for one scoring anchor."""
    und = _undated(rule, ev)
    return minkowski([(v.name, sorted(_var_options(rule, v, ev, anchor, und, missing, closed).items()))
                      for v in rule.vars])


# ------------------------------------------------------------------ proposed
def execute_anchor(rule: Rule, ev: Evidence, missing: str = "unknown", closed: bool = True) -> Result:
    adm = _admissible(rule, ev)
    if adm is None:
        return Result("invalid", note="requested anchor not in evidence")
    per, wit = {}, {}
    for a in adm:
        worlds = _anchor_worlds(rule, ev, a, missing, closed)
        per[a.id] = frozenset(worlds)
        for s, w in worlds.items():
            wit.setdefault(s, (a.id, w))
    scores = frozenset().union(*per.values())
    return Result(_status(scores), scores, per, wit)


# ------------------------------------------------------------------ baselines
def execute_marginal(rule: Rule, ev: Evidence, missing: str = "unknown") -> Result:
    """B2: ideal marginal relaxation. Same admissible anchors and per-variable
    option sets as ANCHOR, but the per-variable sets are unioned over anchors and
    combined independently (drops the same-timepoint coupling only)."""
    adm = _admissible(rule, ev)
    if adm is None:
        return Result("invalid", note="requested anchor not in evidence")
    und = _undated(rule, ev)
    union = {v.name: set() for v in rule.vars}
    for a in adm:
        for v in rule.vars:
            union[v.name] |= set(_var_options(rule, v, ev, a, und, missing))
    reach = minkowski([(k, sorted(s)) for k, s in union.items()])
    scores = frozenset(reach)
    return Result(_status(scores), scores, {}, {s: ("marginal", w) for s, w in reach.items()})


def execute_pooled(rule: Rule, ev: Evidence) -> Result:
    """B2-naive: every documented value anywhere in the note is a candidate
    (no episode or timepoint awareness); unknown only if never documented."""
    sets = []
    for v in rule.vars:
        vals = {v.points(o.raw) for o in ev.obs if o.var == v.name}
        sets.append((v.name, sorted(vals or set(v.options))))
    reach = minkowski(sets)
    return Result(_status(frozenset(reach)), frozenset(reach))


def _pick(rule, ev, policy, scope_filter=None):
    chosen = {}
    for v in rule.vars:
        cands = [o for o in ev.obs if o.var == v.name and (scope_filter is None or scope_filter(o))]
        if cands:
            cands.sort(key=lambda o: o.order)
            chosen[v.name] = cands[0] if policy == "first" else cands[-1]
    return chosen


def _point_value(rule, var, o, amap, cur0):
    """Criterion value of one chosen mention. A LOOKBACK event with known timing is
    judged against the timepoint where it was documented (event occurrence is not
    the criterion)."""
    if var.scope == LOOKBACK and o.raw and o.event_h is not None:
        doc = amap[o.anchor].time_h if o.anchor in amap else cur0
        return var.points(doc - var.lookback_h <= o.event_h <= doc)
    return var.points(o.raw)


def execute_point(rule: Rule, ev: Evidence, policy: str = "first", missing: str = "normal") -> Result:
    """B1/B3: one value per variable (first/last mention), then a calculator.
    missing='normal' is the MedCalc-Bench convention (B1); 'unknown' gives
    calc-bounds-style bounds over undocumented inputs (B3)."""
    chosen = _pick(rule, ev, policy)
    amap, (cur0, _) = _anchor_map(ev), _episode_bounds(ev)
    sets = []
    for v in rule.vars:
        if v.name in chosen:
            sets.append((v.name, [_point_value(rule, v, chosen[v.name], amap, cur0)]))
        elif default_value(rule.name, v, missing) is not None:
            sets.append((v.name, [v.points(default_value(rule.name, v, missing))]))
        else:
            sets.append((v.name, sorted(v.options)))
    reach = minkowski(sets)
    return Result(_status(frozenset(reach)), frozenset(reach))


def execute_abstain_on_conflict(rule: Rule, ev: Evidence) -> Result:
    """B4 (MedCalc-Enforce-style guard): restrict timed inputs to the requested (or
    convention) timepoint when there is one; abstain whenever a timed variable has
    conflicting candidates in scope, including undated ones; otherwise bounds."""
    amap = _anchor_map(ev)
    timed = {v.name for v in rule.vars if v.scope in (INDEX, WINDOW)}
    target = ev.requested
    if target is None and ev.task == "convention":
        cur = [a for a in ev.anchors if a.episode == "current"]
        target = min(cur, key=lambda a: a.time_h).id if cur else None
    if target is not None:
        ok = lambda o: o.var not in timed or o.anchor in (target, None)
    else:
        ok = lambda o: o.var not in timed or o.anchor is None or (
            o.anchor in amap and amap[o.anchor].episode == "current")
    scoped = [o for o in ev.obs if ok(o)]
    for v in rule.vars:
        if v.scope in (INDEX, WINDOW):
            pts = {v.points(o.raw) for o in scoped if o.var == v.name}
            if len(pts) > 1:
                return Result("abstain", note=f"conflict on {v.name}")
    return execute_point(rule, Evidence(ev.anchors, scoped, ev.requested, ev.task), "first", "unknown")


def replay_witnesses(rule: Rule, ev: Evidence, result: Result) -> list[str]:
    """Check every witness: points sum to its score, each variable's points are a
    value its option set allows, and every cited quote is an observation of that
    variable (or an explicit undocumented marker). Returns a list of problems."""
    problems = []
    quotes = {(o.var, o.quote) for o in ev.obs}
    for score, (aid, w) in result.witnesses.items():
        if sum(x["points"] for x in w.values()) != score:
            problems.append(f"{score}: points do not sum")
        for var, x in w.items():
            if x["points"] not in rule.var(var).options:
                problems.append(f"{score}/{var}: points outside domain")
            for q in x["evidence"] or ():
                if not q.startswith("<undocumented") and (var, q) not in quotes:
                    problems.append(f"{score}/{var}: cited quote not in evidence")
    return problems


EXECUTORS = {
    "ANCHOR": lambda r, e: execute_anchor(r, e),
    "B2-marginal": lambda r, e: execute_marginal(r, e),
    "B2-pooled": execute_pooled,
    "B1-first-normal": lambda r, e: execute_point(r, e, "first", "normal"),
    "B1-last-normal": lambda r, e: execute_point(r, e, "last", "normal"),
    "B3-first-bounds": lambda r, e: execute_point(r, e, "first", "unknown"),
    "B4-abstain": execute_abstain_on_conflict,
}
