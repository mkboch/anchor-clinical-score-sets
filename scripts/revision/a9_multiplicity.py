"""REVISION R1 A9: multiplicity map and global-Holm sensitivity (post hoc). DEFINITIONS.md A9.
Reads A6_contrasts_extended.csv (frozen raw p, verified against the archive) and the archived T1 tables.

    python -I scripts/revision/a9_multiplicity.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
from anchorcalc.stats import holm  # noqa: E402

SUP = ("H1a", "H2", "H1b", "H2b", "H5-exact", "H5-falsedet")
LOWER = {"H1a", "H1b", "H5-falsedet", "S1a", "S1b", "S5-falsedet"}


def main():
    a6 = C.read_csv(C.OUT / "A6_contrasts_extended.csv")
    md = (C.FULL / "analysis" / "analysis.md").read_text(encoding="utf-8")
    rows = []
    for r in a6:
        h, split = r["hypothesis"], r["split"]
        if split == "test":
            cls = "co-primary" if h in ("H1a", "H2") else "prespecified secondary" + (" (hardened ANCHOR-H)" if h.startswith("S") else "")
        elif split == "test_hard":
            cls = "secondary replication (hard)"
        else:
            cls = "descriptive (stress)"
        rows.append({"decision": f"{h} {r['config']} {split}", "hypothesis": h, "config": r["config"], "split": split,
                     "class": cls, "holm_family": "none (non-inferiority)" if h == "H3" else f"{h} × 5 configurations, {split}",
                     "verdict_archived": r["verdict_archived"], "p_raw": r["p_raw"], "p_holm": r["p_holm"]})
    # T1 / T1-H and sensitivity tables from the archived analysis.md (one row per split x config)
    split = None
    heads = {"# Confirmatory": "test", "# Secondary replication": "test_hard", "# Descriptive": "test_stress"}
    block = None
    for line in md.splitlines():
        for k, v in heads.items():
            if line.startswith(k):
                split = v
        m = re.match(r"^## (T1-H|T1|sens-\S+):", line)
        block = m.group(1) if m else (None if line.startswith("## ") else block)
        if block and line.startswith("| ") and not line.startswith("| model") and not line.startswith("|---"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            if block.startswith("sens"):
                cls = "descriptive sensitivity (A26; no Holm claim)"
            elif split == "test":
                cls = "prespecified secondary target (research benchmark, not safety)"
            elif split == "test_hard":
                cls = "secondary replication (hard)"
            else:
                cls = "descriptive (stress)"
            rows.append({"decision": f"{block} {cells[0]} {split}", "hypothesis": block, "config": cells[0], "split": split,
                         "class": cls, "holm_family": "none", "verdict_archived": cells[4] if block.startswith("T1") else cells[-1],
                         "p_raw": "", "p_holm": ""})
    for name in ("post-study C1, ANCHOR-D, B0-C (convention-matched external)", "revision R1 Phase A/B analyses (A1–A9)"):
        rows.append({"decision": name, "hypothesis": "", "config": "all", "split": "external" if "post" in name else "all",
                     "class": "exploratory", "holm_family": "none", "verdict_archived": "descriptive", "p_raw": "", "p_holm": ""})
    p1 = C.write_csv(C.OUT / "A9_multiplicity_map.csv", rows,
                     ["decision", "hypothesis", "config", "split", "class", "holm_family", "verdict_archived", "p_raw", "p_holm"])
    # global Holm over 30 natural superiority decisions
    nat = [r for r in a6 if r["split"] == "test" and r["hypothesis"] in SUP]
    ps = {(r["hypothesis"], r["config"]): float(r["p_raw"]) for r in nat}
    g = holm(ps)
    L = ["## A9. Global-Holm sensitivity (post hoc): one Holm correction over the 30 natural superiority decisions", "",
         "H1a, H2, H1b, H2b, H5-exact, H5-falsedet × 5 configurations; archived raw p (verified in A6); verdict = CI wholly "
         "in the intended direction (archived) and global-Holm p < 0.05. H3 (non-inferiority, no Holm) excluded.", "",
         "| hypothesis | config | raw p | archived Holm p (within hypothesis) | archived verdict | global-Holm p | global verdict | changed |",
         "|---|---|---|---|---|---|---|---|"]
    changed = 0
    for r in nat:
        k = (r["hypothesis"], r["config"])
        lo, hi = float(r["lo"]), float(r["hi"])
        ci_ok = hi < 0 if r["hypothesis"] in LOWER else lo > 0
        gv = "supported" if ci_ok and g[k] < 0.05 else "not supported"
        av = "supported" if r["verdict_archived"].startswith("supported") else "not supported"
        changed += int(gv != av)
        L.append(f"| {r['hypothesis']} | {C.SHORT[r['config']]} | {float(r['p_raw']):.4f} | {float(r['p_holm']):.4f} | "
                 f"{r['verdict_archived']} | {g[k]:.4f} | {gv} | {'**yes**' if gv != av else 'no'} |")
    L += ["", f"Verdicts changed by the global correction: **{changed}** of 30."]
    from collections import Counter
    cc = Counter(r["class"] for r in rows)
    L += ["", "### Multiplicity map (counts of reported decisions by class)", "", "| class | decisions |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in sorted(cc.items())]
    L += ["", "Full enumeration: `A9_multiplicity_map.csv`. Co-primary claims: H1a and H2 on the natural test (5 "
          "configurations each, Holm within hypothesis). Everything else is prespecified secondary, secondary replication, "
          "descriptive or exploratory as labelled."]
    p2 = C.write_text(C.OUT / "A9_global_holm.md", "\n".join(L))
    print("\n".join(L))
    C.log_step("python -I scripts/revision/a9_multiplicity.py", [C.OUT / "A6_contrasts_extended.csv", C.FULL / "analysis" / "analysis.md"],
               [p1, p2], f"A9: global Holm changes {changed}/30 verdicts")


if __name__ == "__main__":
    main()
