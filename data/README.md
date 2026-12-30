# data/

The synthetic benchmark is not stored in the repository: it is generated deterministically by the code.

    python -I scripts/make_dataset.py --out data

This writes the six splits (dev, dev_hard, pilot2, test, test_hard, test_stress) and `MANIFEST.json` in about 30 s.
The files are byte-identical to those used in the study; `python -I scripts/freeze.py verify` checks their SHA-256
against the frozen manifest `FREEZE_FINAL.json`.
