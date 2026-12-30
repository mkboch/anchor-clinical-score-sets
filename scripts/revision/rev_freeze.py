"""REVISION R1 Phase C freeze: hashes the revision protocol, new prompts/routes, analysis script and tests, plus
the files they depend on, and chains the v2.3 and post-study freeze manifests.

    python -I scripts/revision/rev_freeze.py create            # stage = candidate
    python -I scripts/revision/rev_freeze.py verify
    python -I scripts/revision/rev_freeze.py approve --by NAME   # the AUTHOR only, after written approval

Stage "approved" is required by run_vllm_rev.py for GPU runs.
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "REVISION_FREEZE.json"
PS_FREEZE = Path.home() / "ANCHOR_v2.2" / "ps_code" / "PS_FREEZE.json"
FILES = [
    "PROTOCOL_REVISION_R1.md",
    "scripts/revision/c_prompts.py", "scripts/revision/run_vllm_rev.py", "scripts/revision/c_score.py",
    "scripts/revision/rev_freeze.py", "scripts/revision/common.py", "tests/revision/test_phase_c.py",
    "results/revision/C_fewshot_examples.json",
    # frozen dependencies (unchanged; hashed again here so the chain is explicit)
    "anchorcalc/llm_io.py", "anchorcalc/metrics.py", "anchorcalc/stats.py", "anchorcalc/rules.py",
    "configs/models.yaml", "data/test.jsonl", "data/test_hard.jsonl", "data/test_stress.jsonl", "data/dev.jsonl",
    "data/pilot2.jsonl", "archive/v2.1/pilot1_families.txt", "FREEZE_FINAL.json",
]


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _combined(files, chain):
    h = hashlib.sha256()
    for k in sorted(files):
        h.update(f"{k}:{files[k]}\n".encode())
    for k in sorted(chain):
        h.update(f"chain:{k}:{chain[k]}\n".encode())
    return h.hexdigest()


def create():
    files = {f: _sha(ROOT / f) for f in FILES}
    chain = {"v2.3 FREEZE_FINAL.json combined": json.loads((ROOT / "FREEZE_FINAL.json").read_text()).get("combined_sha256")
             or json.loads((ROOT / "FREEZE_FINAL.json").read_text()).get("combined"),
             "v2.3 FREEZE_FINAL.json file": _sha(ROOT / "FREEZE_FINAL.json"),
             "post-study PS_FREEZE.json file": _sha(PS_FREEZE)}
    m = {"stage": "candidate", "created": dt.datetime.now().astimezone().isoformat(timespec="seconds"),
         "files": files, "chain": chain, "combined_sha256": _combined(files, chain), "approved_by": None}
    MANIFEST.write_text(json.dumps(m, indent=2))
    return m["combined_sha256"]


def verify(strict=True):
    m = json.loads(MANIFEST.read_text())
    bad = [f for f, h in m["files"].items() if _sha(ROOT / f) != h]
    if _sha(PS_FREEZE) != m["chain"]["post-study PS_FREEZE.json file"]:
        bad.append("PS_FREEZE.json")
    if _combined(m["files"], m["chain"]) != m["combined_sha256"]:
        bad.append("combined")
    if bad and strict:
        raise SystemExit(f"REVISION FREEZE MISMATCH: {bad}")
    return m["combined_sha256"] if not bad else None


def require_approved():
    m = json.loads(MANIFEST.read_text())
    if m.get("stage") != "approved":
        raise SystemExit("revision freeze not approved by the author: GPU runs are not allowed")


def approve(by):
    h = verify(strict=True)
    m = json.loads(MANIFEST.read_text())
    m.update(stage="approved", approved_by=by, approved=dt.datetime.now().astimezone().isoformat(timespec="seconds"))
    MANIFEST.write_text(json.dumps(m, indent=2))
    return h


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("create", "verify", "approve"))
    ap.add_argument("--by")
    a = ap.parse_args()
    if a.cmd == "create":
        print("created (candidate):", create())
    elif a.cmd == "verify":
        h = verify(strict=False)
        stage = json.loads(MANIFEST.read_text())["stage"]
        print(f"ok: {h} (stage {stage})" if h else "MISMATCH")
        sys.exit(0 if h else 1)
    else:
        if not a.by:
            raise SystemExit("--by NAME required")
        print("approved:", approve(a.by))
