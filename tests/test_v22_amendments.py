"""Regression tests for the v2.2 post-pilot amendments (CHANGELOG_v2.2.md, A1-A14)."""
import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "scripts")]
from anchorcalc.executor import execute_anchor, Evidence, Anchor, Obs                # noqa: E402
from anchorcalc.generator import generate, to_evidence, true_value                   # noqa: E402
from anchorcalc.gold import gold_scores                                              # noqa: E402
from anchorcalc.imperative import SCORERS                                            # noqa: E402
from anchorcalc.llm_io import parse_extract, executor_prompt, evidence_json, normalize_units  # noqa: E402
from anchorcalc.rules import RULES, RULES_EVER, make_registry                        # noqa: E402
from anchorcalc.stats import collapse_reps, rep_agreement                            # noqa: E402
from run_vllm import mock_answer                                                     # noqa: E402

HARD = [json.loads(json.dumps(c, default=list)) for c in generate(4, seed=77, families=("F4",))]


class A1PriorToEpisode(unittest.TestCase):
    def test_pilot1_family_perc0006(self):
        """The PERC#0006 pattern: DVT diagnosed on day 2 is not 'prior VTE' at day 2 (primary);
        it is under the v2.1 EVER reading (sensitivity)."""
        pilot1 = [json.loads(l) for l in open(ROOT / "archive/v2.1/pilot.jsonl")]
        c = next(c for c in pilot1 if c["family"].endswith("PERC#0006") and c["variant"] == "req_later")
        self.assertEqual(c["gold"], [2])                                    # v2.1 gold
        self.assertEqual(sorted(gold_scores(c)[0]), [1])                   # A1 primary
        self.assertEqual(sorted(gold_scores(c, registry=RULES_EVER)[0]), [2])
        self.assertEqual(sorted(execute_anchor(RULES["PERC"], to_evidence(c)).scores), [1])
        self.assertEqual(sorted(execute_anchor(RULES_EVER["PERC"], to_evidence(c)).scores), [2])

    def test_only_perc_wells_prior_vte_change(self):
        for name in RULES:
            for v in RULES[name].vars:
                same = v.scope == RULES_EVER[name].var(v.name).scope
                self.assertEqual(same, not (v.name == "prior_vte" and name in ("PERC", "Wells PE")))

    def test_f1_f3_notes_identical_to_v21(self):
        pilot1 = {(c["family"], c["variant"]): c for c in map(json.loads, open(ROOT / "archive/v2.1/pilot.jsonl"))}
        dev = {(c["family"], c["variant"]): c for c in map(json.loads, open(ROOT / "data/dev.jsonl"))}
        for k, c in pilot1.items():
            self.assertEqual(dev[k]["note"], c["note"])
            self.assertEqual(dev[k]["gold_sens_ever"], c["gold"])         # v2.1 gold preserved as sensitivity


class F4HardRenderer(unittest.TestCase):
    def test_executor_equals_gold_both_registries(self):
        for c in HARD:
            ev = to_evidence(c)
            self.assertEqual(sorted(execute_anchor(RULES[c["rule"]], ev).scores), c["gold"], c["note"])
            self.assertEqual(sorted(execute_anchor(RULES_EVER[c["rule"]], ev).scores), c["gold_sens_ever"])

    def test_truth_contained(self):
        for c in HARD:
            rule = RULES[c["rule"]]
            if rule.window_h:
                continue
            times = {a["id"]: a["time_h"] for a in c["anchors"]}
            for aid, allowed in c["gold_per_anchor"].items():
                a2, t2 = (aid, times[aid]) if aid in times else ("pres", 0.0)
                d = {v.name: true_value(rule, v, c["truth"], a2, t2) for v in rule.vars}
                self.assertIn(SCORERS[rule.name](d), allowed, c["note"])

    def test_mock_roundtrip_with_alternative_units(self):
        alt = 0
        for c in HARD:
            out = json.loads(mock_answer(c, "extract"))
            alt += sum(1 for o in out["observations"] if o.get("unit") or
                       (isinstance(o["value"], dict) and o["value"].get("unit")))
            ev, audit = parse_extract(c, json.dumps(out))
            self.assertEqual(audit["dropped_unit"] + audit["dropped_value"], 0, c["note"])
            self.assertEqual(sorted(execute_anchor(RULES[c["rule"]], ev).scores), c["gold"], c["note"])
        self.assertGreater(alt, 10)                                       # alternative units really occur

    def test_no_explicit_hour_offsets_and_consistent_pronouns(self):
        for c in HARD:
            self.assertNotIn("hours after", c["note"])
            sex = next((f["raw"] for f in c["facts"] if f["var"] == "sex"), None)
            if sex == "M":
                self.assertNotRegex(c["note"], r"\b[Hh]er\b")
            if sex == "F":
                self.assertNotRegex(c["note"], r"\b[Hh]is\b")


class Units(unittest.TestCase):
    def test_micromol_conversions(self):
        renal = RULES["SOFA"].var("renal")
        raw, flag = normalize_units(renal, ("creatinine", 442.0), "µmol/L", "creat 442 µmol/L")
        self.assertIsNone(flag)
        self.assertAlmostEqual(raw[1], 5.0)
        bili = RULES["SOFA"].var("bilirubin")
        self.assertAlmostEqual(normalize_units(bili, 205.0, "umol/L", "bili 205 µmol/L")[0], 205 / 17.1)


class MissingProfileAndBoundaries(unittest.TestCase):
    def test_medcalc_cough_default(self):
        rule = RULES["McIsaac (modified Centor)"]
        ev = Evidence([Anchor("a", 0.0)], [Obs("age", 30, None), Obs("temp", 37.0, "a"),
                                           Obs("tender_nodes", False, "a"), Obs("tonsillar_exudate", False, "a")],
                      None, "convention")
        self.assertEqual(execute_anchor(rule, ev, missing="normal").scores, frozenset({0}))
        self.assertEqual(execute_anchor(rule, ev, missing="medcalc").scores, frozenset({1}))

    def test_sofa_medcalc_boundaries(self):
        mc = make_registry(sofa_boundaries="medcalc")["SOFA"]
        self.assertEqual(mc.var("renal").points(("creatinine", 5.0)), 3)
        self.assertEqual(RULES["SOFA"].var("renal").points(("creatinine", 5.0)), 4)
        self.assertEqual(mc.var("pf").points((199.5, True)), 0)
        self.assertEqual(RULES["SOFA"].var("pf").points((199.5, True)), 3)


class B5AndB1(unittest.TestCase):
    def test_b5_prompt_is_built_from_parsed_evidence_only(self):
        c = next(c for c in HARD if c["variant"] == "full_all")
        ev, _ = parse_extract(c, mock_answer(c, "extract"))
        msg = executor_prompt(c, ev)[0]["content"]
        self.assertIn(evidence_json(ev), msg)
        self.assertNotIn(c["note"].splitlines()[0], msg)                  # the note text is never shown
        for o in ev.obs:
            self.assertIn(json.dumps(o.var), msg)

    def test_pipeline_end_to_end_with_repeats(self):
        """mock run (3 repeats, all routes) -> score -> gate: B1 not applicable on 'all',
        B5 present, repeats collapsed, mock is perfect."""
        with tempfile.TemporaryDirectory() as d:
            for rep in (0, 1, 2):
                subprocess.run([sys.executable, "-I", str(ROOT / "scripts/run_vllm.py"), "--model", "mock-oracle",
                                "--cases", str(ROOT / "data/pilot2.jsonl"), "--out", d + "/runs", "--rep", str(rep),
                                "--no-freeze-check"], check=True, capture_output=True)
            subprocess.run([sys.executable, "-I", str(ROOT / "scripts/score_runs.py"), "--cases",
                            str(ROOT / "data/pilot2.jsonl"), "--runs", d + "/runs", "--out", d + "/res"],
                           check=True, capture_output=True)
            rows = list(csv.DictReader(open(d + "/res/llm_rows.pilot2.csv")))
            b1_all = [r for r in rows if r["method"].startswith("B1") and r["task"] == "all"]
            self.assertTrue(b1_all and all(r["applicable"] == "0" and r["exact"] == "" for r in b1_all))
            col = collapse_reps([r for r in rows if r["applicable"] != "0"])
            for meth in ("ANCHOR", "B5-llm-executor"):
                ex = [float(r["exact"]) for r in col if r["method"] == meth]
                self.assertEqual(sum(ex) / len(ex), 1.0, meth)
            self.assertEqual(rep_agreement([r for r in rows if r["method"] == "ANCHOR"])[0], 1.0)
            gate = subprocess.run([sys.executable, "-I", str(ROOT / "scripts/pilot_gate.py"), "--rows",
                                   d + "/res/llm_rows.pilot2.csv"], check=True, capture_output=True, text=True).stdout
            self.assertIn("| mock-oracle | 3 |", gate)
            self.assertIn("NOT AUTHORIZED", gate)


class Freeze(unittest.TestCase):
    def test_freeze_detects_changes(self):
        import freeze
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "F.json"
            freeze.create(p)
            self.assertIsNotNone(freeze.verify(p, strict=True))
            data = json.loads(p.read_text())
            data["files"]["anchorcalc/llm_io.py"] = "0" * 64
            p.write_text(json.dumps(data))
            with self.assertRaises(SystemExit):
                freeze.verify(p, strict=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
