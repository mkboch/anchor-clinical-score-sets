# Freeze chain (checked when this package was built)

1. **v2.3 final freeze** — `FREEZE_FINAL.json` (package root), combined hash `a65b105409b35a573557cb826609aff656e634548318238ffc7518a03f9f0850`; file SHA-256 `e642181a59c300b1dbde6de569508e6ad459b6ffc7eaa69cd3e0f3b1c185154a`.
2. **Post-study plan freeze** — `PS_FREEZE.json` (package root), combined hash `f381343edc6c1bdaa8fd9ad25b6414597d1ee36866e8ffb5cea795ddcb7f9d32`, created 2026-12-22T12:06:43, base v2.3 freeze `a65b105409b35a573557cb826609aff656e634548318238ffc7518a03f9f0850`; file SHA-256 `ec3f72683e28f5d320239fc1cda54053be86d763e809f418642ba0f781818b9d`.
3. **Revision freeze (Phase C)** — `revision/REVISION_FREEZE.json`, combined hash `e6d862308e1d97c747a0064328f55086c3ffb27f10140e2e3d2d547018efbfb8`, stage `approved`, approved 2026-12-28T13:48:44-05:00 by manikm (author; written approval 2026-12-28).
   Its `chain` field records the SHA-256 of both earlier freeze files:
   - v2.3 FREEZE_FINAL.json file: recorded `e642181a59c300b1dbde6de569508e6ad459b6ffc7eaa69cd3e0f3b1c185154a`; matches the packaged file: **True**.
   - post-study PS_FREEZE.json file: recorded `ec3f72683e28f5d320239fc1cda54053be86d763e809f418642ba0f781818b9d`; matches the packaged file: **True**.
   - v2.3 combined hash recorded `a65b105409b35a573557cb826609aff656e634548318238ffc7518a03f9f0850`; matches the combined hash inside FREEZE_FINAL.json: **True**.

Hashes establish content identity, not timing. The revision freeze was made after the original and post-study results were known.
