"""Gold answers by explicit brute force (independent of executor.py / temporal.py).

* Timed inputs: enumerates raw-value worlds and scores them with the imperative
  oracle (imperative.py), never with the declarative point tables.
* EVER_BEFORE / LOOKBACK: enumerates event-time sets on a finite grid that hits every
  region of the timeline, checks each against the axioms in temporal.py's docstring,
  and takes the union over maximal consistent statement subsets (repairs).
* ACTIVE_AT: enumerates status assignments on the grid of relevant times.
Shares only the written semantics, not code.
"""
from __future__ import annotations
from itertools import combinations, product
import math

from .imperative import SCORERS
from .rules import RULES, INDEX, WINDOW, EVER, PRIOR, LOOKBACK, ACTIVE, ASOF

FAR = 1.0e7


def _anchor(case, aid):
    return next((a for a in case["anchors"] if a["id"] == aid), None)


def _bounds(case):
    cur = [a["time_h"] for a in case["anchors"] if a["episode"] == "current"]
    return (min(cur), max(cur)) if cur else (0.0, 0.0)


def _scoring_anchors(case, rule):
    if case.get("requested"):
        return [a for a in case["anchors"] if a["id"] == case["requested"]]
    timed = [v.name for v in rule.vars if v.scope in (INDEX, WINDOW)]
    current = [a for a in case["anchors"] if a["episode"] == "current"]
    if case.get("task") == "convention":           # the score's standard timepoint = earliest current one
        return [min(current, key=lambda a: a["time_h"])] if current else [
            {"id": "__implicit__", "time_h": 0.0, "episode": "current"}]
    if timed:
        hit = {f["anchor"] for f in case["facts"] if f["var"] in timed and f["anchor"]}
    else:
        hit = {f["anchor"] for f in case["facts"] if f["anchor"]}
    chosen = [a for a in current if a["id"] in hit] or current or [{"id": "__implicit__", "time_h": 0.0,
                                                                     "episode": "current"}]
    chosen = sorted(chosen, key=lambda a: a["time_h"])
    if rule.window_h:
        kept = []
        for a in chosen:
            if kept and a["time_h"] < kept[-1]["time_h"] + rule.window_h:
                continue
            kept.append(a)
        chosen = kept
    return chosen


def _statements(case, var):
    cur0, _ = _bounds(case)
    out = []
    for f in case["facts"]:
        if f["var"] != var.name:
            continue
        a = _anchor(case, f["anchor"]) if f["anchor"] else None
        out.append({"v": bool(f["raw"]), "d": a["time_h"] if a else cur0,
                    "e": f.get("event_h") if f["raw"] else None,
                    "cur": a is None or a["episode"] == "current"})
    return out


# ---------------------------------------------------------------- events by model enumeration
def _event_truths(stmts, t, L, cur0, cur_end, closed=True, episode_bound=False):
    lo = (lambda d: -math.inf) if math.isinf(L) else (lambda d: d - L)   # v2.2: true -inf (was -FAR)
    if episode_bound and t >= cur0:
        in_window = lambda e: e < cur0                  # strictly before the current episode
    else:
        in_window = lambda e: lo(t) <= e <= t
    marks = {t, lo(t), cur0, cur_end, -FAR}
    for s in stmts:
        marks |= {s["d"], lo(s["d"])}
        if s["e"] is not None:
            marks.add(s["e"])
    m = sorted(x for x in marks if math.isfinite(x))
    grid = sorted(set(m) | {(a + b) / 2 for a, b in zip(m, m[1:])} | {m[0] - 1, m[-1] + 1})

    def ok(E, sub):
        known = {s["e"] for s in sub if s["v"] and s["e"] is not None}
        if not known <= E:
            return False
        for s in sub:
            span = (lo(s["d"]), s["d"])
            inside = any(span[0] <= e <= span[1] for e in E)
            if s["v"] and s["e"] is None and not inside:
                return False
            if not s["v"] and inside:
                return False
        if closed and any(cur0 <= e <= cur_end and e not in known for e in E):
            return False
        return True

    def truths(sub):
        known = sorted({s["e"] for s in sub if s["v"] and s["e"] is not None})
        k = sum(1 for s in sub if s["v"] and s["e"] is None) + 1
        found = set()
        for r in range(k + 1):
            for extra in combinations(grid, r):
                E = set(known) | set(extra)
                if ok(E, sub):
                    found.add(any(in_window(e) for e in E))
        return found

    return _repair_union(stmts, truths)


def _repair_union(stmts, truths):
    n, maximal, out = len(stmts), [], set()
    for k in range(n, -1, -1):
        for idx in combinations(range(n), k):
            if any(set(idx) <= m for m in maximal):
                continue
            r = truths([stmts[i] for i in idx])
            if r:
                maximal.append(set(idx))
                out |= r
    return out


# ---------------------------------------------------------------- status by enumeration
def _status_truths(stmts, t, t_current, cur0, closed=True):
    def truths(sub):
        times = sorted({s["d"] for s in sub} | {t})
        found = set()
        for vals in product([False, True], repeat=len(times)):
            s_ = dict(zip(times, vals))
            if any(s_[s["d"]] != s["v"] for s in sub):
                continue
            good = True
            if closed:
                for tau in times:
                    is_cur = (tau == t and t_current) or any(s["d"] == tau and s["cur"] for s in sub)
                    if not is_cur or tau < cur0:
                        continue
                    before = [s["d"] for s in sub if s["cur"] and cur0 <= s["d"] <= tau]
                    if before and s_[tau] != s_[max(before)]:
                        good = False
            if good:
                found.add(s_[t])
        return found
    return _repair_union(stmts, truths)


# ---------------------------------------------------------------- per-variable raw candidates
def _raw_candidates(case, rule, var, anchor, assigned, missing, closed=True):
    facts = [f for f in case["facts"] if f["var"] == var.name]
    unknown = list(var.reps) if not (missing == "normal" and var.normal is not None) else [var.normal]
    if var.scope == ASOF:
        return [f["raw"] for f in facts] or list(var.reps)
    if var.scope in (EVER, PRIOR, LOOKBACK, ACTIVE):
        st = _statements(case, var)
        if not st:
            return unknown
        cur0, cur_end = _bounds(case)
        if var.scope == ACTIVE:
            return sorted(_status_truths(st, anchor["time_h"], anchor["episode"] == "current", cur0, closed))
        L = math.inf if var.scope in (EVER, PRIOR) else var.lookback_h
        return sorted(_event_truths(st, anchor["time_h"], L, cur0, cur_end, closed, var.scope == PRIOR))
    mine = [f for f in assigned if f["var"] == var.name]
    if var.scope == INDEX:
        mine += [f for f in facts if f["anchor"] == anchor["id"]]
        return [f["raw"] for f in mine] or unknown
    t0, t1 = anchor["time_h"], anchor["time_h"] + rule.window_h
    for f in facts:
        a = _anchor(case, f["anchor"])
        if a is not None and a["episode"] == "current" and t0 <= a["time_h"] < t1:
            mine.append(f)
    return ("WORST", [f["raw"] for f in mine]) if mine else unknown


def gold_scores(case, missing="unknown", closed=True, registry=None):
    rule = (registry or RULES)[case["rule"]]
    score = SCORERS[rule.name]
    timed = {v.name for v in rule.vars if v.scope in (INDEX, WINDOW)}
    undated = [f for f in case["facts"] if f["anchor"] is None and f["var"] in timed]
    per_anchor = {}
    for a in _scoring_anchors(case, rule):
        found = set()
        for bits in product([0, 1], repeat=len(undated)):
            assigned = [f for f, b in zip(undated, bits) if b]
            cands = {v.name: _raw_candidates(case, rule, v, a, assigned, missing, closed) for v in rule.vars}
            alt_vars = [k for k, c in cands.items() if not isinstance(c, tuple)]
            worst_vars = [k for k, c in cands.items() if isinstance(c, tuple)]
            for combo in product(*(cands[k] for k in alt_vars)):
                base = dict(zip(alt_vars, combo))
                if worst_vars:
                    best = None
                    for wc in product(*(cands[k][1] for k in worst_vars)):
                        d = dict(base)
                        d.update(zip(worst_vars, wc))
                        s = score(d)
                        best = s if best is None else max(best, s)
                    found.add(best)
                else:
                    found.add(score(base))
        per_anchor[a["id"]] = frozenset(found)
    allv = frozenset().union(*per_anchor.values()) if per_anchor else frozenset()
    return allv, per_anchor
