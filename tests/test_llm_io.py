import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
from anchorcalc.llm_io import first_json, parse_extract            # noqa: E402
from anchorcalc.generator import generate                         # noqa: E402
from anchorcalc.executor import execute_anchor                    # noqa: E402
from anchorcalc.rules import RULES                                # noqa: E402
from run_vllm import mock_answer                                  # noqa: E402


class Parsing(unittest.TestCase):
    def test_outer_object_after_reasoning(self):
        t = 'thinking {"x": 1} ... final: {"a": {"b": 2}, "c": [ {"d": 3} ]}'
        self.assertEqual(first_json(t), {"a": {"b": 2}, "c": [{"d": 3}]})

    def test_think_block_ignored(self):
        self.assertEqual(first_json('<think>{"bad": 1}</think>{"ok": true}'), {"ok": True})

    def test_fabricated_quote_dropped(self):
        c = generate(1, seed=3)[0]
        out = {"timepoints": [], "requested_timepoint": None,
               "observations": [{"variable": "age", "value": 99, "timepoint": None, "quote": "NOT IN NOTE"}]}
        ev, audit = parse_extract(c, json.dumps(out))
        self.assertEqual(audit["dropped_quote"], 1)
        self.assertEqual(ev.obs, [])

    def _case(self):
        return [c for c in generate(2, seed=3) if c["rule"] == "CURB-65"][0]

    def test_unsupported_value_rejected(self):          # review: age 999 with quote "70-year-old"
        c = self._case()
        q = next(f["quote"] for f in c["facts"] if f["var"] == "age")
        out = {"timepoints": [], "observations": [{"variable": "age", "value": 999, "timepoint": None, "quote": q}]}
        ev, audit = parse_extract(c, json.dumps(out))
        self.assertEqual((len(ev.obs), audit["dropped_value"]), (0, 1))

    def test_duplicate_timepoints_rejected(self):
        c = self._case()
        out = {"timepoints": [{"id": "T1", "hours": 0, "episode": "current"},
                              {"id": "T1", "hours": 5, "episode": "current"}], "observations": []}
        ev, audit = parse_extract(c, json.dumps(out))
        self.assertIsNone(ev)
        self.assertEqual(audit["reason"], "duplicate_timepoint")

    def test_unknown_timepoint_reference_dropped_not_undated(self):
        c = self._case()
        q = next(f["quote"] for f in c["facts"] if f["var"] == "resp_rate")
        v = next(f["raw"] for f in c["facts"] if f["var"] == "resp_rate")
        out = {"timepoints": [{"id": "T1", "hours": 0, "episode": "current"}],
               "observations": [{"variable": "resp_rate", "value": v, "timepoint": "T9", "quote": q}]}
        ev, audit = parse_extract(c, json.dumps(out))
        self.assertEqual((len(ev.obs), audit["dropped_timepoint_ref"]), (0, 1))

    def test_wrong_unit_rejected(self):
        # v2.2 A8: an alternative-unit quote needs its unit claimed; then it is converted exactly
        from anchorcalc.llm_io import normalize_units
        bun = RULES["CURB-65"].var("bun")
        self.assertEqual(normalize_units(bun, 7.0, None, "urea 7 mmol/L"), (None, "unit"))
        self.assertAlmostEqual(normalize_units(bun, 7.0, "mmol/L", "urea 7 mmol/L")[0], 19.6)
        self.assertEqual(normalize_units(bun, 7.0, "mmol/L", "BUN 7 mg/dL"), (None, "unit"))
        self.assertEqual(normalize_units(bun, 7.0, "g/L", "urea 7 g/L"), (None, "unit"))
        temp = RULES["McIsaac (modified Centor)"].var("temp")
        self.assertAlmostEqual(normalize_units(temp, 101.5, "°F", "T 101.5 °F")[0], (101.5 - 32) * 5 / 9)

    def test_schema_hardening(self):
        c = self._case()
        for bad in ({}, {"observations": []}, {"timepoints": [], "observations": "x"},
                    {"timepoints": [{"id": "T1", "hours": float("nan"), "episode": "current"}], "observations": []},
                    {"timepoints": [{"id": "T1", "hours": 0, "episode": "today"}], "observations": []},
                    {"timepoints": [{"id": "T1", "episode": "current"}], "observations": []}):
            ev, audit = parse_extract(c, json.dumps(bad))
            self.assertIsNone(ev, bad)

    def test_nonfinite_value_dropped(self):
        c = self._case()
        q = next(f["quote"] for f in c["facts"] if f["var"] == "resp_rate")
        txt = '{"timepoints": [], "observations": [{"variable": "resp_rate", "value": Infinity, "timepoint": null, "quote": %s}]}' % json.dumps(q)
        ev, audit = parse_extract(c, txt)
        self.assertEqual(len(ev.obs), 0)

    def test_mock_roundtrip_is_exact(self):
        for c in generate(8, seed=11):
            c = json.loads(json.dumps(c, default=list))
            ev, _ = parse_extract(c, mock_answer(c, "extract"))
            self.assertEqual(sorted(execute_anchor(RULES[c["rule"]], ev).scores), c["gold"], c["note"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
