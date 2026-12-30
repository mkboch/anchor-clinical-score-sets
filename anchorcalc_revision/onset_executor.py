"""REVISION R1 — ANCHOR-onset: an EXPLORATORY, post hoc executor variant (designed after seeing the
in-episode-onset subgroup result). It never replaces the frozen executor; anchorcalc/ is not modified.

Single semantic change (results/revision/DEFINITIONS.md, A5), for event-scope variables only
(EVER_BEFORE, PRIOR_TO_EPISODE, LOOKBACK):

  A positive statement documented at a current-episode time d WITHOUT an event time, for a variable
  that also has a documented NEGATIVE statement at an earlier time d_neg < d, is no longer a
  contradiction under the closed-episode axiom. An onset interval (d_last_neg, d] is opened in which
  the event may lie, notwithstanding the closed-episode axiom (d_last_neg = latest such negative
  before d). Negative statements still exclude their own spans, known event times and repairs are
  unchanged, and ACTIVE_AT status variables are unchanged. Absent documentation (no negative
  statement) does not trigger the change.

Implementation: execute_anchor_onset() runs the frozen anchorcalc.executor.execute_anchor with the
executor module's reference to temporal.event_values temporarily replaced by onset_event_values()
(restored in a finally block). The frozen temporal.event_values itself is never modified.
"""
from __future__ import annotations

from contextlib import contextmanager

import anchorcalc.executor as _ex
from anchorcalc import temporal as _t
from anchorcalc.temporal import Iv, INF, _contains, _hits, _minus, _span, _subtract, _repairs


def _onset_intervals(stmts, cur0, L):
    """(d_last_neg, d] for every positive, current-episode statement without event time that has an
    earlier negative statement; negative spans are removed from the interval."""
    negs = [s for s in stmts if not s.value]
    parts = []
    for s in stmts:
        if not (s.value and s.event is None and s.current and s.doc >= cur0):
            continue
        earlier = [n.doc for n in negs if n.doc < s.doc]
        if not earlier:
            continue
        iv = [Iv(max(earlier), s.doc, False, True)]
        for n in negs:
            iv = _subtract(iv, _span(n.doc, L))
        parts += iv
    return parts


def _event_values_onset(stmts, t, L, cur0, cur_end, closed, episode_bound=False):
    """Frozen temporal._event_values with onset intervals added to the region where events may lie."""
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
    free = free + _onset_intervals(stmts, cur0, L)          # the only change
    pts = [Iv(e, e) for e in known]
    allowed = free + pts
    if any(not _hits(allowed, x) for x in exist):
        return None
    if episode_bound and t >= cur0:
        w = Iv(-INF, cur0, True, False)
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


def onset_event_values(stmts, t, L, cur0, cur_end, closed=True, episode_bound=False):
    return _repairs(list(stmts), lambda sub: _event_values_onset(sub, t, L, cur0, cur_end, closed, episode_bound))


@contextmanager
def _onset_semantics():
    saved = _ex.event_values
    _ex.event_values = onset_event_values
    try:
        yield
    finally:
        _ex.event_values = saved


def execute_anchor_onset(rule, ev, missing="unknown", closed=True):
    with _onset_semantics():
        return _ex.execute_anchor(rule, ev, missing, closed)


assert _t.event_values is not onset_event_values
