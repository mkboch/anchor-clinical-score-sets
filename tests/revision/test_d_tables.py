"""REVISION R1: toy tests for scripts/revision/d_tables.py (formatting, filters, prose trace)."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts" / "revision"))
import d_tables as D  # noqa: E402


class Formatting(unittest.TestCase):
    def test_fmt(self):
        self.assertEqual(D.fmt("0.98653", "f4"), "0.9865")
        self.assertEqual(D.fmt("-0.04384", "f3"), "-0.044")
        self.assertEqual(D.fmt("-0.0001", "f3"), "0.000")          # no "-0.000"
        self.assertEqual(D.fmt("3.353e-07", "g2"), "3.4e-07")
        self.assertEqual(D.fmt("0.0709", "g2"), "0.071")
        self.assertEqual(D.fmt("1", "yn"), "yes")
        self.assertEqual(D.fmt("1770.0", "int"), "1770")
        self.assertEqual(D.tex_g2("3.4e-07"), "$3.4\\times10^{-7}$")
        self.assertEqual(D.tex_g2("0.071"), "0.071")

    def test_filter_values_may_contain_semicolons(self):
        f = D.parse_filter("class=descriptive sensitivity (A26; no Holm claim);split=test|test_hard")
        self.assertEqual(f["class"], {"descriptive sensitivity (A26; no Holm claim)"})
        self.assertEqual(f["split"], {"test", "test_hard"})

    def test_norm(self):
        self.assertEqual(D.norm("$-0.041$ to 1,770 cases"), "-0.041 to 1770 cases")


class ProseTrace(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        d = Path(self.tmp.name)
        (d / "toy.csv").write_text("# header\nsplit,config,x,p\ntest,a,0.10,0.01\ntest,b,0.30,0.20\nhard,a,0.90,0.04\n",
                                   encoding="utf-8")
        (d / "note.md").write_text("Verdicts changed: **0** of 30.\n", encoding="utf-8")
        self.old = D.RES, D.PAPER, D._CACHE.copy()
        D.RES = D.PAPER = d
        D._CACHE.clear()

    def tearDown(self):
        D.RES, D.PAPER, cache = self.old
        D._CACHE.clear()
        D._CACHE.update(cache)
        self.tmp.cleanup()

    def spec(self, **kw):
        s = dict(file="toy.csv", column="x", filter="split=test", agg="value", fmt="f3")
        s.update(kw)
        return s

    def test_values(self):
        self.assertEqual(D.prose_value(self.spec(agg="min")), "0.100")
        self.assertEqual(D.prose_value(self.spec(agg="max")), "0.300")
        self.assertEqual(D.prose_value(self.spec(agg="sum", fmt="f1")), "0.4")
        self.assertEqual(D.prose_value(self.spec(agg="count", filter="config=a")), "2")
        self.assertEqual(D.prose_value(self.spec(agg="count_lt:0.05", column="p", filter="")), "2")
        self.assertEqual(D.prose_value(self.spec(filter="split=hard")), "0.900")
        self.assertEqual(D.prose_value(dict(file="note.md", column=r"\*\*(\d+)\*\* of", filter="", agg="text",
                                            fmt="str")), "0")

    def test_one_requires_unique_row(self):
        with self.assertRaises(SystemExit):
            D.prose_value(self.spec())                            # two rows match split=test

    def test_trace_records_rows(self):
        T = D.Trace()
        self.assertEqual(T.v("loc", "ms", "toy.csv", "x", "split=hard", "f2"), "0.90")
        self.assertEqual(T.rows[0]["source_file"], "results/revision/toy.csv")
        self.assertEqual(T.rows[0]["row_filter"], "split=hard")


if __name__ == "__main__":
    unittest.main()
