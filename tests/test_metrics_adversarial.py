"""Adversarial regression tests: corrupted temporal extractions must lower the
strict temporal metrics, while harmless relabelling must not."""
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "scripts")]
from anchorcalc.generator import generate                 # noqa: E402
from anchorcalc.llm_io import parse_extract               # noqa: E402
from anchorcalc.metrics import extraction_quality         # noqa: E402
from run_vllm import mock_answer                          # noqa: E402

CASES = [json.loads(json.dumps(c, default=list)) for c in generate(6, seed=21)
         + generate(3, seed=22, families=("F4",))]   # v2.2: harder renderer too


def q(case, mutate):
    o = json.loads(mock_answer(case, "extract"))
    mutate(o)
    ev, _ = parse_extract(case, json.dumps(o))
    return extraction_quality(case, ev)


class Adversarial(unittest.TestCase):
    def test_perfect_is_perfect(self):
        for c in CASES:
            m = q(c, lambda o: None)
            self.assertEqual((m["ev_recall"], m["joint_correct"]), (1.0, 1), c["note"])
            self.assertIn(m["strict_attribution"], (1.0, None))

    def test_prior_relabelled_current_fails(self):
        cs = [c for c in CASES if c["variant"] == "prior_distractor"]
        self.assertTrue(cs)
        for c in cs:
            def mut(o):
                for t in o["timepoints"]:
                    t["episode"] = "current"
            m = q(c, mut)
            self.assertLess(m["tp_episode"], 1.0)
            self.assertLess(m["strict_attribution"], 1.0)
            self.assertEqual(m["joint_correct"], 0)

    def test_event_timing_corruption_fails(self):
        cs = [c for c in CASES if any(f.get("event_h") is not None for f in c["facts"])]
        self.assertTrue(cs)
        for c in cs:
            def mut(o):
                for ob in o["observations"]:
                    if ob.get("event_hours_before_timepoint") is not None:
                        ob["event_hours_before_timepoint"] += 3 * 168
            m = q(c, mut)
            self.assertLess(m["event_timing"], 1.0)
            self.assertEqual(m["joint_correct"], 0)

    def test_wrong_hours_fail(self):
        cs = [c for c in CASES if len(c["anchors"]) >= 2]
        for c in cs:
            def mut(o):
                for t in o["timepoints"]:
                    t["hours"] = t["hours"] + 200
            m = q(c, mut)
            self.assertLess(m["tp_timing"], 1.0)
            self.assertEqual(m["joint_correct"], 0)

    def test_swapped_values_between_timepoints_fail(self):
        cs = [c for c in CASES if c["variant"] in ("full_all", "full_conv") and c["rule"] != "CHA2DS2-VASc"]
        for c in cs:
            def mut(o):
                ids = [t["id"] for t in o["timepoints"]]
                hours = [t["hours"] for t in o["timepoints"]]
                for t, h in zip(o["timepoints"], reversed(hours)):
                    t["hours"] = h                       # time labels swapped, contents kept
            m = q(c, mut)
            self.assertEqual(m["joint_correct"], 0, c["note"])

    def test_harmless_id_relabel_passes(self):
        for c in CASES:
            def mut(o):
                ren = {t["id"]: "X" + t["id"] for t in o["timepoints"]}
                for t in o["timepoints"]:
                    t["id"] = ren[t["id"]]
                for ob in o["observations"]:
                    if ob["timepoint"]:
                        ob["timepoint"] = ren[ob["timepoint"]]
                if o["requested_timepoint"]:
                    o["requested_timepoint"] = ren[o["requested_timepoint"]]
            self.assertEqual(q(c, mut)["joint_correct"], 1, c["note"])

    def test_wrong_requested_timepoint_fails(self):
        for c in [c for c in CASES if c["task"] == "requested" and len(c["anchors"]) >= 2]:
            def mut(o):
                other = [t["id"] for t in o["timepoints"] if t["id"] != o["requested_timepoint"]]
                o["requested_timepoint"] = other[0]
            self.assertEqual(q(c, mut)["req_correct"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
