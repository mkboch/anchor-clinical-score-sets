"""REVISION R1: toy test for scripts/revision/c_compute.py (log parsing, GPU-hours, call counts)."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "revision"))
import c_compute as K  # noqa: E402

LOG = """=== gemma-4-31b on GPUs 2,3 (env) wrapper start 2026-12-28T13:50:23-05:00 commit abc
=== test gemma-4-31b GPUs 2,3 start 2026-12-28T13:50:24-05:00; deadbeef  data/test.jsonl
=== test m1 GPUs 0 start 2026-12-28T14:00:00-05:00; deadbeef  data/test.jsonl
=== test gemma-4-31b GPUs 2,3 exit 0 end 2026-12-28T14:20:24-05:00
=== test m1 GPUs 0 exit 0 end 2026-12-28T15:30:00-05:00
REV_C_DONE m1 2026-12-28T15:30:00-05:00""".splitlines()


class Compute(unittest.TestCase):
    def test_jobs(self):
        js = {j["config"]: j for j in K.jobs(LOG)}
        self.assertEqual(sorted(js), ["gemma-4-31b", "m1"])
        self.assertAlmostEqual(js["gemma-4-31b"]["gpu_hours"], 1.0)      # 30 min x 2 GPUs
        self.assertAlmostEqual(js["m1"]["gpu_hours"], 1.5)               # 90 min x 1 GPU
        self.assertEqual(js["m1"]["exit"], 0)

    def test_unterminated_job_stops(self):
        with self.assertRaises(SystemExit):
            K.jobs(LOG[:2])

    def test_calls(self):
        with tempfile.TemporaryDirectory() as td:
            d = Path(td) / "m1"
            d.mkdir()
            (d / "test.direct_fs.r0.jsonl").write_text("{}\n{}\n", encoding="utf-8")
            for s in range(5):
                (d / f"test.direct_sc.s{s}.r0.jsonl").write_text("{}\n{}\n\n", encoding="utf-8")
            self.assertEqual(K.calls(Path(td), "test", "m1"), 12)


if __name__ == "__main__":
    unittest.main()
