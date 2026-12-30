"""Pilot 2 gates and decision rules (v2.2 A3/A12, v2.2.1 A16/A18/A20; v2.3 A22/A23: M5 and rare-event intervals).

Every metric is computed per case as the mean over repeats (repeats are repeated measurements),
with every expected case in the denominator: an invalid output counts as a failure IN EACH REPEAT,
before repeats are averaged (v2.2.1 A16). Gates are computed only for configurations with complete
coverage: 3 repeats x 4 routes x every expected case, no duplicates (v2.2.1 A18).
Gates use the Pilot-2 cases rendered F1/F2 (dev); F4 (dev_hard) cases are reported separately.

Extraction gates (pass/fail, per model configuration)
  G1 valid structured extraction            >= 0.95
  G2 unsupported quote/value/unit/variable  <= 0.05   (drops / (drops + kept observations))
  G3 evidence recall                        >= 0.90
  G4 semantic strict temporal attribution   >= 0.85   (strict_attribution_sem, A3)
Method and stability checks (reported; NEVER used to select models or results)
  M1 ANCHOR - B2 exact match > 0
  M2 ANCHOR - B2 false-determinate: upper 95% CI <= +0.02
  M3 ANCHOR false-determinate: upper 95% CI vs the 0.03 research benchmark target (not a safety claim),
     rare-event interval (stats.rare_rate_ci, v2.3 A23: case-weighted Clopper-Pearson with the rho = 1
     effective sample size; the family-level estimand is reported beside it)
  M4 ANCHOR score-set agreement across repeats (reported)
  M5 B5 valid output among B5 calls made on valid evidence, counted per repeat from the raw
     (uncollapsed) records (v2.3 A22: v2.2.1 computed it after collapse_reps, see the regression test)
Decision rules
  D-a A model configuration is eligible for the confirmatory study iff G1-G4 all pass.
  D-b Proceed to the final freeze iff >= 2 configurations are eligible, at least one of them
      Qwen4-35B-A3B (low) or gpt-oss-120b (medium). Otherwise stop and report.
  D-c No prompt, parser, gate or rule change is allowed after Pilot 2 except to fix a defect that
      the test suite proves (logged as an amendment). Failing models are reported, not re-prompted.
  D-d F4: if G1 on F4 < 0.90 for every model, inspect for note-gold contradictions only; renderer
      difficulty is never tuned.

    python -I scripts/pilot_gate.py --rows results/pilot2/llm_rows.pilot2.csv
"""
import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import json                                                                                  # noqa: E402
from anchorcalc.stats import paired_effect, collapse_reps, rep_agreement, rare_rate_ci, paired_rare   # noqa: E402

ROUTES = ("extract", "point", "direct", "executor")

GATES = {"G1": 0.95, "G2": 0.05, "G3": 0.90, "G4": 0.85}
M2_MARGIN, M3_TARGET = 0.02, 0.03
PILOT1_MODELS = ("qwen4-35b-a3b", "gpt-oss-120b")


def num(x):
    return None if x in ("", "None", None) else float(x)


def mean(xs):
    xs = [x for x in xs if x is not None]
    return sum(xs) / len(xs) if xs else None


def f(x):
    return "n/a" if x is None else f"{x:.3f}"


def extraction_gates(anc):
    """anc: collapsed ANCHOR rows (one per case; collapse_reps already applied the all-case rule per
    repeat, A16). Every expected case counts; an invalid extraction in any repeat counts 0 there."""
    valid = mean([num(r.get("g1_valid")) for r in anc])
    drops = sum(sum(num(r.get(k)) or 0 for k in ("dropped_quote", "dropped_value", "dropped_unit", "dropped_var"))
                for r in anc)
    kept = sum(num(r.get("n_obs")) or 0 for r in anc)
    unsup = drops / (drops + kept) if drops + kept else None
    rec = mean([num(r.get("g3_recall")) for r in anc])
    att = mean([num(r.get("g4_attr_sem")) for r in anc])
    att_strict = mean([num(r.get("g4_attr_strict")) for r in anc])
    ok = {"G1": valid is not None and valid >= GATES["G1"], "G2": unsup is not None and unsup <= GATES["G2"],
          "G3": rec is not None and rec >= GATES["G3"], "G4": att is not None and att >= GATES["G4"]}
    return dict(valid=valid, unsup=unsup, rec=rec, att=att, att_strict=att_strict), ok


def coverage_problems(cov, model, expected_reps):
    """v2.2.1 (A18): gates are computed only for complete configurations: every expected repeat, all
    four routes, every expected case present (B5 'no_valid_evidence' records count as present)."""
    probs = []
    reps = cov.get(model, {})
    for rep in [str(r) for r in range(expected_reps)]:
        if rep not in reps:
            probs.append(f"repeat {rep} missing")
            continue
        for route in ROUTES:
            c = reps[rep].get(route)
            if not c or not c["file_present"]:
                probs.append(f"rep {rep} {route}: file missing")
            elif c["present"] != c["expected"]:
                probs.append(f"rep {rep} {route}: {c['present']}/{c['expected']} cases (e.g. {c['missing_first'][:2]})")
    extra = sorted(set(reps) - {str(r) for r in range(expected_reps)})
    if extra:
        probs.append(f"unexpected repeats {extra}")
    return probs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", required=True)
    ap.add_argument("--expected-reps", type=int, default=3)
    a = ap.parse_args()
    raw = list(csv.DictReader(open(a.rows)))
    cov_path = Path(a.rows).with_name(Path(a.rows).name.replace("llm_rows.", "coverage.").replace(".csv", ".json"))
    if not cov_path.exists():
        raise SystemExit(f"{cov_path} missing: run score_runs.py (v2.2.1) first")
    cov = json.loads(cov_path.read_text())
    rows = collapse_reps([r for r in raw if r.get("applicable", "1") != "0"])
    L = ["# Pilot 2 gate report (definitions in PROTOCOL_v2.3.md §7: v2.2.1 gates; M2, M3, M5 as amended in v2.3)", "",
         "## Extraction gates (F1/F2 dev cases; per-case mean over repeats; invalid = failure)", "",
         "| model | reps | G1 valid | G2 unsupported | G3 recall | G4 attribution (semantic) | strict (reported) | eligible |",
         "|---|---|---|---|---|---|---|---|"]
    eligible, incomplete = [], {}
    models = sorted({r["model"] for r in rows})
    for m in models:
        probs = coverage_problems(cov, m, a.expected_reps)
        if probs:
            incomplete[m] = probs
            L.append(f"| {m} | INCOMPLETE: gates not computed | | | | | | NO |")
            continue
        anc = [r for r in rows if r["model"] == m and r["method"] == "ANCHOR" and r["render"] != "F4"]
        if not anc:
            continue
        v, ok = extraction_gates(anc)
        el = all(ok.values())
        if el and m != "mock-oracle":
            eligible.append(m)
        mark = lambda g, x: f"{f(x)} {'PASS' if ok[g] else 'FAIL'}"
        L.append(f"| {m} | {max(int(r['n_reps']) for r in anc)} | {mark('G1', v['valid'])} | {mark('G2', v['unsup'])} | "
                 f"{mark('G3', v['rec'])} | {mark('G4', v['att'])} | {f(v['att_strict'])} | {'YES' if el else 'NO'} |")
    L += ["", "## F4 (harder renderer, dev_hard) - reported separately", "",
          "| model | G1 valid | G2 unsupported | G3 recall | G4 attribution | ANCHOR exact | B2 exact | B0 exact |",
          "|---|---|---|---|---|---|---|---|"]
    for m in models:
        anc = [r for r in rows if r["model"] == m and r["method"] == "ANCHOR" and r["render"] == "F4"]
        if not anc:
            continue
        v, _ = extraction_gates(anc)
        ex = lambda meth: mean([num(r["exact"]) for r in rows if r["model"] == m and r["method"] == meth
                                and r["render"] == "F4"])
        L.append(f"| {m} | {f(v['valid'])} | {f(v['unsup'])} | {f(v['rec'])} | {f(v['att'])} | "
                 f"{f(ex('ANCHOR'))} | {f(ex('B2-marginal'))} | {f(ex('B0-direct'))} |")
    L += ["", "## Method and stability checks (reported only; never used for selection)", "",
          "| model | M1 exact ANCHOR-B2 [95% CI] | M2 false-det ANCHOR-B2 [95% CI] | M3 ANCHOR false-det [95% CI] "
          "vs 0.03 target | M4 rep agreement (cases) | M5 B5 valid | ANCHOR-B0 exact | ANCHOR-B5 exact |",
          "|---|---|---|---|---|---|---|---|"]
    for m in models:
        sel = [r for r in rows if r["model"] == m and r["render"] != "F4"]
        g = lambda meth: [r for r in sel if r["method"] == meth]
        if not g("ANCHOR"):
            continue
        ex = paired_effect(g("ANCHOR"), g("B2-marginal"), "exact", n_perm=2000)
        fd = paired_rare(g("ANCHOR"), g("B2-marginal"), "false_det")
        r3 = rare_rate_ci(g("ANCHOR"), "false_det")
        m3 = (r3["est"], r3["lo"], r3["hi"])
        agr, nagr = rep_agreement([r for r in raw if r["model"] == m and r["method"] == "ANCHOR"])
        b5 = g("B5-llm-executor")
        # v2.3 A22: per repeat, from the raw rows; a repeat whose evidence was invalid made no B5 call
        b5_calls = [num(r["parse_ok"]) for r in raw if r["model"] == m and r["method"] == "B5-llm-executor"
                    and r["render"] != "F4" and r.get("applicable", "1") != "0"
                    and r.get("output") != "no_valid_evidence"]
        b5_valid = mean(b5_calls) if b5_calls else None
        b5_txt = f"{f(b5_valid)} ({int(sum(b5_calls))}/{len(b5_calls)})" if b5_calls else "n/a"
        b0 = paired_effect(g("ANCHOR"), g("B0-direct"), "exact", n_perm=500) if g("B0-direct") else {"diff": None}
        b5e = paired_effect(g("ANCHOR"), b5, "exact", n_perm=500) if b5 else {"diff": None}
        L.append(f"| {m} | {f(ex['diff'])} [{f(ex['lo'])}, {f(ex['hi'])}] {'ok' if (ex['diff'] or 0) > 0 else 'no'} | "
                 f"{f(fd['diff'])} [{f(fd['lo'])}, {f(fd['hi'])}] {'ok' if fd['hi'] is not None and fd['hi'] <= M2_MARGIN else 'no'}"
                 f" ({fd.get('method')}) | "
                 f"{f(m3[0])} [{f(m3[1])}, {f(m3[2])}] {'within' if m3[2] is not None and m3[2] <= M3_TARGET else 'above'}"
                 f"; families {r3['fam_events']}/{r3['families']} [{f(r3['fam_lo'])}, {f(r3['fam_hi'])}] | "
                 f"{f(agr)} ({nagr}) | {b5_txt} | {f(b0['diff'])} | {f(b5e['diff'])} |")
    if incomplete:
        L += ["", "## Incomplete configurations (A18): gates not computed, not eligible", ""]
        for m, probs in incomplete.items():
            L.append(f"- {m}: " + "; ".join(probs[:8]) + (" …" if len(probs) > 8 else ""))
    L += ["", "M3 (v2.3 A23): case-weighted rate with Clopper-Pearson on the rho = 1 effective sample size "
          "(Kish effective number of families); the family-level rate (families with >= 1 event) has an exact "
          "Clopper-Pearson interval. M2: paired interval for ANCHOR - B2, family-clustered bootstrap with >= 5 "
          "discordant families, otherwise Newcombe method 10 (rho = 1 effective n); never upper(A) - estimate(B). "
          "M5 (v2.3 A22): B5 calls made on valid evidence, per repeat, raw records (valid/calls)."]
    proceed = len(eligible) >= 2 and any(m.split("@")[0] in PILOT1_MODELS for m in eligible)
    L += ["", f"**Eligible configurations (D-a):** {', '.join(eligible) or 'none'}",
          f"**Decision (D-b):** {'PROCEED to final freeze (after human review)' if proceed else 'STOP and report'}",
          "", "Full test, stress, hard and external runs remain NOT AUTHORIZED until the investigators review "
          "this report and create the final freeze."]
    out = Path(a.rows).with_name("pilot2_gate.md")
    out.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
