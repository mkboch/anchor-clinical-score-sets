# REVISION R1 — Phase C compute from the run logs (definition C-K; descriptive)

## Phase C compute (definition C-K)

| split | configuration | GPUs | wall min | GPU-hours | calls |
|---|---|---|---|---|---|
| test | gemma-4-31b | 2,3 | 46.0 | 1.53 | 16560 |
| test | gpt-oss-120b | 0 | 36.9 | 0.61 | 16560 |
| test | muse-glimmer-1.5-30b | 1 | 15.7 | 0.26 | 16560 |
| test | qwen4-35b-a3b | 4 | 101.2 | 1.69 | 16560 |
| test | qwen4-35b-a3b-none | 5 | 68.1 | 1.14 | 16560 |
| test_hard | gemma-4-31b | 2,3 | 48.8 | 1.63 | 16560 |
| test_hard | gpt-oss-120b | 0 | 45.0 | 0.75 | 16560 |
| test_hard | muse-glimmer-1.5-30b | 1 | 17.1 | 0.28 | 16560 |
| test_hard | qwen4-35b-a3b | 4 | 168.5 | 2.81 | 16560 |
| test_hard | qwen4-35b-a3b-none | 5 | 68.7 | 1.14 | 16560 |
| test_stress | gemma-4-31b | 2,3 | 19.9 | 0.66 | 4680 |
| test_stress | gpt-oss-120b | 0 | 12.2 | 0.20 | 4680 |
| test_stress | muse-glimmer-1.5-30b | 1 | 5.5 | 0.09 | 4680 |
| test_stress | qwen4-35b-a3b | 4 | 31.9 | 0.53 | 4680 |
| test_stress | qwen4-35b-a3b-none | 5 | 21.3 | 0.36 | 4680 |
| **all** | | | | **13.69** | **189000** |

Jobs: 15; non-zero exits: 0; first start 2026-12-28T13:50:24-05:00, last end 2026-12-28T18:52:03-05:00.
