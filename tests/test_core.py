import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from anchorcalc.rules import RULES, INDEX, WINDOW                         # noqa: E402
from anchorcalc.imperative import SCORERS                                  # noqa: E402
from anchorcalc.generator import generate, sample, to_evidence, true_value # noqa: E402
from anchorcalc.gold import gold_scores                                    # noqa: E402
from anchorcalc.executor import (execute_anchor, execute_marginal, Evidence,  # noqa: E402
                                 Anchor, Obs)

CASES = generate(n_families=25, seed=7)


class DualOracle(unittest.TestCase):
    def test_tables_match_imperative_random(self):
        rng = random.Random(1)
        for rule in RULES.values():
            for _ in range(5000):
                d = {v.name: sample(v, rng, rule.name) for v in rule.vars}
                self.assertEqual(sum(v.points(d[v.name]) for v in rule.vars), SCORERS[rule.name](d),
                                 (rule.name, d))

    def test_tables_match_imperative_on_region_representatives(self):
        from itertools import product
        for rule in RULES.values():
            for combo in product(*(v.reps for v in rule.vars)):
                d = {v.name: x for v, x in zip(rule.vars, combo)}
                self.assertEqual(sum(v.points(d[v.name]) for v in rule.vars), SCORERS[rule.name](d))

    def test_sofa_urine_output_and_mcisaac_scope(self):
        sofa = RULES["SOFA"].var("renal")
        self.assertEqual(sofa.points(("urine_output", 450)), 3)
        self.assertEqual(sofa.points(("urine_output", 199)), 4)
        self.assertEqual(sofa.points(("urine_output", 500)), 0)
        self.assertEqual(sofa.points(("creatinine", 3.5)), 3)
        with self.assertRaises(ValueError):
            RULES["McIsaac (modified Centor)"].var("age").points(2)

    def test_published_boundaries(self):
        c = RULES["CURB-65"]
        self.assertEqual(c.var("resp_rate").points(30), 1)
        self.assertEqual(c.var("bp").points((90, 60)), 1)      # DBP <= 60
        self.assertEqual(c.var("bp").points((90, 61)), 0)
        self.assertEqual(RULES["PERC"].var("hr").points(100), 1)   # >= 100
        self.assertEqual(RULES["Wells PE"].var("hr").points(100), 0)  # > 100
        self.assertEqual(RULES["McIsaac (modified Centor)"].var("temp").points(38.0), 0)
        self.assertEqual(RULES["CHA2DS2-VASc"].var("age").points(75), 2)


class ExactSemantics(unittest.TestCase):
    def test_anchor_equals_bruteforce_gold(self):
        for c in CASES:
            r = execute_anchor(RULES[c["rule"]], to_evidence(c))
            self.assertEqual(sorted(r.scores), c["gold"], (c["rule"], c["variant"], c["note"]))
            self.assertEqual({k: sorted(v) for k, v in r.per_anchor.items()}, c["gold_per_anchor"])

    def test_missing_normal_policy_matches(self):
        for c in CASES[:400]:
            r = execute_anchor(RULES[c["rule"]], to_evidence(c), missing="normal")
            self.assertEqual(r.scores, gold_scores(c, missing="normal")[0])

    def test_truth_contained(self):
        """The true score at each scoring timepoint lies in that timepoint's gold set
        (worst-in-window rules excluded: their truth spans several timepoints)."""
        for c in CASES:
            rule = RULES[c["rule"]]
            if rule.window_h:
                continue
            times = {a["id"]: a["time_h"] for a in c["anchors"]}
            for aid, allowed in c["gold_per_anchor"].items():
                a2, t2 = (aid, times[aid]) if aid in times else ("pres", 0.0)   # implicit anchor = presentation
                d = {v.name: true_value(rule, v, c["truth"], a2, t2) for v in rule.vars}
                self.assertIn(SCORERS[rule.name](d), allowed, (c["variant"], aid, c["note"]))

    def test_views_share_one_truth(self):
        from collections import defaultdict
        import json
        fam = defaultdict(set)
        for c in CASES:
            fam[c["family"]].add(json.dumps(c["truth"], sort_keys=True))
        self.assertTrue(all(len(v) == 1 for v in fam.values()))

    def test_marginal_is_superset(self):
        for c in CASES:
            rule, ev = RULES[c["rule"]], to_evidence(c)
            self.assertLessEqual(execute_anchor(rule, ev).scores, execute_marginal(rule, ev).scores)

    def test_witness_replays(self):
        from anchorcalc.executor import replay_witnesses
        for c in CASES:
            rule, ev = RULES[c["rule"]], to_evidence(c)
            self.assertEqual(replay_witnesses(rule, ev, execute_anchor(rule, ev)), [], c["note"])

    def test_open_episode_matches_gold(self):
        for c in CASES[::3]:
            r = execute_anchor(RULES[c["rule"]], to_evidence(c), closed=False)
            self.assertEqual(r.scores, gold_scores(c, closed=False)[0], c["note"])

    def test_convention_task_scores_earliest_current_timepoint(self):
        for c in [c for c in CASES if c["task"] == "convention"]:
            self.assertLessEqual(len(c["gold_per_anchor"]), 1)
            cur = [a for a in c["anchors"] if a["episode"] == "current"]
            want = min(cur, key=lambda a: a["time_h"])["id"] if cur else "__implicit__"
            self.assertEqual(list(c["gold_per_anchor"]), [want])

    def test_rendered_dates_match_offsets(self):
        import datetime as dt
        from anchorcalc.generator import BASE_TIME
        base = dt.datetime.strptime(BASE_TIME, "%Y-%m-%d %H:%M")
        for c in [c for c in CASES if c["render_family"] == "F3"]:
            for a in c["anchors"]:
                d = (base + dt.timedelta(hours=a["time_h"])).strftime("%Y-%m-%d %H:%M")
                if any(f["anchor"] == a["id"] for f in c["facts"]):
                    self.assertIn(d, c["note"])

    def test_lookback_point_baseline_uses_criterion(self):
        from anchorcalc.executor import execute_point
        rule = RULES["PERC"]
        ev = Evidence([Anchor("a", 0.0)], [Obs("age", 30, None),
                                           Obs("recent_surgery_trauma", True, "a", "q", 0, -6 * 168.0)])
        r = execute_point(rule, ev, "first", "normal")
        self.assertEqual(r.scores, frozenset({0}))          # surgery 6 weeks ago does not meet the 4-week criterion

    def test_stress_families_expose_coupling(self):
        for c in [c for c in generate(4, seed=9, stress=True) if c["variant"] == "full_all"]:
            rule, ev = RULES[c["rule"]], to_evidence(c)
            self.assertTrue(execute_marginal(rule, ev).scores - execute_anchor(rule, ev).scores)

    def test_unknown_is_not_normal(self):
        rule = RULES["CURB-65"]
        ev = Evidence([Anchor("a", 0.0)], [Obs("age", 70, None), Obs("confusion", False, "a")])
        self.assertEqual(execute_anchor(rule, ev).scores, frozenset({1, 2, 3, 4}))
        self.assertEqual(execute_anchor(rule, ev, missing="normal").scores, frozenset({1}))

    def test_requested_missing_anchor_is_invalid(self):
        rule = RULES["CURB-65"]
        ev = Evidence([Anchor("a", 0.0)], [Obs("age", 70, None)], requested="zzz")
        self.assertEqual(execute_anchor(rule, ev).status, "invalid")


if __name__ == "__main__":
    unittest.main(verbosity=2)
