"""Supplementary semantics-equivalent attribution (`*_sem`): accepts only declared
assumption (3) (undated history == documented at the earliest current timepoint).
Strict metrics must be unchanged; corruptions must still fail the `_sem` metrics."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "scripts")]
from anchorcalc.generator import generate                 # noqa: E402
from anchorcalc.llm_io import parse_extract               # noqa: E402
from anchorcalc.metrics import extraction_quality         # noqa: E402
from anchorcalc.rules import RULES, HISTORY_SCOPES        # noqa: E402
from run_vllm import mock_answer                          # noqa: E402

CASES = [json.loads(json.dumps(c, default=list)) for c in generate(6, seed=21)
         + generate(3, seed=22, families=("F4",))]   # v2.2: harder renderer too


def q(case, mutate):
    o = json.loads(mock_answer(case, "extract"))
    mutate(o)
    ev, _ = parse_extract(case, json.dumps(o))
    return extraction_quality(case, ev)


def hist(case, var):
    return RULES[case["rule"]].var(var).scope in HISTORY_SCOPES


class Semantic(unittest.TestCase):
    def test_perfect_is_perfect(self):
        for c in CASES:
            m = q(c, lambda o: None)
            self.assertIn(m["strict_attribution_sem"], (1.0, None))
            self.assertEqual((m["req_correct_sem"], m["joint_correct_sem"]), (1, 1))

    def test_undated_history_moved_to_admission_passes_sem_only(self):
        """The gpt-oss/Glimmer smoke pattern: CHA2DS2-VASc with no current section; the model
        creates the question's admission timepoint at hour 0 and attaches undated history to it."""
        cs = [c for c in CASES if c["rule"] == "CHA2DS2-VASc" and c["variant"] == "prior_distractor"]
        self.assertTrue(cs)
        for c in cs:
            def mut(o):
                o["timepoints"].append({"id": "TA", "label": "admission", "episode": "current", "hours": 0})
                o["requested_timepoint"] = "TA"
                for x in o["observations"]:
                    if x["timepoint"] is None and hist(c, x["variable"]):
                        x["timepoint"] = "TA"
            m = q(c, mut)
            self.assertLess(m["strict_attribution"], 1.0)          # strict metric unchanged
            self.assertEqual(m["joint_correct"], 0)
            self.assertEqual(m["strict_attribution_sem"], 1.0)
            self.assertEqual((m["req_correct_sem"], m["joint_correct_sem"]), (1, 1))

    def test_history_moved_to_later_timepoint_fails_sem(self):
        # needs an earlier current timepoint: if 'later' is the only documented current one,
        # undated history IS documented there (executor and gold semantics), so it is not an error
        cs = [c for c in CASES if any(a["id"] == "later" for a in c["anchors"])
              and any(a["id"] == "pres" for a in c["anchors"])
              and any(f["anchor"] is None and hist(c, f["var"]) for f in c["facts"])]
        self.assertTrue(cs)
        for c in cs:
            later = next(f"T{i+1}" for i, a in enumerate(c["anchors"]) if a["id"] == "later")

            def mut(o):
                for x in o["observations"]:
                    if x["timepoint"] is None and hist(c, x["variable"]):
                        x["timepoint"] = later
            m = q(c, mut)
            self.assertLess(m["strict_attribution_sem"], 1.0)
            self.assertEqual(m["joint_correct_sem"], 0)

    def test_prior_relabelled_current_still_fails_sem(self):
        for c in [c for c in CASES if c["variant"] == "prior_distractor"]:
            def mut(o):
                for t in o["timepoints"]:
                    t["episode"] = "current"
            m = q(c, mut)
            if any(f["anchor"] == "prior" for f in c["facts"]):
                self.assertLess(m["strict_attribution_sem"], 1.0)
                self.assertEqual(m["joint_correct_sem"], 0)

    def test_timed_value_undated_gets_no_allowance(self):
        for c in [c for c in CASES if c["variant"] == "undated"]:
            pres = next((f"T{i+1}" for i, a in enumerate(c["anchors"]) if a["id"] == "pres"), None)

            def mut(o):
                for x in o["observations"]:
                    if x["timepoint"] is None and not hist(c, x["variable"]) and \
                            RULES[c["rule"]].var(x["variable"]).scope != "AS_OF":
                        x["timepoint"] = pres
            m = q(c, mut)
            self.assertLess(m["strict_attribution_sem"], 1.0)


if __name__ == "__main__":
    unittest.main()
