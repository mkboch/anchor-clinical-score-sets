"""REVISION R1 A6: raw p-values, discordant families, permutation floor, relative reductions (post hoc
reporting). DEFINITIONS.md A6.

Raw p are printed in the archived analysis.md only to 4 decimals, which cannot reproduce Holm exactly, so
they are recomputed with the FROZEN procedure (scripts/analysis.py hyp_block: paired_rare / paired_effect,
seed 0) and accepted only if the recomputed raw and Holm values equal every archived printed value.

    python -I scripts/revision/a6_contrasts.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402
import stats_rev as S  # noqa: E402
sys.path.insert(0, str(C.ROOT / "scripts"))
from analysis import HYP, HYP_H  # noqa: E402  (frozen definitions)
from anchorcalc.stats import paired_effect, paired_rare, holm  # noqa: E402

SECTIONS = {"test": "# Confirmatory", "test_hard": "# Secondary replication", "test_stress": "# Descriptive"}
FLOOR = 1 / 10001


def parse_archived(md):
    """{(split, hyp, model): {'p': str, 'holm': str, 'verdict': str, 'diff': str}} from analysis.md."""
    out, split, hyp = {}, None, None
    for line in md.splitlines():
        for s, head in SECTIONS.items():
            if line.startswith(head):
                split = s
        m = re.match(r"^## (sens-)?(H1a|H1b|H2b|H2|H3|H5-exact|H5-falsedet|S1a|S1b|S2b|S2|S5-exact|S5-falsedet|S0-exact|S0-falsedet):", line)
        if m:
            hyp = None if m.group(1) else m.group(2)
            continue
        if line.startswith("## "):
            hyp = None
        if hyp and split and line.startswith("| ") and not line.startswith("| model") and not line.startswith("|---"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            out[(split, hyp, cells[0])] = {"diff": cells[1], "ci": cells[2], "interval": cells[3], "p": cells[4],
                                           "holm": cells[5], "verdict": cells[-1]}
    return out


def compute(split, model, h, key, ma, mb, stratum):
    rows = C.load_rows(split, rep="0", methods={ma, mb})
    sel = [r for r in rows if r["model"] == model and (stratum is None or r.get(stratum) == "1")
           and r.get("applicable", "1") != "0"]
    ra, rb = [r for r in sel if r["method"] == ma], [r for r in sel if r["method"] == mb]
    res = paired_rare(ra, rb, key) if key == "false_det" else paired_effect(ra, rb, key)
    al = S._aligned(ra, rb, key)
    disc_f = len({f for (f, _), (x, y) in al.items() if x != y})
    rel = None
    if key == "false_det":
        keep = set(al)
        merged = [{"family": f, "a": x, "b": y} for (f, _), (x, y) in al.items()]
        rel = S.ratio_ci(merged, "a", "b")
    return {"split": split, "model": model, "hyp": h, "res": res, "disc_f": disc_f, "rel": rel}


def main():
    md = (C.FULL / "analysis" / "analysis.md").read_text(encoding="utf-8")
    arch = parse_archived(md)
    allh = {**HYP, **HYP_H}
    jobs = [(s, m, h, *allh[h]) for s in C.ROWS for h in allh for m in C.CONFIGS]
    res = S.pmap(compute, [(s, m, h, key, ma, mb, st) for s, m, h, key, ma, mb, st, _ in jobs])
    by = {(r["split"], r["hyp"], r["model"]): r for r in res}
    out, mism = [], []
    for s in C.ROWS:
        for h, (key, ma, mb, st, direction) in allh.items():
            ps = {m: by[(s, h, m)]["res"]["p"] for m in C.CONFIGS}
            adj = holm(ps) if direction != "noninferior" else {}
            for m in C.CONFIGS:
                r = by[(s, h, m)]
                rr = r["res"]
                a = arch.get((s, h, m))
                p4, h4 = f"{rr['p']:.4f}", (f"{adj[m]:.4f}" if m in adj else "n/a")
                d3 = "n/a" if rr["diff"] is None else f"{rr['diff']:.3f}"
                if a is None or a["p"] != p4 or a["holm"] != h4 or a["diff"] != d3:
                    mism.append((s, h, m, a and a["p"], p4, a and a["holm"], h4))
                cls = ("co-primary" if h in ("H1a", "H2") else "prespecified secondary") if s == "test" else (
                    "secondary replication (hard)" if s == "test_hard" else "descriptive (stress)")
                if h.startswith("S"):
                    cls = cls.replace("co-primary", "prespecified secondary") + " [hardened ANCHOR-H]"
                rel = r["rel"] or {}
                out.append({"split": s, "hypothesis": h, "class": cls, "config": m, "metric": key, "comparison": f"{ma} vs {mb}",
                            "stratum": st or "all", "diff": rr["diff"], "lo": rr["lo"], "hi": rr["hi"],
                            "interval": rr.get("method", "bootstrap"), "p_raw": rr["p"], "p_holm": adj.get(m),
                            "n_cases": rr["n_cases"], "n_families": rr["n_families"], "discordant_families": r["disc_f"],
                            "floor_binding": int(abs(rr["p"] - FLOOR) < 1e-12) if rr["p"] is not None else 0,
                            "verdict_archived": a["verdict"] if a else "",
                            "fd_comparator": rr.get("est_b"), "fd_anchor": rr.get("est_a"),
                            "rel_reduction": rel.get("est"), "rel_lo": rel.get("lo"), "rel_hi": rel.get("hi"),
                            "rel_boot_dropped": rel.get("dropped")})
    fields = ["split", "hypothesis", "class", "config", "metric", "comparison", "stratum", "diff", "lo", "hi", "interval",
              "p_raw", "p_holm", "floor_binding", "n_cases", "n_families", "discordant_families", "verdict_archived",
              "fd_anchor", "fd_comparator", "rel_reduction", "rel_lo", "rel_hi", "rel_boot_dropped"]
    p1 = C.write_csv(C.OUT / "A6_contrasts_extended.csv", out, fields)
    f = S.fmt
    L = ["## A6. Prespecified contrasts with raw p, discordant families and relative reductions", "",
         "Estimates, CIs, raw and Holm p are the frozen values, recomputed with the frozen procedure (seed 0) and "
         f"checked against every printed archived value: **{len(out) - len(mism)}/{len(out)} match**"
         + ("" if not mism else " — MISMATCH, stop") + ". Relative reduction (FD contrasts) = (FD_comparator − "
         "FD_ANCHOR)/FD_comparator with a family-bootstrap 95% CI (2,000 resamples, seed 20261228; new, post hoc). "
         "Floor binding = raw p equals the Monte Carlo floor 1/10,001 (printed 0.0001; Holm ×5 = 0.0005).", ""]
    if mism:
        L += ["| split | hyp | config | archived p | recomputed p | archived Holm | recomputed Holm |", "|---|---|---|---|---|---|---|"]
        L += [f"| {' | '.join(str(x) for x in mm)} |" for mm in mism]
    for s in C.ROWS:
        L += ["", f"### {s}", "", "| hypothesis | config | diff [95% CI] | raw p | Holm p | floor binding | discordant fam. | "
              "relative reduction [95% CI] | archived verdict |", "|---|---|---|---|---|---|---|---|---|"]
        for r in out:
            if r["split"] != s:
                continue
            rel = "" if r["rel_reduction"] is None else f"{f(r['rel_reduction'])} [{f(r['rel_lo'])}, {f(r['rel_hi'])}]"
            L.append(f"| {r['hypothesis']} | {C.SHORT[r['config']]} | {f(r['diff'])} [{f(r['lo'])}, {f(r['hi'])}] | "
                     f"{f(r['p_raw'], 4)} | {f(r['p_holm'], 4)} | {'yes' if r['floor_binding'] else 'no'} | "
                     f"{r['discordant_families']} | {rel} | {r['verdict_archived']} |")
    p2 = C.write_text(C.OUT / "A6_contrasts_extended.md", "\n".join(L))
    print("\n".join(L[:12]))
    C.log_step("python -I scripts/revision/a6_contrasts.py", [C.FULL / "analysis" / "analysis.md"] + list(C.ROWS.values()),
               [p1, p2], f"A6: archived p reproduced {len(out) - len(mism)}/{len(out)}")
    sys.exit(2 if mism else 0)


if __name__ == "__main__":
    main()
