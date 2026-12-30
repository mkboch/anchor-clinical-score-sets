"""REVISION R1 Phase C tests: few-shot provenance, sampled route, parsing/aggregation, mock end-to-end on Pilot 2."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts" / "revision"))

import c_prompts as P          # noqa: E402
import c_score as S            # noqa: E402
import run_vllm_rev as R       # noqa: E402
from anchorcalc.llm_io import parse_direct, prompts  # noqa: E402
from anchorcalc.rules import RULES  # noqa: E402


def fams(path):
    return {json.loads(x)["family"] for x in open(path, encoding="utf-8")}


class FewShotProvenance(unittest.TestCase):
    def test_examples_only_from_eligible_dev_families(self):
        forbidden = set()
        for s in ("test", "test_hard", "test_stress", "pilot2"):
            forbidden |= fams(ROOT / "data" / f"{s}.jsonl")
        forbidden |= {x.strip() for x in open(P.PILOT1) if x.strip()}
        dev = fams(ROOT / "data" / "dev.jsonl")
        for rule in RULES:
            ex = P.select_examples(rule)
            self.assertEqual([k for k, _ in ex], list(P.KINDS))
            for kind, c in ex:
                self.assertIn(c["family"], dev)
                self.assertNotIn(c["family"], forbidden)
                if kind == "determinate":
                    self.assertEqual(len(c["gold"]), 1)
                elif kind == "timepoint-dependent":
                    self.assertTrue(c["strata"]["timepoint_dependent"])
                else:
                    self.assertGreater(len(c["gold"]), 1)

    def test_frozen_b0_prompt_is_last_turn_unchanged(self):
        c = json.loads(open(ROOT / "data" / "test.jsonl").readline())
        m = P.direct_fs_messages(c)
        self.assertEqual(len(m), 7)
        self.assertEqual(m[-1:], prompts(c)["direct"])
        self.assertEqual(P.direct_sc_messages(c), prompts(c)["direct"])

    def test_worked_answer_parses_to_gold(self):
        for rule in RULES:
            for _, c in P.select_examples(rule):
                self.assertEqual(parse_direct(P.worked_answer(c), RULES[c["rule"]].scale), frozenset(c["gold"]))

    def test_manifest_file_matches_selection(self):
        saved = json.loads((ROOT / "results" / "revision" / "C_fewshot_examples.json").read_text())
        self.assertEqual(saved["examples"], P.example_manifest())


class Aggregation(unittest.TestCase):
    def test_union(self):
        self.assertEqual(P.aggregate_union([frozenset({1}), None, frozenset({2, 3}), frozenset(), frozenset({1})]),
                         frozenset({1, 2, 3}))
        self.assertIsNone(P.aggregate_union([None, frozenset()]))

    def test_majority_and_ties(self):
        a, b, c = frozenset({2}), frozenset({1, 2}), frozenset({3})
        self.assertEqual(P.aggregate_majority([a, b, b, c, None]), b)          # most frequent
        self.assertEqual(P.aggregate_majority([b, b, a, a, c]), a)             # tie -> smaller set
        self.assertEqual(P.aggregate_majority([c, a, None, None, None]), a)    # tie, same size -> lexicographic
        self.assertIsNone(P.aggregate_majority([None] * 5))

    def test_parse_wells_half_points(self):
        self.assertEqual(parse_direct('{"status": "ambiguous", "possible_scores": [1.5, 4.5]}', 2), frozenset({3, 9}))


class MockEndToEnd(unittest.TestCase):
    def test_mock_oracle_pilot2(self):
        with tempfile.TemporaryDirectory() as td:
            outdir = R.main(["--model", "mock-oracle", "--cases", str(ROOT / "data" / "pilot2.jsonl"), "--out", td,
                             "--no-freeze-check"])
            files = sorted(p.name for p in outdir.glob("pilot2.direct_sc.s*.r0.jsonl"))
            self.assertEqual(files, [f"pilot2.direct_sc.s{s}.r0.jsonl" for s in P.SC_SEEDS])
            for s in P.SC_SEEDS:
                recs = [json.loads(x) for x in open(outdir / f"pilot2.direct_sc.s{s}.r0.jsonl")]
                self.assertTrue(all(r["seed"] == s for r in recs))
            rows = S.score_split(td, ROOT / "data" / "pilot2.jsonl", "mock-oracle")
            n = sum(1 for _ in open(ROOT / "data" / "pilot2.jsonl"))
            self.assertEqual(len(rows), 3 * n)
            self.assertTrue(all(r["exact"] == "1" for r in rows))
            with self.assertRaises(SystemExit):    # never overwrite without --rerun
                R.main(["--model", "mock-oracle", "--cases", str(ROOT / "data" / "pilot2.jsonl"), "--out", td,
                        "--no-freeze-check"])

    def test_gpu_mem_util_matches_frozen_runs(self):
        cfgp = str(ROOT / "configs" / "models.yaml")
        for m in ("gemma-4-31b", "gpt-oss-120b", "muse-glimmer-1.5-30b", "qwen4-35b-a3b", "qwen4-35b-a3b-none"):
            base = R.engine_cfg(cfgp, m, None)
            cfg = R.engine_cfg(cfgp, m, 0.93)
            self.assertEqual(cfg["gpu_memory_utilization"], 0.93)
            self.assertEqual({k: v for k, v in cfg.items() if k != "gpu_memory_utilization"},
                             {k: v for k, v in base.items() if k != "gpu_memory_utilization"})
        with self.assertRaises(SystemExit):      # a GPU run without the option is refused before any work
            R.main(["--model", "gpt-oss-120b", "--cases", str(ROOT / "data" / "pilot2.jsonl"), "--out", "unused",
                    "--no-freeze-check"])

    def test_coverage_gap_stops(self):
        with tempfile.TemporaryDirectory() as td:
            outdir = R.main(["--model", "mock-oracle", "--cases", str(ROOT / "data" / "pilot2.jsonl"), "--out", td,
                             "--no-freeze-check"])
            p = outdir / "pilot2.direct_sc.s3.r0.jsonl"
            lines = p.read_text().splitlines()
            p.write_text("\n".join(lines[:-1]) + "\n")
            with self.assertRaises(SystemExit):
                S.score_split(td, ROOT / "data" / "pilot2.jsonl", "mock-oracle")


if __name__ == "__main__":
    unittest.main()
