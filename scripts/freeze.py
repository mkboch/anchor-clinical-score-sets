"""Protocol freeze (v2.2 A14; v2.3 A27: final freeze with investigator approval).

    python -I scripts/freeze.py create                 # writes FREEZE_FINAL.json, stage "final-candidate"
    python -I scripts/freeze.py verify                 # hashes unchanged since create?
    python -I scripts/freeze.py approve --by "<name>"  # INVESTIGATORS ONLY, after reviewing the package:
                                                       # re-verifies and sets stage "final"
    python -I scripts/freeze.py status

The freeze covers prompts and parsing (llm_io.py), rules and semantics, executor and baselines, the
hardened variant, gold, generator, metrics, statistics, gate and analysis definitions, the model
registry, the pinned CPU analysis dependencies, the protocol, the full-study runner and instruction,
and every data file. run_vllm.py refuses frozen runs unless the freeze verifies AND its stage is
"final". The Pilot 2 freeze (FREEZE_PILOT2.json, combined b17167b8...) is archived in archive/v2.2.1/;
it no longer verifies against this tree by design (v2.3 changes code).
"""
import hashlib
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT = ROOT / "FREEZE_FINAL.json"
FROZEN = (sorted(str(p.relative_to(ROOT)).replace("\\", "/") for p in (ROOT / "anchorcalc").glob("*.py"))
          + ["scripts/run_vllm.py", "scripts/score_runs.py", "scripts/pilot_gate.py", "scripts/analysis.py",
             "scripts/make_dataset.py", "scripts/freeze.py", "scripts/check_env.py", "configs/models.yaml",
             "requirements-cpu.txt", "PROTOCOL_v2.3.md", "CLAUDE_CODE_FULL.md", "server_tools/full_run.sh",
             "data/MANIFEST.json"])


def _sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def snapshot():
    files = {f: _sha(ROOT / f) for f in FROZEN}
    manifest = json.loads((ROOT / "data/MANIFEST.json").read_text())
    for name, v in manifest.items():
        files[f"data/{name}.jsonl"] = _sha(ROOT / f"data/{name}.jsonl")
        if files[f"data/{name}.jsonl"] != v["sha256"]:
            raise SystemExit(f"data/{name}.jsonl does not match MANIFEST.json")
    combined = hashlib.sha256(json.dumps(files, sort_keys=True).encode()).hexdigest()
    return files, combined


def create(path=DEFAULT):
    files, combined = snapshot()
    Path(path).write_text(json.dumps({"stage": "final-candidate", "protocol": "PROTOCOL_v2.3.md",
                                      "created": time.strftime("%Y-%m-%dT%H:%M:%S"),
                                      "combined_sha256": combined, "files": files}, indent=2))
    print("frozen (candidate):", combined)


def verify(path=DEFAULT, strict=True):
    if not Path(path).exists():
        msg = f"{path} missing: create the freeze before any run"
        if strict:
            raise SystemExit(msg)
        print(msg)
        return None
    frozen = json.loads(Path(path).read_text())
    files, combined = snapshot()
    changed = sorted(f for f in set(files) | set(frozen["files"]) if files.get(f) != frozen["files"].get(f))
    if changed:
        msg = "FREEZE VIOLATION, changed since freeze: " + ", ".join(changed)
        if strict:
            raise SystemExit(msg)
        print(msg)
    return combined


def require_final(path=DEFAULT):
    """Frozen runs need the investigators' approval recorded in the freeze file."""
    stage = json.loads(Path(path).read_text()).get("stage")
    if stage != "final":
        raise SystemExit(f"{Path(path).name} stage is '{stage}': full-study runs need the investigators' "
                         "approval (freeze.py approve --by <name>) after their review of the package")


def approve(by, path=DEFAULT):
    if not by:
        raise SystemExit("approve needs --by <investigator name>")
    combined = verify(path, strict=True)
    data = json.loads(Path(path).read_text())
    if data["combined_sha256"] != combined:
        raise SystemExit("combined hash differs from the candidate; re-create and re-review")
    data.update(stage="final", approved_by=by, approved=time.strftime("%Y-%m-%dT%H:%M:%S"))
    Path(path).write_text(json.dumps(data, indent=2))
    print("final freeze approved:", combined, "by", by)


def status(path=DEFAULT):
    data = json.loads(Path(path).read_text())
    print(data.get("stage"), data["combined_sha256"], data.get("approved_by", ""), data.get("approved", ""))


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "approve":
        approve(sys.argv[sys.argv.index("--by") + 1] if "--by" in sys.argv else None)
    else:
        {"create": create, "verify": lambda: print("ok:", verify()), "status": status}[cmd]()
