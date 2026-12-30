# REVISION R1 — post hoc analysis of archived outputs (Phase A/B)

## Phase 0 inventory (archived inputs; read-only)

| path | sha256 (prefix) | note |
|---|---|---|
| `/home/manikm/ANCHOR_v2.2/rev_code/PROTOCOL_v2.3.md` | `208a19e5cd0f1e5e…` | frozen protocol (v2.3-final-freeze) |
| `/home/manikm/ANCHOR_v2.2/rev_code/FREEZE_FINAL.json` | `e642181a59c300b1…` | v2.3 freeze manifest |
| `/home/manikm/ANCHOR_v2.2/ps_code/PS_FREEZE.json` | `ec3f72683e28f5d3…` | post-study freeze manifest |
| `/home/manikm/ANCHOR_v2.2/rev_code/data/test.jsonl` | `b0d4cca1db6e408e…` | case file with gold metadata |
| `/home/manikm/ANCHOR_v2.2/rev_code/data/test_hard.jsonl` | `533a2da243dc886c…` | case file with gold metadata |
| `/home/manikm/ANCHOR_v2.2/rev_code/data/test_stress.jsonl` | `d4d8bc993c956895…` | case file with gold metadata |
| `/home/manikm/ANCHOR_v2.2/rev_code/data/dev.jsonl` | `75d95b85792ef8f7…` | case file with gold metadata |
| `/home/manikm/ANCHOR_v2.2/rev_code/data/pilot2.jsonl` | `464ed4d01b9a6024…` | case file with gold metadata |
| `/home/manikm/ANCHOR_v2.2/ps_code/data/medcalc_test.jsonl` | `28dfa808c9495ac8…` | external case file (post-study worktree; contains note texts, never packaged) |
| `/home/manikm/ANCHOR_v2.2/code/results/full/test/llm_rows.test.csv` | `f3b406fb14398644…` | per-case rows, test (all methods; reps 0–2 for qwen4-35b-a3b, gpt-oss-120b on test) |
| `/home/manikm/ANCHOR_v2.2/code/results/full/test_hard/llm_rows.test_hard.csv` | `0868055cca7ca614…` | per-case rows, test_hard (all methods; reps 0–2 for qwen4-35b-a3b, gpt-oss-120b on test) |
| `/home/manikm/ANCHOR_v2.2/code/results/full/test_stress/llm_rows.test_stress.csv` | `f274f04b900b1417…` | per-case rows, test_stress (all methods; reps 0–2 for qwen4-35b-a3b, gpt-oss-120b on test) |
| `/home/manikm/ANCHOR_v2.2/code/results/full/analysis/analysis.md` | `a7799dcf220816b3…` | frozen analysis output (Tables S7–S13 source) |
| `/home/manikm/ANCHOR_v2.2/code/results/full/RAW_SHA256_MANIFEST.txt` | `3264d8701b95861f…` | raw-output manifest |
| `/home/manikm/ANCHOR_v2.2/code/results/full/error_analysis/error_cases.csv` | `d1bd559347796c31…` | archived error review (376 case-repeats) |
| `/home/manikm/ANCHOR_v2.2/code/results/full/compute/run_accounting.csv` | `5ab1c7203acbf330…` | run accounting |
| `/home/manikm/ANCHOR_v2.2/ps_code/results_ps/ps_scores/case_level_v23_c1_d.csv` | `7f666cbd928bce69…` | external per-case outputs: ANCHOR, C1, ANCHOR-D, B1, B1-D, B0-C, original B0 |
| `/home/manikm/ANCHOR_v2.2/ps_code/results_ps/ps_scores/CONVENTION_MATCHED.md` | `75e0a69790bcc848…` | post-study convention-matched table |

Raw synthetic outputs: 95 JSONL files under `/home/manikm/ANCHOR_v2.2/full/runs` (extraction JSONs are the `*.extract.r*.jsonl` and `*.extract_h*` files); per-file hashes are in RAW_SHA256_MANIFEST.txt.

Raw external outputs: 40 JSONL files under `external/medcalc_runs` and `post_study/runs` (not copied into any package: patient-level external outputs).

Run logs: 19 per-job vLLM logs plus scheduler logs under `/home/manikm/ANCHOR_v2.2/full/logs`.

Earliest held-out inference start (meta `started`): **2026-12-21T23:12:50** in `/home/manikm/ANCHOR_v2.2/full/runs/gpt-oss-120b/test.direct.r0.meta.json`; latest: 2026-12-22T03:13:50 in `/home/manikm/ANCHOR_v2.2/full/runs/gemma-4-31b/test_stress.point.r0.meta.json`.

## Case schema (data/test.jsonl, 2,760 cases)

| field | meaning (from generator / case files) |
|---|---|
| `family` | family id `split:RULE#NNNN`; resampling unit |
| `variant` | view type: pres_only (360), missing (360), prior_distractor (300), full_conv (360), full_all (360), req_pres (360), req_later (360), undated (300) |
| `task` | convention (1380), all (660), requested (720) |
| `requested` | requested anchor id for task `requested` (`pres`/`later`), else null |
| `anchors` | list of {id, label, episode (current/prior), time_h} |
| `gold` | gold score set (union over admissible anchors); Wells in half-point units |
| `gold_per_anchor` | {anchor id: gold set at that anchor} |
| `gold_missing_normal`, `gold_sens_ever` | alternate gold (missing-as-normal; ever-before prior VTE) |
| `facts` | visible gold facts: var, raw, quote, anchor (or null), order; optional event_h, onset, undated, text |
| `truth` | latent truth: demo, timed (per anchor), ever (event hour), look (lookback), active |
| `strata` | coupling_exposed, determinate, timepoint_dependent |
| `rule`, `render_family` | calculator; renderer F1/F2/F3 (natural) or F4 (hard) |

Top-level key counts: {'anchors': 2760, 'facts': 2760, 'family': 2760, 'gold': 2760, 'gold_missing_normal': 2760, 'gold_per_anchor': 2760, 'gold_sens_ever': 2760, 'note': 2760, 'question': 2760, 'render_family': 2760, 'requested': 2760, 'rule': 2760, 'split': 2760, 'strata': 2760, 'task': 2760, 'truth': 2760, 'variant': 2760}

Fact key counts: {'anchor': 27248, 'order': 27248, 'quote': 27248, 'raw': 27248, 'var': 27248, 'undated': 300, 'event_h': 4637, 'text': 5776, 'onset': 215}

Row files add per-method fields (`method`, `model`, `rep`, `pred` with `|`-separated scores or `invalid`/`abstain`, `exact`, `false_det`, `sound`, `size`, `applicable`, `in_episode_onset`, `timepoint_dependent`, `coupling_exposed`, `determinate`, extraction metrics).
