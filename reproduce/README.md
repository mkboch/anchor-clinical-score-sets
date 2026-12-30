# Reproducing Tables 1, 2, 3 and S7

Requirements: Python 3.12 and the pinned CPU packages in `requirements.txt`. No GPU, no model, no data download.

```
python3.12 -m venv venv
venv/bin/pip install -r reproduce/requirements.txt          # Windows: venv\Scripts\pip
venv/bin/python reproduce/reproduce_tables.py               # run from the repository root
```

What it does:
1. Decompresses the per-case scored rows in `rows/` (synthetic test, hard and stress splits; every method and
   repeat) if needed, and runs the frozen confirmatory analysis `scripts/analysis.py` (unchanged) on them. This takes
   about three minutes on one CPU core (2,000 bootstrap resamples, 10,000 sign-flip permutations, frozen seeds).
2. Checks that the regenerated `analysis.md` is byte-identical to `aggregate_results/full/analysis/analysis.md`
   (source of Tables 1, 2 and S7, including bootstrap intervals and permutation p-values) and that
   `analysis_reps.csv` has the archived SHA-256.
3. Checks the 50 counts of Table 3 against the aggregate external table `results/revision/A7_external_counts.csv`.

It prints PASS or FAIL for each check and exits with code 0 only if all pass.
