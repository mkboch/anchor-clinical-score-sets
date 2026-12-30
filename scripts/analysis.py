"""Pre-specified confirmatory analysis (v2.3; FROZEN with PROTOCOL_v2.3.md §8-§9). NOT for Pilot 2.

Confirmatory set: test (natural, renderers F1-F3), repeat 0 only. Secondary replication: test_hard
(F4). Descriptive: test_stress (selected). Repeats > 0 are used only for the run-to-run variance
report and are collapsed per case (repeated measurements), never pooled as extra cases.

Hypotheses (paired by case, family-clustered bootstrap CI, family-level sign-flip permutation p,
Holm across model configurations within each hypothesis, alpha 0.05):
  H1a  false-det   ANCHOR < B0-direct        all cases                         (co-primary)
  H1b  false-det   ANCHOR < B0-direct        timepoint-dependent cases
  H2   exact       ANCHOR > B2-marginal      coupling-exposed cases            (co-primary)
  H2b  exact       ANCHOR > B0-direct        timepoint-dependent cases
  H3   exact       ANCHOR@normal vs B1-LLM-normal@normal, determinate cases where B1 is applicable
                   (identical case subset), non-inferiority margin -0.02 (CI lower bound > -0.02)
  H5   exact and false-det, ANCHOR vs B5-llm-executor (same evidence), all cases (secondary)
  T1   ANCHOR false-det upper 95% CI <= 0.03: a research benchmark target, NOT evidence of safety
Sensitivity (reported): ANCHOR@ever vs gold_sens_ever (A1), ANCHOR@normal, F4 replication.
v2.3 amendments (PROTOCOL_v2.3.md):
  A23 rare events: case-weighted and family-level estimands; paired Newcombe / bootstrap intervals for
      differences; every configuration's permutation p enters Holm (m fixed = number of configurations).
  A24/A25 secondary: ANCHOR-H (hardened variant) vs B0, B2-marginal-H, B5-llm-executor-H and ANCHOR;
      separate Holm family per secondary hypothesis; never pooled with the primary family.
  A26 descriptive stratum in_episode_onset (newly diagnosed during the stay; a documented limitation).
  A29 repeat sensitivity for qwen4-35b-a3b and gpt-oss-120b: per-repeat estimates, repeat-mean
      analysis and any-repeat false-determinate; repeat 0 stays primary.

    python -I scripts/analysis.py --rows results/test/llm_rows.test.csv --out results/test
"""
import argparse
import csv
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from anchorcalc.stats import (paired_effect, paired_rare, holm, micro_macro, collapse_reps, rep_agreement,  # noqa
                             rare_rate_ci)

NI_MARGIN, T1_TARGET = -0.02, 0.03
REP_SENS_MODELS = ("qwen4-35b-a3b", "gpt-oss-120b")
HYP = {  # name: (metric, method A, method B, stratum or None, direction)
    "H1a": ("false_det", "ANCHOR", "B0-direct", None, "lower"),
    "H1b": ("false_det", "ANCHOR", "B0-direct", "timepoint_dependent", "lower"),
    "H2": ("exact", "ANCHOR", "B2-marginal", "coupling_exposed", "higher"),
    "H2b": ("exact", "ANCHOR", "B0-direct", "timepoint_dependent", "higher"),
    "H3": ("exact", "ANCHOR@normal", "B1-LLM-normal@normal", "determinate", "noninferior"),
    "H5-exact": ("exact", "ANCHOR", "B5-llm-executor", None, "higher"),
    "H5-falsedet": ("false_det", "ANCHOR", "B5-llm-executor", None, "lower"),
}
HYP_H = {  # v2.3 A24/A25 secondary: the hardened variant on matched (hardened) evidence
    "S1a": ("false_det", "ANCHOR-H", "B0-direct", None, "lower"),
    "S1b": ("false_det", "ANCHOR-H", "B0-direct", "timepoint_dependent", "lower"),
    "S2": ("exact", "ANCHOR-H", "B2-marginal-H", "coupling_exposed", "higher"),
    "S2b": ("exact", "ANCHOR-H", "B0-direct", "timepoint_dependent", "higher"),
    "S5-exact": ("exact", "ANCHOR-H", "B5-llm-executor-H", None, "higher"),
    "S5-falsedet": ("false_det", "ANCHOR-H", "B5-llm-executor-H", None, "lower"),
    "S0-exact": ("exact", "ANCHOR-H", "ANCHOR", None, "two-sided"),
    "S0-falsedet": ("false_det", "ANCHOR-H", "ANCHOR", None, "two-sided"),
}


def f(x, d=3):
    return "n/a" if x is None else f"{x:.{d}f}"


def hyp_block(rows, models, hyps, L, label=""):
    for h, (key, ma, mb, stratum, direction) in hyps.items():
        res = {}
        for m in models:
            sel = [r for r in rows if r["model"] == m and (stratum is None or r.get(stratum) == "1")
                   and r.get("applicable", "1") != "0"]
            ra, rb = [r for r in sel if r["method"] == ma], [r for r in sel if r["method"] == mb]
            if not ra or not rb:
                continue
            # v2.3 A23: paired rare-event interval; the permutation p always enters Holm
            res[m] = paired_rare(ra, rb, key) if key == "false_det" else paired_effect(ra, rb, key)
        if not res:
            L += [f"## {label}{h}: {key}, {ma} vs {mb}: no data (method not run)", ""]
            continue
        adj = holm({m: r["p"] for m, r in res.items()}) if direction != "noninferior" else {}
        L += [f"## {label}{h}: {key}, {ma} vs {mb}{', ' + stratum if stratum else ''}", "",
              "| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | "
              "family-level diff [95% CI] | verdict |", "|---|---|---|---|---|---|---|---|---|---|---|"]
        for m, r in res.items():
            if r["diff"] is None:
                verdict = "no data"
            elif direction == "noninferior":
                verdict = "non-inferior" if r["lo"] > NI_MARGIN else "not shown"
            elif direction == "lower":
                verdict = "supported" if r["hi"] < 0 and adj.get(m, 1) < 0.05 else "not supported"
            elif direction == "higher":
                verdict = "supported" if r["lo"] > 0 and adj.get(m, 1) < 0.05 else "not supported"
            else:
                verdict = "descriptive"
            if r.get("method") == "newcombe-rho1" and verdict == "not supported":
                verdict += f" ({r['discordant_families']} discordant families)"
            fam = (f"{f(r.get('fam_diff'))} [{f(r.get('fam_lo'))}, {f(r.get('fam_hi'))}]" if key == "false_det" else "")
            L.append(f"| {m} | {f(r['diff'])} | [{f(r['lo'])}, {f(r['hi'])}] | {r.get('method', 'bootstrap')} | "
                     f"{f(r['p'], 4)} | {f(adj.get(m), 4)} | {r['n_cases']} | {r['n_families']} | "
                     f"{r.get('discordant_families', '')} | {fam} | {verdict} |")
        L.append("")


def t1_block(rows, models, L, method="ANCHOR"):
    L += [f"## T1{'-H' if method == 'ANCHOR-H' else ''}: {method} false-determinate rate vs the 0.03 research "
          "benchmark target (not a safety claim)", "",
          "Case-weighted estimand (primary): Clopper-Pearson on the rho = 1 effective sample size (Kish effective "
          "number of families). Family-level estimand: families with >= 1 false-determinate case, exact "
          "Clopper-Pearson. Kish-ICC interval: secondary, reported only (non-monotone).", "",
          "| model | events / cases | families | case-weighted rate [95% CI] | within target | families with event "
          "| family-level rate [95% CI] | ICC (ANOVA) | Kish-ICC 95% CI |", "|---|---|---|---|---|---|---|---|---|"]
    for m in models:
        t = rare_rate_ci([r for r in rows if r["model"] == m and r["method"] == method], "false_det")
        if not t["n"]:
            continue
        L.append(f"| {m} | {f(t['events'], 1)} / {t['n']} | {t['families']} | {f(t['est'])} [{f(t['lo'])}, {f(t['hi'])}] | "
                 f"{'yes' if t['hi'] is not None and t['hi'] <= T1_TARGET else 'no'} | {t['fam_events']} | "
                 f"{f(t['fam_est'])} [{f(t['fam_lo'])}, {f(t['fam_hi'])}] | {f(t['rho'], 3)} | "
                 f"[{f(t['lo_icc'])}, {f(t['hi_icc'])}] |")
    L.append("")


def run(rows, title, L):
    models = sorted({r["model"] for r in rows})
    L += [f"# {title}", "", "## Primary and pre-specified secondary hypotheses (v2.2.1 definitions, v2.3 A23 inference)", ""]
    hyp_block(rows, models, HYP, L)
    t1_block(rows, models, L, "ANCHOR")
    L += ["# Secondary analysis: hardened variant ANCHOR-H (v2.3 A24/A25; developed after Pilot 2; separate "
          "Holm families; never replaces a primary result)", ""]
    hyp_block(rows, models, HYP_H, L)
    t1_block(rows, models, L, "ANCHOR-H")
    L += ["# Sensitivity (A26): primary hypotheses excluding in-episode-onset cases (gold dates a newly diagnosed "
          "condition at its diagnosis; ANCHOR does not assume diagnosis time = onset). Descriptive; no Holm claim.", ""]
    hyp_block([r for r in rows if r.get("in_episode_onset") != "1"], models,
              {k: v for k, v in HYP.items() if k in ("H1a", "H2", "H5-exact", "H5-falsedet")}, L, label="sens-")
    L += ["## Matched evidence (A25)", "", "| model | ANCHOR-H cases with E_H != E | B5-H rows | B5-H evidence-verified | "
          "B5 evidence-verified |", "|---|---|---|---|---|"]
    for m in models:
        ah = [r for r in rows if r["model"] == m and r["method"] == "ANCHOR-H" and r.get("ev_h_differs") not in (None, "")]
        b5h = [r for r in rows if r["model"] == m and r["method"] == "B5-llm-executor-H"]
        b5 = [r for r in rows if r["model"] == m and r["method"] == "B5-llm-executor" and r.get("output") == "ok"]
        ver = lambda rs: f"{sum(1 for r in rs if r.get('evidence_verified') == '1')}/{len(rs)}"
        L.append(f"| {m} | {sum(1 for r in ah if r['ev_h_differs'] == '1')}/{len(ah)} | {len(b5h)} | "
                 f"{ver([r for r in b5h if r.get('output') == 'ok'])} | {ver(b5)} |")
    L.append("")
    L += ["", "## All methods (micro / macro over scores; B1 on its applicable subset only)", "",
          "| model | method | stratum | n | exact micro | exact macro | false-det | sound | invalid/abstain |",
          "|---|---|---|---|---|---|---|---|---|"]
    grp = defaultdict(list)
    for r in rows:
        if r.get("applicable", "1") == "0":
            continue
        grp[(r["model"], r["method"], "ALL")].append(r)
        for s in ("timepoint_dependent", "coupling_exposed", "determinate", "in_episode_onset"):
            if r.get(s) == "1":
                grp[(r["model"], r["method"], s)].append(r)
        grp[(r["model"], r["method"], "task=" + str(r["task"]))].append(r)
    for (m, meth, st), rs in sorted(grp.items()):
        mi, ma_ = micro_macro(rs, "exact")
        L.append(f"| {m} | {meth} | {st} | {len(rs)} | {f(mi)} | {f(ma_)} | {f(micro_macro(rs, 'false_det')[0])} | "
                 f"{f(micro_macro(rs, 'sound')[0])} | {f(micro_macro(rs, 'abstain')[0])} |")
    L += ["", "## Extraction quality (ANCHOR rows)", "",
          "| model | recall | precision | identity | episode | timing | event timing | attribution strict | "
          "attribution semantic | joint semantic | requested ok | truncated | output tokens |",
          "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for m in models:
        rs = [r for r in rows if r["model"] == m and r["method"] == "ANCHOR"]
        g = lambda k: micro_macro(rs, k)[0] if rs and k in rs[0] else None
        L.append(" | ".join([f"| {m}"] + [f(g(k)) for k in ("ev_recall", "ev_precision", "tp_identity", "tp_episode",
                 "tp_timing", "event_timing", "strict_attribution", "strict_attribution_sem", "joint_correct_sem",
                 "req_correct", "truncated")] + [f(g("output_tokens"), 0)]) + " |")
    L.append("")


def rep_sensitivity(raw, L):
    """v2.3 A29: repeat-based sensitivity on `test` for Qwen4 (low) and gpt-oss-120b. Repeat 0 stays primary;
    nothing here enters a primary verdict or Holm family."""
    L += ["# Repeat sensitivity (A29; descriptive; repeat 0 is primary)", ""]
    for m in REP_SENS_MODELS:
        rows = [r for r in raw if r["set"] == "test" and r["model"] == m]
        reps_present = sorted({r["rep"] for r in rows})
        if len(reps_present) < 2:
            L += [f"{m}: repeats present {reps_present}; sensitivity not computable.", ""]
            continue
        L += [f"## {m} (repeats {', '.join(reps_present)})", "",
              "| analysis | H1a false-det ANCHOR-B0 [95% CI] | H2 exact ANCHOR-B2 (coupling) [95% CI] | "
              "T1 ANCHOR false-det [95% CI] | ANCHOR exact |", "|---|---|---|---|---|"]
        sets = [(f"repeat {k}", [r for r in rows if r["rep"] == k]) for k in reps_present]
        sets.append(("mean over repeats (collapsed per case)", collapse_reps(rows)))
        for name, rs in sets:
            g = lambda meth, st=None: [r for r in rs if r["method"] == meth and (st is None or r.get(st) in ("1", 1, 1.0))]
            h1 = paired_rare(g("ANCHOR"), g("B0-direct"), "false_det")
            h2 = paired_effect(g("ANCHOR", "coupling_exposed"), g("B2-marginal", "coupling_exposed"), "exact", n_perm=200)
            t = rare_rate_ci(g("ANCHOR"), "false_det")
            ex = micro_macro(g("ANCHOR"), "exact")[0]
            L.append(f"| {name} | {f(h1['diff'])} [{f(h1['lo'])}, {f(h1['hi'])}] | {f(h2['diff'])} [{f(h2['lo'])}, "
                     f"{f(h2['hi'])}] | {f(t['est'])} [{f(t['lo'])}, {f(t['hi'])}] | {f(ex)} |")
        anc = defaultdict(list)
        for r in rows:
            if r["method"] == "ANCHOR":
                anc[(r["family"], r["variant"])].append(r)
        anyfd = [dict(family=k[0], variant=k[1], false_det=float(any(r["false_det"] == "1" for r in v)))
                 for k, v in anc.items() if len(v) == len(reps_present)]
        t = rare_rate_ci(anyfd, "false_det")
        agr, n = rep_agreement([r for r in rows if r["method"] == "ANCHOR"])
        L += ["", f"Worst case (false-determinate in ANY repeat): {f(t['est'])} [{f(t['lo'])}, {f(t['hi'])}] over "
              f"{t['n']} cases; families with an event {t['fam_events']}/{t['families']}. ANCHOR score-set agreement "
              f"across repeats: {f(agr)} ({n} cases).", ""]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", required=True, nargs="+", help="llm_rows CSVs (test, test_hard, test_stress)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    raw = [r for p in a.rows for r in csv.DictReader(open(p))]
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    L = ["Confirmatory = set 'test', repeat 0. Other sets and repeats are secondary or descriptive.", ""]
    for setname, title in (("test", "Confirmatory: natural test set (F1-F3), repeat 0"),
                           ("test_hard", "Secondary replication: F4 hard renderer, repeat 0"),
                           ("test_stress", "Descriptive: selected stress set, repeat 0")):
        rows = [r for r in raw if r["set"] == setname and r["rep"] == "0"]
        if rows:
            run(rows, title, L)
    reps = [r for r in raw if r["method"] == "ANCHOR"]
    agr, n = rep_agreement(reps)
    L += ["# Run-to-run variance (repeats collapsed per case; never pooled as extra cases)", "",
          f"ANCHOR score-set agreement across repeats: {f(agr)} over {n} cases with >= 2 repeats.", ""]
    rep_sensitivity(raw, L)
    multi = collapse_reps([r for r in raw if r["set"] == "test"])
    if any(int(r["n_reps"]) > 1 for r in multi):
        L.append("Per-case means over repeats are reported in analysis_reps.csv.")
        with open(out / "analysis_reps.csv", "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=sorted({k for r in multi for k in r}))
            w.writeheader()
            w.writerows(multi)
    (out / "analysis.md").write_text("\n".join(L) + "\n")
    print("\n".join(L[:60]))


if __name__ == "__main__":
    main()
