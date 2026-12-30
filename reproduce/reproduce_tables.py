"""Reproduce Tables 1, 2, 3 and S7 of the ANCHOR manuscript from this repository alone.

    python reproduce/reproduce_tables.py [--out OUT_DIR]

1. Runs the frozen confirmatory analysis (scripts/analysis.py, unchanged) on the archived per-case
   scored rows in rows/ (synthetic benchmark only). Tables 1, 2 and S7 are taken from its output analysis.md.
2. Checks that analysis.md is byte-identical to the archived aggregate_results/full/analysis/analysis.md, and that
   analysis_reps.csv has the archived SHA-256 (the 51 MB file itself is not packaged).
3. Checks the Table 3 counts (external benchmark; aggregate counts only, no note text) against the packaged
   aggregate tables.
Exit code 0 only if every check passes.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import subprocess
import sys
import tempfile
from pathlib import Path

DEP = Path(__file__).resolve().parents[1]
REPS_SHA256 = "e234639a9ee3cc6a2ae3158569213dd6d0fa9004c5296d54e5edfbe9463ac4f9"
# Table 3 as printed in the manuscript: (configuration, profile) -> ANCHOR, B1, ANCHOR-D, B1-D, B0-C exact of 120
TABLE3 = {("gemma-4-31b", "registry"): (69, 67, 80, 74, 100), ("gpt-oss-120b", "registry"): (67, 58, 77, 59, 99),
          ("muse-glimmer-1.5-30b", "registry"): (65, 68, 72, 70, 101), ("qwen4-35b-a3b", "registry"): (64, 66, 67, 68, 102),
          ("qwen4-35b-a3b-none", "registry"): (68, 74, 71, 76, 97),
          ("gemma-4-31b", "MedCalc"): (77, 69, 88, 76, 99), ("gpt-oss-120b", "MedCalc"): (69, 60, 79, 61, 106),
          ("muse-glimmer-1.5-30b", "MedCalc"): (70, 70, 77, 72, 110), ("qwen4-35b-a3b", "MedCalc"): (69, 69, 72, 71, 110),
          ("qwen4-35b-a3b-none", "MedCalc"): (73, 75, 76, 77, 98)}
METHODS = ("ANCHOR", "B1", "ANCHOR-D", "B1-D", "B0-C")


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    out = Path(a.out) if a.out else Path(tempfile.mkdtemp(prefix="anchor_repro_"))
    out.mkdir(parents=True, exist_ok=True)
    rows = [DEP / "rows" / f"llm_rows.{s}.csv" for s in ("test", "test_hard", "test_stress")]
    for r in rows:  # the repository stores the rows gzip-compressed
        gz = r.with_name(r.name + ".gz")
        if not r.exists() and gz.exists():
            import gzip
            import shutil
            with gzip.open(gz, "rb") as fi, open(r, "wb") as fo:
                shutil.copyfileobj(fi, fo)
    cmd = [sys.executable, "-I", str(DEP / "scripts" / "analysis.py"), "--rows", *map(str, rows),
           "--out", str(out)]
    print("running:", " ".join(cmd))
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL)
    ok = True
    same = (out / "analysis.md").read_bytes() == (DEP / "aggregate_results/full/analysis/analysis.md").read_bytes()
    print(f"[{'PASS' if same else 'FAIL'}] analysis.md byte-identical to the archived copy (Tables 1, 2, S7)")
    ok &= same
    rs = sha(out / "analysis_reps.csv") == REPS_SHA256
    print(f"[{'PASS' if rs else 'FAIL'}] analysis_reps.csv SHA-256 equals the archived value")
    ok &= rs
    ext = DEP / "results/revision/A7_external_counts.csv"
    got = {}
    with open(ext, encoding="utf-8") as fh:
        for r in csv.DictReader(l for l in fh if not l.startswith("#")):
            got[(r["config"], r["profile"], r["method"])] = int(r["exact"])
    bad = [(k, m, exp, got.get((*k, m))) for k, vals in TABLE3.items() for m, exp in zip(METHODS, vals)
           if got.get((*k, m)) != exp]
    print(f"[{'PASS' if not bad else 'FAIL'}] Table 3: 50 counts match the packaged aggregate table" +
          ("" if not bad else f"; mismatches: {bad}"))
    ok &= not bad
    print("ALL CHECKS PASSED" if ok else "SOME CHECKS FAILED", "| output:", out)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
