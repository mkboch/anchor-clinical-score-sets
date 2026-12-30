"""REVISION R1 tests: Phase A/B scripts on hand-made toy examples with known answers."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts" / "revision"))

import a1_bands as A1          # noqa: E402
import a2_initial as A2        # noqa: E402
import a3_width as A3          # noqa: E402
import a4_scope as A4          # noqa: E402
import a5_onset as A5          # noqa: E402
import a7_external as A7       # noqa: E402
import b1_timeline as B1       # noqa: E402
import common as C             # noqa: E402
import stats_rev as S          # noqa: E402
from anchorcalc.executor import Anchor, Evidence, Obs  # noqa: E402
from anchorcalc.stats import holm  # noqa: E402

F = frozenset
CHA_CASE = {  # toy two-anchor CHA2DS2-VASc case: PAD newly diagnosed at the later anchor
    "rule": "CHA2DS2-VASc", "task": "all", "requested": None, "family": "toy#0", "variant": "full_all",
    "anchors": [{"id": "pres", "time_h": 0.0, "episode": "current", "label": "admission"},
                {"id": "later", "time_h": 60.0, "episode": "current", "label": "day 3"}],
    "facts": [{"var": "age", "raw": 59, "anchor": None, "quote": "59", "order": 1},
              {"var": "sex", "raw": "M", "anchor": None, "quote": "man", "order": 2},
              {"var": "chf", "raw": False, "anchor": None, "quote": "no heart failure", "order": 3, "event_h": None},
              {"var": "hypertension", "raw": True, "anchor": None, "quote": "hypertension", "order": 4, "event_h": None},
              {"var": "diabetes", "raw": False, "anchor": None, "quote": "no diabetes", "order": 5, "event_h": None},
              {"var": "stroke_tia_te", "raw": True, "anchor": None, "quote": "prior stroke", "order": 6, "event_h": None},
              {"var": "vascular_disease", "raw": False, "anchor": "pres", "quote": "no vascular disease", "order": 7, "event_h": None},
              {"var": "vascular_disease", "raw": True, "anchor": "later", "quote": "PAD was diagnosed", "order": 8,
               "event_h": 60.0, "onset": True}],
    "gold": [3, 4], "gold_per_anchor": {"pres": [3], "later": [4]}, "strata": {"timepoint_dependent": True}}


class PhaseAB(unittest.TestCase):
    def test_a1_band_indicators(self):
        # CURB-65 bands {0-1}, {2}, {3-5}
        self.assertEqual(A1.indicators("CURB-65", F({0.0, 1.0}), F({1.0})),
                         {"band_exact": 1, "band_det": 1, "false_band_det": 0})          # set wrong, band right
        self.assertEqual(A1.indicators("CURB-65", F({2.0}), F({1.0, 2.0})),
                         {"band_exact": 0, "band_det": 1, "false_band_det": 1})
        self.assertEqual(A1.indicators("CURB-65", None, F({2.0})), {"band_exact": 0, "band_det": 0, "false_band_det": 0})
        self.assertEqual(A1.case_props("CURB-65", F({0.0, 1.0})), {"gold_band_ambiguous": 0, "set_amb_band_det": 1})
        self.assertEqual(A1.indicators("Wells PE", F({3.0}), F({4.0}))["band_exact"], 0)   # half-units: 1.5 vs 2.0

    def test_a2_timing_class(self):
        base = {"anchors": [{"id": "pres", "time_h": 0.0, "episode": "current"}, {"id": "later", "time_h": 30.0, "episode": "current"},
                            {"id": "prior", "time_h": -900.0, "episode": "prior"}]}
        self.assertEqual(A2.timing_class(dict(base, task="convention", requested=None)), "initial")
        self.assertEqual(A2.timing_class(dict(base, task="requested", requested="pres")), "initial")
        self.assertEqual(A2.timing_class(dict(base, task="requested", requested="later")), "later")
        self.assertEqual(A2.timing_class(dict(base, task="all", requested=None)), "all")

    def test_a3_width(self):
        w = A3.width_stats([(F({1, 2, 3}), F({2})), (F({2}), F({2, 3})), (F({4}), F({4}))], 4)
        self.assertAlmostEqual(w["mean_size"], 5 / 3)
        self.assertAlmostEqual(w["mean_excess"], 2 / 3)
        self.assertAlmostEqual(w["mean_missed"], 1 / 3)
        self.assertEqual(w["collapse_given_amb"], 1.0)
        self.assertEqual(w["invalid_rate"], 0.25)
        self.assertEqual(A3.nearest_rank([1, 1, 3, 9], 0.9), 9)

    def test_a4_scope_tag(self):
        tag, vs = A4.scope_tag(CHA_CASE)
        self.assertEqual(tag, "EVER_BEFORE")
        self.assertEqual(vs, ("vascular_disease",))
        single = dict(CHA_CASE, task="requested", requested="later")
        self.assertEqual(A4.scope_tag(single)[0], "none")

    def test_a5_classify(self):
        A = [Anchor("pres", 0.0), Anchor("later", 60.0)]
        mk = lambda obs: Evidence(A, obs, None, "all")
        self.assertEqual(A5.classify(CHA_CASE, None), A5.CLASSES[4])
        self.assertEqual(A5.classify(CHA_CASE, mk([])), A5.CLASSES[3])
        self.assertEqual(A5.classify(CHA_CASE, mk([Obs("vascular_disease", True, "later", "PAD")])), A5.CLASSES[2])
        self.assertEqual(A5.classify(CHA_CASE, mk([Obs("vascular_disease", True, "later", "PAD", event_h=50.0)])), A5.CLASSES[0])
        self.assertEqual(A5.classify(CHA_CASE, mk([Obs("vascular_disease", True, "later", "PAD", event_h=0.0)])), A5.CLASSES[1])

    def test_stats_paired_and_ratio(self):
        a = [{"family": "f1", "variant": "v", "x": 0}, {"family": "f2", "variant": "v", "x": 0}]
        b = [{"family": "f1", "variant": "v", "x": 1}, {"family": "f2", "variant": "v", "x": 0}]
        r = S.paired(a, b, "x")
        self.assertAlmostEqual(r["diff"], -0.5)
        self.assertEqual(r["discordant_families"], 1)
        self.assertEqual(r["p"], 1.0)                    # one discordant family: exact sign-flip p = 1
        rr = S.ratio_ci([{"family": "f1", "a": 0, "b": 1}, {"family": "f2", "a": 1, "b": 1}], "a", "b", n_boot=200)
        self.assertAlmostEqual(rr["est"], 0.5)

    def test_a7_mcnemar_and_cp(self):
        p, mid = A7.mcnemar_exact(0, 5)
        self.assertAlmostEqual(p, 2 * 0.5 ** 5)
        self.assertAlmostEqual(mid, 2 * (0.5 ** 5 - 0.5 * 0.5 ** 5))
        self.assertEqual(A7.mcnemar_exact(0, 0), (1.0, 1.0))
        lo, hi = A7.clopper_pearson(0, 120)
        self.assertEqual(lo, 0.0)
        self.assertAlmostEqual(hi, 1 - 0.025 ** (1 / 120), places=6)

    def test_a9_global_holm_toy(self):
        adj = holm({"a": 0.01, "b": 0.02, "c": 0.04})
        self.assertAlmostEqual(adj["a"], 0.03)
        self.assertAlmostEqual(adj["b"], 0.04)
        self.assertAlmostEqual(adj["c"], 0.04)

    def test_b1_amendment_ids(self):
        ids = list(B1.amendments())
        self.assertEqual(ids, [f"A{i}" for i in range(1, 30)])

    def test_common_parse_set(self):
        self.assertEqual(C.parse_set("1|2|4"), F({1.0, 2.0, 4.0}))
        self.assertIsNone(C.parse_set("invalid"))
        self.assertEqual(C.parse_set("{2,3}"), F({2.0, 3.0}))


if __name__ == "__main__":
    unittest.main()
