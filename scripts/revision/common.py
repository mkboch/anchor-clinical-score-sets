"""REVISION R1 shared helpers: paths to the frozen archive (read-only), loaders, output headers, log.

Nothing here writes outside results/revision/ or REVISION_LOG.md. The frozen archive is only read.
"""
from __future__ import annotations

import csv
import datetime as _dt
import hashlib
import json
import os
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]                 # the revision-r1 worktree
sys.path.insert(0, str(ROOT))
HOME = Path(os.path.expanduser("~"))
ARCHIVE = Path(os.environ.get("ANCHOR_ARCHIVE", HOME / "ANCHOR_v2.2" / "code"))        # v2.3-amendment worktree
PS = Path(os.environ.get("ANCHOR_PS", HOME / "ANCHOR_v2.2" / "ps_code"))               # post-study worktree
FULL = ARCHIVE / "results" / "full"
ROWS = {s: FULL / s / f"llm_rows.{s}.csv" for s in ("test", "test_hard", "test_stress")}
DATA = ROOT / "data"
EXT_CASES = PS / "results_ps" / "ps_scores" / "case_level_v23_c1_d.csv"
OUT = ROOT / "results" / "revision"
LOG = ROOT / "REVISION_LOG.md"
SEED = 20261228
N_BOOT, N_PERM = 2000, 10000
CONFIGS = ("gemma-4-31b", "gpt-oss-120b", "muse-glimmer-1.5-30b", "qwen4-35b-a3b", "qwen4-35b-a3b-none")
SHORT = {"gemma-4-31b": "Gemma", "gpt-oss-120b": "gpt-oss", "muse-glimmer-1.5-30b": "Glimmer",
         "qwen4-35b-a3b": "Qwen low", "qwen4-35b-a3b-none": "Qwen none"}
HEADER_AB = "# REVISION R1 — post hoc analysis of archived outputs (Phase A/B)"


def sha256(path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_rows(split, rep="0", methods=None):
    """Archived per-case rows for one split; repeat 0 unless rep=None (all repeats)."""
    out = []
    with open(ROWS[split], newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if rep is not None and r["rep"] != rep:
                continue
            if methods is not None and r["method"] not in methods:
                continue
            out.append(r)
    return out


def load_cases(split):
    with open(DATA / f"{split}.jsonl", encoding="utf-8") as fh:
        return {(c["family"], c["variant"]): c for c in map(json.loads, fh)}


def parse_set(s):
    """'{1,2}' / '1|2' / '[1, 2]' / '' -> frozenset of floats; None for invalid / abstain markers."""
    if s is None:
        return None
    s = str(s).strip()
    if s in ("", "None", "n/a", "invalid", "abstain"):
        return None
    s = s.strip("{}[]()")
    if not s:
        return frozenset()
    parts = [p for p in s.replace("|", ",").replace(";", ",").split(",") if p.strip()]
    try:
        return frozenset(float(p) for p in parts)
    except ValueError:
        return None


def write_text(path, text, header=HEADER_AB):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    body = text if text.startswith(header) else header + "\n\n" + text
    path.write_text(body if body.endswith("\n") else body + "\n", encoding="utf-8")
    return path


def write_csv(path, rows, fields, header=HEADER_AB):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as fh:
        fh.write(header + "\n")
        w = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow(r)
    return path


def read_csv(path):
    """Read a revision CSV (skips the leading '# REVISION' header line)."""
    with open(path, newline="", encoding="utf-8") as fh:
        first = fh.readline()
        if not first.startswith("#"):
            fh.seek(0)
        return list(csv.DictReader(fh))


def log_step(command, inputs, outputs, result):
    ts = _dt.datetime.now().astimezone().isoformat(timespec="seconds")
    lines = [f"### {ts}", f"- command: `{command}`"]
    for p in inputs:
        lines.append(f"- input: `{p}` sha256 `{sha256(p)}`")
    for p in outputs:
        lines.append(f"- output: `{p}` sha256 `{sha256(p)}`")
    lines += [f"- result: {result}", ""]
    with open(LOG, "a", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


def by_key(rows):
    """{(model, method): {(family, variant): row}}"""
    d = defaultdict(dict)
    for r in rows:
        d[(r["model"], r["method"])][(r["family"], r["variant"])] = r
    return d
