"""REVISION R1: toy test for scripts/revision/c_rates.py (coverage gate, truncation and invalid-output counts)."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "revision"))
import c_prompts as P  # noqa: E402
import c_rates as CR  # noqa: E402
import run_vllm_rev as R  # noqa: E402

CASES = ROOT / "data" / "pilot2.jsonl"


def rewrite(path, idx, **changes):
    recs = [json.loads(x) for x in open(path, encoding="utf-8")]
    recs[idx].update(changes)
    path.write_text("".join(json.dumps(r) + "\n" for r in recs), encoding="utf-8")


class Rates(unittest.TestCase):
    def test_counts_on_mock_outputs(self):
        with tempfile.TemporaryDirectory() as td:
            out = R.main(["--model", "mock-oracle", "--cases", str(CASES), "--out", td, "--no-freeze-check"])
            n = sum(1 for _ in open(CASES))
            # case 0: B0-FS truncated and unparseable; case 1: every SC sample garbage -> both aggregates invalid
            rewrite(out / "pilot2.direct_fs.r0.jsonl", 0, text="{\"possible_sc", finish_reason="length")
            for s in P.SC_SEEDS:
                rewrite(out / f"pilot2.direct_sc.s{s}.r0.jsonl", 1, text="no json here", finish_reason="stop")
            # case 2: only seed 0 truncated (still parseable) -> truncation counted, aggregate stays valid
            rewrite(out / "pilot2.direct_sc.s0.r0.jsonl", 2, finish_reason="length")
            rows = {r["route"]: r for r in CR.rates(td, CASES, "mock-oracle")}
            self.assertEqual((rows["direct_fs"]["truncated"], rows["direct_fs"]["invalid"], rows["direct_fs"]["n"]),
                             (1, 1, n))
            self.assertEqual((rows["direct_sc s0"]["truncated"], rows["direct_sc s0"]["invalid"]), (1, 1))
            self.assertEqual((rows["direct_sc s3"]["truncated"], rows["direct_sc s3"]["invalid"]), (0, 1))
            self.assertEqual((rows["direct_sc pooled"]["truncated"], rows["direct_sc pooled"]["invalid"],
                              rows["direct_sc pooled"]["n"]), (1, 5, 5 * n))
            self.assertEqual(rows["B0-FS"]["invalid"], 1)
            self.assertEqual(rows["B0-SC-union"]["invalid"], 1)
            self.assertEqual(rows["B0-SC-majority"]["invalid"], 1)
            self.assertAlmostEqual(rows["direct_fs"]["invalid_rate"], 1 / n)

    def test_coverage_gap_stops(self):
        with tempfile.TemporaryDirectory() as td:
            out = R.main(["--model", "mock-oracle", "--cases", str(CASES), "--out", td, "--no-freeze-check"])
            p = out / "pilot2.direct_sc.s4.r0.jsonl"
            p.write_text("".join(p.read_text(encoding="utf-8").splitlines(keepends=True)[:-1]), encoding="utf-8")
            with self.assertRaises(SystemExit):
                CR.load(td, CASES, "mock-oracle")


if __name__ == "__main__":
    unittest.main()
