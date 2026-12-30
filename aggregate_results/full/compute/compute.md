# Run accounting and compute (read-only `server_tools/full_compute_report.py`)

## 1. Expected versus received per configuration, split, repeat and route (from the raw files)

expected: extract/direct/executor/executor_h = every case, point = every case except task 'all'. executor and executor_h hold one record per case (`no_valid_evidence` records included). executor_h: new = B5-H calls actually made (E_H != E); reused = pointer to the executor output.

| split | configuration | rep | route | expected | records | unique ids | truncated | output tokens | new B5-H calls | reused | no valid evidence | generation s |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| test | gemma-4-31b | 0 | extract | 2760 | 2760 | 2760 | 0 | 2181734 |  |  |  | 755 |
| test | gemma-4-31b | 0 | point | 2100 | 2100 | 2100 | 0 | 483708 |  |  |  | 110 |
| test | gemma-4-31b | 0 | direct | 2760 | 2760 | 2760 | 28 | 1380460 |  |  |  | 455 |
| test | gemma-4-31b | 0 | executor | 2760 | 2760 | 2760 | 37 | 1548465 |  |  | 0 | 791 |
| test | gemma-4-31b | 0 | executor_h | 2760 | 2760 | 2760 | 0 | 0 | 0 | 2760 | 0 | 0 |
| test | gpt-oss-120b | 0 | extract | 2760 | 2760 | 2760 | 0 | 4184855 |  |  |  | 1162 |
| test | gpt-oss-120b | 0 | point | 2100 | 2100 | 2100 | 0 | 1739688 |  |  |  | 302 |
| test | gpt-oss-120b | 0 | direct | 2760 | 2760 | 2760 | 0 | 1543882 |  |  |  | 309 |
| test | gpt-oss-120b | 0 | executor | 2760 | 2760 | 2760 | 0 | 1607818 |  |  | 0 | 497 |
| test | gpt-oss-120b | 0 | executor_h | 2760 | 2760 | 2760 | 0 | 0 | 0 | 2760 | 0 | 0 |
| test | gpt-oss-120b | 1 | extract | 2760 | 2760 | 2760 | 0 | 4167703 |  |  |  | 1041 |
| test | gpt-oss-120b | 1 | point | 2100 | 2100 | 2100 | 0 | 1703864 |  |  |  | 285 |
| test | gpt-oss-120b | 1 | direct | 2760 | 2760 | 2760 | 0 | 1547720 |  |  |  | 302 |
| test | gpt-oss-120b | 1 | executor | 2760 | 2760 | 2760 | 0 | 1617163 |  |  | 0 | 472 |
| test | gpt-oss-120b | 1 | executor_h | 2760 | 2760 | 2760 | 0 | 0 | 0 | 2760 | 0 | 0 |
| test | gpt-oss-120b | 2 | extract | 2760 | 2760 | 2760 | 0 | 4172496 |  |  |  | 1022 |
| test | gpt-oss-120b | 2 | point | 2100 | 2100 | 2100 | 0 | 1714033 |  |  |  | 286 |
| test | gpt-oss-120b | 2 | direct | 2760 | 2760 | 2760 | 0 | 1541839 |  |  |  | 301 |
| test | gpt-oss-120b | 2 | executor | 2760 | 2760 | 2760 | 0 | 1614842 |  |  | 0 | 467 |
| test | gpt-oss-120b | 2 | executor_h | 2760 | 2760 | 2760 | 0 | 0 | 0 | 2760 | 0 | 0 |
| test | muse-glimmer-1.5-30b | 0 | extract | 2760 | 2760 | 2760 | 0 | 2063225 |  |  |  | 443 |
| test | muse-glimmer-1.5-30b | 0 | point | 2100 | 2100 | 2100 | 0 | 900209 |  |  |  | 167 |
| test | muse-glimmer-1.5-30b | 0 | direct | 2760 | 2760 | 2760 | 0 | 707052 |  |  |  | 133 |
| test | muse-glimmer-1.5-30b | 0 | executor | 2760 | 2760 | 2760 | 0 | 633370 |  |  | 0 | 242 |
| test | muse-glimmer-1.5-30b | 0 | executor_h | 2760 | 2760 | 2760 | 0 | 0 | 0 | 2760 | 0 | 0 |
| test | qwen4-35b-a3b | 0 | extract | 2760 | 2760 | 2760 | 0 | 2941776 |  |  |  | 2201 |
| test | qwen4-35b-a3b | 0 | point | 2100 | 2100 | 2100 | 0 | 742393 |  |  |  | 506 |
| test | qwen4-35b-a3b | 0 | direct | 2760 | 2760 | 2760 | 0 | 1117534 |  |  |  | 866 |
| test | qwen4-35b-a3b | 0 | executor | 2760 | 2760 | 2760 | 0 | 915548 |  |  | 0 | 843 |
| test | qwen4-35b-a3b | 0 | executor_h | 2760 | 2760 | 2760 | 0 | 245 | 3 | 2757 | 0 | 1 |
| test | qwen4-35b-a3b | 1 | extract | 2760 | 2760 | 2760 | 0 | 2902768 |  |  |  | 2173 |
| test | qwen4-35b-a3b | 1 | point | 2100 | 2100 | 2100 | 0 | 729616 |  |  |  | 497 |
| test | qwen4-35b-a3b | 1 | direct | 2760 | 2760 | 2760 | 0 | 1150213 |  |  |  | 884 |
| test | qwen4-35b-a3b | 1 | executor | 2760 | 2760 | 2760 | 1 | 954292 |  |  | 0 | 862 |
| test | qwen4-35b-a3b | 1 | executor_h | 2760 | 2760 | 2760 | 0 | 476 | 5 | 2755 | 0 | 1 |
| test | qwen4-35b-a3b | 2 | extract | 2760 | 2760 | 2760 | 2 | 2917399 |  |  |  | 2202 |
| test | qwen4-35b-a3b | 2 | point | 2100 | 2100 | 2100 | 0 | 735913 |  |  |  | 511 |
| test | qwen4-35b-a3b | 2 | direct | 2760 | 2760 | 2760 | 1 | 1179323 |  |  |  | 935 |
| test | qwen4-35b-a3b | 2 | executor | 2760 | 2760 | 2760 | 0 | 917016 |  |  | 2 | 853 |
| test | qwen4-35b-a3b | 2 | executor_h | 2760 | 2760 | 2760 | 0 | 231 | 3 | 2755 | 2 | 1 |
| test | qwen4-35b-a3b-none | 0 | extract | 2760 | 2760 | 2760 | 0 | 1834394 |  |  |  | 1312 |
| test | qwen4-35b-a3b-none | 0 | point | 2100 | 2100 | 2100 | 0 | 579727 |  |  |  | 393 |
| test | qwen4-35b-a3b-none | 0 | direct | 2760 | 2760 | 2760 | 0 | 861224 |  |  |  | 625 |
| test | qwen4-35b-a3b-none | 0 | executor | 2760 | 2760 | 2760 | 0 | 773911 |  |  | 6 | 685 |
| test | qwen4-35b-a3b-none | 0 | executor_h | 2760 | 2760 | 2760 | 0 | 3193 | 13 | 2741 | 6 | 3 |
| test_hard | gemma-4-31b | 0 | extract | 2760 | 2760 | 2760 | 0 | 2141774 |  |  |  | 766 |
| test_hard | gemma-4-31b | 0 | point | 2100 | 2100 | 2100 | 0 | 518232 |  |  |  | 121 |
| test_hard | gemma-4-31b | 0 | direct | 2760 | 2760 | 2760 | 21 | 1404314 |  |  |  | 463 |
| test_hard | gemma-4-31b | 0 | executor | 2760 | 2760 | 2760 | 57 | 1923153 |  |  | 0 | 954 |
| test_hard | gemma-4-31b | 0 | executor_h | 2760 | 2760 | 2760 | 0 | 551 | 1 | 2759 | 0 | 8 |
| test_hard | gpt-oss-120b | 0 | extract | 2760 | 2760 | 2760 | 0 | 4471747 |  |  |  | 1181 |
| test_hard | gpt-oss-120b | 0 | point | 2100 | 2100 | 2100 | 0 | 1761577 |  |  |  | 305 |
| test_hard | gpt-oss-120b | 0 | direct | 2760 | 2760 | 2760 | 0 | 1820631 |  |  |  | 377 |
| test_hard | gpt-oss-120b | 0 | executor | 2760 | 2760 | 2760 | 0 | 1727003 |  |  | 0 | 500 |
| test_hard | gpt-oss-120b | 0 | executor_h | 2760 | 2760 | 2760 | 0 | 590 | 2 | 2758 | 0 | 2 |
| test_hard | muse-glimmer-1.5-30b | 0 | extract | 2760 | 2760 | 2760 | 0 | 2192924 |  |  |  | 488 |
| test_hard | muse-glimmer-1.5-30b | 0 | point | 2100 | 2100 | 2100 | 0 | 970614 |  |  |  | 175 |
| test_hard | muse-glimmer-1.5-30b | 0 | direct | 2760 | 2760 | 2760 | 0 | 853650 |  |  |  | 179 |
| test_hard | muse-glimmer-1.5-30b | 0 | executor | 2760 | 2760 | 2760 | 0 | 637550 |  |  | 0 | 247 |
| test_hard | muse-glimmer-1.5-30b | 0 | executor_h | 2760 | 2760 | 2760 | 0 | 0 | 0 | 2760 | 0 | 0 |
| test_hard | qwen4-35b-a3b | 0 | extract | 2760 | 2760 | 2760 | 2 | 3193009 |  |  |  | 2365 |
| test_hard | qwen4-35b-a3b | 0 | point | 2100 | 2100 | 2100 | 1 | 989182 |  |  |  | 685 |
| test_hard | qwen4-35b-a3b | 0 | direct | 2760 | 2760 | 2760 | 9 | 1970954 |  |  |  | 1587 |
| test_hard | qwen4-35b-a3b | 0 | executor | 2760 | 2760 | 2760 | 0 | 940232 |  |  | 2 | 860 |
| test_hard | qwen4-35b-a3b | 0 | executor_h | 2760 | 2760 | 2760 | 0 | 2305 | 10 | 2748 | 2 | 4 |
| test_hard | qwen4-35b-a3b-none | 0 | extract | 2760 | 2760 | 2760 | 0 | 1825360 |  |  |  | 1290 |
| test_hard | qwen4-35b-a3b-none | 0 | point | 2100 | 2100 | 2100 | 0 | 585538 |  |  |  | 394 |
| test_hard | qwen4-35b-a3b-none | 0 | direct | 2760 | 2760 | 2760 | 0 | 889937 |  |  |  | 635 |
| test_hard | qwen4-35b-a3b-none | 0 | executor | 2760 | 2760 | 2760 | 0 | 769415 |  |  | 37 | 675 |
| test_hard | qwen4-35b-a3b-none | 0 | executor_h | 2760 | 2760 | 2760 | 0 | 23399 | 88 | 2635 | 37 | 17 |
| test_stress | gemma-4-31b | 0 | extract | 780 | 780 | 780 | 0 | 649252 |  |  |  | 238 |
| test_stress | gemma-4-31b | 0 | point | 580 | 580 | 580 | 0 | 131722 |  |  |  | 33 |
| test_stress | gemma-4-31b | 0 | direct | 780 | 780 | 780 | 6 | 395693 |  |  |  | 204 |
| test_stress | gemma-4-31b | 0 | executor | 780 | 780 | 780 | 12 | 507348 |  |  | 0 | 307 |
| test_stress | gemma-4-31b | 0 | executor_h | 780 | 780 | 780 | 0 | 0 | 0 | 780 | 0 | 0 |
| test_stress | gpt-oss-120b | 0 | extract | 780 | 780 | 780 | 0 | 1237814 |  |  |  | 321 |
| test_stress | gpt-oss-120b | 0 | point | 580 | 580 | 580 | 0 | 481609 |  |  |  | 88 |
| test_stress | gpt-oss-120b | 0 | direct | 780 | 780 | 780 | 0 | 466051 |  |  |  | 100 |
| test_stress | gpt-oss-120b | 0 | executor | 780 | 780 | 780 | 0 | 514269 |  |  | 0 | 158 |
| test_stress | gpt-oss-120b | 0 | executor_h | 780 | 780 | 780 | 0 | 0 | 0 | 780 | 0 | 0 |
| test_stress | muse-glimmer-1.5-30b | 0 | extract | 780 | 780 | 780 | 0 | 610745 |  |  |  | 136 |
| test_stress | muse-glimmer-1.5-30b | 0 | point | 580 | 580 | 580 | 0 | 252659 |  |  |  | 57 |
| test_stress | muse-glimmer-1.5-30b | 0 | direct | 780 | 780 | 780 | 0 | 206661 |  |  |  | 51 |
| test_stress | muse-glimmer-1.5-30b | 0 | executor | 780 | 780 | 780 | 0 | 182432 |  |  | 0 | 77 |
| test_stress | muse-glimmer-1.5-30b | 0 | executor_h | 780 | 780 | 780 | 0 | 0 | 0 | 780 | 0 | 0 |
| test_stress | qwen4-35b-a3b | 0 | extract | 780 | 780 | 780 | 1 | 893894 |  |  |  | 683 |
| test_stress | qwen4-35b-a3b | 0 | point | 580 | 580 | 580 | 0 | 209153 |  |  |  | 144 |
| test_stress | qwen4-35b-a3b | 0 | direct | 780 | 780 | 780 | 0 | 356539 |  |  |  | 283 |
| test_stress | qwen4-35b-a3b | 0 | executor | 780 | 780 | 780 | 0 | 296329 |  |  | 1 | 266 |
| test_stress | qwen4-35b-a3b | 0 | executor_h | 780 | 780 | 780 | 0 | 102 | 1 | 778 | 1 | 1 |
| test_stress | qwen4-35b-a3b-none | 0 | extract | 780 | 780 | 780 | 0 | 546983 |  |  |  | 392 |
| test_stress | qwen4-35b-a3b-none | 0 | point | 580 | 580 | 580 | 0 | 160896 |  |  |  | 109 |
| test_stress | qwen4-35b-a3b-none | 0 | direct | 780 | 780 | 780 | 0 | 254107 |  |  |  | 186 |
| test_stress | qwen4-35b-a3b-none | 0 | executor | 780 | 780 | 780 | 0 | 225787 |  |  | 2 | 203 |
| test_stress | qwen4-35b-a3b-none | 0 | executor_h | 780 | 780 | 780 | 0 | 613 | 2 | 776 | 2 | 2 |

## 2. Wall time and GPU-hours per run (start/end from run_accounting.log; model load included; GPU-h = wall x GPUs)

| split | configuration | rep | GPUs | start | end | exit | wall min | GPU-h | output tokens (all routes) | truncated (all routes) |
|---|---|---|---|---|---|---|---|---|---|---|
| test | gemma-4-31b | 0 | 0,1 | 2026-12-22T01:30:02-05:00 | 2026-12-22T02:06:40-05:00 | 0 | 36.6 | 1.22 | 5594367 | 65 |
| test | gpt-oss-120b | 0 | 7 | 2026-12-21T23:11:53-05:00 | 2026-12-21T23:50:47-05:00 | 0 | 38.9 | 0.65 | 9076243 | 0 |
| test | gpt-oss-120b | 1 | 2 | 2026-12-22T01:31:03-05:00 | 2026-12-22T02:07:06-05:00 | 0 | 36.0 | 0.6 | 9036450 | 0 |
| test | gpt-oss-120b | 2 | 2 | 2026-12-22T02:07:06-05:00 | 2026-12-22T02:42:45-05:00 | 0 | 35.6 | 0.59 | 9043210 | 0 |
| test | muse-glimmer-1.5-30b | 0 | 7 | 2026-12-22T00:11:42-05:00 | 2026-12-22T00:29:00-05:00 | 0 | 17.3 | 0.29 | 4303856 | 0 |
| test | qwen4-35b-a3b | 0 | 6 | 2026-12-21T23:11:53-05:00 | 2026-12-22T00:27:04-05:00 | 0 | 75.2 | 1.25 | 5717496 | 0 |
| test | qwen4-35b-a3b | 1 | 7 | 2026-12-22T00:49:51-05:00 | 2026-12-22T02:05:03-05:00 | 0 | 75.2 | 1.25 | 5737365 | 1 |
| test | qwen4-35b-a3b | 2 | 7 | 2026-12-22T02:05:03-05:00 | 2026-12-22T03:21:39-05:00 | 0 | 76.6 | 1.28 | 5749882 | 3 |
| test | qwen4-35b-a3b-none | 0 | 6 | 2026-12-22T00:47:51-05:00 | 2026-12-22T01:39:43-05:00 | 0 | 51.9 | 0.86 | 4052449 | 0 |
| test_hard | gemma-4-31b | 0 | 0,1 | 2026-12-22T02:27:20-05:00 | 2026-12-22T03:07:21-05:00 | 0 | 40.0 | 1.33 | 5988024 | 78 |
| test_hard | gpt-oss-120b | 0 | 4 | 2026-12-22T01:33:04-05:00 | 2026-12-22T02:13:31-05:00 | 0 | 40.5 | 0.67 | 9781548 | 0 |
| test_hard | muse-glimmer-1.5-30b | 0 | 5 | 2026-12-22T01:33:04-05:00 | 2026-12-22T01:52:07-05:00 | 0 | 19.1 | 0.32 | 4654738 | 0 |
| test_hard | qwen4-35b-a3b | 0 | 3 | 2026-12-22T01:31:03-05:00 | 2026-12-22T03:04:18-05:00 | 0 | 93.2 | 1.55 | 7095682 | 12 |
| test_hard | qwen4-35b-a3b-none | 0 | 6 | 2026-12-22T02:00:12-05:00 | 2026-12-22T02:51:56-05:00 | 0 | 51.7 | 0.86 | 4093649 | 0 |
| test_stress | gemma-4-31b | 0 | 4,6 | 2026-12-22T03:12:33-05:00 | 2026-12-22T03:26:57-05:00 | 0 | 14.4 | 0.48 | 1684015 | 18 |
| test_stress | gpt-oss-120b | 0 | 4 | 2026-12-22T02:34:22-05:00 | 2026-12-22T02:46:31-05:00 | 0 | 12.2 | 0.2 | 2699743 | 0 |
| test_stress | muse-glimmer-1.5-30b | 0 | 5 | 2026-12-22T02:57:29-05:00 | 2026-12-22T03:03:40-05:00 | 0 | 6.2 | 0.1 | 1252497 | 0 |
| test_stress | qwen4-35b-a3b | 0 | 5 | 2026-12-22T02:12:15-05:00 | 2026-12-22T02:36:43-05:00 | 0 | 24.5 | 0.41 | 1756017 | 1 |
| test_stress | qwen4-35b-a3b-none | 0 | 2 | 2026-12-22T03:03:30-05:00 | 2026-12-22T03:19:53-05:00 | 0 | 16.4 | 0.27 | 1188386 | 0 |

## 3. GPU-hours per configuration and split

| configuration | test | test_hard | test_stress | total |
|---|---|---|---|---|
| gemma-4-31b | 1.22 | 1.33 | 0.48 | 3.04 |
| gpt-oss-120b | 1.84 | 0.67 | 0.20 | 2.72 |
| muse-glimmer-1.5-30b | 0.29 | 0.32 | 0.10 | 0.71 |
| qwen4-35b-a3b | 3.78 | 1.55 | 0.41 | 5.75 |
| qwen4-35b-a3b-none | 0.86 | 0.86 | 0.27 | 2.00 |
| **all** | 8.00 | 4.74 | 1.47 | **14.21** |

Study wall time (first start to last end): 2026-12-21T23:11:53-05:00 -> 2026-12-22T03:26:57-05:00 (4.25 h).

## 4. nvidia-smi logs (5 s samples; per log file: the GPUs of one launch)

| log file | GPUs | samples | busy share (util > 0) | mean util when busy | mean power W | max memory MiB |
|---|---|---|---|---|---|---|
| gpu_util_test_0_1.csv | [0, 1] | 440 | 0.97 | 99% | 652 | 75971 |
| gpu_util_test_2.csv | [2] | 431 | 0.98 | 99% | 662 | 79779 |
| gpu_util_test_6.20261222T004751.csv | [6] | 451 | 0.99 | 89% | 465 | 76585 |
| gpu_util_test_6.csv | [6] | 312 | 0.98 | 85% | 452 | 76585 |
| gpu_util_test_7.20261222T001141.csv | [7] | 234 | 0.91 | 98% | 627 | 76785 |
| gpu_util_test_7.20261222T004951.csv | [7] | 104 | 0.98 | 98% | 658 | 74085 |
| gpu_util_test_7.csv | [7] | 911 | 0.99 | 89% | 467 | 76073 |
| gpu_util_test_hard_0_1.csv | [0, 1] | 480 | 0.97 | 99% | 655 | 75981 |
| gpu_util_test_hard_3.csv | [3] | 560 | 0.99 | 91% | 471 | 76593 |
| gpu_util_test_hard_4.csv | [4] | 243 | 0.99 | 99% | 665 | 76255 |
| gpu_util_test_hard_5.csv | [5] | 115 | 0.97 | 99% | 649 | 73885 |
| gpu_util_test_hard_6.csv | [6] | 311 | 0.98 | 83% | 446 | 76595 |
| gpu_util_test_stress_2.csv | [2] | 99 | 0.92 | 82% | 408 | 76073 |
| gpu_util_test_stress_4.csv | [4] | 73 | 0.96 | 97% | 623 | 76137 |
| gpu_util_test_stress_4_6.csv | [4, 6] | 174 | 0.93 | 98% | 589 | 76137 |
| gpu_util_test_stress_5.20261222T025728.csv | [5] | 147 | 0.95 | 88% | 447 | 76073 |
| gpu_util_test_stress_5.csv | [5] | 38 | 0.92 | 95% | 587 | 75297 |
