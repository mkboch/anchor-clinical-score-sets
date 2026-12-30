"""REVISION R1 Round 2, R2-A1: oracle-study provenance (post hoc; DEFINITIONS.md R2-A1). CPU only, read-only.

    python -I scripts/revision/r2_a1_oracle.py
"""
from __future__ import annotations

import csv
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
from anchorcalc.generator import generate, to_evidence  # noqa: E402
from anchorcalc.rules import RULES, INDEX, WINDOW  # noqa: E402

HEADER = "# REVISION R1 Round 2 — post hoc (R2-A1 oracle provenance)"
ORACLE = {"natural": dict(dirname="oracle_natural", kw=dict(families=("F1", "F2", "F3"))),
          "hard": dict(dirname="oracle_hard", kw=dict(families=("F4",))),
          "stress": dict(dirname="oracle_stress", kw=dict(families=("F1", "F2", "F3"), stress=True))}
SEED = 20261220


def eligible_misassign(case) -> bool:
    """As coded in oracle_study.perturb('misassign_one'): a timed (INDEX/WINDOW) observation with an anchor, and > 1 anchor."""
    ev = to_evidence(case)
    rule = RULES[case["rule"]]
    timed = [o for o in ev.obs if rule.var(o.var).scope in (INDEX, WINDOW) and o.anchor]
    return bool(timed) and len(ev.anchors) > 1


def fingerprint(c):
    return json.dumps([c["rule"], c["truth"]], sort_keys=True)


def archived_keys(dirname):
    p = C.ARCHIVE / "results" / dirname / "oracle_rows.csv"
    with open(p, newline="") as fh:
        rows = [r for r in csv.DictReader(fh) if r["cond"] == "gold_evidence" and r["method"] == "ANCHOR"]
    return [(r["family"], r["variant"], r["rule"]) for r in rows], rows


def git_log(path):
    out = subprocess.run(["git", "log", "--format=%h %aI %s", "--", path], cwd=C.ARCHIVE, capture_output=True,
                         text=True).stdout.strip().splitlines()
    return out


def main():
    data = {}
    for sp in ("dev", "dev_hard", "pilot2", "test", "test_hard", "test_stress"):
        with open(C.DATA / f"{sp}.jsonl", encoding="utf-8") as fh:
            data[sp] = [json.loads(x) for x in fh]
    p1 = set((C.ROOT / "archive" / "v2.1" / "pilot1_families.txt").read_text().split())
    data["pilot1"] = [c for c in data["dev"] if c["family"] in p1]
    fp = {sp: {fingerprint(c) for c in cs} for sp, cs in data.items()}
    notes = {sp: {(c["rule"], c["variant"], c["note"]) for c in cs} for sp, cs in data.items()}
    L = ["## R2-A1. Oracle-study provenance (post hoc)", ""]
    rows_out = []
    ok_all = True
    for name, spec in ORACLE.items():
        keys, arch = archived_keys(spec["dirname"])
        nfam = len({k[0] for k in keys}) // len({k[2] for k in keys})     # families per rule
        cases = generate(nfam, SEED, **spec["kw"])
        regen = [(c["family"], c["variant"], c["rule"]) for c in cases]
        match = sorted(regen) == sorted(keys)
        ok_all &= match
        per_rule = Counter(c["rule"] for c in cases)
        per_view = Counter(c["variant"] for c in cases)
        elig = sum(eligible_misassign(c) for c in cases)
        mis_n = sum(1 for r in csv.DictReader(open(C.ARCHIVE / "results" / spec["dirname"] / "oracle_rows.csv"))
                    if r["cond"] == "misassign_one" and r["method"] == "ANCHOR")
        ov = {sp: sum(fingerprint(c) in fp[sp] for c in cases) for sp in fp}
        ovn = {sp: sum((c["rule"], c["variant"], c["note"]) in notes[sp] for c in cases) for sp in notes}
        idshare = {sp: len({c["family"] for c in cases} & {c["family"].split(":", 1)[-1] for c in data[sp]})
                   for sp in data}
        log = git_log(f"results/{spec['dirname']}")
        rows_out.append({"oracle": name, "seed": SEED, "families_per_rule": nfam, "rules": len(per_rule),
                         "families": len({(c["rule"], c["family"]) for c in cases}), "cases": len(cases),
                         "regenerated_equals_archived": int(match), "misassign_eligible": elig,
                         "misassign_rows_archived": mis_n,
                         **{f"content_overlap_{sp}": ov[sp] for sp in ov},
                         **{f"note_overlap_{sp}": ovn[sp] for sp in ovn},
                         **{f"shared_family_ids_{sp}": idshare[sp] for sp in idshare},
                         "first_commit": log[-1] if log else "", "last_commit": log[0] if log else ""})
        L += [f"### Oracle {name}", "",
              f"- Seed {SEED}; {nfam} families per rule × {len(per_rule)} rules; {len(cases)} cases.",
              f"- Cases per rule: {dict(per_rule)}; per view: {dict(per_view)}.",
              f"- Regenerated (family, variant, rule) list equals the archived gold-evidence rows: **{match}**.",
              f"- `misassign_one`-eligible cases: {elig}; archived misassign_one ANCHOR rows: {mis_n}.",
              f"- Content overlap (identical rule + latent truth) with: " + ", ".join(f"{k} {v}" for k, v in ov.items()) + ".",
              f"- Identical note text (same rule and view) with: " + ", ".join(f"{k} {v}" for k, v in ovn.items()) + ".",
              f"- Shared family ids (uninformative; ids are reused across generations): " +
              ", ".join(f"{k} {v}" for k, v in idshare.items()) + ".",
              f"- Archived outputs, git history (newest first): " + "; ".join(log) + ".", ""]
    L += ["First held-out inference: 2026-12-21T23:12:50-05:00 (B1).", "",
          f"Pass criterion (regeneration equals archive for every oracle set): **{ok_all}**."]
    p1_ = C.write_csv(C.OUT / "PH_A1_oracle.csv", rows_out, list(rows_out[0]), header=HEADER)
    p2_ = C.write_text(C.OUT / "PH_A1_oracle.md", "\n".join(L) + "\n", header=HEADER)
    C.log_step("python -I scripts/revision/r2_a1_oracle.py", [], [p1_, p2_], f"R2-A1 pass={ok_all}")
    print("\n".join(L))
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
