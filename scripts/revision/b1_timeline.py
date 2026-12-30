"""REVISION R1 B1: amendment timeline and deposit package (prepared, NOT uploaded). DEFINITIONS.md B1.

    python -I scripts/revision/b1_timeline.py
"""
from __future__ import annotations

import datetime as dt
import json
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

TAGS = ("v2.2-pilot2-freeze", "v2.2.1-pilot2-freeze", "v2.3-final-freeze")
FILES = ("CHANGELOG_v2.2.md", "CHANGELOG_v2.3.md", "PROTOCOL_v2.3.md")


def git(*a):
    return subprocess.run(["git", *a], cwd=C.ROOT, capture_output=True, text=True, check=True).stdout.strip()


def amendments():
    out = {}
    for fn in ("CHANGELOG_v2.2.md", "CHANGELOG_v2.3.md"):
        for line in (C.ROOT / fn).read_text(encoding="utf-8").splitlines():
            m = re.match(r"^\| (A\d{1,2}) \|(.*)$", line)
            if m and m.group(1) not in out:
                cells = [c.strip() for c in m.group(2).split("|")]
                desc = cells[1] if re.fullmatch(r"(D\d.*|E\d.*|new|—|safeguard.*|\d.*)", cells[0]) and len(cells) > 1 else cells[0]
                desc = re.sub(r"\*\*", "", desc)
                out[m.group(1)] = (fn, desc.split(". ")[0][:160])
    return dict(sorted(out.items(), key=lambda kv: int(kv[0][1:])))


def first_held_out():
    starts = []
    for meta in sorted((C.HOME / "ANCHOR_v2.2" / "full" / "runs").rglob("test*.meta.json")):
        starts.append((json.loads(meta.read_text())["started"], str(meta)))
    return min(starts)


def main():
    tagc = {t: git("rev-parse", f"{t}^{{commit}}") for t in TAGS}
    first, first_file = first_held_out()
    t0 = dt.datetime.fromisoformat(first).replace(tzinfo=dt.timezone(dt.timedelta(hours=-5)))  # server local time, EST
    rows = []
    for aid, (src, desc) in amendments().items():
        pat = rf"(^|[^0-9A-Za-z]){aid}([^0-9]|$)"
        log = git("log", "--reverse", "--format=%H|%aI", "-G", pat, "v2.3-final-freeze", "--", *FILES).splitlines()
        if not log:
            rows.append({"id": aid, "description": desc, "source": src, "commit": "NOT FOUND", "commit_time": "",
                         "freeze_entered": "", "before_first_held_out_inference": ""})
            continue
        h, ts = log[0].split("|")
        entered = next((t for t in TAGS if subprocess.run(["git", "merge-base", "--is-ancestor", h, tagc[t]],
                                                          cwd=C.ROOT).returncode == 0), "")
        before = dt.datetime.fromisoformat(ts) < t0
        rows.append({"id": aid, "description": desc, "source": src, "commit": h[:7], "commit_time": ts,
                     "freeze_entered": entered, "before_first_held_out_inference": "yes" if before else "no"})
    p1 = C.write_csv(C.OUT / "B1_amendment_timeline.csv", rows,
                     ["id", "description", "source", "commit", "commit_time", "freeze_entered", "before_first_held_out_inference"])
    reg = subprocess.run(["grep", "-rIl", "-i", "-E", r"osf\.io|clinicaltrials\.gov|zenodo|aspredicted|preregist|pre-regist",
                          "--exclude-dir=results", "--exclude-dir=revision", "--exclude-dir=deposit", "."], cwd=C.ROOT, capture_output=True, text=True).stdout.split()
    L = ["## B1. Amendment timeline (provenance facts from git; post hoc)", "",
         f"First held-out inference: **{first}** (server local time, EST, UTC−5), the earliest `started` field among "
         f"`full/runs/*/test*.meta.json` (`{first_file}`); the matching vLLM log `full/logs/test.gpt-oss-120b.rep0.log` "
         "begins at 12-21 23:12:01 (engine start).", "",
         "Commit = first commit on the history of `v2.3-final-freeze` whose changes to CHANGELOG_v2.2.md, CHANGELOG_v2.3.md "
         "or PROTOCOL_v2.3.md add the id. Freeze entered = first freeze tag containing that commit "
         f"({', '.join(f'{t} → {tagc[t][:7]}' for t in TAGS)}).", "",
         "| id | description | commit | commit time | freeze entered | before first held-out inference |",
         "|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| {r['id']} | {r['description']} | {r['commit']} | {r['commit_time']} | {r['freeze_entered']} | "
                 f"{r['before_first_held_out_inference']} |")
    other = [f for f in reg if "build_plan_pdf" not in f]
    L += ["", "**Public registry.** " + (
        "The protocol was frozen and hashed locally but was not deposited in a public registry before held-out inference."
        if not other else f"Possible registry references found: {other} — author to check.") +
          (" The only textual hit is the research-plan builder `docs/build_plan_pdf.py` line 95 (\"a pre-registered pilot\"), "
           "plan wording with no registry identifier, URL or deposit record; it is not evidence of a public registration. "
           "AUTHOR TO CONFIRM that no registration exists outside the archive." if any("build_plan_pdf" in f for f in reg) else ""),
          "", "Hashes prove content identity, not timing; commit timestamps are author-controlled (set by the committing machine)."]
    p2 = C.write_text(C.OUT / "B1_amendment_timeline.md", "\n".join(L))
    # deposit package (prepared only)
    dep = C.ROOT / "deposit"
    stage = dep / "stage"
    if stage.exists():
        shutil.rmtree(stage)
    (stage / "data").mkdir(parents=True)
    for f in ("FREEZE_FINAL.json", "PROTOCOL_v2.3.md", "CHANGELOG_v2.2.md", "CHANGELOG_v2.3.md", "RULE_AUDIT.md", "README.md"):
        shutil.copy2(C.ROOT / f, stage / f)
    shutil.copy2(C.PS / "PS_FREEZE.json", stage / "PS_FREEZE.json")
    shutil.copy2(p1, stage / "B1_amendment_timeline.csv")
    shutil.copy2(p2, stage / "B1_amendment_timeline.md")
    subprocess.run(["git", "bundle", "create", str(stage / "anchor_history_to_v2.3-final-freeze.bundle"), "v2.3-final-freeze"],
                   cwd=C.ROOT, check=True, capture_output=True)
    for s in ("test", "test_hard", "test_stress", "dev", "dev_hard", "pilot2"):
        if (C.DATA / f"{s}.jsonl").exists():
            shutil.copy2(C.DATA / f"{s}.jsonl", stage / "data" / f"{s}.jsonl")
    for d in ("anchorcalc", "scripts", "tests", "configs"):
        shutil.copytree(C.ROOT / d, stage / "implementation" / d, ignore=shutil.ignore_patterns("__pycache__", "revision"))
    agg = stage / "aggregate_results"
    agg.mkdir()
    for rel in ("analysis/analysis.md", "compute/compute.md", "compute/run_accounting.csv", "RAW_SHA256_MANIFEST.txt",
                "test/coverage.test.json", "test_hard/coverage.test_hard.json", "test_stress/coverage.test_stress.json"):
        tgt = agg / "full" / rel
        tgt.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(C.FULL / rel, tgt)
    for rel in ("ps_scores/CONVENTION_MATCHED.md", "ps_scores/SUMMARY_v23_c1_d.md", "compute/GPU_ACCOUNTING.md"):
        tgt = agg / "post_study" / rel
        tgt.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(C.PS / "results_ps" / rel, tgt)
    (stage / "README_DEPOSIT.md").write_text("""# ANCHOR v2.3 revision deposit (PREPARED, NOT UPLOADED)

The author uploads this package; nothing here was sent to any external service.

| item | what it proves | what it does not prove |
|---|---|---|
| FREEZE_FINAL.json, PS_FREEZE.json | the hashed content of every frozen file (code, prompts, data, gates, analysis) at the v2.3 final freeze and the post-study freeze | when the hashes were computed (hashes prove content identity, not timing) |
| PROTOCOL_v2.3.md, CHANGELOG_*.md | the frozen protocol text and amendment history A1–A29 | that it was publicly registered (it was not: frozen and hashed locally only) |
| B1_amendment_timeline.* | the git commit in which each amendment first appears and the freeze that contains it, relative to the first held-out inference timestamp | independent timing: commit timestamps and run-metadata times are set by the author's machine |
| anchor_history_to_v2.3-final-freeze.bundle | the full repository history up to tag v2.3-final-freeze (`git clone` the bundle) | anything after the freeze (results were committed later on branch v2.3-amendment) |
| data/ | the synthetic benchmark cases with gold metadata (no real patients) | external MedCalc note texts, which are excluded |
| implementation/ | the frozen implementation (anchorcalc, scripts, tests, configs) | the revision scripts (separate package) |
| aggregate_results/ | aggregate analysis tables, coverage, compute accounting, raw-output hash manifest, post-study aggregate tables | per-case external outputs (excluded: patient-level external outputs) |

Excluded by design: MedCalc-Bench note texts, all per-case external outputs, raw model outputs (their SHA-256 values are in
aggregate_results/full/RAW_SHA256_MANIFEST.txt), credentials, and any MIMIC data (none was used).
""", encoding="utf-8")
    zp = dep / "anchor_revision_deposit.zip"
    if zp.exists():
        zp.unlink()
    with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(stage.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(stage))
    bad = [n for n in zipfile.ZipFile(zp).namelist() if re.search(r"medcalc_(test|train)\.jsonl|external/|case_level", n)]
    L += ["", f"**Deposit package (prepared, not uploaded):** `deposit/anchor_revision_deposit.zip`, sha256 `{C.sha256(zp)}`, "
          f"{len(zipfile.ZipFile(zp).namelist())} files; excluded-content check: {'PASS' if not bad else bad}."]
    p2 = C.write_text(C.OUT / "B1_amendment_timeline.md", "\n".join(L))
    shutil.rmtree(stage)
    print("\n".join(L))
    C.log_step("python -I scripts/revision/b1_timeline.py", [C.ROOT / f for f in FILES], [p1, p2, zp],
               "B1 amendment timeline and deposit package (not uploaded)")


if __name__ == "__main__":
    main()
