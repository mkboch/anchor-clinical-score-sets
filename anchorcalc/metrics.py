"""Case-level metrics and family-clustered paired bootstrap."""
from __future__ import annotations
import random
from collections import defaultdict

from .rules import RULES


def case_metrics(rule_name, gold, result):
    g = frozenset(gold)
    rule = RULES[rule_name]
    if result is None or result.status in ("abstain", "invalid"):
        return {"exact": 0, "false_det": 0, "sound": 0, "abstain": 1, "spurious": 0,
                "det_correct": 0, "cat_exact": 0, "cat_false_det": 0, "size": 0}
    p = frozenset(result.scores)
    gc = frozenset(rule.category(s) for s in g)
    pc = frozenset(rule.category(s) for s in p)
    return {
        "exact": int(p == g),
        "false_det": int(len(p) == 1 and p != g),
        "sound": int(g <= p),
        "abstain": 0,
        "spurious": len(p - g),
        "det_correct": int(len(g) == 1 and p == g),
        "cat_exact": int(pc == gc) if rule.bands else None,
        "cat_false_det": int(len(pc) == 1 and pc != gc) if rule.bands else None,
        "size": len(p),
    }


def aggregate(rows, key="exact"):
    vals = [r[key] for r in rows if r[key] is not None]
    return sum(vals) / len(vals) if vals else float("nan")


def paired_bootstrap(rows_a, rows_b, key, cluster, n=2000, seed=0):
    """rows_a/rows_b aligned lists of metric dicts; cluster = list of family ids."""
    by = defaultdict(list)
    for i, c in enumerate(cluster):
        by[c].append(i)
    fams = list(by)
    rng = random.Random(seed)

    def diff(idx):
        a = [rows_a[i][key] for i in idx if rows_a[i][key] is not None]
        b = [rows_b[i][key] for i in idx if rows_b[i][key] is not None]
        return (sum(a) / len(a)) - (sum(b) / len(b)) if a and b else 0.0

    point = diff(range(len(cluster)))
    boots = []
    for _ in range(n):
        idx = [i for f in (rng.choice(fams) for _ in fams) for i in by[f]]
        boots.append(diff(idx))
    boots.sort()
    return point, boots[int(0.025 * n)], boots[int(0.975 * n) - 1]


def _hours_tol(gold_h):
    return max(6.0, 0.10 * abs(gold_h))


def _event_tol(doc_h, event_h):
    return max(24.0, 0.15 * abs(doc_h - event_h))


def extraction_quality(case, ev):
    """Extraction quality against generator gold (synthetic data only).

    Identity: each model timepoint is aligned to a gold timepoint by the evidence
    it holds (one-to-one). Identity alone cannot see a mislabelled episode or a
    wrong time, so every aligned timepoint is also checked independently:
      episode   model 'current'/'prior' equals gold
      timing    |hours - gold hours| <= max(6 h, 10%)
    An observation is strictly attributed only if its timepoint is the aligned
    gold one (or both undated), that timepoint passes episode and timing, and any
    gold event time is reproduced within max(24 h, 15% of its lag) (a model event
    time where gold has none also fails). joint_correct = every gold fact
    recovered with its value and strictly attributed, the requested timepoint
    correct, and no spurious timepoints."""
    from collections import Counter
    from .rules import RULES
    rule = RULES[case["rule"]]
    gold = case["facts"]
    g_anchor = {a["id"]: a for a in case["anchors"]}
    empty = {"ev_recall": 0.0, "ev_precision": None, "tp_identity": None, "tp_episode": None,
             "tp_timing": None, "event_timing": None, "strict_attribution": None, "req_correct": 0,
             "spurious_timepoints": None, "joint_correct": 0,
             "strict_attribution_sem": None, "req_correct_sem": 0, "joint_correct_sem": 0}
    if ev is None:
        return empty

    def same(f, o):
        if f["var"] != o.var:
            return False
        v = rule.var(f["var"])
        a, b = f["raw"], o.raw
        if v.kind in ("bp", "pf", "cardio", "renal"):
            a, b = list(a), list(b)
        return f["var"] == o.var and (f["quote"] in o.quote or o.quote in f["quote"]) and a == b

    cand = {i: [j for j, o in enumerate(ev.obs) if same(f, o)] for i, f in enumerate(gold)}
    users = Counter(j for js in cand.values() for j in js)
    votes = Counter()
    for i, js in cand.items():
        if len(js) == 1 and users[js[0]] == 1 and ev.obs[js[0]].anchor is not None and gold[i]["anchor"]:
            votes[(ev.obs[js[0]].anchor, gold[i]["anchor"])] += 1
    mapping = {}
    for (la, ga), _ in votes.most_common():
        if la not in mapping and ga not in mapping.values():
            mapping[la] = ga
    used, pairs = set(), []
    for i, js in sorted(cand.items(), key=lambda kv: len(kv[1])):
        free = [j for j in js if j not in used]
        if not free:
            continue
        f = gold[i]

        def fits(j):
            a = ev.obs[j].anchor
            if f["anchor"] is None or a is None:
                return a is None and f["anchor"] is None
            return mapping[a] == f["anchor"] if a in mapping else f["anchor"] not in mapping.values()
        best = next((j for j in free if fits(j)), free[0])
        a = ev.obs[best].anchor
        if a is not None and f["anchor"] and a not in mapping and f["anchor"] not in mapping.values():
            mapping[a] = f["anchor"]
        used.add(best)
        pairs.append((f, ev.obs[best]))
    left_m = [a.id for a in ev.anchors if a.id not in mapping]
    left_g = [a for a in g_anchor if a not in mapping.values()]
    if len(left_m) == 1 and len(left_g) == 1:
        mapping[left_m[0]] = left_g[0]

    m_anchor = {a.id: a for a in ev.anchors}
    ep_ok = {la: m_anchor[la].episode == g_anchor[ga]["episode"] for la, ga in mapping.items()}
    tm_ok = {la: abs(m_anchor[la].time_h - g_anchor[ga]["time_h"]) <= _hours_tol(g_anchor[ga]["time_h"])
             for la, ga in mapping.items()}
    cur = [a["time_h"] for a in case["anchors"] if a["episode"] == "current"]
    g_cur0 = min(cur) if cur else 0.0

    # Supplementary (added at Stage 0/pilot, 2026-12-21; NOT a pre-specified gate metric):
    # declared assumption (3) makes an undated history statement equivalent to one documented at
    # the earliest current timepoint. `*_sem` metrics accept exactly that equivalence and nothing
    # else; timed (INDEX/WINDOW) facts are scored as in the strict metric. AS_OF facts (age, sex)
    # are patient constants whose timepoint the executor ignores, so any timepoint is equivalent.
    from .rules import HISTORY_SCOPES, ASOF
    g_cur_a = [a for a in case["anchors"] if a["episode"] == "current"]
    g_pres = min(g_cur_a, key=lambda a: a["time_h"])["id"] if g_cur_a else None
    m_cur = [a for a in ev.anchors if a.episode == "current"]
    m_first = min(m_cur, key=lambda a: a.time_h).id if m_cur else None

    def pres_equiv(aid):
        return (aid is not None and aid == m_first
                and abs(m_anchor[aid].time_h - g_cur0) <= _hours_tol(g_cur0)
                and (aid not in mapping or mapping[aid] == g_pres))

    strict, sem, ev_ok_list = [], [], []
    for f, o in pairs:
        if f["anchor"] is None:
            ok = o.anchor is None
        else:
            ok = o.anchor in mapping and mapping[o.anchor] == f["anchor"] and ep_ok[o.anchor] and tm_ok[o.anchor]
        ok_sem = ok
        if rule.var(f["var"]).scope == ASOF:
            ok_sem = True
        elif rule.var(f["var"]).scope in HISTORY_SCOPES:
            if f["anchor"] is None:
                ok_sem = o.anchor is None or pres_equiv(o.anchor)
            elif f["anchor"] == g_pres and o.anchor is None:
                ok_sem = True
        ge, me = f.get("event_h"), o.event_h
        if ge is not None:
            doc = g_anchor[f["anchor"]]["time_h"] if f["anchor"] else g_cur0
            e_ok = me is not None and abs(me - ge) <= _event_tol(doc, ge)
            ev_ok_list.append(e_ok)
            ok, ok_sem = ok and e_ok, ok_sem and e_ok
        elif me is not None:
            ok = ok_sem = False
            ev_ok_list.append(False)
        strict.append(ok)
        sem.append(ok_sem)
    gold_req = case["requested"]
    if gold_req is None and case.get("task") == "convention":
        cur_a = [a for a in case["anchors"] if a["episode"] == "current"]
        gold_req = min(cur_a, key=lambda a: a["time_h"])["id"] if cur_a else None
    if ev.requested is None:
        # not choosing is right for 'all'; for 'convention' the executor applies the convention itself
        req_ok = gold_req is None or (case.get("task") == "convention")
    else:
        req_ok = (gold_req is not None and ev.requested in mapping and mapping[ev.requested] == gold_req
                  and tm_ok[ev.requested] and ep_ok[ev.requested])
    spurious = len([a for a in ev.anchors if a.id not in mapping])
    # semantics-equivalent: with no documented current timepoint in gold, naming the question's
    # convention timepoint (earliest current, at the gold presentation time) is not an error
    req_sem, spurious_sem = req_ok, spurious
    if g_pres is None and case.get("task") == "convention":
        req_sem = ev.requested is None or pres_equiv(ev.requested)
        spurious_sem = len([a for a in ev.anchors if a.id not in mapping and not pres_equiv(a.id)])
    mean = lambda xs: sum(xs) / len(xs) if xs else None
    joint = int(len(pairs) == len(gold) and all(strict) and bool(req_ok) and spurious == 0)
    joint_sem = int(len(pairs) == len(gold) and all(sem) and bool(req_sem) and spurious_sem == 0)
    return {"ev_recall": len(pairs) / len(gold) if gold else 1.0,
            "ev_precision": len(used) / len(ev.obs) if ev.obs else None,
            "tp_identity": len(mapping) / len(g_anchor) if g_anchor else None,
            "tp_episode": mean(list(ep_ok.values())), "tp_timing": mean(list(tm_ok.values())),
            "event_timing": mean(ev_ok_list), "strict_attribution": mean(strict),
            "req_correct": int(bool(req_ok)), "spurious_timepoints": spurious, "joint_correct": joint,
            "strict_attribution_sem": mean(sem), "req_correct_sem": int(bool(req_sem)),
            "joint_correct_sem": joint_sem}
