"""CPU-only oracle study: every executor on gold-structured evidence, plus
controlled extraction-error injections. No LLM. Writes results/oracle_*.csv/md.

    python -I scripts/oracle_study.py --families 100 --out results
"""
import argparse
import csv
import dataclasses
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from anchorcalc.generator import generate, to_evidence            # noqa: E402
from anchorcalc.executor import EXECUTORS, Evidence, Obs, execute_anchor, execute_point   # noqa: E402
from anchorcalc.gold import gold_scores                               # noqa: E402
from anchorcalc.metrics import case_metrics, aggregate, paired_bootstrap   # noqa: E402
from anchorcalc.rules import RULES, INDEX, WINDOW                  # noqa: E402

KEYS = ("exact", "false_det", "sound", "abstain", "spurious", "cat_false_det")


def perturb(case, ev, kind, rng):
    rule = RULES[case["rule"]]
    timed = [i for i, o in enumerate(ev.obs) if rule.var(o.var).scope in (INDEX, WINDOW) and o.anchor]
    obs = list(ev.obs)
    if kind == "drop_all_anchors":
        obs = [dataclasses.replace(o, anchor=None) if rule.var(o.var).scope in (INDEX, WINDOW) else o
               for o in obs]
    elif kind == "misassign_one" and timed and len(ev.anchors) > 1:
        i = rng.choice(timed)
        others = [a.id for a in ev.anchors if a.id != obs[i].anchor]
        obs[i] = dataclasses.replace(obs[i], anchor=rng.choice(others))
    elif kind == "omit_one" and obs:
        obs.pop(rng.randrange(len(obs)))
    elif kind == "prior_as_current":
        anchors = [dataclasses.replace(a, episode="current") for a in ev.anchors]
        return Evidence(anchors, obs, ev.requested)
    else:
        return None
    return Evidence(ev.anchors, obs, ev.requested)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--families", type=int, default=100)
    ap.add_argument("--seed", type=int, default=20261220)
    ap.add_argument("--out", default="results")
    ap.add_argument("--stress", action="store_true", help="use the selected stress set instead of natural")
    ap.add_argument("--hard", action="store_true", help="use the F4 hard renderer (v2.2)")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    cases = generate(a.families, a.seed, families=("F4",) if a.hard else ("F1", "F2", "F3"), stress=a.stress)
    rows = []
    for c in cases:
        ev = to_evidence(c)
        for name, fn in EXECUTORS.items():
            m = case_metrics(c["rule"], c["gold"], fn(RULES[c["rule"]], ev))
            rows.append(dict(cond="gold_evidence", method=name, rule=c["rule"], variant=c["variant"],
                             family=c["family"], **{k: int(v) for k, v in c["strata"].items()}, **m))
    # sensitivity: benchmark convention (undocumented = normal) for both gold and methods
    for c in cases:
        g = sorted(gold_scores(c, missing="normal")[0])
        ev, rule = to_evidence(c), RULES[c["rule"]]
        for name, res in (("ANCHOR", execute_anchor(rule, ev, missing="normal")),
                          ("B1-first-normal", execute_point(rule, ev, "first", "normal")),
                          ("B1-last-normal", execute_point(rule, ev, "last", "normal"))):
            rows.append(dict(cond="gold_missing_normal", method=name, rule=c["rule"], variant=c["variant"],
                             family=c["family"], **{k: int(v) for k, v in c["strata"].items()},
                             **case_metrics(c["rule"], g, res)))
    # sensitivity (A1): v2.1 'ever' reading of prior VTE, for both gold and method; and the
    # mismatch when ANCHOR uses the primary reading but gold uses the v2.1 one.
    from anchorcalc.rules import RULES_EVER
    for c in cases:
        ev = to_evidence(c)
        for cond, res, g in (("A1_ever_both", execute_anchor(RULES_EVER[c["rule"]], ev), c["gold_sens_ever"]),
                             ("A1_primary_vs_ever_gold", execute_anchor(RULES[c["rule"]], ev), c["gold_sens_ever"])):
            rows.append(dict(cond=cond, method="ANCHOR", rule=c["rule"], variant=c["variant"], family=c["family"],
                             **{k: int(v) for k, v in c["strata"].items()}, **case_metrics(c["rule"], g, res)))
    # sensitivity: drop the closed-episode axiom. 'open_episode' = gold and ANCHOR both open;
    # 'closed_vs_open_gold' = how far the closed-episode assumption moves ANCHOR's answers.
    for c in cases:
        g_open = sorted(gold_scores(c, closed=False)[0])
        ev, rule = to_evidence(c), RULES[c["rule"]]
        for cond, res in (("open_episode", execute_anchor(rule, ev, closed=False)),
                          ("closed_vs_open_gold", execute_anchor(rule, ev))):
            rows.append(dict(cond=cond, method="ANCHOR", rule=c["rule"], variant=c["variant"], family=c["family"],
                             **{k: int(v) for k, v in c["strata"].items()}, **case_metrics(c["rule"], g_open, res)))
    rng = random.Random(a.seed)
    for kind in ("drop_all_anchors", "misassign_one", "omit_one", "prior_as_current"):
        for c in cases:
            ev = perturb(c, to_evidence(c), kind, rng)
            if ev is None:
                continue
            for name in ("ANCHOR", "B2-marginal", "B3-first-bounds", "B4-abstain"):
                m = case_metrics(c["rule"], c["gold"], EXECUTORS[name](RULES[c["rule"]], ev))
                rows.append(dict(cond=kind, method=name, rule=c["rule"], variant=c["variant"],
                                 family=c["family"], **{k: int(v) for k, v in c["strata"].items()}, **m))
    with open(out / "oracle_rows.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    grp = defaultdict(list)
    for r in rows:
        grp[(r["cond"], r["method"], "view=" + r["variant"])].append(r)
        grp[(r["cond"], r["method"], "ALL")].append(r)
        for k in ("determinate", "timepoint_dependent", "coupling_exposed"):
            grp[(r["cond"], r["method"], f"{k}={r[k]}")].append(r)
    lines = ["| condition | method | variant | n | exact | false-det | sound | abstain | spurious/case |",
             "|---|---|---|---|---|---|---|---|---|"]
    for (cond, meth, var), rs in sorted(grp.items()):
        lines.append(f"| {cond} | {meth} | {var} | {len(rs)} | {aggregate(rs,'exact'):.3f} | "
                     f"{aggregate(rs,'false_det'):.3f} | {aggregate(rs,'sound'):.3f} | "
                     f"{aggregate(rs,'abstain'):.3f} | {aggregate(rs,'spurious'):.2f} |")
    # paired contrasts on gold evidence
    base = [r for r in rows if r["cond"] == "gold_evidence"]
    anc = [r for r in base if r["method"] == "ANCHOR"]
    lines += ["", "Paired differences on gold evidence (ANCHOR minus baseline; 95% CI, clustered by family):", ""]
    for other in ("B2-marginal", "B1-first-normal", "B3-first-bounds", "B4-abstain"):
        oth = [r for r in base if r["method"] == other]
        for key in ("exact", "false_det"):
            p, lo, hi = paired_bootstrap(anc, oth, key, [r["family"] for r in anc], n=1000)
            lines.append(f"- {key}: ANCHOR - {other} = {p:+.3f} [{lo:+.3f}, {hi:+.3f}]")
    (out / "oracle_summary.md").write_text("\n".join(lines) + "\n")
    print("\n".join(l for l in lines if "| ALL |" in l or l.startswith("-") or l.startswith("| condition")))
    print(f"\ncases={len(cases)} rows={len(rows)} -> {out}/")


if __name__ == "__main__":
    main()
