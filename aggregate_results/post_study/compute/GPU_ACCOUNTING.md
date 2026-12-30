# Post-study GPU accounting (external MedCalc test only; no synthetic inference)

| configuration | GPUs | start | end | exit | wall min (incl. load) | GPU-h | generation wall s (sum of routes) | calls |
|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0,1 | 12:07:44 | 12:12:17 | 0 | 4.5 | 0.152 | 188 | 180 |
| gpt-oss-120b | 2 | 12:07:44 | 12:10:12 | 0 | 2.5 | 0.041 | 87 | 180 |
| muse-glimmer-1.5-30b | 3 | 12:07:44 | 12:09:57 | 0 | 2.2 | 0.037 | 79 | 180 |
| qwen4-35b-a3b | 4 | 12:07:44 | 12:10:18 | 0 | 2.6 | 0.043 | 61 | 180 |
| qwen4-35b-a3b-none | 5 | 12:07:44 | 12:10:08 | 0 | 2.4 | 0.040 | 52 | 180 |

Total: 0.31 GPU-hours (wall time x GPUs, model load included), 900 model calls, 2026-12-22. Every GPU showed 0 MiB and no process immediately before each launch; no other job was running or touched.
