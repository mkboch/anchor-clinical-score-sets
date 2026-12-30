"""Temporal reasoning for EVER_BEFORE, LOOKBACK and ACTIVE_AT inputs (executor side).

Formal model (shared with gold.py, which checks it by grid model enumeration)
---------------------------------------------------------------------------
Events (EVER_BEFORE, LOOKBACK). A world is a set E of event times.
  positive statement, known event time e:   e in E
  positive statement, unknown event time:   some e in E with e in [d - L, d]
  negative statement documented at d:       no e in E with e in [d - L, d]
  closed-episode axiom (default on):        no e in E inside [cur0, cur_end] except the
                                            known event times of positive statements
                                            (v2.2, A1: closed at cur0 - an undocumented event
                                            cannot sit exactly at the episode start)
  value at t:                               exists e in E with e in [t - L, t]
  PRIOR_TO_EPISODE (v2.2, A1):              exists e in E with e < cur0 when t >= cur0,
                                            else e <= t  (L = infinity)
  (L = infinity for EVER_BEFORE.) Undated statements count as documented at cur0.
Status (ACTIVE_AT). A world is a status function s(tau).
  statement (v, d):                         s(d) = v
  closed-episode axiom:                     inside the current episode, s persists from the
                                            latest statement at or before tau
  value at t:                               s(t)
Contradictory statements are resolved as in consistent query answering: the answer
is the union over maximal consistent subsets (repairs). Statements documented after
t never constrain t unless they are about an interval that contains t.
"""
from __future__ import annotations
from dataclasses import dataclass
from itertools import combinations
import math

INF = math.inf


@dataclass(frozen=True)
class Stmt:
    value: bool
    doc: float                 # documentation time (hours)
    event: float | None = None # known event time (EVER/LOOKBACK positives only)
    current: bool = True       # documented in the current episode


# ---------------------------------------------------------------- interval algebra
@dataclass(frozen=True)
class Iv:
    lo: float
    hi: float
    lo_c: bool = True
    hi_c: bool = True

    def empty(self):
        return self.lo > self.hi or (self.lo == self.hi and not (self.lo_c and self.hi_c))


def _inter(a: Iv, b: Iv) -> Iv:
    if a.lo > b.lo or (a.lo == b.lo and not a.lo_c):
        lo, lo_c = a.lo, a.lo_c
    else:
        lo, lo_c = b.lo, b.lo_c
    if a.hi < b.hi or (a.hi == b.hi and not a.hi_c):
        hi, hi_c = a.hi, a.hi_c
    else:
        hi, hi_c = b.hi, b.hi_c
    return Iv(lo, hi, lo_c, hi_c)


def _minus(a: Iv, b: Iv) -> list[Iv]:
    if _inter(a, b).empty():
        return [a]
    out = [Iv(a.lo, b.lo, a.lo_c, not b.lo_c), Iv(b.hi, a.hi, not b.hi_c, a.hi_c)]
    return [x for x in out if not x.empty()]


def _subtract(parts: list[Iv], b: Iv) -> list[Iv]:
    return [y for x in parts for y in _minus(x, b)]


def _hits(parts: list[Iv], w: Iv) -> bool:
    return any(not _inter(p, w).empty() for p in parts)


def _contains(w: Iv, x: float) -> bool:
    return (w.lo < x or (w.lo == x and w.lo_c)) and (x < w.hi or (x == w.hi and w.hi_c))


def _span(d: float, L: float) -> Iv:
    return Iv(-INF if L == INF else d - L, d)


# ---------------------------------------------------------------- events
def _event_values(stmts, t, L, cur0, cur_end, closed, episode_bound=False):
    """Possible truth values at t for one consistent statement set, or None if unsat."""
    negs = [_span(s.doc, L) for s in stmts if not s.value]
    known = [s.event for s in stmts if s.value and s.event is not None]
    exist = [_span(s.doc, L) for s in stmts if s.value and s.event is None]
    if any(_contains(n, e) for n in negs for e in known):
        return None
    free = [Iv(-INF, INF)]
    for n in negs:
        free = _subtract(free, n)
    if closed:
        free = _subtract(free, Iv(cur0, cur_end, True, True))
    pts = [Iv(e, e) for e in known]
    allowed = free + pts
    if any(not _hits(allowed, x) for x in exist):
        return None
    if episode_bound and t >= cur0:
        w = Iv(-INF, cur0, True, False)            # strictly before the current episode
    else:
        w = Iv(t - L if L != INF else -INF, t)
    vals = set()
    if any(_contains(w, e) for e in known) or _hits(free, w):
        vals.add(True)
    if not any(_contains(w, e) for e in known):
        outside = []
        for a in allowed:
            outside += _minus(a, w)
        if all(_hits(outside, x) for x in exist):
            vals.add(False)
    return vals


def _repairs(stmts, check):
    """Union of check() over maximal consistent subsets."""
    n = len(stmts)
    sat_sets, out = [], set()
    for k in range(n, -1, -1):
        for idx in combinations(range(n), k):
            s = set(idx)
            if any(s < m for m in sat_sets):
                continue
            r = check([stmts[i] for i in idx])
            if r is not None:
                sat_sets.append(s)
                out |= r
    return out


def event_values(stmts, t, L, cur0, cur_end, closed=True, episode_bound=False):
    return _repairs(list(stmts), lambda sub: _event_values(sub, t, L, cur0, cur_end, closed, episode_bound))


# ---------------------------------------------------------------- status
def status_values(stmts, t, t_current, cur0, closed=True):
    """ACTIVE_AT: values of s(t). Statements at the same time that disagree are a
    conflict (both repairs survive); statements at other times never conflict."""
    if closed and t_current:
        prior = [s for s in stmts if s.current and cur0 <= s.doc <= t]
        if prior:
            last = max(s.doc for s in prior)
            return {s.value for s in prior if s.doc == last}
        return {False, True}
    here = [s for s in stmts if s.doc == t]
    return {s.value for s in here} or {False, True}
