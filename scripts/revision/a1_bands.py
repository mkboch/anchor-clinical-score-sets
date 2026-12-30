"""REVISION R1 A1: band-level agreement (post hoc, descriptive). Definitions: results/revision/DEFINITIONS.md A1.

    python -I scripts/revision/a1_bands.py
"""
from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import stats_rev as S  # noqa: E402
from anchorcalc.rules import RULES  # noqa: E402

METHODS = {"ANCHOR": "ANCHOR", "ANCHOR-H": "ANCHOR-H", "B0": "B0-direct", "B1": "B1-LLM-normal",
           "B2": "B2-marginal", "B5": "B5-llm-executor"}
BANDED = [n for n, r in RULES.items() if r.bands]
SPLITS = ("test", "test_hard", "test_stress")


def bands(rule, s):
    return frozenset(RULES[rule].category(int(round(x))) for x in s)


def indicators(rule, pred, gold):
    """Per-case band indicators (DEFINITIONS A1). pred: frozenset or None (invalid); gold: frozenset."""
    bg = bands(rule, gold)
    if pred is None or not pred:
        return {"band_exact": 0, "band_det": 0, "false_band_det": 0}
    bp = bands(rule, pred)
    return {"band_exact": int(bp == bg), "band_det": int(len(bp) == 1),
            "false_band_det": int(len(bp) == 1 and bp != bg)}


def case_props(rule, gold):
    bg = bands(rule, gold)
    return {"gold_band_ambiguous": int(len(bg) > 1), "set_amb_band_det": int(len(gold) > 1 and len(bg) == 1)}


def main():
    out_rows, contrast_rows, prop_rows = [], [], []
    for split in SPLITS:
        cases = C.load_cases(split)
        rows = C.load_rows(split, rep="0", methods=set(METHODS.values()))
        rows = [r for r in rows if r["rule"] in BANDED and r.get("applicable", "1") != "0"]
        for r in rows:
            g = frozenset(float(x) for x in cases[(r["family"], r["variant"])]["gold"])
            p = C.parse_set(r["pred"]) if r["output"] == "ok" else None
            r.update(indicators(r["rule"], p, g))
        # case properties
        for rule in BANDED + ["ALL"]:
            cs = [c for c in cases.values() if c["rule"] in BANDED and (rule == "ALL" or c["rule"] == rule)]
            pr = [dict(family=c["family"], **case_props(c["rule"], frozenset(float(x) for x in c["gold"]))) for c in cs]
            prop_rows.append({"split": split, "rule": rule, "cases": len(pr),
                              "gold_band_ambiguous": sum(x["gold_band_ambiguous"] for x in pr) / len(pr),
                              "set_amb_band_det": sum(x["set_amb_band_det"] for x in pr) / len(pr),
                              "set_ambiguous": sum(1 for c in cs if len(c["gold"]) > 1) / len(pr)})
        grp = defaultdict(list)
        for r in rows:
            grp[(r["model"], r["method"], "ALL")].append(r)
            grp[(r["model"], r["method"], r["rule"])].append(r)
        KEYS = ("band_exact", "band_det", "false_band_det", "exact", "false_det")
        slim = {k: [{"family": r["family"], "variant": r["variant"], **{x: r[x] for x in KEYS}} for r in v]
                for k, v in grp.items()}
        items = sorted(slim.items())
        cis = S.pmap(S.mean_ci, [(rs, key) for _, rs in items for key in KEYS])
        it = iter(cis)
        for (m, meth, rule), rs in items:
            label = next(k for k, v in METHODS.items() if v == meth)
            rec = {"split": split, "config": m, "method": label, "rule": rule, "cases": len(rs),
                   "families": len({r["family"] for r in rs})}
            for key in KEYS:
                ci = next(it)
                rec.update({key: ci["est"], key + "_lo": ci["lo"], key + "_hi": ci["hi"]})
            out_rows.append(rec)
        jobs = [(m, rule, key) for m in C.CONFIGS for rule in ["ALL"] + BANDED for key in ("band_exact", "false_band_det")]
        res = S.pmap(S.paired, [(slim.get((m, "ANCHOR", rule), []), slim.get((m, "B0-direct", rule), []), key)
                                for m, rule, key in jobs])
        for (m, rule, key), pr in zip(jobs, res):
            contrast_rows.append({"split": split, "config": m, "rule": rule, "metric": key, **pr})
    fields = ["split", "config", "method", "rule", "cases", "families"] + [
        k + s for k in ("band_exact", "band_det", "false_band_det", "exact", "false_det") for s in ("", "_lo", "_hi")]
    p1 = C.write_csv(C.OUT / "A1_bands.csv", out_rows, fields)
    p2 = C.write_csv(C.OUT / "A1_bands_contrasts.csv", contrast_rows,
                     ["split", "config", "rule", "metric", "diff", "lo", "hi", "p", "est_a", "est_b", "n_cases",
                      "n_families", "discordant", "discordant_families"])
    p3 = C.write_csv(C.OUT / "A1_bands_gold_properties.csv", prop_rows,
                     ["split", "rule", "cases", "set_ambiguous", "gold_band_ambiguous", "set_amb_band_det"])
    f = S.fmt
    L = ["## A1. Band-level agreement (post hoc, descriptive)", "",
         "Rules with registry bands only (CURB-65, PERC, Wells PE, McIsaac; 1,920 natural cases per configuration). "
         "CHA2DS2-VASc and SOFA have no registry bands and are excluded; no bands were invented. Repeat 0. "
         "Family-bootstrap 95% CIs (2,000 resamples, seed 20261228). B1 on applicable cases only.", "",
         "### Gold properties (how much set ambiguity crosses a band)", "",
         "| split | rule | cases | set-ambiguous (|G|>1) | band-ambiguous (|B(G)|>1) | set-ambiguous but band-determinate |",
         "|---|---|---|---|---|---|"]
    for r in prop_rows:
        L.append(f"| {r['split']} | {r['rule']} | {r['cases']} | {f(r['set_ambiguous'])} | {f(r['gold_band_ambiguous'])} | "
                 f"{f(r['set_amb_band_det'])} |")
    for split in SPLITS:
        L += ["", f"### Main-text summary: {split}, four banded rules pooled", "",
              "| configuration | ANCHOR band-exact | B0 band-exact | ANCHOR false band-det. | B0 false band-det. | "
              "ANCHOR set-exact | B0 set-exact |", "|---|---|---|---|---|---|---|"]
        idx = {(r["config"], r["method"]): r for r in out_rows if r["split"] == split and r["rule"] == "ALL"}
        for m in C.CONFIGS:
            a, b = idx[(m, "ANCHOR")], idx[(m, "B0")]
            ci = lambda r, k: f"{f(r[k])} [{f(r[k + '_lo'])}, {f(r[k + '_hi'])}]"
            L.append(f"| {C.SHORT[m]} | {ci(a, 'band_exact')} | {ci(b, 'band_exact')} | {ci(a, 'false_band_det')} | "
                     f"{ci(b, 'false_band_det')} | {f(a['exact'])} | {f(b['exact'])} |")
        L += ["", f"Paired ANCHOR − B0 ({split}, pooled; descriptive, raw two-sided permutation p, no Holm):", "",
              "| configuration | band-exact diff [95% CI] | p | discordant fam. | false band-det. diff [95% CI] | p | "
              "discordant fam. |", "|---|---|---|---|---|---|---|"]
        cidx = {(r["config"], r["metric"]): r for r in contrast_rows if r["split"] == split and r["rule"] == "ALL"}
        for m in C.CONFIGS:
            x, y = cidx[(m, "band_exact")], cidx[(m, "false_band_det")]
            L.append(f"| {C.SHORT[m]} | {f(x['diff'])} [{f(x['lo'])}, {f(x['hi'])}] | {f(x['p'], 4)} | "
                     f"{x['discordant_families']} | {f(y['diff'])} [{f(y['lo'])}, {f(y['hi'])}] | {f(y['p'], 4)} | "
                     f"{y['discordant_families']} |")
    L += ["", "Full per-method, per-rule table (supplement): `A1_bands.csv`; all paired contrasts: `A1_bands_contrasts.csv`."]
    p4 = C.write_text(C.OUT / "A1_bands.md", "\n".join(L))
    print("\n".join(L))
    C.log_step("python -I scripts/revision/a1_bands.py", [C.ROWS[s] for s in SPLITS], [p1, p2, p3, p4],
               "A1 band-level agreement computed")


if __name__ == "__main__":
    main()
