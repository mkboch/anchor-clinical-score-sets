"""Code-path test of the optional MIMIC-IV component on a FABRICATED fixture (no real data)."""
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class MimicComponent(unittest.TestCase):
    def test_validate_on_fake_fixture(self):
        out = subprocess.run([sys.executable, "-I", str(ROOT / "scripts/mimic_structured.py"), "validate",
                              "--events", str(ROOT / "tests/fixtures/mimic_events_FAKE.csv"),
                              "--ref", str(ROOT / "tests/fixtures/mimic_ref_FAKE.csv")],
                             capture_output=True, text=True, check=True).stdout
        # worst first-24h values: PF 180 ventilated=3, plt 120=1, bili 1.5=1, MAP 65=1, GCS 14=1,
        # renal max(creat 1.6=1, UO 450=3)=3 -> 10; platelets 30 at hour 40 is outside the window
        self.assertIn("total SOFA agreement=1.000", out)


if __name__ == "__main__":
    unittest.main()
