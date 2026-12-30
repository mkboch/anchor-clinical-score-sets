"""REVISION R1 A2: initial-assessment restriction (post hoc, descriptive). DEFINITIONS.md A2.

    python -I scripts/revision/a2_initial.py
"""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import stats_rev as S  # noqa: E402

HYP = {  # frozen metric / comparator / stratum definitions (scripts/analysis.py HYP)
    "H1a": ("false_det", "B0-direct", None),
    "H2": ("exact", "B2-marginal", "coupling_exposed"),
    "H2b": ("exact", "B0-direct", "timepoint_dependent"),
    "H5-exact": ("exact", "B5-llm-executor", None),
    "H5-falsedet": ("false_det", "B5-llm-executor", None),
}
SPLITS = ("test", "test_hard", "test_stress")


def timing_class(case):
    """'initial' | 'later' | 'all' (DEFINITIONS A2)."""
    if case["task"] == "all":
        return "all"
    if case["task"] == "convention":
        return "initial"
    cur = [a for a in case["anchors"] if a["episode"] == "current"]
    first = min(cur, key=lambda a: a["time_h"])["id"] if cur else None
    return "initial" if case["requested"] == first else "later"


def main():
    out, counts = [], []
    stop = False
    for split in SPLITS:
        cases = C.load_cases(split)
        cls = {k: timing_class(c) for k, c in cases.items()}
        for rule in sorted({c["rule"] for c in cases.values()}):
            cc = Counter(cls[k] for k, c in cases.items() if c["rule"] == rule)
            counts.append({"split": split, "rule": rule, "initial": cc["initial"], "later": cc["later"],
                           "all": cc["all"], "later_or_all": cc["later"] + cc["all"]})
            if split == "test" and rule in ("PERC", "Wells PE") and (cc["initial"] != 300 or cc["later"] + cc["all"] != 180):
                stop = True
        rows = C.load_rows(split, rep="0", methods={"ANCHOR", "B0-direct", "B2-marginal", "B5-llm-executor"})
        for r in rows:
            r["timing"] = cls[(r["family"], r["variant"])]
        subsets = {"all rules, initial": lambda r: r["timing"] == "initial"}
        for rule in ("PERC", "Wells PE"):
            subsets[f"{rule}, initial"] = (lambda rr: lambda r: r["rule"] == rr and r["timing"] == "initial")(rule)
            subsets[f"{rule}, later (requested-later + all-scores)"] = (
                lambda rr: lambda r: r["rule"] == rr and r["timing"] != "initial")(rule)
        subsets["PERC+Wells, initial"] = lambda r: r["rule"] in ("PERC", "Wells PE") and r["timing"] == "initial"
        subsets["PERC+Wells, later"] = lambda r: r["rule"] in ("PERC", "Wells PE") and r["timing"] != "initial"
        jobs = []
        for name, pred in subsets.items():
            sel = [r for r in rows if pred(r)]
            for m in C.CONFIGS:
                for h, (key, comp, stratum) in HYP.items():
                    st = (lambda r: True) if stratum is None else (lambda r, s=stratum: r[s] == "1")
                    a = [r for r in sel if r["model"] == m and r["method"] == "ANCHOR" and st(r)]
                    b = [r for r in sel if r["model"] == m and r["method"] == comp and st(r)]
                    jobs.append(((split, name, m, h, key, comp), a, b, key))
        res = S.pmap(S.paired, [(a, b, key) for _, a, b, key in jobs])
        for (meta, _, _, _), pr in zip(jobs, res):
            split_, name, m, h, key, comp = meta
            out.append({"split": split_, "subset": name, "config": m, "contrast": h, "metric": key,
                        "comparator": comp, **pr})
    p1 = C.write_csv(C.OUT / "A2_initial_assessment.csv", out,
                     ["split", "subset", "config", "contrast", "metric", "comparator", "diff", "lo", "hi", "p",
                      "est_a", "est_b", "n_cases", "n_families", "discordant", "discordant_families"])
    f = S.fmt
    L = ["## A2. Initial-assessment restriction (post hoc, descriptive; no Holm verdicts)", "",
         "Initial-assessment case = task convention, or task requested with the requested anchor equal to the "
         "earliest current-episode anchor; requested-later and all-scores tasks are 'later'. Contrasts use the "
         "frozen metric/comparator/stratum definitions; family-bootstrap 95% CI (seed 20261228), raw two-sided "
         "family sign-flip p. Repeat 0.", "", "### Case counts", "",
         "| split | rule | initial | requested-later | all-scores | later total |", "|---|---|---|---|---|---|"]
    for c in counts:
        L.append(f"| {c['split']} | {c['rule']} | {c['initial']} | {c['later']} | {c['all']} | {c['later_or_all']} |")
    L += ["", f"Check against the manuscript (natural PERC and Wells: 300 initial, 180 later): "
          f"{'**MISMATCH — stopped**' if stop else 'matches'}.", ""]
    if stop:
        C.write_text(C.OUT / "A2_initial_assessment.md", "\n".join(L))
        print("\n".join(L))
        sys.exit(2)
    for split in SPLITS:
        for name in ("all rules, initial", "PERC+Wells, initial", "PERC+Wells, later", "PERC, initial",
                     "PERC, later (requested-later + all-scores)", "Wells PE, initial",
                     "Wells PE, later (requested-later + all-scores)"):
            L += [f"### {split}: {name}", "", "| contrast | " + " | ".join(C.SHORT[m] for m in C.CONFIGS) + " |",
                  "|---|" + "---|" * len(C.CONFIGS)]
            for h in HYP:
                cells = []
                for m in C.CONFIGS:
                    r = next(x for x in out if x["split"] == split and x["subset"] == name and x["config"] == m
                             and x["contrast"] == h)
                    cells.append("empty" if not r["n_cases"] else
                                 f"{f(r['diff'])} [{f(r['lo'])}, {f(r['hi'])}] p={f(r['p'], 4)} (n={r['n_cases']}, "
                                 f"disc.fam={r['discordant_families']})")
                L.append(f"| {h} | " + " | ".join(cells) + " |")
            L.append("")
    p2 = C.write_text(C.OUT / "A2_initial_assessment.md", "\n".join(L))
    print("\n".join(L[:40]))
    C.log_step("python -I scripts/revision/a2_initial.py", [C.ROWS[s] for s in SPLITS], [p1, p2],
               "A2 initial-assessment contrasts computed; counts match manuscript")


if __name__ == "__main__":
    main()
