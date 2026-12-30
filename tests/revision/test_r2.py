"""REVISION R1 Round 2: toy tests for r2_rows.py, r2_gold.py, r2_figs.py and the deposit reproduction checks."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "revision"))
import r2_rows as R  # noqa: E402
import r2_gold as G  # noqa: E402
import r2_figs as F  # noqa: E402

fs = frozenset


class Rows(unittest.TestCase):
    def test_subset_check(self):
        pairs = [(fs({1}), fs({1}), fs({1})),            # B2 singleton
                 (fs({2}), fs({1, 2}), fs({2})),         # narrowed to exact singleton
                 (fs({1}), fs({1, 2}), fs({1, 2})),      # narrowed to FD singleton
                 (fs({3}), fs({1, 2}), fs({3}))]         # violation
        self.assertEqual(R.subset_check(pairs), {"violations": 1, "b2_singleton": 1,
                                                 "narrowed_singleton_exact": 1, "narrowed_singleton_fd": 1})

    def test_fd_decomposition(self):
        d = R.fd_decomposition([(0, 1, True), (0, 1, False), (0, 1, False), (1, 0, False), (1, 1, False)])
        self.assertEqual((d["net_in"], d["net_out"], d["net_total"]), (1, 1, 2))
        self.assertAlmostEqual(d["share_out"], 0.5)

    def test_singleton_profile(self):
        items = [(fs({1}), 0, fs({2})),          # wrong singleton, determinate gold
                 (fs({1}), 0, fs({1, 2})),       # collapse inside gold
                 (fs({3}), 0, fs({1, 2})),       # singleton outside ambiguous gold
                 (fs({1, 2}), 0, fs({1, 2})),    # multi-score: no FD
                 (None, 1, fs({1})), (None, 0, fs({1}))]
        p = R.singleton_profile(items)
        self.assertEqual((p["singleton"], p["fd"], p["fd_wrong_det"], p["fd_amb_inside"], p["fd_amb_outside"],
                          p["abstain"], p["invalid"]), (3, 3, 1, 1, 1, 1, 1))
        self.assertEqual(R.rare(1, 2760), "1/2,760 (0.036%)")


class Gold(unittest.TestCase):
    def test_gaps(self):
        self.assertEqual(G.gaps([2, 4]), (True, {2, 3, 4}))
        self.assertEqual(G.gaps([2, 3]), (False, {2, 3}))
        self.assertEqual(G.gaps([0, 2], grid={0, 2, 3}), (False, {0, 2}))

    def test_partition(self):
        self.assertEqual(G.partition(fs({3.0}), 3.0), "exact singleton")
        self.assertEqual(G.partition(fs({2.0}), 3.0), "wrong singleton")
        self.assertEqual(G.partition(fs({2.0, 3.0}), 3.0), "multiple incl. label")
        self.assertEqual(G.partition(fs({1.0, 2.0}), 3.0), "multiple excl. label")
        self.assertEqual(G.partition(None, 3.0), "invalid/abstained")

    def test_onset_class(self):
        case = {"anchors": [{"id": "pres", "time_h": 0.0}, {"id": "later", "time_h": 30.0}],
                "facts": [{"var": "x", "raw": False, "anchor": "pres"}]}
        f = {"var": "x", "anchor": "later", "event_h": 30.0, "text": "x was diagnosed", "onset": True}
        self.assertEqual(G.onset_class(case, f), "b diagnosis at an assessment")
        self.assertEqual(G.onset_class(case, dict(f, event_h=20.0)), "a explicit event time")
        self.assertEqual(G.onset_class(case, dict(f, text="x present")), "c status change only")

    def test_wording_patterns(self):
        self.assertTrue(G.TIE.search("PE and pneumonia judged equally likely"))
        self.assertTrue(G.THREE.search("immobilized for 3 days"))
        self.assertFalse(G.THREE.search("five days of immobilization"))


class Figs(unittest.TestCase):
    def test_fig3_values(self):
        rows = [{"split": s, "config": c, "method": m, "stratum": "ALL", "exact": "0.5"}
                for s in ("test", "test_hard") for c in F.C.CONFIGS for m in ("ANCHOR", "B0")]
        rows.append({"split": "test", "config": F.C.CONFIGS[0], "method": "ANCHOR", "stratum": "gold ambiguous", "exact": "0.9"})
        v = F.fig3_values(rows)
        self.assertEqual(v[("test", "ANCHOR")], [0.5] * 5)


class Reproduce(unittest.TestCase):
    def test_table3_constant(self):
        sys.path.insert(0, str(ROOT / "deposit_src" / "reproduce"))
        import reproduce_tables as RT
        self.assertEqual(len(RT.TABLE3), 10)
        self.assertEqual(sum(len(v) for v in RT.TABLE3.values()), 50)


if __name__ == "__main__":
    unittest.main()
