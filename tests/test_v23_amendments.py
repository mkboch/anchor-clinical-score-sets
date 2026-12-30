"""Regression tests for the v2.3 final amendment (A22-A29, PROTOCOL_v2.3.md / CHANGELOG_v2.3.md).

    python -I -m unittest tests/test_v23_amendments.py -v       (CPU env: requirements-cpu.txt)
"""
import copy
import csv
import json
import random
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
from anchorcalc.stats import (rare_rate_ci, paired_rare, newcombe_paired, signflip_p, kish_clusters,   # noqa: E402
                              holm)
from anchorcalc.hardened import (h2_check, harden, execute_anchor_h, names_conventional,             # noqa: E402
                                 evidence_sha)
from anchorcalc.executor import execute_anchor                                                         # noqa: E402
from anchorcalc.llm_io import parse_extract                                                            # noqa: E402
from anchorcalc.metrics import case_metrics                                                            # noqa: E402
from anchorcalc.rules import RULES                                                                     # noqa: E402
from run_vllm import mock_answer                                                                       # noqa: E402

PY = sys.executable
PILOT2 = [json.loads(l) for l in open(ROOT / "data/pilot2.jsonl")]


def run(*args, check=True):
    return subprocess.run([PY, "-I", *map(str, args)], capture_output=True, text=True, check=check)


def mock_runs(d, reps=(0, 1, 2), routes=None):
    for rep in reps:
        extra = ["--routes", *routes] if routes else []
        run(ROOT / "scripts/run_vllm.py", "--model", "mock-oracle", "--cases", ROOT / "data/pilot2.jsonl",
            "--rep", rep, "--out", Path(d) / "runs", "--no-freeze-check", *extra)


# ----------------------------------------------------------------------------- A22 M5
class A22M5PerRepeat(unittest.TestCase):
    """The Pilot 2 defect test (server_tools/defect_tests/test_m5_repeat_collapse.py) integrated: it FAILED
    on v2.2.1 (gate M5 0.952) and must pass now."""

    def test_m5_counts_only_repeats_with_valid_evidence(self):
        with tempfile.TemporaryDirectory() as d:
            mock_runs(d)
            run(ROOT / "scripts/score_runs.py", "--cases", ROOT / "data/pilot2.jsonl", "--runs", Path(d) / "runs",
                "--out", Path(d) / "res")
            p = Path(d) / "res/llm_rows.pilot2.csv"
            rows = list(csv.DictReader(open(p)))
            f1f2 = sorted({(r["family"], r["variant"]) for r in rows if r["render"] != "F4"})
            hit = set(f1f2[:20])
            for r in rows:
                if (r["family"], r["variant"]) in hit and r["rep"] == "1":
                    if r["route"] == "extract":
                        r["parse_ok"] = "0"
                    if r["method"] == "B5-llm-executor":
                        r.update(output="no_valid_evidence", parse_ok="0", pred="invalid", exact="0",
                                 false_det="0", sound="0", abstain="1")
            with open(p, "w", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=list(rows[0]))
                w.writeheader()
                w.writerows(rows)
            out = run(ROOT / "scripts/pilot_gate.py", "--rows", p).stdout
            line = next(l for l in out.splitlines() if l.startswith("| mock-oracle |") and "[" in l)
            m5 = line.strip("|").split("|")[5].strip()
            self.assertTrue(m5.startswith("1.000"), m5)
            n_calls = sum(1 for r in rows if r["method"] == "B5-llm-executor" and r["render"] != "F4")
            self.assertIn(f"({n_calls - 20}/{n_calls - 20})", m5)

    def test_m5_detects_invalid_b5_output_in_a_later_repeat(self):
        with tempfile.TemporaryDirectory() as d:
            mock_runs(d)
            run(ROOT / "scripts/score_runs.py", "--cases", ROOT / "data/pilot2.jsonl", "--runs", Path(d) / "runs",
                "--out", Path(d) / "res")
            p = Path(d) / "res/llm_rows.pilot2.csv"
            rows = list(csv.DictReader(open(p)))
            k = 0
            for r in rows:
                if r["method"] == "B5-llm-executor" and r["render"] != "F4" and r["rep"] == "2" and k < 6:
                    r.update(parse_ok="0", pred="invalid")
                    k += 1
            with open(p, "w", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=list(rows[0]))
                w.writeheader()
                w.writerows(rows)
            out = run(ROOT / "scripts/pilot_gate.py", "--rows", p).stdout
            line = next(l for l in out.splitlines() if l.startswith("| mock-oracle |") and "[" in l)
            n = sum(1 for r in rows if r["method"] == "B5-llm-executor" and r["render"] != "F4")
            self.assertIn(f"({n - 6}/{n})", line)


# ----------------------------------------------------------------------------- A23 rare events
def fam_rows(sizes, events=()):
    rows, i = [], 0
    for fi, m in enumerate(sizes):
        for v in range(m):
            rows.append(dict(family=f"f{fi}", variant=f"v{v}", false_det=1 if i in events else 0))
            i += 1
    return rows


class A23RareEvents(unittest.TestCase):
    def test_equal_families_reproduce_the_v221_zero_event_bounds(self):
        for k, hi in ((18, 0.1853), (360, 0.0102)):
            r = rare_rate_ci(fam_rows([8] * k))
            self.assertAlmostEqual(r["hi"], hi, places=3)
            self.assertAlmostEqual(r["fam_hi"], hi, places=3)
            self.assertEqual(r["n_eff"], k)

    def test_unequal_families_use_the_kish_effective_number(self):
        by = {"a": [0] * 2, "b": [0] * 14}
        self.assertAlmostEqual(kish_clusters(by), 256 / 200)
        r = rare_rate_ci(fam_rows([2, 14] * 50))
        self.assertLess(r["n_eff"], 100)
        self.assertGreater(r["hi"], rare_rate_ci(fam_rows([8] * 100))["hi"])

    def test_family_level_estimand_is_exact_on_family_counts(self):
        rows = fam_rows([8] * 40, events={0, 1, 2, 9})        # 4 case events in 2 families
        r = rare_rate_ci(rows)
        self.assertEqual(r["fam_events"], 2)
        self.assertAlmostEqual(r["fam_est"], 2 / 40)
        self.assertAlmostEqual(r["est"], 4 / 320)
        from scipy.stats import beta
        self.assertAlmostEqual(r["fam_hi"], beta.ppf(0.975, 3, 38), places=6)

    def test_case_weighted_bound_is_monotone_in_events(self):
        his = [rare_rate_ci(fam_rows([8] * 360, events={j * 240 for j in range(ev)}))["hi"] for ev in (0, 1, 2, 3, 5, 10)]
        self.assertEqual(his, sorted(his))

    def test_paired_difference_is_not_upper_a_minus_estimate_b(self):
        a = fam_rows([8] * 18)
        b = fam_rows([8] * 18, events={3, 50})
        r = paired_rare(a, b)
        self.assertEqual(r["method"], "newcombe-rho1")
        self.assertNotAlmostEqual(r["hi"], rare_rate_ci(a)["hi"] - rare_rate_ci(b)["est"], places=3)
        self.assertLess(r["lo"], r["diff"])
        self.assertLess(r["diff"], r["hi"])
        z = paired_rare(a, copy.deepcopy(a))
        self.assertLess(z["lo"], 0.0)                         # identical arms: CI straddles 0
        self.assertGreater(z["hi"], 0.0)
        self.assertEqual(z["p"], 1.0)

    def test_bootstrap_needs_five_discordant_families(self):
        a = fam_rows([1] * 40)
        b = fam_rows([1] * 40, events=set(range(4)))
        self.assertEqual(paired_rare(a, b)["method"], "newcombe-rho1")
        b = fam_rows([1] * 40, events=set(range(5)))
        self.assertEqual(paired_rare(a, b)["method"], "bootstrap")

    def test_exact_sign_flip_p(self):
        self.assertAlmostEqual(signflip_p([1, 1, 1, 0, 0]), 2 / 8)
        self.assertAlmostEqual(signflip_p([0, 0]), 1.0)
        self.assertGreaterEqual(signflip_p([1, 1, 1, 1]), 0.125)    # 4 discordant families can never reach 0.05

    def test_holm_family_includes_every_configuration(self):
        res = {"m1": paired_rare(fam_rows([1] * 40), fam_rows([1] * 40, events=set(range(12)))),
               "m2": paired_rare(fam_rows([1] * 40), fam_rows([1] * 40, events={0}))}
        adj = holm({m: r["p"] for m, r in res.items()})
        self.assertEqual(set(adj), {"m1", "m2"})

    def test_newcombe_paired_coverage(self):
        rng = random.Random(1)
        n, p1, p2, cover, R = 150, 0.04, 0.10, 0, 400
        for _ in range(R):
            xs, ys = [], []
            for _ in range(n):
                u = rng.random()
                x = u < p1
                y = x or rng.random() < (p2 - p1) / (1 - p1)       # positively correlated pairs
                xs.append(float(x))
                ys.append(float(y))
            from anchorcalc.stats import _phi
            lo, hi = newcombe_paired(sum(xs) / n, sum(ys) / n, _phi(xs, ys), n)
            cover += lo <= p1 - p2 <= hi
        self.assertGreaterEqual(cover / R, 0.92)


# ----------------------------------------------------------------------------- A24 hardened variant
class A24Hardened(unittest.TestCase):
    def v(self, rule, name):
        return RULES[rule].var(name)

    def test_h2_variable_specific_support(self):
        cha = "CHA2DS2-VASc"
        self.assertEqual(h2_check(self.v(cha, "diabetes"), False, "Otherwise: no heart failure; no hypertension."), "support")
        self.assertIsNone(h2_check(self.v(cha, "diabetes"), False, "no diabetes"))
        self.assertIsNone(h2_check(self.v(cha, "chf"), False, "Otherwise: no heart failure; no hypertension."))
        self.assertEqual(h2_check(self.v("CURB-65", "bun"), 30.0, "respiratory rate 30/min"), "support")
        self.assertIsNone(h2_check(self.v("CURB-65", "bun"), 30.0, "BUN 30 mg/dL"))

    def test_h2_negation_scope(self):
        mc = "McIsaac (modified Centor)"
        self.assertEqual(h2_check(self.v(mc, "tender_nodes"), False, "tender anterior cervical nodes"), "negation")
        self.assertIsNone(h2_check(self.v(mc, "tender_nodes"), True, "tender anterior cervical nodes"))
        self.assertIsNone(h2_check(self.v(mc, "cough"), False, "denies cough"))
        self.assertEqual(h2_check(self.v(mc, "cough"), True, "denies cough"), "negation")
        self.assertIsNone(h2_check(self.v(mc, "cough"), True, "no fever but a dry cough"))      # scope ends at 'but'
        self.assertIsNone(h2_check(self.v("Wells PE", "hemoptysis"), False, "hemoptysis: absent"))
        self.assertIsNone(h2_check(self.v("CURB-65", "confusion"), False, "alert and fully oriented"))
        self.assertIsNone(h2_check(self.v("CURB-65", "confusion"), True, "not oriented to place"))

    def test_h2_pseudo_negation(self):
        self.assertIsNone(h2_check(self.v("McIsaac (modified Centor)", "cough"), True,
                                   "A separately recorded value (time not documented): cough."))

    def test_h2_keeps_every_gold_evidence_quote_in_dev(self):
        for f in ("dev.jsonl", "dev_hard.jsonl"):
            for c in map(json.loads, open(ROOT / "data" / f)):
                rule = RULES[c["rule"]]
                for fa in c["facts"]:
                    v = rule.var(fa["var"])
                    raw = bool(fa["raw"]) if v.kind == "bool" else fa["raw"]
                    self.assertIsNone(h2_check(v, raw, fa["quote"]), (f, c["family"], fa))

    def test_anchor_h_equals_anchor_on_perfect_extractions(self):
        for c in PILOT2:
            ev, evh, info = harden(c, mock_answer(c, "extract"))
            self.assertEqual(evidence_sha(ev), evidence_sha(evh))
            self.assertEqual(execute_anchor_h(c, evh, info).scores, execute_anchor(RULES[c["rule"]], ev).scores, c["family"])

    def test_h1_rejected_sofa_observation_opens_the_window(self):
        sofa = [c for c in PILOT2 if c["rule"] == "SOFA" and c["task"] != "all"]
        tested = 0
        for c in sofa:
            obj = json.loads(mock_answer(c, "extract"))
            card = [o for o in obj["observations"] if o["variable"] == "cardio" and o["timepoint"] is not None]
            if not card:
                continue
            card[0]["value"] = {"map": card[0]["value"]["map"], "vasopressor": "dopa>5|ne>0.1"}   # invalid label
            text = json.dumps(obj)
            ev, evh, info = harden(c, text)
            base = execute_anchor(RULES["SOFA"], ev)
            hard = execute_anchor_h(c, evh, info)
            self.assertGreaterEqual(info["h_sofa_rejected"], 1)
            self.assertTrue(base.scores <= hard.scores)
            if info["h_sofa_open"]:
                self.assertTrue(frozenset(c["gold"]) <= hard.scores, c["family"])
                tested += 1
        self.assertGreater(tested, 0)

    def test_h3_conventional_timepoint(self):
        self.assertTrue(names_conventional("SOFA", "What is the patient's SOFA score at its standard timepoint, "
                                                   "the first 24 hours of ICU admission?"))
        self.assertTrue(names_conventional("CHA2DS2-VASc", "What is the patient's CHA2DS2-VASc score at admission?"))
        self.assertFalse(names_conventional("CHA2DS2-VASc", "What is the patient's CHA2DS2-VASc score at hospital "
                                                            "day 3 (60 hours after admission)?"))
        self.assertFalse(names_conventional("CURB-65", "List every CURB-65 score that the note supports at any "
                                                       "documented timepoint of the current episode."))
        c = next(c for c in PILOT2 if c["task"] == "requested" and c["requested"] == "pres" and len(c["anchors"]) > 1)
        obj = json.loads(mock_answer(c, "extract"))
        later = [t["id"] for t in obj["timepoints"] if t["episode"] == "current" and t["hours"] > 0][0]
        obj["requested_timepoint"] = later
        ev, evh, info = harden(c, json.dumps(obj))
        hard = execute_anchor_h(c, evh, info)
        self.assertEqual(info["h_tp_mismatch"], 1)
        self.assertTrue(frozenset(c["gold"]) <= hard.scores)
        self.assertTrue(execute_anchor(RULES[c["rule"]], ev).scores <= hard.scores)


# ----------------------------------------------------------------------------- A25 matched evidence
class A25MatchedEvidence(unittest.TestCase):
    def test_executor_h_reuses_identical_evidence_and_scores(self):
        with tempfile.TemporaryDirectory() as d:
            mock_runs(d, reps=(0,), routes=["extract", "point", "direct", "executor", "executor_h"])
            recs = [json.loads(l) for l in open(Path(d) / "runs/mock-oracle/pilot2.executor_h.r0.jsonl")]
            self.assertEqual(len(recs), 184)
            self.assertTrue(all(r.get("reused") == "executor" for r in recs))   # perfect evidence: E_H == E
            run(ROOT / "scripts/score_runs.py", "--cases", ROOT / "data/pilot2.jsonl", "--runs", Path(d) / "runs",
                "--out", Path(d) / "res")
            rows = list(csv.DictReader(open(Path(d) / "res/llm_rows.pilot2.csv")))
            b5h = [r for r in rows if r["method"] == "B5-llm-executor-H"]
            self.assertEqual(len(b5h), 184)
            self.assertTrue(all(r["evidence_verified"] == "1" and r["exact"] == "1" for r in b5h))
            cov = json.loads((Path(d) / "res/coverage.pilot2.json").read_text())
            self.assertEqual(cov["mock-oracle"]["0"]["executor_h"]["present"], 184)

    def test_evidence_mismatch_is_a_hard_error(self):
        with tempfile.TemporaryDirectory() as d:
            mock_runs(d, reps=(0,), routes=["extract", "point", "direct", "executor", "executor_h"])
            p = Path(d) / "runs/mock-oracle/pilot2.executor.r0.jsonl"
            recs = [json.loads(l) for l in open(p)]
            recs[0]["evidence_sha256"] = "0" * 64
            p.write_text("".join(json.dumps(r) + "\n" for r in recs))
            r = run(ROOT / "scripts/score_runs.py", "--cases", ROOT / "data/pilot2.jsonl", "--runs", Path(d) / "runs",
                    "--out", Path(d) / "res", check=False)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("EVIDENCE MISMATCH", r.stdout + r.stderr)

    def test_executor_h_requires_executor_output(self):
        with tempfile.TemporaryDirectory() as d:
            r = run(ROOT / "scripts/run_vllm.py", "--model", "mock-oracle", "--cases", ROOT / "data/pilot2.jsonl",
                    "--out", Path(d) / "runs", "--no-freeze-check", "--routes", "extract", "executor_h", check=False)
            self.assertNotEqual(r.returncode, 0)


class A23A29AnalysisEndToEnd(unittest.TestCase):
    def test_analysis_runs_all_sections_on_mock_rows(self):
        with tempfile.TemporaryDirectory() as d:
            mock_runs(d, reps=(0, 1, 2), routes=["extract", "point", "direct", "executor", "executor_h"])
            run(ROOT / "scripts/score_runs.py", "--cases", ROOT / "data/pilot2.jsonl", "--runs", Path(d) / "runs",
                "--out", Path(d) / "res")
            with open(Path(d) / "res/llm_rows.pilot2.csv") as fh:
                rows = list(csv.DictReader(fh))
            for r in rows:
                r["set"], r["model"] = "test", "qwen4-35b-a3b"
            with open(Path(d) / "rows.csv", "w", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=list(rows[0]))
                w.writeheader()
                w.writerows(rows)
            run(ROOT / "scripts/analysis.py", "--rows", Path(d) / "rows.csv", "--out", Path(d) / "an")
            md = (Path(d) / "an/analysis.md").read_text()
            for h in ("## H1a:", "## T1:", "## S1a:", "## S5-exact:", "## T1-H:", "## sens-H1a:", "## Matched evidence",
                      "# Repeat sensitivity", "## qwen4-35b-a3b (repeats 0, 1, 2)", "in_episode_onset"):
                self.assertIn(h, md)
            self.assertNotIn("upper(A) - estimate", md)


# ----------------------------------------------------------------------------- A26 stratum
class A26InEpisodeOnset(unittest.TestCase):
    def test_stratum_marks_newly_diagnosed_conditions(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        from score_runs import in_episode_onset
        flagged = [c for c in PILOT2 if in_episode_onset(c)]
        self.assertTrue(flagged)
        cha = [c for c in flagged if c["rule"] == "CHA2DS2-VASc" and c["render_family"] != "F4"]
        self.assertGreaterEqual(len(cha), 8)


# ----------------------------------------------------------------------------- A27 / A28 freeze and env
class A27FinalFreeze(unittest.TestCase):
    def test_candidate_freeze_blocks_runs_until_approved(self):
        import freeze
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "F.json"
            freeze.create(p)
            with self.assertRaises(SystemExit):
                freeze.require_final(p)
            freeze.approve("test investigator", p)
            freeze.require_final(p)
            self.assertEqual(json.loads(p.read_text())["approved_by"], "test investigator")

    def test_frozen_list_covers_the_amendment(self):
        import freeze
        for f in ("anchorcalc/hardened.py", "anchorcalc/stats.py", "requirements-cpu.txt", "PROTOCOL_v2.3.md",
                  "scripts/check_env.py", "CLAUDE_CODE_FULL.md", "server_tools/full_run.sh"):
            self.assertIn(f, freeze.FROZEN)


class A28CpuEnvironment(unittest.TestCase):
    def test_pinned_cpu_environment(self):
        r = run(ROOT / "scripts/check_env.py", check=False)
        self.assertEqual(r.returncode, 0, r.stdout)


# ----------------------------------------------------------------------------- primary method preserved
class PrimaryPreserved(unittest.TestCase):
    """A rescore of the real Pilot 2 raw outputs with v2.3 code must reproduce every v2.2.1 primary row
    value (all methods and columns that existed in v2.2.1). Skipped when the raw runs are not present."""
    RAW = ROOT / "results/pilot2/raw_runs"
    FROZEN_CSV = ROOT / "results/pilot2/llm_rows.pilot2.csv"

    @unittest.skipUnless((ROOT / "results/pilot2/raw_runs").exists(), "Pilot 2 raw runs not in this tree")
    def test_pilot2_primary_rows_unchanged(self):
        with tempfile.TemporaryDirectory() as d:
            run(ROOT / "scripts/score_runs.py", "--cases", ROOT / "data/pilot2.jsonl", "--runs", self.RAW, "--out", d)
            new = list(csv.DictReader(open(Path(d) / "llm_rows.pilot2.csv")))
            old = list(csv.DictReader(open(self.FROZEN_CSV)))
            cols = list(old[0])
            key = lambda r: (r["model"], r["rep"], r["family"], r["variant"], r["method"])
            newmap = {key(r): r for r in new}
            for r in old:
                n = newmap[key(r)]
                self.assertEqual({c: r[c] for c in cols}, {c: n[c] for c in cols}, key(r))
            self.assertEqual({key(r) for r in new if not r["method"].endswith("-H")}, {key(r) for r in old})


if __name__ == "__main__":
    unittest.main(verbosity=2)
