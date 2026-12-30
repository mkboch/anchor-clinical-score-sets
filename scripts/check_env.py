"""Verify the CPU analysis environment against requirements-cpu.txt (v2.3 A28).

    python -I scripts/check_env.py            # exit 1 on any missing or mismatched package
Scoring, gating, analysis and the test suite must run in an environment that passes this check.
"""
import sys
from importlib import metadata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def pins():
    out = {}
    for line in (ROOT / "requirements-cpu.txt").read_text().splitlines():
        line = line.split("#")[0].strip()
        if line:
            name, ver = line.split("==")
            out[name.strip()] = ver.strip()
    return out


def check():
    problems = []
    for name, ver in pins().items():
        try:
            have = metadata.version(name)
        except metadata.PackageNotFoundError:
            problems.append(f"{name}: not installed (need {ver})")
            continue
        if have != ver:
            problems.append(f"{name}: {have} installed, {ver} pinned")
    if sys.version_info[:2] != (3, 12):
        problems.append(f"python {sys.version.split()[0]}: 3.12 expected")
    return problems


if __name__ == "__main__":
    p = check()
    print("CPU environment OK: " + ", ".join(f"{k}=={v}" for k, v in pins().items()) if not p else "\n".join(p))
    sys.exit(1 if p else 0)
