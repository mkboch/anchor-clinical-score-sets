"""REVISION R1 Phase C: prompts for the stronger direct baselines (prespecified in PROTOCOL_REVISION_R1.md).

B0-FS (route direct_fs): the FROZEN B0 prompt (anchorcalc.llm_io.prompts(case)["direct"], unchanged) preceded by
three worked examples per rule as prior chat turns. Each example is a development case rendered with the same
frozen B0 template (user turn) and a deterministic worked answer (assistant turn): timepoints, per-timepoint
supported scores from the gold reference, undocumented variables, and the full set answer in the B0 JSON format.
No model wrote any example.

Example selection (fixed; never looks at model output): eligible families = data/dev.jsonl families that are
not Pilot 1 families (archive/v2.1/pilot1_families.txt) and not Pilot 2 families (data/pilot2.jsonl); never test,
hard or stress (different files). Per rule, in ascending family-id order:
  1. determinate:          first eligible family whose `full_conv` case has |gold| = 1;
  2. timepoint-dependent:  first eligible family whose `full_all` case is timepoint-dependent (a different
                           family from 1 if possible);
  3. missing evidence:     first eligible family whose `missing` case has |gold| > 1 (different from 1 and 2 if
                           possible).
B0-SC (route direct_sc): the frozen B0 prompt unchanged, sampled k = 5 times (temperature 0.7, top-p 0.95,
seeds 0-4).
"""
from __future__ import annotations

import json
import sys
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from anchorcalc.llm_io import prompts  # noqa: E402  (frozen B0 prompt)
from anchorcalc.rules import RULES  # noqa: E402

DEV = ROOT / "data" / "dev.jsonl"
PILOT2 = ROOT / "data" / "pilot2.jsonl"
PILOT1 = ROOT / "archive" / "v2.1" / "pilot1_families.txt"
K_SC, SC_TEMPERATURE, SC_TOP_P, SC_SEEDS = 5, 0.7, 0.95, (0, 1, 2, 3, 4)
KINDS = ("determinate", "timepoint-dependent", "missing evidence")


@lru_cache(maxsize=1)
def eligible_cases():
    p1 = {x.strip() for x in open(PILOT1, encoding="utf-8") if x.strip()}
    p2 = {json.loads(x)["family"] for x in open(PILOT2, encoding="utf-8")}
    cases = [json.loads(x) for x in open(DEV, encoding="utf-8")]
    return [c for c in cases if c["family"] not in p1 and c["family"] not in p2 and c["family"].startswith("dev:")]


@lru_cache(maxsize=None)
def select_examples(rule_name):
    """Three (kind, case) pairs for one rule, by the fixed selection rule."""
    by_fam = {}
    for c in eligible_cases():
        if c["rule"] == rule_name:
            by_fam.setdefault(c["family"], {})[c["variant"]] = c
    fams = sorted(by_fam)
    tests = (("full_conv", lambda c: len(c["gold"]) == 1),
             ("full_all", lambda c: bool(c["strata"]["timepoint_dependent"])),
             ("missing", lambda c: len(c["gold"]) > 1))
    chosen, used = [], set()
    for kind, (variant, ok) in zip(KINDS, tests):
        cands = [f for f in fams if variant in by_fam[f] and ok(by_fam[f][variant])]
        pick = next((f for f in cands if f not in used), cands[0] if cands else None)
        if pick is None:
            raise ValueError(f"no eligible {kind} example for {rule_name}")
        used.add(pick)
        chosen.append((kind, by_fam[pick][variant]))
    return tuple(chosen)


def _fmt(scores, scale):
    vals = [s / scale for s in sorted(scores)]
    return [int(v) if float(v).is_integer() else v for v in vals]


def worked_answer(case):
    """Deterministic worked reasoning from the gold reference (no model)."""
    rule = RULES[case["rule"]]
    cur = sorted((a for a in case["anchors"] if a["episode"] == "current"), key=lambda a: a["time_h"])
    prior = [a for a in case["anchors"] if a["episode"] != "current"]
    lab = {a["id"]: a["label"] for a in case["anchors"]}
    lines = ["Timepoints in the current episode: " + ("; ".join(f"{a['label']} ({a['time_h']:g} h)" for a in cur)
                                                    if cur else "none stated (the presentation is the standard timepoint)") + "."]
    if prior:
        lines.append("Earlier encounters (history only, not scoring timepoints): " + "; ".join(a["label"] for a in prior) + ".")
    task = case.get("task")
    if task == "requested":
        lines.append(f"The question names one timepoint: {lab.get(case['requested'], case['requested'])}.")
    elif task == "convention":
        lines.append("The question asks for the standard timepoint, the earliest current-episode timepoint.")
    else:
        lines.append("The question asks for every score supported at any current-episode timepoint.")
    tim = {a["id"]: a["time_h"] for a in case["anchors"]}
    for aid, s in sorted(case["gold_per_anchor"].items(), key=lambda kv: tim.get(kv[0], 0.0)):
        lines.append(f"At {lab.get(aid, 'the presentation')}: the documented findings support {_fmt(s, rule.scale)}.")
    documented = {f["var"] for f in case["facts"]}
    missing = [v.name for v in rule.vars if v.name not in documented]
    if missing:
        lines.append("Never documented (unknown, may take any value): " + ", ".join(missing) + ".")
    g = _fmt(case["gold"], rule.scale)
    lines.append(f"Possible scores: {g}.")
    lines.append(json.dumps({"status": "determinate" if len(g) == 1 else "ambiguous", "possible_scores": g}))
    return "\n".join(lines)


def direct_fs_messages(case):
    """B0-FS: three worked examples (prior chat turns) + the frozen B0 prompt for this case, unchanged."""
    msgs = []
    for _, ex in select_examples(case["rule"]):
        msgs += [{"role": "user", "content": prompts(ex)["direct"][0]["content"]},
                 {"role": "assistant", "content": worked_answer(ex)}]
    return msgs + prompts(case)["direct"]


def direct_sc_messages(case):
    """B0-SC: the frozen B0 prompt, unchanged."""
    return prompts(case)["direct"]


def example_manifest():
    return {r: [{"kind": k, "id": f'{c["family"]}|{c["variant"]}', "gold": c["gold"]} for k, c in select_examples(r)]
            for r in RULES}


# ------------------------------------------------------------------ B0-SC aggregation (prespecified)
def aggregate_union(sets):
    """Union of the valid sample answers; None (invalid) if no sample is valid."""
    valid = [s for s in sets if s is not None and len(s) > 0]
    return frozenset().union(*valid) if valid else None


def aggregate_majority(sets):
    """Most frequent valid answer set; ties -> smallest set, then lexicographically smallest sorted tuple;
    None (invalid) if no sample is valid."""
    valid = [frozenset(s) for s in sets if s is not None and len(s) > 0]
    if not valid:
        return None
    counts = {}
    for s in valid:
        counts[s] = counts.get(s, 0) + 1
    return min(counts, key=lambda s: (-counts[s], len(s), tuple(sorted(s))))


if __name__ == "__main__":
    print(json.dumps(example_manifest(), indent=1))
