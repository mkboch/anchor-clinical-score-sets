"""REVISION R1 C-F figure: false-determinate rate (x) vs exactness (y), natural test, one point per
method × configuration (ANCHOR, B0, B0-FS, B0-SC-union, B0-SC-majority). Post hoc, descriptive. Runs in env_rev.

    ~/ANCHOR_v2.2/env_rev/bin/python -I scripts/revision/c_plot.py
    ~/ANCHOR_v2.2/env_rev/bin/python -I scripts/revision/c_plot.py --manuscript ms_fig6.pdf   # header-free copy
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

LEVELS = C.OUT / "C_stronger_b0" / "C_levels.csv"
MARK = {"ANCHOR": ("o", "#1f4e79", "ANCHOR"), "B0-direct": ("s", "#c55a11", "B0"),
        "B0-FS": ("D", "#bf9000", "B0-FS"), "B0-SC-union": ("^", "#548235", "B0-SC-union"),
        "B0-SC-majority": ("v", "#7030a0", "B0-SC-majority")}


def points(rows, split="test"):
    """{label: [(fd, exact, config)]} for the five methods, values unchanged from C_levels.csv."""
    pts = {}
    for meth, (_, _, lab) in MARK.items():
        pts[lab] = [(float(r["false_det"]), float(r["exact"]), r["config"]) for r in rows
                    if r["split"] == split and r["method"] == meth]
    return pts


def main(argv=None):
    import argparse
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    ap = argparse.ArgumentParser()
    ap.add_argument("--manuscript", help="write a header-free copy to this path only")
    a = ap.parse_args(argv)
    pts = points(C.read_csv(LEVELS))
    fig, ax = plt.subplots(figsize=(6.4, 4.4))
    for meth, (mk, col, lab) in MARK.items():
        xs = pts[lab]
        ax.scatter([p[0] for p in xs], [p[1] for p in xs], marker=mk, color=col, s=44, label=lab,
                   edgecolor="white", linewidth=0.5, zorder=3)
    ax.set_xlabel("False-determinate rate")
    ax.set_ylabel("Exact score-set agreement")
    ax.set_xlim(left=-0.005)
    ax.grid(alpha=0.3)
    ax.legend(fontsize=8, loc="lower left", frameon=False)
    if a.manuscript:
        fig.tight_layout()
        fig.savefig(a.manuscript)
        C.log_step(f"env_rev/bin/python -I scripts/revision/c_plot.py --manuscript {a.manuscript}", [LEVELS],
                   [Path(a.manuscript)], "C-F figure, manuscript copy (no header line)")
        return
    fig.suptitle("REVISION R1 (post hoc, Phase C outputs): natural test, one point per method × configuration",
                 fontsize=8)
    fig.tight_layout()
    out = C.OUT / "C_fd_exact.pdf"
    fig.savefig(out)
    fig.savefig(C.OUT / "C_fd_exact.png", dpi=160)
    C.log_step("env_rev/bin/python -I scripts/revision/c_plot.py", [LEVELS], [out, C.OUT / "C_fd_exact.png"],
               "C-F figure written")


if __name__ == "__main__":
    main()
