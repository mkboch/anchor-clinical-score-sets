"""REVISION R1 A7: Figure 4 regenerated with Clopper–Pearson 95% error bars (env_rev).

The script that produced the published Figure 4 is not in the archive; layout (two panels, grouped bars
ANCHOR / ANCHOR-D / Direct B0-C, y = exact official label of 120) and colours are matched visually to the
published figure.

    ~/ANCHOR_v2.2/env_rev/bin/python -I scripts/revision/a7_plot.py
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

SERIES = (("ANCHOR", "ANCHOR", "#1d4a63"), ("ANCHOR-D", "ANCHOR-D", "#2a7a76"), ("B0-C", "Direct B0-C", "#c8692e"))


def main():
    rows = C.read_csv(C.OUT / "A7_external_counts.csv")
    idx = {(r["config"], r["profile"], r["method"]): r for r in rows}
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 3.6), sharey=True)
    w = 0.26
    for ax, prof, title in zip(axes, ("registry", "MedCalc"),
                               ("A. Registry missing-as-normal", "B. MedCalc missing-value profile")):
        for j, (meth, lab, col) in enumerate(SERIES):
            xs, ys, lo, hi = [], [], [], []
            for i, m in enumerate(C.CONFIGS):
                r = idx[(m, prof, meth)]
                k = int(r["exact"])
                xs.append(i + (j - 1) * w)
                ys.append(k)
                lo.append(k - float(r["cp_lo"]) * 120)
                hi.append(float(r["cp_hi"]) * 120 - k)
            ax.bar(xs, ys, w, color=col, label=lab, yerr=[lo, hi], capsize=2, error_kw={"elinewidth": 0.8})
        ax.set_xticks(range(len(C.CONFIGS)))
        ax.set_xticklabels([C.SHORT[m] for m in C.CONFIGS], rotation=35, ha="right", fontsize=8)
        ax.set_title(title, fontsize=8, loc="left")
        ax.set_ylim(0, 125)
        ax.grid(axis="y", alpha=0.3)
    axes[0].set_ylabel("Exact official label (of 120)", fontsize=8)
    axes[1].legend(fontsize=7, loc="lower left", frameon=False)
    fig.text(0.5, 0.005, "Error bars: Clopper–Pearson 95% CI. Exploratory, post-study; previously inspected cases.",
             ha="center", fontsize=7)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    out = C.OUT / "fig4_with_ci.pdf"
    fig.savefig(out)
    fig.savefig(C.OUT / "fig4_with_ci.png", dpi=160)
    C.log_step("env_rev/bin/python -I scripts/revision/a7_plot.py", [C.OUT / "A7_external_counts.csv"], [out],
               "Figure 4 with CIs written")


if __name__ == "__main__":
    main()
