"""REVISION R1 Round 2 (C3): Figures 3 and 4 with legends moved off the bars (env_rev). Data unchanged.

Figure 3: the published figure's source script is not in the archive; it is redrawn from the archived exactness
values in A3_width.csv (stratum ALL; ANCHOR and B0; natural and hard), with the published layout and colours.
Figure 4: same data and drawing as a7_plot.py (A7_external_counts.csv), legend above the panels.

    ~/ANCHOR_v2.2/env_rev/bin/python -I scripts/revision/r2_figs.py [--manuscript DIR]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

BLUE, TEAL, ORANGE = "#1d4a63", "#2a7a76", "#c8692e"


def fig3_values(rows):
    """{(split, method): [exact per configuration in C.CONFIGS order]} from A3_width rows (stratum ALL)."""
    idx = {(r["split"], r["config"], r["method"]): float(r["exact"]) for r in rows if r["stratum"] == "ALL"}
    return {(s, m): [idx[(s, c, m)] for c in C.CONFIGS] for s in ("test", "test_hard") for m in ("ANCHOR", "B0")}


def main(argv=None):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ap = argparse.ArgumentParser()
    ap.add_argument("--manuscript", help="directory for header-free manuscript copies ms_fig3_r2.pdf, ms_fig4_r2.pdf")
    a = ap.parse_args(argv)
    v = fig3_values(C.read_csv(C.OUT / "A3_width.csv"))
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.3), sharey=True)
    w = 0.34
    for ax, split, title in zip(axes, ("test", "test_hard"), ("A. Confirmatory notes (F1–F3)", "B. Hard notes (F4)")):
        for j, (m, lab, col) in enumerate((("ANCHOR", "ANCHOR", BLUE), ("B0", "Direct B0", ORANGE))):
            ax.bar([i + (j - 0.5) * w for i in range(5)], v[(split, m)], w, color=col, label=lab)
        ax.set_xticks(range(5))
        ax.set_xticklabels([C.SHORT[c] for c in C.CONFIGS], rotation=35, ha="right", fontsize=8)
        ax.set_title(title, fontsize=9, loc="left")
        ax.set_ylim(0, 1.02)
        ax.grid(axis="y", alpha=0.3)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
    axes[0].set_ylabel("Exact score-set match", fontsize=8)
    h, l = axes[0].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=2, frameon=False, fontsize=8, bbox_to_anchor=(0.5, 1.0))
    fig.tight_layout(rect=(0, 0, 1, 0.92))
    f3 = [fig]
    rows = C.read_csv(C.OUT / "A7_external_counts.csv")
    idx = {(r["config"], r["profile"], r["method"]): r for r in rows}
    fig4, axes = plt.subplots(1, 2, figsize=(9.5, 3.8), sharey=True)
    w = 0.26
    for ax, prof, title in zip(axes, ("registry", "MedCalc"),
                               ("A. Registry missing-as-normal", "B. MedCalc missing-value profile")):
        for j, (meth, lab, col) in enumerate((("ANCHOR", "ANCHOR", BLUE), ("ANCHOR-D", "ANCHOR-D", TEAL),
                                              ("B0-C", "Direct B0-C", ORANGE))):
            xs, ys, lo, hi = [], [], [], []
            for i, m in enumerate(C.CONFIGS):
                r = idx[(m, prof, meth)]
                k = int(r["exact"])
                xs.append(i + (j - 1) * w)
                ys.append(k)
                lo.append(k - float(r["cp_lo"]) * 120)
                hi.append(float(r["cp_hi"]) * 120 - k)
            ax.bar(xs, ys, w, color=col, label=lab, yerr=[lo, hi], capsize=2, error_kw={"elinewidth": 0.8})
        ax.set_xticks(range(5))
        ax.set_xticklabels([C.SHORT[m] for m in C.CONFIGS], rotation=35, ha="right", fontsize=8)
        ax.set_title(title, fontsize=8, loc="left")
        ax.set_ylim(0, 125)
        ax.grid(axis="y", alpha=0.3)
    axes[0].set_ylabel("Exact official label (of 120)", fontsize=8)
    h, l = axes[0].get_legend_handles_labels()
    fig4.legend(h, l, loc="upper center", ncol=3, frameon=False, fontsize=8, bbox_to_anchor=(0.5, 1.0))
    fig4.text(0.5, 0.005, "Error bars: Clopper–Pearson 95% CI. Exploratory, post-study; previously inspected cases.",
              ha="center", fontsize=7)
    fig4.tight_layout(rect=(0, 0.04, 1, 0.92))
    outs = []
    if a.manuscript:
        d = Path(a.manuscript)
        fig.savefig(d / "ms_fig3_r2.pdf")
        fig4.savefig(d / "ms_fig4_r2.pdf")
        outs = [d / "ms_fig3_r2.pdf", d / "ms_fig4_r2.pdf"]
    else:
        for f, n in ((fig, "R2_fig3"), (fig4, "R2_fig4")):
            f.savefig(C.OUT / f"{n}.pdf")
            f.savefig(C.OUT / f"{n}.png", dpi=160)
            outs.append(C.OUT / f"{n}.pdf")
    C.log_step("env_rev/bin/python -I scripts/revision/r2_figs.py" + (f" --manuscript {a.manuscript}" if a.manuscript else ""),
               [C.OUT / "A3_width.csv", C.OUT / "A7_external_counts.csv"], outs, "Figures 3 and 4, legends off the bars")


if __name__ == "__main__":
    main()
