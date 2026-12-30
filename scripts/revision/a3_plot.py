"""REVISION R1 A3 figure: mean excess width vs exactness (natural and hard panels). Runs in env_rev.

    ~/ANCHOR_v2.2/env_rev/bin/python -I scripts/revision/a3_plot.py
    ~/ANCHOR_v2.2/env_rev/bin/python -I scripts/revision/a3_plot.py --manuscript ms_fig5.pdf   # Phase D copy

--manuscript OUT (Phase D, 2026-12-28): same data and drawing, without the in-figure header line (the manuscript
caption carries the post hoc label); written only to OUT, results/revision outputs are not touched.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

MARK = {"ANCHOR": ("o", "#1f4e79"), "ANCHOR-H": ("D", "#5b9bd5"), "B0": ("s", "#c55a11"), "B1": ("v", "#7f7f7f"),
        "B2": ("^", "#548235"), "B3": ("<", "#a9d18e"), "B4": (">", "#bf9000"), "B5": ("P", "#7030a0")}


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--manuscript", help="write a header-free copy to this path only")
    a = ap.parse_args(argv)
    rows = [r for r in C.read_csv(C.OUT / "A3_width.csv") if r["stratum"] == "ALL"]
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.2), sharey=True)
    for ax, split, title in zip(axes, ("test", "test_hard"), ("A. Natural test (F1–F3)", "B. Hard notes (F4)")):
        for meth, (mk, col) in MARK.items():
            pts = [(float(r["mean_excess"]), float(r["exact"])) for r in rows
                   if r["split"] == split and r["method"] == meth and r["mean_excess"] not in ("", "None")]
            if pts:
                ax.scatter([p[0] for p in pts], [p[1] for p in pts], marker=mk, color=col, s=36, label=meth,
                           edgecolor="white", linewidth=0.5)
        ax.set_title(title, fontsize=10)
        ax.set_xlabel("Mean excess width |P \\ G| (valid predictions)")
        ax.grid(alpha=0.3)
    axes[0].set_ylabel("Exact score-set agreement")
    axes[1].legend(fontsize=8, loc="lower right", ncol=2, frameon=False)
    if a.manuscript:
        fig.tight_layout()
        fig.savefig(a.manuscript)
        C.log_step(f"env_rev/bin/python -I scripts/revision/a3_plot.py --manuscript {a.manuscript}",
                   [C.OUT / "A3_width.csv"], [Path(a.manuscript)], "A3 figure, manuscript copy (no header line)")
        return
    fig.suptitle("REVISION R1 (post hoc): one point per method × configuration, repeat 0", fontsize=9)
    fig.tight_layout()
    out = C.OUT / "A3_width.pdf"
    fig.savefig(out)
    fig.savefig(C.OUT / "A3_width.png", dpi=160)
    C.log_step("env_rev/bin/python -I scripts/revision/a3_plot.py", [C.OUT / "A3_width.csv"], [out, C.OUT / "A3_width.png"],
               "A3 figure written")


if __name__ == "__main__":
    main()
