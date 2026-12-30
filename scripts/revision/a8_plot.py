"""REVISION R1 A8 figure (env_rev): coverage of the T1 intervals vs ICC."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402


def main():
    rows = C.read_csv(C.OUT / "A8_coverage.csv")
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.6), sharey=True)
    for ax, (k2, ku, title) in zip(axes, (("case_two_sided", "case_upper", "A. Case-weighted CP on n* (T1)"),
                                          ("fam_two_sided_unweighted", "fam_upper_unweighted", "B. Family-level any-event (θ_F)"))):
        for rate in sorted({r["rate"] for r in rows}, key=float):
            rs = sorted((r for r in rows if r["rate"] == rate), key=lambda r: float(r["icc"]))
            x = [float(r["icc"]) for r in rs]
            ax.plot(x, [float(r[k2]) for r in rs], marker="o", label=f"rate {rate}")
            ax.plot(x, [float(r[ku]) for r in rs], marker="x", linestyle=":", color=ax.lines[-1].get_color())
        ax.axhline(0.95, color="k", lw=0.8)
        ax.set_title(title, fontsize=9)
        ax.set_xlabel("Within-family ICC")
        ax.grid(alpha=0.3)
    axes[0].set_ylabel("Empirical coverage (solid: two-sided; dotted: upper bound)")
    axes[1].legend(fontsize=7, frameon=False)
    fig.suptitle("REVISION R1 (post hoc): 10,000 replicates per cell; natural-test family sizes", fontsize=8)
    fig.tight_layout()
    out = C.OUT / "A8_coverage.pdf"
    fig.savefig(out)
    C.log_step("env_rev/bin/python -I scripts/revision/a8_plot.py", [C.OUT / "A8_coverage.csv"], [out], "A8 figure written")


if __name__ == "__main__":
    main()
