"""Stage 0 (2026-12-21): pin the boundary decisions recorded in RULE_AUDIT.md (E4-E6, E2)
in both independent implementations, so neither can drift silently."""
import unittest

from anchorcalc.imperative import mcisaac, sofa
from anchorcalc.rules import RULES

SOFA_R = RULES["SOFA"]
MCI = RULES["McIsaac (modified Centor)"]
BASE = {"pf": (450, False), "platelets": 210, "bilirubin": 0.7, "cardio": (82, "none"), "gcs": 15,
        "renal": ("creatinine", 0.8)}


def decl(rule, d):
    return sum(v.points(d[v.name]) for v in rule.vars)


class Stage0Boundaries(unittest.TestCase):
    def both(self, rule, imp, d, expected):
        self.assertEqual(imp(d), expected)
        self.assertEqual(decl(rule, d), expected)

    def test_e5_creatinine_exactly_5_is_four_points(self):        # MDCalc ">=5.0"; MedCalc-Bench gives 3
        self.both(SOFA_R, sofa, dict(BASE, renal=("creatinine", 5.0)), 4)
        self.both(SOFA_R, sofa, dict(BASE, renal=("creatinine", 4.9)), 3)

    def test_e6_pf_just_below_200_ventilated_is_three_points(self):  # MedCalc-Bench gap at [199, 200)
        self.both(SOFA_R, sofa, dict(BASE, pf=(199.5, True)), 3)
        self.both(SOFA_R, sofa, dict(BASE, pf=(199.5, False)), 2)
        self.both(SOFA_R, sofa, dict(BASE, pf=(200, True)), 2)

    def test_bilirubin_12_is_four_points(self):
        self.both(SOFA_R, sofa, dict(BASE, bilirubin=12.0), 4)
        self.both(SOFA_R, sofa, dict(BASE, bilirubin=11.9), 3)

    def test_e4_mcisaac_under_3_not_applicable(self):
        d = {"temp": 37.0, "cough": True, "tender_nodes": False, "tonsillar_exudate": False, "age": 2}
        with self.assertRaises(ValueError):
            mcisaac(d)
        with self.assertRaises(ValueError):
            decl(MCI, d)

    def test_e2_missing_cough_normal_is_cough_present(self):      # MedCalc-Bench: unstated cough -> +1
        self.assertIs(MCI.var("cough").normal, True)
        self.assertEqual(MCI.var("cough").points(MCI.var("cough").normal), 0)


if __name__ == "__main__":
    unittest.main()
