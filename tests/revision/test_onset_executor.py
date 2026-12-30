"""REVISION R1 tests: exploratory ANCHOR-onset executor on hand-made toy evidence with known answers."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

import anchorcalc.executor as ex                                   # noqa: E402
from anchorcalc import temporal                                   # noqa: E402
from anchorcalc.executor import Anchor, Evidence, Obs, execute_anchor  # noqa: E402
from anchorcalc.rules import RULES                                 # noqa: E402
from anchorcalc_revision.onset_executor import execute_anchor_onset  # noqa: E402

CHA = RULES["CHA2DS2-VASc"]
WELLS = RULES["Wells PE"]
A2 = [Anchor("pres", 0.0, "current"), Anchor("later", 60.0, "current")]


def cha_ev(vasc_obs):
    base = [Obs("age", 59, None, "59-year-old"), Obs("sex", "M", None, "man"), Obs("chf", False, None, "no heart failure"),
            Obs("hypertension", True, None, "hypertension"), Obs("diabetes", False, None, "no diabetes"),
            Obs("stroke_tia_te", True, None, "a prior ischemic stroke")]
    return Evidence(A2, base + vasc_obs, None, "all")


class OnsetExecutorTests(unittest.TestCase):
    def test_negative_then_undated_positive_opens_onset(self):
        # no vascular disease at admission; PAD diagnosed on day 3, no event time extracted.
        ev = cha_ev([Obs("vascular_disease", False, "pres", "no vascular disease"),
                     Obs("vascular_disease", True, "later", "peripheral arterial disease was diagnosed")])
        frozen = execute_anchor(CHA, ev)
        onset = execute_anchor_onset(CHA, ev)
        # base score: HTN 1 + stroke 2 = 3; PAD adds 1 at the later anchor only
        self.assertEqual(onset.per_anchor, {"pres": frozenset({3}), "later": frozenset({4})})
        self.assertEqual(onset.scores, frozenset({3, 4}))
        # the frozen closed-episode semantics treat the pair as a contradiction and widen the later anchor
        self.assertEqual(frozen.per_anchor["later"], frozenset({3, 4}))

    def test_known_event_time_unchanged(self):
        ev = cha_ev([Obs("vascular_disease", False, "pres", "no vascular disease"),
                     Obs("vascular_disease", True, "later", "PAD diagnosed", event_h=60.0)])
        self.assertEqual(execute_anchor(CHA, ev).per_anchor, execute_anchor_onset(CHA, ev).per_anchor)

    def test_no_negative_statement_unchanged(self):
        ev = cha_ev([Obs("vascular_disease", True, "later", "PAD diagnosed")])
        self.assertEqual(execute_anchor(CHA, ev).per_anchor, execute_anchor_onset(CHA, ev).per_anchor)

    def test_prior_to_episode_not_counted_after_onset(self):
        # Wells: no prior VTE at presentation; DVT found at the later anchor (no event time).
        base = [Obs("dvt_signs", False, "later", "no DVT signs"), Obs("pe_most_likely", False, "later", "PE not most likely"),
                Obs("hr", 90, "later", "HR 90"), Obs("immobilization_surgery", False, None, "no surgery"),
                Obs("hemoptysis", False, "later", "no hemoptysis"), Obs("malignancy", False, None, "no cancer"),
                Obs("prior_vte", False, "pres", "no prior VTE"), Obs("prior_vte", True, "later", "DVT on ultrasound")]
        ev = Evidence(A2, base, "later", "requested")
        onset = execute_anchor_onset(WELLS, ev)
        self.assertEqual(onset.scores, frozenset({0}))       # in-episode DVT is not 'previous' (A1)
        frozen = execute_anchor(WELLS, ev)
        self.assertIn(0, frozen.scores)

    def test_frozen_reference_restored(self):
        ev = cha_ev([Obs("vascular_disease", False, "pres", "no vascular disease"),
                     Obs("vascular_disease", True, "later", "PAD")])
        execute_anchor_onset(CHA, ev)
        self.assertIs(ex.event_values, temporal.event_values)


if __name__ == "__main__":
    unittest.main()
