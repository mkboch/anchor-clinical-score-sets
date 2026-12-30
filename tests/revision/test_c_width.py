"""REVISION R1: toy tests for scripts/revision/c_width.py and c_plot.py (no data files, no matplotlib)."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "revision"))
import c_plot as CP  # noqa: E402
import c_width as CW  # noqa: E402


def row(method, pred, exact, variant="v", family="f", split="test", model="m"):
    return {"split": split, "model": model, "method": method, "family": family, "variant": variant,
            "pred": pred, "exact": str(exact)}


class Width(unittest.TestCase):
    def test_toy(self):
        cases = {"test": {("f", "a"): {"gold": [1, 2]}, ("f", "b"): {"gold": [3]}}}
        rows = [row("B0-SC-union", "1|2|5", 0, "a"), row("B0-SC-union", "3", 1, "b"),
                row("B0-FS", "1", 0, "a"), row("B0-FS", "invalid", 0, "b"),
                row("ANCHOR", "1|2", 1, "a")]          # not a Phase C method: ignored
        out = {(r["method"], r["stratum"]): r for r in CW.stats(rows, cases)}
        u = out[("B0-SC-union", "ALL")]
        self.assertEqual((u["n"], u["valid"], u["mean_size"], u["mean_excess"], u["exact"]), (2, 2, 2.0, 0.5, 0.5))
        f = out[("B0-FS", "ALL")]
        self.assertEqual((f["n"], f["valid"], f["invalid_rate"], f["mean_missed"]), (2, 1, 0.5, 1.0))
        self.assertEqual(out[("B0-FS", "gold ambiguous")]["collapse_given_amb"], 1.0)
        self.assertNotIn(("ANCHOR", "ALL"), out)

    def test_plot_points(self):
        rows = [{"split": "test", "config": "g", "method": "ANCHOR", "false_det": "0.004", "exact": "0.93"},
                {"split": "test_hard", "config": "g", "method": "ANCHOR", "false_det": "0.1", "exact": "0.7"},
                {"split": "test", "config": "g", "method": "B0-SC-union", "false_det": "0.037", "exact": "0.828"}]
        p = CP.points(rows)
        self.assertEqual(p["ANCHOR"], [(0.004, 0.93, "g")])
        self.assertEqual(p["B0-SC-union"], [(0.037, 0.828, "g")])
        self.assertEqual(p["B0"], [])


if __name__ == "__main__":
    unittest.main()
