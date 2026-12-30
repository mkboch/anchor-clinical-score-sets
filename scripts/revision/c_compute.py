"""REVISION R1 C-K: Phase C compute (GPU-hours and calls) from the run logs. DEFINITIONS.md C-K.

    python -I scripts/revision/c_compute.py     # env_cpu; writes results/revision/C_compute.{csv,md}
"""
from __future__ import annotations

import re
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C  # noqa: E402

LOG = C.ROOT.parent / "revision_c" / "logs" / "run_accounting.log"
RUNS = C.ROOT / "runs_rev"
HEADER = "# REVISION R1 — Phase C compute from the run logs (definition C-K; descriptive)"
LINE = re.compile(r"^=== (test\w*) (\S+) GPUs (\S+) (start|exit (\d+) end) (\S+?);?(?:\s|$)")


def jobs(lines):
    """[{split, config, gpus, start, end, exit}] from run_accounting.log lines (wrapper lines ignored)."""
    open_, out = {}, []
    for ln in lines:
        m = LINE.match(ln.strip())
        if not m:
            continue
        split, cfg, gpus, kind, code, ts = m.groups()
        t = datetime.fromisoformat(ts)
        if kind == "start":
            open_[(split, cfg)] = (gpus, t)
        else:
            g, t0 = open_.pop((split, cfg))
            out.append({"split": split, "config": cfg, "gpus": g, "n_gpus": len(g.split(",")), "start": t0.isoformat(),
                        "end": t.isoformat(), "exit": int(code), "wall_min": (t - t0).total_seconds() / 60})
    if open_:
        raise SystemExit(f"jobs without an end line: {sorted(open_)}")
    for j in out:
        j["gpu_hours"] = j["wall_min"] / 60 * j["n_gpus"]
    return out


def calls(runs, split, cfg):
    files = [runs / cfg / f"{split}.direct_fs.r0.jsonl"] + [runs / cfg / f"{split}.direct_sc.s{s}.r0.jsonl"
                                                              for s in range(5)]
    return sum(sum(1 for line in open(f, encoding="utf-8") if line.strip()) for f in files)


def main():
    js = jobs(open(LOG, encoding="utf-8").read().splitlines())
    for j in js:
        j["calls"] = calls(RUNS, j["split"], j["config"])
    fields = ["split", "config", "gpus", "n_gpus", "start", "end", "exit", "wall_min", "gpu_hours", "calls"]
    tot = {"split": "ALL", "config": "ALL", "gpus": "", "n_gpus": "", "start": min(j["start"] for j in js),
           "end": max(j["end"] for j in js), "exit": max(j["exit"] for j in js), "wall_min": "",
           "gpu_hours": sum(j["gpu_hours"] for j in js), "calls": sum(j["calls"] for j in js)}
    rows = sorted(js, key=lambda j: (j["split"], j["config"])) + [tot]
    p1 = C.write_csv(C.OUT / "C_compute.csv", rows, fields, header=HEADER)
    md = ["## Phase C compute (definition C-K)", "", "| split | configuration | GPUs | wall min | GPU-hours | calls |",
          "|---|---|---|---|---|---|"]
    md += [f"| {j['split']} | {j['config']} | {j['gpus']} | {j['wall_min']:.1f} | {j['gpu_hours']:.2f} | {j['calls']} |"
           for j in rows[:-1]]
    md += [f"| **all** | | | | **{tot['gpu_hours']:.2f}** | **{tot['calls']}** |", "",
           f"Jobs: {len(js)}; non-zero exits: {sum(j['exit'] != 0 for j in js)}; first start {tot['start']}, last end {tot['end']}."]
    p2 = C.write_text(C.OUT / "C_compute.md", "\n".join(md) + "\n", header=HEADER)
    C.log_step("python -I scripts/revision/c_compute.py", [LOG], [p1, p2],
               f"C-K: {len(js)} jobs, {tot['gpu_hours']:.2f} GPU-hours, {tot['calls']} calls")


if __name__ == "__main__":
    main()
