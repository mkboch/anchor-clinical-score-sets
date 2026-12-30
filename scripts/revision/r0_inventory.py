"""REVISION R1 Phase 0: locate and list archived inputs (with SHA-256) and document the case schema.

    python -I scripts/revision/r0_inventory.py
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

HOME = C.HOME / "ANCHOR_v2.2"


def entry(p, note=""):
    p = Path(p)
    if not p.exists():
        return f"| `{p}` | MISSING | {note} |"
    return f"| `{p}` | `{C.sha256(p)[:16]}…` | {note} |"


def main():
    L = ["## Phase 0 inventory (archived inputs; read-only)", "",
         "| path | sha256 (prefix) | note |", "|---|---|---|"]
    L.append(entry(C.ROOT / "PROTOCOL_v2.3.md", "frozen protocol (v2.3-final-freeze)"))
    L.append(entry(C.ROOT / "FREEZE_FINAL.json", "v2.3 freeze manifest"))
    L.append(entry(C.PS / "PS_FREEZE.json", "post-study freeze manifest"))
    for s in ("test", "test_hard", "test_stress", "dev", "pilot2"):
        L.append(entry(C.DATA / f"{s}.jsonl", "case file with gold metadata"))
    L.append(entry(C.PS / "data" / "medcalc_test.jsonl", "external case file (post-study worktree; contains note texts, never packaged)"))
    for s, p in C.ROWS.items():
        L.append(entry(p, f"per-case rows, {s} (all methods; reps 0–2 for qwen4-35b-a3b, gpt-oss-120b on test)"))
    L.append(entry(C.FULL / "analysis" / "analysis.md", "frozen analysis output (Tables S7–S13 source)"))
    L.append(entry(C.FULL / "RAW_SHA256_MANIFEST.txt", "raw-output manifest"))
    L.append(entry(C.FULL / "error_analysis" / "error_cases.csv", "archived error review (376 case-repeats)"))
    L.append(entry(C.FULL / "compute" / "run_accounting.csv", "run accounting"))
    L.append(entry(C.EXT_CASES, "external per-case outputs: ANCHOR, C1, ANCHOR-D, B1, B1-D, B0-C, original B0"))
    L.append(entry(C.PS / "results_ps" / "ps_scores" / "CONVENTION_MATCHED.md", "post-study convention-matched table"))
    runs = sorted((HOME / "full" / "runs").rglob("*.jsonl"))
    L += ["", f"Raw synthetic outputs: {len(runs)} JSONL files under `{HOME / 'full' / 'runs'}` (extraction JSONs are the "
          "`*.extract.r*.jsonl` and `*.extract_h*` files); per-file hashes are in RAW_SHA256_MANIFEST.txt.", ""]
    ext = sorted((HOME / "external" / "medcalc_runs").rglob("*.jsonl")) + sorted((HOME / "post_study" / "runs").rglob("*.jsonl"))
    L += [f"Raw external outputs: {len(ext)} JSONL files under `external/medcalc_runs` and `post_study/runs` "
          "(not copied into any package: patient-level external outputs).", ""]
    logs = sorted((HOME / "full" / "logs").glob("*.rep*.log"))
    L += [f"Run logs: {len(logs)} per-job vLLM logs plus scheduler logs under `{HOME / 'full' / 'logs'}`.", ""]
    starts = []
    for meta in sorted((HOME / "full" / "runs").rglob("test*.meta.json")):
        m = json.loads(meta.read_text())
        starts.append((m.get("started"), str(meta)))
    starts.sort()
    L += [f"Earliest held-out inference start (meta `started`): **{starts[0][0]}** in `{starts[0][1]}`; latest: "
          f"{starts[-1][0]} in `{starts[-1][1]}`.", ""]
    # schema
    cases = [json.loads(x) for x in open(C.DATA / "test.jsonl", encoding="utf-8")]
    keys = collections.Counter(k for c in cases for k in c)
    fkeys = collections.Counter(k for c in cases for f in c["facts"] for k in f)
    L += ["## Case schema (data/test.jsonl, 2,760 cases)", "",
          "| field | meaning (from generator / case files) |", "|---|---|",
          "| `family` | family id `split:RULE#NNNN`; resampling unit |",
          "| `variant` | view type: " + ", ".join(f"{k} ({v})" for k, v in collections.Counter(c['variant'] for c in cases).items()) + " |",
          "| `task` | " + ", ".join(f"{k} ({v})" for k, v in collections.Counter(c['task'] for c in cases).items()) + " |",
          "| `requested` | requested anchor id for task `requested` (`pres`/`later`), else null |",
          "| `anchors` | list of {id, label, episode (current/prior), time_h} |",
          "| `gold` | gold score set (union over admissible anchors); Wells in half-point units |",
          "| `gold_per_anchor` | {anchor id: gold set at that anchor} |",
          "| `gold_missing_normal`, `gold_sens_ever` | alternate gold (missing-as-normal; ever-before prior VTE) |",
          "| `facts` | visible gold facts: var, raw, quote, anchor (or null), order; optional event_h, onset, undated, text |",
          "| `truth` | latent truth: demo, timed (per anchor), ever (event hour), look (lookback), active |",
          "| `strata` | coupling_exposed, determinate, timepoint_dependent |",
          "| `rule`, `render_family` | calculator; renderer F1/F2/F3 (natural) or F4 (hard) |", "",
          f"Top-level key counts: {dict(keys)}", "", f"Fact key counts: {dict(fkeys)}", "",
          "Row files add per-method fields (`method`, `model`, `rep`, `pred` with `|`-separated scores or "
          "`invalid`/`abstain`, `exact`, `false_det`, `sound`, `size`, `applicable`, `in_episode_onset`, "
          "`timepoint_dependent`, `coupling_exposed`, `determinate`, extraction metrics)."]
    out = C.write_text(C.OUT / "R0_inventory.md", "\n".join(L))
    print("\n".join(L[:60]))
    C.log_step("python -I scripts/revision/r0_inventory.py", [C.DATA / "test.jsonl"], [out], "inventory and schema written")


if __name__ == "__main__":
    main()
