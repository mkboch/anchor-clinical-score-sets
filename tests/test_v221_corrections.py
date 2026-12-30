"""Regression tests for the v2.2.1 targeted corrections (CHANGELOG_v2.2.md, A16-A21)."""
import csv
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "scripts")]
from anchorcalc.llm_io import prompts, executor_prompt, rule_semantics, parse_extract, D1_LINE   # noqa: E402
from anchorcalc.stats import collapse_reps, rare_rate_ci, paired_rare                         # noqa: E402
from pilot_gate import extraction_gates                                                       # noqa: E402
from run_vllm import mock_answer                                                               # noqa: E402

PILOT2 = [json.loads(l) for l in open(ROOT / "data/pilot2.jsonl")]
PY = sys.executable


def run(*args, check=True):
    return subprocess.run([PY, "-I", *map(str, args)], capture_output=True, text=True, check=check)


def mock_reps(out, reps=(0, 1, 2), extra=()):
    for r in reps:
        run(ROOT / "scripts/run_vllm.py", "--model", "mock-oracle", "--cases", ROOT / "data/pilot2.jsonl",
            "--out", out, "--rep", r, "--no-freeze-check", *extra)


class A16GateAllCase(unittest.TestCase):
    def rows(self):
        """20 cases x 3 repeats; 57/60 extractions valid (95%); every valid repeat has semantic
        attribution 0.89; the 3 invalid repeats fall in 3 different cases."""
        out = []
        for i in range(20):
            for rep in range(3):
                inv = i < 3 and rep == 0
                out.append(dict(model="m", method="ANCHOR", route="extract", family=f"f{i}", variant="v", rep=rep,
                                render="F1", parse_ok="0" if inv else "1", ev_recall="0.0" if inv else "1.0",
                                n_obs="0" if inv else "10", dropped_quote="0", dropped_value="0", dropped_unit="0",
                                dropped_var="0", strict_attribution_sem="" if inv else "0.89",
                                strict_attribution="" if inv else "0.89"))
        return out

    def test_exact_eligibility_reversal(self):
        rows = self.rows()
        # v2.2 behaviour (the bug): None dropped while averaging repeats -> every case 0.89 -> PASS
        by = {}
        for r in rows:
            if r["strict_attribution_sem"]:
                by.setdefault(r["family"], []).append(float(r["strict_attribution_sem"]))
        legacy = sum(sum(v) / len(v) for v in by.values()) / len(by)
        self.assertAlmostEqual(legacy, 0.89)
        self.assertGreaterEqual(legacy, 0.85)
        # v2.2.1: invalid repeats contribute 0 before averaging -> 0.8455 -> FAIL
        v, ok = extraction_gates(collapse_reps(rows))
        self.assertAlmostEqual(v["valid"], 0.95)
        self.assertAlmostEqual(v["att"], 0.95 * 0.89)
        self.assertAlmostEqual(v["att"], 0.8455)
        self.assertFalse(ok["G4"])
        self.assertTrue(ok["G1"])

    def test_valid_but_empty_extraction_is_not_applicable_for_attribution(self):
        r = dict(self.rows()[5], ev_recall="0.0", strict_attribution_sem="", strict_attribution="")
        col = collapse_reps([r])[0]
        self.assertIsNone(col["g4_attr_sem"])
        self.assertEqual(col["g3_recall"], 0.0)


class A17B0Semantics(unittest.TestCase):
    def test_b0_and_b5_receive_identical_rule_semantics(self):
        for c in PILOT2:
            sem = rule_semantics(c)
            self.assertIn(sem, prompts(c)["direct"][0]["content"])
            ev, _ = parse_extract(c, mock_answer(c, "extract"))
            self.assertIn(sem, executor_prompt(c, ev)[0]["content"])

    def test_d1_stated_exactly_where_it_applies(self):
        for c in PILOT2:
            has = D1_LINE.strip("\n- ") in prompts(c)["direct"][0]["content"]
            self.assertEqual(has, c["rule"] in ("PERC", "Wells PE"), c["rule"])


class A19VteExtraction(unittest.TestCase):
    def test_extraction_asks_for_all_vte_but_point_asks_for_the_criterion(self):
        c = next(c for c in PILOT2 if c["rule"] == "Wells PE")
        ext = prompts(c)["extract"][-1]["content"]
        self.assertIn("before OR during the current episode", ext)
        self.assertIn("including a DVT or PE diagnosed during this episode", ext)
        self.assertIn("before the current episode began", prompts(c)["point"][-1]["content"])

    def test_sensitivity_analysis_is_valid_end_to_end(self):
        """With complete VTE extraction (historical AND in-episode), ANCHOR reproduces both the primary
        (A1) gold and the 'ever' sensitivity gold. Uses the 27 dev cases where D1 changes the answer
        (Pilot 2 has none; dev is not held out)."""
        dev = [json.loads(l) for l in open(ROOT / "data/dev.jsonl")]
        d1 = [c for c in dev if c["gold"] != c["gold_sens_ever"]]
        self.assertEqual(len(d1), 27)
        self.assertTrue(all(any(f.get("onset") and f["var"] == "prior_vte" for f in c["facts"]) for c in d1))
        with tempfile.TemporaryDirectory() as d:
            cases = Path(d) / "d1.jsonl"
            cases.write_text("".join(json.dumps(c) + "\n" for c in d1))
            run(ROOT / "scripts/run_vllm.py", "--model", "mock-oracle", "--cases", cases, "--out", d + "/runs",
                "--rep", 0, "--no-freeze-check")
            run(ROOT / "scripts/score_runs.py", "--cases", cases, "--runs", d + "/runs", "--out", d + "/res")
            rows = list(csv.DictReader(open(next(Path(d, "res").glob("llm_rows.*.csv")))))
            for meth in ("ANCHOR", "ANCHOR@ever"):
                ex = [float(r["exact"]) for r in rows if r["method"] == meth]
                self.assertEqual(len(ex), 27, meth)
                self.assertEqual(sum(ex) / len(ex), 1.0, meth)


class A18Coverage(unittest.TestCase):
    def test_duplicate_output_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            mock_reps(d + "/runs", reps=(0,))
            f = Path(d) / "runs/mock-oracle/pilot2.direct.r0.jsonl"
            f.write_text(f.read_text() + f.read_text().splitlines()[0] + "\n")
            r = run(ROOT / "scripts/score_runs.py", "--cases", ROOT / "data/pilot2.jsonl", "--runs", d + "/runs",
                    "--out", d + "/res", check=False)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("DUPLICATE", r.stderr)

    def test_missing_repeat_blocks_gates(self):
        with tempfile.TemporaryDirectory() as d:
            mock_reps(d + "/runs", reps=(0, 1))
            run(ROOT / "scripts/score_runs.py", "--cases", ROOT / "data/pilot2.jsonl", "--runs", d + "/runs",
                "--out", d + "/res")
            out = run(ROOT / "scripts/pilot_gate.py", "--rows", d + "/res/llm_rows.pilot2.csv").stdout
            self.assertIn("INCOMPLETE", out)
            self.assertIn("repeat 2 missing", out)
            self.assertIn("STOP", out)

    def test_missing_route_blocks_gates(self):
        with tempfile.TemporaryDirectory() as d:
            mock_reps(d + "/runs")
            (Path(d) / "runs/mock-oracle/pilot2.executor.r1.jsonl").unlink()
            run(ROOT / "scripts/score_runs.py", "--cases", ROOT / "data/pilot2.jsonl", "--runs", d + "/runs",
                "--out", d + "/res")
            out = run(ROOT / "scripts/pilot_gate.py", "--rows", d + "/res/llm_rows.pilot2.csv").stdout
            self.assertIn("rep 1 executor: file missing", out)

    def test_complete_mock_passes(self):
        with tempfile.TemporaryDirectory() as d:
            mock_reps(d + "/runs")
            run(ROOT / "scripts/score_runs.py", "--cases", ROOT / "data/pilot2.jsonl", "--runs", d + "/runs",
                "--out", d + "/res")
            cov = json.load(open(d + "/res/coverage.pilot2.json"))
            self.assertEqual(cov["mock-oracle"]["0"]["point"]["expected"], 140)
            out = run(ROOT / "scripts/pilot_gate.py", "--rows", d + "/res/llm_rows.pilot2.csv").stdout
            self.assertIn("| mock-oracle | 3 | 1.000 PASS | 0.000 PASS | 1.000 PASS | 1.000 PASS |", out)

    def test_rerun_preserves_previous_outputs(self):
        with tempfile.TemporaryDirectory() as d:
            mock_reps(d + "/runs", reps=(0,))
            r = run(ROOT / "scripts/run_vllm.py", "--model", "mock-oracle", "--cases", ROOT / "data/pilot2.jsonl",
                    "--out", d + "/runs", "--rep", 0, "--no-freeze-check", check=False)
            self.assertNotEqual(r.returncode, 0)                       # no silent overwrite
            r = run(ROOT / "scripts/run_vllm.py", "--model", "mock-oracle", "--cases", ROOT / "data/pilot2.jsonl",
                    "--out", d + "/runs", "--rep", 0, "--routes", "extract", "--rerun", "--no-freeze-check",
                    check=False)
            self.assertNotEqual(r.returncode, 0)                       # B5 would rest on a superseded extraction
            mock_reps(d + "/runs", reps=(0,), extra=("--rerun",))
            base = Path(d) / "runs/mock-oracle"
            kept = list((base / "superseded").rglob("pilot2.extract.r0.jsonl"))
            self.assertEqual(len(kept), 1)
            self.assertIn("archived", (base / "RERUNS.log").read_text())
            self.assertTrue((base / "pilot2.extract.r0.jsonl").exists())


class A20RareEvents(unittest.TestCase):
    def test_zero_events_never_give_a_degenerate_interval(self):
        for k, hi in ((18, 0.1853), (360, 0.0102)):
            rows = [dict(family=f"f{i}", false_det=0) for i in range(k) for _ in range(8)]
            r = rare_rate_ci(rows)
            self.assertEqual(r["est"], 0.0)
            self.assertAlmostEqual(r["hi"], hi, places=3)
            self.assertEqual(r["rho_used"], 1.0)

    def test_primary_bound_is_monotone_in_events(self):
        his = []
        for ev in (0, 1, 2, 3, 5, 10):
            rows = [dict(family=f"f{i}", false_det=0) for i in range(360) for _ in range(8)]
            for j in range(ev):
                rows[j * 240]["false_det"] = 1
            his.append(rare_rate_ci(rows)["hi"])
        self.assertEqual(his, sorted(his))
        self.assertLess(his[1] - his[0], 0.01)

    def test_paired_rare_falls_back_without_discordant_cases(self):
        # v2.3 A23 supersedes the v2.2.1 fallback (upper(A) - estimate(B), no p-value), which is not a
        # confidence bound for the difference; the v2.2.1 assertion is archived in archive/v2.2.1/tests/.
        a = [dict(family=f"f{i}", variant="v", false_det=0) for i in range(18)]
        r = paired_rare(a, [dict(x) for x in a])
        self.assertNotEqual(r["method"], "bootstrap")
        self.assertEqual(r["p"], 1.0)
        self.assertLess(r["lo"], 0.0)
        self.assertGreater(r["hi"], 0.0)

    def test_paired_rare_uses_bootstrap_with_enough_discordance(self):
        a = [dict(family=f"f{i}", variant="v", false_det=0) for i in range(40)]
        b = [dict(family=f"f{i}", variant="v", false_det=1 if i < 10 else 0) for i in range(40)]
        self.assertEqual(paired_rare(a, b)["method"], "bootstrap")


class A21Counts(unittest.TestCase):
    def test_b1_applicable_count(self):
        self.assertEqual(sum(1 for c in PILOT2 if c["task"] != "all"), 140)
        self.assertEqual(len(PILOT2), 184)


if __name__ == "__main__":
    unittest.main(verbosity=2)
