Confirmatory = set 'test', repeat 0. Other sets and repeats are secondary or descriptive.

# Confirmatory: natural test set (F1-F3), repeat 0

## Primary and pre-specified secondary hypotheses (v2.2.1 definitions, v2.3 A23 inference)

## H1a: false_det, ANCHOR vs B0-direct

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.044 | [-0.060, -0.028] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 56 | -0.097 [-0.138, -0.059] | supported |
| gpt-oss-120b | -0.047 | [-0.065, -0.031] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 58 | -0.128 [-0.169, -0.089] | supported |
| muse-glimmer-1.5-30b | -0.035 | [-0.050, -0.020] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 26 | -0.067 [-0.098, -0.041] | supported |
| qwen4-35b-a3b | -0.063 | [-0.080, -0.047] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 113 | -0.217 [-0.269, -0.164] | supported |
| qwen4-35b-a3b-none | -0.117 | [-0.136, -0.097] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 201 | -0.433 [-0.491, -0.371] | supported |

## H1b: false_det, ANCHOR vs B0-direct, timepoint_dependent

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.015 | [-0.026, -0.006] | bootstrap | 0.0078 | 0.0391 | 533 | 330 | 8 | -0.024 [-0.047, -0.008] | supported |
| gpt-oss-120b | -0.011 | [-0.021, -0.004] | bootstrap | 0.0312 | 0.1250 | 533 | 330 | 6 | -0.018 [-0.039, -0.003] | not supported |
| muse-glimmer-1.5-30b | 0.000 | [-0.013, 0.013] | newcombe-rho1 | 1.0000 | 1.0000 | 533 | 330 | 0 | 0.000 [-0.012, 0.012] | not supported (0 discordant families) |
| qwen4-35b-a3b | -0.004 | [-0.020, 0.011] | newcombe-rho1 | 0.6250 | 1.0000 | 533 | 330 | 4 | -0.006 [-0.024, 0.009] | not supported (4 discordant families) |
| qwen4-35b-a3b-none | -0.017 | [-0.032, -0.004] | bootstrap | 0.0352 | 0.1250 | 533 | 330 | 15 | -0.027 [-0.054, -0.004] | not supported |

## H2: exact, ANCHOR vs B2-marginal, coupling_exposed

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.960 | [0.933, 0.982] | bootstrap | 0.0001 | 0.0005 | 396 | 236 |  |  | supported |
| gpt-oss-120b | 0.907 | [0.874, 0.938] | bootstrap | 0.0001 | 0.0005 | 396 | 236 |  |  | supported |
| muse-glimmer-1.5-30b | 0.992 | [0.983, 1.000] | bootstrap | 0.0001 | 0.0005 | 396 | 236 |  |  | supported |
| qwen4-35b-a3b | 0.942 | [0.916, 0.965] | bootstrap | 0.0001 | 0.0005 | 396 | 236 |  |  | supported |
| qwen4-35b-a3b-none | 0.838 | [0.787, 0.887] | bootstrap | 0.0001 | 0.0005 | 396 | 236 |  |  | supported |

## H2b: exact, ANCHOR vs B0-direct, timepoint_dependent

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.265 | [0.220, 0.309] | bootstrap | 0.0001 | 0.0005 | 533 | 330 |  |  | supported |
| gpt-oss-120b | 0.263 | [0.213, 0.310] | bootstrap | 0.0001 | 0.0005 | 533 | 330 |  |  | supported |
| muse-glimmer-1.5-30b | 0.191 | [0.153, 0.230] | bootstrap | 0.0001 | 0.0005 | 533 | 330 |  |  | supported |
| qwen4-35b-a3b | 0.291 | [0.244, 0.337] | bootstrap | 0.0001 | 0.0005 | 533 | 330 |  |  | supported |
| qwen4-35b-a3b-none | 0.302 | [0.253, 0.346] | bootstrap | 0.0001 | 0.0005 | 533 | 330 |  |  | supported |

## H3: exact, ANCHOR@normal vs B1-LLM-normal@normal, determinate

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.015 | [-0.042, 0.013] | bootstrap | 0.3438 | n/a | 1650 | 342 |  |  | not shown |
| gpt-oss-120b | 0.003 | [-0.024, 0.029] | bootstrap | 0.8619 | n/a | 1650 | 342 |  |  | not shown |
| muse-glimmer-1.5-30b | -0.019 | [-0.042, 0.002] | bootstrap | 0.0933 | n/a | 1650 | 342 |  |  | not shown |
| qwen4-35b-a3b | -0.010 | [-0.033, 0.013] | bootstrap | 0.4164 | n/a | 1650 | 342 |  |  | not shown |
| qwen4-35b-a3b-none | -0.019 | [-0.047, 0.010] | bootstrap | 0.2014 | n/a | 1650 | 342 |  |  | not shown |

## H5-exact: exact, ANCHOR vs B5-llm-executor

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.126 | [0.096, 0.155] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 |  |  | supported |
| gpt-oss-120b | 0.070 | [0.048, 0.091] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 |  |  | supported |
| muse-glimmer-1.5-30b | 0.049 | [0.023, 0.075] | bootstrap | 0.0003 | 0.0005 | 2760 | 360 |  |  | supported |
| qwen4-35b-a3b | 0.122 | [0.097, 0.147] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 |  |  | supported |
| qwen4-35b-a3b-none | 0.150 | [0.122, 0.177] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 |  |  | supported |

## H5-falsedet: false_det, ANCHOR vs B5-llm-executor

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.052 | [-0.069, -0.036] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 70 | -0.156 [-0.199, -0.114] | supported |
| gpt-oss-120b | -0.028 | [-0.036, -0.020] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 60 | -0.161 [-0.203, -0.124] | supported |
| muse-glimmer-1.5-30b | -0.037 | [-0.053, -0.022] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 26 | -0.072 [-0.104, -0.048] | supported |
| qwen4-35b-a3b | -0.050 | [-0.065, -0.035] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 66 | -0.158 [-0.200, -0.120] | supported |
| qwen4-35b-a3b-none | -0.100 | [-0.119, -0.083] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 162 | -0.394 [-0.447, -0.340] | supported |

## T1: ANCHOR false-determinate rate vs the 0.03 research benchmark target (not a safety claim)

Case-weighted estimand (primary): Clopper-Pearson on the rho = 1 effective sample size (Kish effective number of families). Family-level estimand: families with >= 1 false-determinate case, exact Clopper-Pearson. Kish-ICC interval: secondary, reported only (non-monotone).

| model | events / cases | families | case-weighted rate [95% CI] | within target | families with event | family-level rate [95% CI] | ICC (ANOVA) | Kish-ICC 95% CI |
|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 12.0 / 2760 | 360 | 0.004 [0.000, 0.018] | yes | 12 | 0.033 [0.017, 0.058] | 0.010 | [0.002, 0.008] |
| gpt-oss-120b | 8.0 / 2760 | 360 | 0.003 [0.000, 0.016] | yes | 7 | 0.019 [0.008, 0.040] | 0.053 | [0.001, 0.006] |
| muse-glimmer-1.5-30b | 1.0 / 2760 | 360 | 0.000 [0.000, 0.011] | yes | 1 | 0.003 [0.000, 0.015] | 0.014 | [0.000, 0.002] |
| qwen4-35b-a3b | 25.0 / 2760 | 360 | 0.009 [0.002, 0.025] | yes | 20 | 0.056 [0.034, 0.084] | 0.070 | [0.005, 0.014] |
| qwen4-35b-a3b-none | 39.0 / 2760 | 360 | 0.014 [0.005, 0.032] | no | 29 | 0.081 [0.055, 0.114] | 0.085 | [0.009, 0.021] |

# Secondary analysis: hardened variant ANCHOR-H (v2.3 A24/A25; developed after Pilot 2; separate Holm families; never replaces a primary result)

## S1a: false_det, ANCHOR-H vs B0-direct

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.048 | [-0.065, -0.032] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 47 | -0.131 [-0.169, -0.098] | supported |
| gpt-oss-120b | -0.049 | [-0.067, -0.033] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 55 | -0.142 [-0.182, -0.105] | supported |
| muse-glimmer-1.5-30b | -0.035 | [-0.050, -0.020] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 25 | -0.069 [-0.101, -0.045] | supported |
| qwen4-35b-a3b | -0.071 | [-0.087, -0.055] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 101 | -0.261 [-0.310, -0.214] | supported |
| qwen4-35b-a3b-none | -0.124 | [-0.143, -0.105] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 195 | -0.467 [-0.522, -0.407] | supported |

## S1b: false_det, ANCHOR-H vs B0-direct, timepoint_dependent

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.015 | [-0.026, -0.006] | bootstrap | 0.0078 | 0.0391 | 533 | 330 | 8 | -0.024 [-0.047, -0.008] | supported |
| gpt-oss-120b | -0.011 | [-0.021, -0.004] | bootstrap | 0.0312 | 0.1250 | 533 | 330 | 6 | -0.018 [-0.039, -0.003] | not supported |
| muse-glimmer-1.5-30b | 0.000 | [-0.013, 0.013] | newcombe-rho1 | 1.0000 | 1.0000 | 533 | 330 | 0 | 0.000 [-0.012, 0.012] | not supported (0 discordant families) |
| qwen4-35b-a3b | -0.004 | [-0.020, 0.011] | newcombe-rho1 | 0.6250 | 1.0000 | 533 | 330 | 4 | -0.006 [-0.024, 0.009] | not supported (4 discordant families) |
| qwen4-35b-a3b-none | -0.017 | [-0.032, -0.004] | bootstrap | 0.0352 | 0.1250 | 533 | 330 | 15 | -0.027 [-0.054, -0.004] | not supported |

## S2: exact, ANCHOR-H vs B2-marginal-H, coupling_exposed

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.960 | [0.933, 0.982] | bootstrap | 0.0001 | 0.0005 | 396 | 236 |  |  | supported |
| gpt-oss-120b | 0.907 | [0.874, 0.938] | bootstrap | 0.0001 | 0.0005 | 396 | 236 |  |  | supported |
| muse-glimmer-1.5-30b | 0.992 | [0.983, 1.000] | bootstrap | 0.0001 | 0.0005 | 396 | 236 |  |  | supported |
| qwen4-35b-a3b | 0.944 | [0.919, 0.967] | bootstrap | 0.0001 | 0.0005 | 396 | 236 |  |  | supported |
| qwen4-35b-a3b-none | 0.841 | [0.791, 0.889] | bootstrap | 0.0001 | 0.0005 | 396 | 236 |  |  | supported |

## S2b: exact, ANCHOR-H vs B0-direct, timepoint_dependent

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.265 | [0.220, 0.309] | bootstrap | 0.0001 | 0.0005 | 533 | 330 |  |  | supported |
| gpt-oss-120b | 0.263 | [0.213, 0.310] | bootstrap | 0.0001 | 0.0005 | 533 | 330 |  |  | supported |
| muse-glimmer-1.5-30b | 0.191 | [0.153, 0.230] | bootstrap | 0.0001 | 0.0005 | 533 | 330 |  |  | supported |
| qwen4-35b-a3b | 0.293 | [0.246, 0.338] | bootstrap | 0.0001 | 0.0005 | 533 | 330 |  |  | supported |
| qwen4-35b-a3b-none | 0.304 | [0.256, 0.349] | bootstrap | 0.0001 | 0.0005 | 533 | 330 |  |  | supported |

## S5-exact: exact, ANCHOR-H vs B5-llm-executor-H

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.126 | [0.096, 0.155] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 |  |  | supported |
| gpt-oss-120b | 0.070 | [0.048, 0.091] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 |  |  | supported |
| muse-glimmer-1.5-30b | 0.049 | [0.023, 0.075] | bootstrap | 0.0003 | 0.0005 | 2760 | 360 |  |  | supported |
| qwen4-35b-a3b | 0.122 | [0.098, 0.148] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 |  |  | supported |
| qwen4-35b-a3b-none | 0.151 | [0.122, 0.178] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 |  |  | supported |

## S5-falsedet: false_det, ANCHOR-H vs B5-llm-executor-H

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.057 | [-0.073, -0.041] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 68 | -0.189 [-0.233, -0.150] | supported |
| gpt-oss-120b | -0.030 | [-0.038, -0.022] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 63 | -0.175 [-0.218, -0.138] | supported |
| muse-glimmer-1.5-30b | -0.038 | [-0.054, -0.022] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 27 | -0.075 [-0.107, -0.050] | supported |
| qwen4-35b-a3b | -0.056 | [-0.071, -0.041] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 73 | -0.194 [-0.239, -0.155] | supported |
| qwen4-35b-a3b-none | -0.104 | [-0.122, -0.086] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 165 | -0.411 [-0.464, -0.356] | supported |

## S0-exact: exact, ANCHOR-H vs ANCHOR

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.000 | [0.000, 0.000] | bootstrap | 1.0000 | 1.0000 | 2760 | 360 |  |  | descriptive |
| gpt-oss-120b | 0.000 | [0.000, 0.000] | bootstrap | 1.0000 | 1.0000 | 2760 | 360 |  |  | descriptive |
| muse-glimmer-1.5-30b | 0.000 | [0.000, 0.000] | bootstrap | 1.0000 | 1.0000 | 2760 | 360 |  |  | descriptive |
| qwen4-35b-a3b | 0.001 | [0.000, 0.002] | bootstrap | 0.4910 | 1.0000 | 2760 | 360 |  |  | descriptive |
| qwen4-35b-a3b-none | 0.005 | [0.002, 0.008] | bootstrap | 0.0002 | 0.0010 | 2760 | 360 |  |  | descriptive |

## S0-falsedet: false_det, ANCHOR-H vs ANCHOR

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.004 | [-0.007, -0.002] | bootstrap | 0.0005 | 0.0015 | 2760 | 360 | 12 | -0.033 [-0.057, -0.016] | descriptive |
| gpt-oss-120b | -0.002 | [-0.005, -0.000] | bootstrap | 0.0625 | 0.1250 | 2760 | 360 | 5 | -0.014 [-0.032, -0.001] | descriptive |
| muse-glimmer-1.5-30b | -0.000 | [-0.011, 0.010] | newcombe-rho1 | 1.0000 | 1.0000 | 2760 | 360 | 1 | -0.003 [-0.016, 0.008] | descriptive |
| qwen4-35b-a3b | -0.008 | [-0.012, -0.004] | bootstrap | 0.0000 | 0.0002 | 2760 | 360 | 16 | -0.044 [-0.071, -0.025] | descriptive |
| qwen4-35b-a3b-none | -0.007 | [-0.011, -0.004] | bootstrap | 0.0000 | 0.0002 | 2760 | 360 | 16 | -0.033 [-0.056, -0.015] | descriptive |

## T1-H: ANCHOR-H false-determinate rate vs the 0.03 research benchmark target (not a safety claim)

Case-weighted estimand (primary): Clopper-Pearson on the rho = 1 effective sample size (Kish effective number of families). Family-level estimand: families with >= 1 false-determinate case, exact Clopper-Pearson. Kish-ICC interval: secondary, reported only (non-monotone).

| model | events / cases | families | case-weighted rate [95% CI] | within target | families with event | family-level rate [95% CI] | ICC (ANOVA) | Kish-ICC 95% CI |
|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.0 / 2760 | 360 | 0.000 [0.000, 0.010] | yes | 0 | 0.000 [0.000, 0.010] | n/a | [0.000, 0.010] |
| gpt-oss-120b | 2.0 / 2760 | 360 | 0.001 [0.000, 0.012] | yes | 2 | 0.006 [0.001, 0.020] | 0.014 | [0.000, 0.003] |
| muse-glimmer-1.5-30b | 0.0 / 2760 | 360 | 0.000 [0.000, 0.010] | yes | 0 | 0.000 [0.000, 0.010] | n/a | [0.000, 0.010] |
| qwen4-35b-a3b | 4.0 / 2760 | 360 | 0.001 [0.000, 0.013] | yes | 4 | 0.011 [0.003, 0.028] | 0.008 | [0.000, 0.004] |
| qwen4-35b-a3b-none | 19.0 / 2760 | 360 | 0.007 [0.001, 0.022] | yes | 17 | 0.047 [0.028, 0.075] | 0.042 | [0.004, 0.011] |

# Sensitivity (A26): primary hypotheses excluding in-episode-onset cases (gold dates a newly diagnosed condition at its diagnosis; ANCHOR does not assume diagnosis time = onset). Descriptive; no Holm claim.

## sens-H1a: false_det, ANCHOR vs B0-direct

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.040 | [-0.055, -0.024] | bootstrap | 0.0001 | 0.0005 | 2545 | 360 | 54 | -0.092 [-0.131, -0.054] | supported |
| gpt-oss-120b | -0.043 | [-0.059, -0.028] | bootstrap | 0.0001 | 0.0005 | 2545 | 360 | 53 | -0.125 [-0.165, -0.089] | supported |
| muse-glimmer-1.5-30b | -0.031 | [-0.045, -0.017] | bootstrap | 0.0001 | 0.0005 | 2545 | 360 | 25 | -0.064 [-0.095, -0.039] | supported |
| qwen4-35b-a3b | -0.058 | [-0.074, -0.042] | bootstrap | 0.0001 | 0.0005 | 2545 | 360 | 101 | -0.200 [-0.250, -0.151] | supported |
| qwen4-35b-a3b-none | -0.117 | [-0.136, -0.098] | bootstrap | 0.0001 | 0.0005 | 2545 | 360 | 190 | -0.422 [-0.479, -0.362] | supported |

## sens-H2: exact, ANCHOR vs B2-marginal, coupling_exposed

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 1.000 | [1.000, 1.000] | bootstrap | 0.0001 | 0.0005 | 376 | 225 |  |  | supported |
| gpt-oss-120b | 0.936 | [0.910, 0.961] | bootstrap | 0.0001 | 0.0005 | 376 | 225 |  |  | supported |
| muse-glimmer-1.5-30b | 1.000 | [1.000, 1.000] | bootstrap | 0.0001 | 0.0005 | 376 | 225 |  |  | supported |
| qwen4-35b-a3b | 0.949 | [0.924, 0.971] | bootstrap | 0.0001 | 0.0005 | 376 | 225 |  |  | supported |
| qwen4-35b-a3b-none | 0.880 | [0.835, 0.923] | bootstrap | 0.0001 | 0.0005 | 376 | 225 |  |  | supported |

## sens-H5-exact: exact, ANCHOR vs B5-llm-executor

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.190 | [0.167, 0.213] | bootstrap | 0.0001 | 0.0005 | 2545 | 360 |  |  | supported |
| gpt-oss-120b | 0.117 | [0.101, 0.133] | bootstrap | 0.0001 | 0.0005 | 2545 | 360 |  |  | supported |
| muse-glimmer-1.5-30b | 0.079 | [0.059, 0.102] | bootstrap | 0.0001 | 0.0005 | 2545 | 360 |  |  | supported |
| qwen4-35b-a3b | 0.157 | [0.135, 0.180] | bootstrap | 0.0001 | 0.0005 | 2545 | 360 |  |  | supported |
| qwen4-35b-a3b-none | 0.201 | [0.177, 0.225] | bootstrap | 0.0001 | 0.0005 | 2545 | 360 |  |  | supported |

## sens-H5-falsedet: false_det, ANCHOR vs B5-llm-executor

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.049 | [-0.065, -0.034] | bootstrap | 0.0001 | 0.0005 | 2545 | 360 | 69 | -0.153 [-0.196, -0.112] | supported |
| gpt-oss-120b | -0.026 | [-0.035, -0.019] | bootstrap | 0.0001 | 0.0005 | 2545 | 360 | 53 | -0.142 [-0.182, -0.107] | supported |
| muse-glimmer-1.5-30b | -0.033 | [-0.047, -0.019] | bootstrap | 0.0001 | 0.0005 | 2545 | 360 | 26 | -0.072 [-0.104, -0.048] | supported |
| qwen4-35b-a3b | -0.046 | [-0.060, -0.032] | bootstrap | 0.0001 | 0.0005 | 2545 | 360 | 61 | -0.150 [-0.190, -0.114] | supported |
| qwen4-35b-a3b-none | -0.096 | [-0.114, -0.079] | bootstrap | 0.0001 | 0.0005 | 2545 | 360 | 154 | -0.378 [-0.430, -0.324] | supported |

## Matched evidence (A25)

| model | ANCHOR-H cases with E_H != E | B5-H rows | B5-H evidence-verified | B5 evidence-verified |
|---|---|---|---|---|
| gemma-4-31b | 0/2760 | 2760 | 2760/2760 | 2760/2760 |
| gpt-oss-120b | 0/2760 | 2760 | 2760/2760 | 2760/2760 |
| muse-glimmer-1.5-30b | 0/2760 | 2760 | 2760/2760 | 2760/2760 |
| qwen4-35b-a3b | 3/2760 | 2760 | 2760/2760 | 2760/2760 |
| qwen4-35b-a3b-none | 13/2754 | 2760 | 2754/2754 | 2754/2754 |


## All methods (micro / macro over scores; B1 on its applicable subset only)

| model | method | stratum | n | exact micro | exact macro | false-det | sound | invalid/abstain |
|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | ANCHOR | ALL | 2760 | 0.930 | 0.928 | 0.004 | 0.996 | 0.000 |
| gemma-4-31b | ANCHOR | coupling_exposed | 396 | 0.960 | 0.954 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR | determinate | 1736 | 0.917 | 0.920 | 0.007 | 0.993 | 0.000 |
| gemma-4-31b | ANCHOR | in_episode_onset | 215 | 0.163 | 0.120 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR | task=all | 660 | 0.950 | 0.954 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR | task=convention | 1380 | 0.956 | 0.955 | 0.009 | 0.991 | 0.000 |
| gemma-4-31b | ANCHOR | task=requested | 720 | 0.864 | 0.864 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR | timepoint_dependent | 533 | 0.953 | 0.959 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR-H | ALL | 2760 | 0.930 | 0.928 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR-H | coupling_exposed | 396 | 0.960 | 0.954 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR-H | determinate | 1736 | 0.917 | 0.920 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR-H | in_episode_onset | 215 | 0.163 | 0.120 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR-H | task=all | 660 | 0.950 | 0.954 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR-H | task=convention | 1380 | 0.956 | 0.955 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR-H | task=requested | 720 | 0.864 | 0.864 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR-H | timepoint_dependent | 533 | 0.953 | 0.959 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@ever | ALL | 2760 | 0.935 | 0.932 | 0.004 | 0.996 | 0.000 |
| gemma-4-31b | ANCHOR@ever | coupling_exposed | 396 | 0.970 | 0.966 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@ever | determinate | 1736 | 0.919 | 0.922 | 0.007 | 0.993 | 0.000 |
| gemma-4-31b | ANCHOR@ever | in_episode_onset | 215 | 0.219 | 0.202 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@ever | task=all | 660 | 0.968 | 0.971 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@ever | task=convention | 1380 | 0.956 | 0.955 | 0.009 | 0.991 | 0.000 |
| gemma-4-31b | ANCHOR@ever | task=requested | 720 | 0.864 | 0.864 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@ever | timepoint_dependent | 533 | 0.961 | 0.966 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@normal | ALL | 2760 | 0.930 | 0.928 | 0.004 | 0.996 | 0.000 |
| gemma-4-31b | ANCHOR@normal | coupling_exposed | 396 | 0.960 | 0.954 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@normal | determinate | 1736 | 0.917 | 0.920 | 0.007 | 0.993 | 0.000 |
| gemma-4-31b | ANCHOR@normal | in_episode_onset | 215 | 0.163 | 0.120 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@normal | task=all | 660 | 0.950 | 0.954 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@normal | task=convention | 1380 | 0.956 | 0.955 | 0.009 | 0.991 | 0.000 |
| gemma-4-31b | ANCHOR@normal | task=requested | 720 | 0.864 | 0.864 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@normal | timepoint_dependent | 533 | 0.953 | 0.959 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B0-direct | ALL | 2760 | 0.875 | 0.877 | 0.048 | 0.891 | 0.000 |
| gemma-4-31b | B0-direct | coupling_exposed | 396 | 0.702 | 0.714 | 0.013 | 0.763 | 0.000 |
| gemma-4-31b | B0-direct | determinate | 1736 | 0.972 | 0.970 | 0.016 | 0.984 | 0.000 |
| gemma-4-31b | B0-direct | in_episode_onset | 215 | 0.819 | 0.726 | 0.093 | 0.828 | 0.000 |
| gemma-4-31b | B0-direct | task=all | 660 | 0.720 | 0.742 | 0.017 | 0.765 | 0.000 |
| gemma-4-31b | B0-direct | task=convention | 1380 | 0.921 | 0.921 | 0.056 | 0.926 | 0.000 |
| gemma-4-31b | B0-direct | task=requested | 720 | 0.929 | 0.929 | 0.062 | 0.938 | 0.000 |
| gemma-4-31b | B0-direct | timepoint_dependent | 533 | 0.689 | 0.724 | 0.015 | 0.724 | 0.000 |
| gemma-4-31b | B1-LLM-bounds | ALL | 2100 | 0.890 | 0.882 | 0.097 | 0.895 | 0.000 |
| gemma-4-31b | B1-LLM-bounds | determinate | 1650 | 0.929 | 0.919 | 0.068 | 0.932 | 0.000 |
| gemma-4-31b | B1-LLM-bounds | in_episode_onset | 147 | 0.878 | 0.784 | 0.122 | 0.878 | 0.000 |
| gemma-4-31b | B1-LLM-bounds | task=convention | 1380 | 0.903 | 0.893 | 0.080 | 0.908 | 0.000 |
| gemma-4-31b | B1-LLM-bounds | task=requested | 720 | 0.867 | 0.867 | 0.129 | 0.871 | 0.000 |
| gemma-4-31b | B1-LLM-normal | ALL | 2100 | 0.730 | 0.721 | 0.269 | 0.730 | 0.000 |
| gemma-4-31b | B1-LLM-normal | determinate | 1650 | 0.929 | 0.919 | 0.070 | 0.930 | 0.000 |
| gemma-4-31b | B1-LLM-normal | in_episode_onset | 147 | 0.878 | 0.784 | 0.122 | 0.878 | 0.000 |
| gemma-4-31b | B1-LLM-normal | task=convention | 1380 | 0.659 | 0.646 | 0.341 | 0.659 | 0.000 |
| gemma-4-31b | B1-LLM-normal | task=requested | 720 | 0.867 | 0.867 | 0.132 | 0.868 | 0.000 |
| gemma-4-31b | B1-LLM-normal@normal | ALL | 2100 | 0.891 | 0.884 | 0.108 | 0.892 | 0.000 |
| gemma-4-31b | B1-LLM-normal@normal | determinate | 1650 | 0.929 | 0.919 | 0.070 | 0.930 | 0.000 |
| gemma-4-31b | B1-LLM-normal@normal | in_episode_onset | 147 | 0.878 | 0.784 | 0.122 | 0.878 | 0.000 |
| gemma-4-31b | B1-LLM-normal@normal | task=convention | 1380 | 0.904 | 0.894 | 0.095 | 0.904 | 0.000 |
| gemma-4-31b | B1-LLM-normal@normal | task=requested | 720 | 0.867 | 0.867 | 0.132 | 0.868 | 0.000 |
| gemma-4-31b | B2-marginal | ALL | 2760 | 0.793 | 0.790 | 0.004 | 0.996 | 0.000 |
| gemma-4-31b | B2-marginal | coupling_exposed | 396 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal | determinate | 1736 | 0.893 | 0.897 | 0.007 | 0.993 | 0.000 |
| gemma-4-31b | B2-marginal | in_episode_onset | 215 | 0.144 | 0.092 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal | task=all | 660 | 0.374 | 0.426 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal | task=convention | 1380 | 0.956 | 0.955 | 0.009 | 0.991 | 0.000 |
| gemma-4-31b | B2-marginal | task=requested | 720 | 0.864 | 0.864 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal | timepoint_dependent | 533 | 0.340 | 0.430 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal-H | ALL | 2760 | 0.793 | 0.790 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal-H | coupling_exposed | 396 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal-H | determinate | 1736 | 0.893 | 0.897 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal-H | in_episode_onset | 215 | 0.144 | 0.092 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal-H | task=all | 660 | 0.374 | 0.426 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal-H | task=convention | 1380 | 0.956 | 0.955 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal-H | task=requested | 720 | 0.864 | 0.864 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal-H | timepoint_dependent | 533 | 0.340 | 0.430 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B3-first-bounds | ALL | 2760 | 0.560 | 0.561 | 0.434 | 0.560 | 0.000 |
| gemma-4-31b | B3-first-bounds | coupling_exposed | 396 | 0.093 | 0.111 | 0.907 | 0.093 | 0.000 |
| gemma-4-31b | B3-first-bounds | determinate | 1736 | 0.692 | 0.674 | 0.308 | 0.692 | 0.000 |
| gemma-4-31b | B3-first-bounds | in_episode_onset | 215 | 0.428 | 0.388 | 0.572 | 0.428 | 0.000 |
| gemma-4-31b | B3-first-bounds | task=all | 660 | 0.123 | 0.154 | 0.877 | 0.123 | 0.000 |
| gemma-4-31b | B3-first-bounds | task=convention | 1380 | 0.791 | 0.787 | 0.196 | 0.791 | 0.000 |
| gemma-4-31b | B3-first-bounds | task=requested | 720 | 0.517 | 0.517 | 0.483 | 0.517 | 0.000 |
| gemma-4-31b | B3-first-bounds | timepoint_dependent | 533 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| gemma-4-31b | B4-abstain | ALL | 2760 | 0.662 | 0.661 | 0.126 | 0.662 | 0.206 |
| gemma-4-31b | B4-abstain | coupling_exposed | 396 | 0.000 | 0.000 | 0.003 | 0.000 | 0.997 |
| gemma-4-31b | B4-abstain | determinate | 1736 | 0.854 | 0.841 | 0.122 | 0.854 | 0.024 |
| gemma-4-31b | B4-abstain | in_episode_onset | 215 | 0.456 | 0.429 | 0.386 | 0.456 | 0.158 |
| gemma-4-31b | B4-abstain | task=all | 660 | 0.067 | 0.103 | 0.073 | 0.067 | 0.861 |
| gemma-4-31b | B4-abstain | task=convention | 1380 | 0.869 | 0.862 | 0.119 | 0.869 | 0.000 |
| gemma-4-31b | B4-abstain | task=requested | 720 | 0.810 | 0.810 | 0.190 | 0.810 | 0.000 |
| gemma-4-31b | B4-abstain | timepoint_dependent | 533 | 0.000 | 0.000 | 0.088 | 0.000 | 0.912 |
| gemma-4-31b | B5-llm-executor | ALL | 2760 | 0.804 | 0.805 | 0.057 | 0.829 | 0.012 |
| gemma-4-31b | B5-llm-executor | coupling_exposed | 396 | 0.432 | 0.486 | 0.038 | 0.528 | 0.043 |
| gemma-4-31b | B5-llm-executor | determinate | 1736 | 0.968 | 0.964 | 0.020 | 0.978 | 0.002 |
| gemma-4-31b | B5-llm-executor | in_episode_onset | 215 | 0.795 | 0.690 | 0.093 | 0.795 | 0.028 |
| gemma-4-31b | B5-llm-executor | task=all | 660 | 0.518 | 0.556 | 0.042 | 0.582 | 0.045 |
| gemma-4-31b | B5-llm-executor | task=convention | 1380 | 0.877 | 0.873 | 0.059 | 0.891 | 0.003 |
| gemma-4-31b | B5-llm-executor | task=requested | 720 | 0.928 | 0.928 | 0.064 | 0.936 | 0.000 |
| gemma-4-31b | B5-llm-executor | timepoint_dependent | 533 | 0.460 | 0.530 | 0.047 | 0.514 | 0.049 |
| gemma-4-31b | B5-llm-executor-H | ALL | 2760 | 0.804 | 0.805 | 0.057 | 0.829 | 0.012 |
| gemma-4-31b | B5-llm-executor-H | coupling_exposed | 396 | 0.432 | 0.486 | 0.038 | 0.528 | 0.043 |
| gemma-4-31b | B5-llm-executor-H | determinate | 1736 | 0.968 | 0.964 | 0.020 | 0.978 | 0.002 |
| gemma-4-31b | B5-llm-executor-H | in_episode_onset | 215 | 0.795 | 0.690 | 0.093 | 0.795 | 0.028 |
| gemma-4-31b | B5-llm-executor-H | task=all | 660 | 0.518 | 0.556 | 0.042 | 0.582 | 0.045 |
| gemma-4-31b | B5-llm-executor-H | task=convention | 1380 | 0.877 | 0.873 | 0.059 | 0.891 | 0.003 |
| gemma-4-31b | B5-llm-executor-H | task=requested | 720 | 0.928 | 0.928 | 0.064 | 0.936 | 0.000 |
| gemma-4-31b | B5-llm-executor-H | timepoint_dependent | 533 | 0.460 | 0.530 | 0.047 | 0.514 | 0.049 |
| gpt-oss-120b | ANCHOR | ALL | 2760 | 0.921 | 0.918 | 0.003 | 0.993 | 0.000 |
| gpt-oss-120b | ANCHOR | coupling_exposed | 396 | 0.907 | 0.907 | 0.000 | 0.972 | 0.000 |
| gpt-oss-120b | ANCHOR | determinate | 1736 | 0.910 | 0.913 | 0.005 | 0.995 | 0.000 |
| gpt-oss-120b | ANCHOR | in_episode_onset | 215 | 0.284 | 0.284 | 0.009 | 0.991 | 0.000 |
| gpt-oss-120b | ANCHOR | task=all | 660 | 0.923 | 0.928 | 0.000 | 0.983 | 0.000 |
| gpt-oss-120b | ANCHOR | task=convention | 1380 | 0.947 | 0.948 | 0.003 | 0.997 | 0.000 |
| gpt-oss-120b | ANCHOR | task=requested | 720 | 0.868 | 0.868 | 0.006 | 0.994 | 0.000 |
| gpt-oss-120b | ANCHOR | timepoint_dependent | 533 | 0.921 | 0.933 | 0.000 | 0.979 | 0.000 |
| gpt-oss-120b | ANCHOR-H | ALL | 2760 | 0.921 | 0.918 | 0.001 | 0.999 | 0.000 |
| gpt-oss-120b | ANCHOR-H | coupling_exposed | 396 | 0.907 | 0.907 | 0.000 | 0.995 | 0.000 |
| gpt-oss-120b | ANCHOR-H | determinate | 1736 | 0.910 | 0.913 | 0.001 | 0.999 | 0.000 |
| gpt-oss-120b | ANCHOR-H | in_episode_onset | 215 | 0.284 | 0.284 | 0.009 | 0.991 | 0.000 |
| gpt-oss-120b | ANCHOR-H | task=all | 660 | 0.923 | 0.928 | 0.000 | 0.997 | 0.000 |
| gpt-oss-120b | ANCHOR-H | task=convention | 1380 | 0.947 | 0.948 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | ANCHOR-H | task=requested | 720 | 0.868 | 0.868 | 0.003 | 0.997 | 0.000 |
| gpt-oss-120b | ANCHOR-H | timepoint_dependent | 533 | 0.921 | 0.933 | 0.000 | 0.996 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | ALL | 2760 | 0.924 | 0.922 | 0.003 | 0.993 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | coupling_exposed | 396 | 0.914 | 0.917 | 0.000 | 0.972 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | determinate | 1736 | 0.912 | 0.915 | 0.005 | 0.995 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | in_episode_onset | 215 | 0.326 | 0.348 | 0.009 | 0.991 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | task=all | 660 | 0.936 | 0.940 | 0.000 | 0.983 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | task=convention | 1380 | 0.947 | 0.948 | 0.003 | 0.997 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | task=requested | 720 | 0.868 | 0.868 | 0.006 | 0.994 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | timepoint_dependent | 533 | 0.925 | 0.936 | 0.000 | 0.979 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | ALL | 2760 | 0.925 | 0.923 | 0.005 | 0.991 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | coupling_exposed | 396 | 0.929 | 0.933 | 0.000 | 0.972 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | determinate | 1736 | 0.913 | 0.916 | 0.007 | 0.993 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | in_episode_onset | 215 | 0.284 | 0.284 | 0.009 | 0.991 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | task=all | 660 | 0.936 | 0.940 | 0.000 | 0.983 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | task=convention | 1380 | 0.949 | 0.949 | 0.005 | 0.995 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | task=requested | 720 | 0.871 | 0.871 | 0.008 | 0.992 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | timepoint_dependent | 533 | 0.936 | 0.947 | 0.000 | 0.979 | 0.000 |
| gpt-oss-120b | B0-direct | ALL | 2760 | 0.857 | 0.856 | 0.050 | 0.896 | 0.000 |
| gpt-oss-120b | B0-direct | coupling_exposed | 396 | 0.629 | 0.697 | 0.008 | 0.780 | 0.000 |
| gpt-oss-120b | B0-direct | determinate | 1736 | 0.963 | 0.960 | 0.021 | 0.979 | 0.000 |
| gpt-oss-120b | B0-direct | in_episode_onset | 215 | 0.819 | 0.726 | 0.107 | 0.833 | 0.000 |
| gpt-oss-120b | B0-direct | task=all | 660 | 0.698 | 0.722 | 0.012 | 0.817 | 0.000 |
| gpt-oss-120b | B0-direct | task=convention | 1380 | 0.902 | 0.900 | 0.060 | 0.915 | 0.000 |
| gpt-oss-120b | B0-direct | task=requested | 720 | 0.915 | 0.915 | 0.065 | 0.932 | 0.000 |
| gpt-oss-120b | B0-direct | timepoint_dependent | 533 | 0.659 | 0.712 | 0.011 | 0.780 | 0.000 |
| gpt-oss-120b | B1-LLM-bounds | ALL | 2100 | 0.855 | 0.850 | 0.076 | 0.915 | 0.000 |
| gpt-oss-120b | B1-LLM-bounds | determinate | 1650 | 0.893 | 0.886 | 0.045 | 0.954 | 0.000 |
| gpt-oss-120b | B1-LLM-bounds | in_episode_onset | 147 | 0.803 | 0.700 | 0.136 | 0.864 | 0.000 |
| gpt-oss-120b | B1-LLM-bounds | task=convention | 1380 | 0.880 | 0.876 | 0.051 | 0.936 | 0.000 |
| gpt-oss-120b | B1-LLM-bounds | task=requested | 720 | 0.807 | 0.807 | 0.125 | 0.874 | 0.000 |
| gpt-oss-120b | B1-LLM-normal | ALL | 2100 | 0.713 | 0.708 | 0.264 | 0.727 | 0.000 |
| gpt-oss-120b | B1-LLM-normal | determinate | 1650 | 0.908 | 0.902 | 0.070 | 0.924 | 0.000 |
| gpt-oss-120b | B1-LLM-normal | in_episode_onset | 147 | 0.816 | 0.718 | 0.177 | 0.823 | 0.000 |
| gpt-oss-120b | B1-LLM-normal | task=convention | 1380 | 0.651 | 0.646 | 0.324 | 0.664 | 0.000 |
| gpt-oss-120b | B1-LLM-normal | task=requested | 720 | 0.832 | 0.832 | 0.150 | 0.847 | 0.000 |
| gpt-oss-120b | B1-LLM-normal@normal | ALL | 2100 | 0.867 | 0.862 | 0.110 | 0.882 | 0.000 |
| gpt-oss-120b | B1-LLM-normal@normal | determinate | 1650 | 0.908 | 0.902 | 0.070 | 0.924 | 0.000 |
| gpt-oss-120b | B1-LLM-normal@normal | in_episode_onset | 147 | 0.816 | 0.718 | 0.177 | 0.823 | 0.000 |
| gpt-oss-120b | B1-LLM-normal@normal | task=convention | 1380 | 0.886 | 0.881 | 0.090 | 0.901 | 0.000 |
| gpt-oss-120b | B1-LLM-normal@normal | task=requested | 720 | 0.832 | 0.832 | 0.150 | 0.847 | 0.000 |
| gpt-oss-120b | B2-marginal | ALL | 2760 | 0.791 | 0.788 | 0.003 | 0.994 | 0.000 |
| gpt-oss-120b | B2-marginal | coupling_exposed | 396 | 0.000 | 0.000 | 0.000 | 0.980 | 0.000 |
| gpt-oss-120b | B2-marginal | determinate | 1736 | 0.887 | 0.891 | 0.005 | 0.995 | 0.000 |
| gpt-oss-120b | B2-marginal | in_episode_onset | 215 | 0.251 | 0.235 | 0.009 | 0.991 | 0.000 |
| gpt-oss-120b | B2-marginal | task=all | 660 | 0.379 | 0.429 | 0.000 | 0.988 | 0.000 |
| gpt-oss-120b | B2-marginal | task=convention | 1380 | 0.947 | 0.948 | 0.003 | 0.997 | 0.000 |
| gpt-oss-120b | B2-marginal | task=requested | 720 | 0.868 | 0.868 | 0.006 | 0.994 | 0.000 |
| gpt-oss-120b | B2-marginal | timepoint_dependent | 533 | 0.345 | 0.436 | 0.000 | 0.985 | 0.000 |
| gpt-oss-120b | B2-marginal-H | ALL | 2760 | 0.791 | 0.788 | 0.001 | 0.999 | 0.000 |
| gpt-oss-120b | B2-marginal-H | coupling_exposed | 396 | 0.000 | 0.000 | 0.000 | 0.995 | 0.000 |
| gpt-oss-120b | B2-marginal-H | determinate | 1736 | 0.887 | 0.891 | 0.001 | 0.999 | 0.000 |
| gpt-oss-120b | B2-marginal-H | in_episode_onset | 215 | 0.251 | 0.235 | 0.009 | 0.991 | 0.000 |
| gpt-oss-120b | B2-marginal-H | task=all | 660 | 0.379 | 0.429 | 0.000 | 0.997 | 0.000 |
| gpt-oss-120b | B2-marginal-H | task=convention | 1380 | 0.947 | 0.948 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | B2-marginal-H | task=requested | 720 | 0.868 | 0.868 | 0.003 | 0.997 | 0.000 |
| gpt-oss-120b | B2-marginal-H | timepoint_dependent | 533 | 0.345 | 0.436 | 0.000 | 0.996 | 0.000 |
| gpt-oss-120b | B3-first-bounds | ALL | 2760 | 0.557 | 0.558 | 0.434 | 0.559 | 0.000 |
| gpt-oss-120b | B3-first-bounds | coupling_exposed | 396 | 0.093 | 0.111 | 0.902 | 0.096 | 0.000 |
| gpt-oss-120b | B3-first-bounds | determinate | 1736 | 0.689 | 0.671 | 0.309 | 0.691 | 0.000 |
| gpt-oss-120b | B3-first-bounds | in_episode_onset | 215 | 0.428 | 0.388 | 0.572 | 0.428 | 0.000 |
| gpt-oss-120b | B3-first-bounds | task=all | 660 | 0.121 | 0.151 | 0.874 | 0.124 | 0.000 |
| gpt-oss-120b | B3-first-bounds | task=convention | 1380 | 0.789 | 0.784 | 0.196 | 0.791 | 0.000 |
| gpt-oss-120b | B3-first-bounds | task=requested | 720 | 0.512 | 0.513 | 0.486 | 0.514 | 0.000 |
| gpt-oss-120b | B3-first-bounds | timepoint_dependent | 533 | 0.000 | 0.000 | 0.996 | 0.002 | 0.000 |
| gpt-oss-120b | B4-abstain | ALL | 2760 | 0.655 | 0.654 | 0.127 | 0.658 | 0.207 |
| gpt-oss-120b | B4-abstain | coupling_exposed | 396 | 0.000 | 0.000 | 0.005 | 0.000 | 0.995 |
| gpt-oss-120b | B4-abstain | determinate | 1736 | 0.844 | 0.830 | 0.121 | 0.849 | 0.027 |
| gpt-oss-120b | B4-abstain | in_episode_onset | 215 | 0.456 | 0.429 | 0.386 | 0.456 | 0.158 |
| gpt-oss-120b | B4-abstain | task=all | 660 | 0.065 | 0.100 | 0.076 | 0.067 | 0.858 |
| gpt-oss-120b | B4-abstain | task=convention | 1380 | 0.862 | 0.854 | 0.120 | 0.866 | 0.000 |
| gpt-oss-120b | B4-abstain | task=requested | 720 | 0.797 | 0.797 | 0.188 | 0.803 | 0.007 |
| gpt-oss-120b | B4-abstain | timepoint_dependent | 533 | 0.000 | 0.000 | 0.092 | 0.000 | 0.908 |
| gpt-oss-120b | B5-llm-executor | ALL | 2760 | 0.851 | 0.849 | 0.030 | 0.909 | 0.000 |
| gpt-oss-120b | B5-llm-executor | coupling_exposed | 396 | 0.490 | 0.560 | 0.023 | 0.727 | 0.000 |
| gpt-oss-120b | B5-llm-executor | determinate | 1736 | 0.941 | 0.939 | 0.030 | 0.969 | 0.000 |
| gpt-oss-120b | B5-llm-executor | in_episode_onset | 215 | 0.777 | 0.670 | 0.051 | 0.898 | 0.000 |
| gpt-oss-120b | B5-llm-executor | task=all | 660 | 0.608 | 0.637 | 0.024 | 0.777 | 0.000 |
| gpt-oss-120b | B5-llm-executor | task=convention | 1380 | 0.928 | 0.924 | 0.030 | 0.943 | 0.000 |
| gpt-oss-120b | B5-llm-executor | task=requested | 720 | 0.926 | 0.926 | 0.037 | 0.963 | 0.000 |
| gpt-oss-120b | B5-llm-executor | timepoint_dependent | 533 | 0.553 | 0.627 | 0.024 | 0.734 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | ALL | 2760 | 0.851 | 0.849 | 0.030 | 0.909 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | coupling_exposed | 396 | 0.490 | 0.560 | 0.023 | 0.727 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | determinate | 1736 | 0.941 | 0.939 | 0.030 | 0.969 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | in_episode_onset | 215 | 0.777 | 0.670 | 0.051 | 0.898 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | task=all | 660 | 0.608 | 0.637 | 0.024 | 0.777 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | task=convention | 1380 | 0.928 | 0.924 | 0.030 | 0.943 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | task=requested | 720 | 0.926 | 0.926 | 0.037 | 0.963 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | timepoint_dependent | 533 | 0.553 | 0.627 | 0.024 | 0.734 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | ALL | 2760 | 0.962 | 0.959 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | coupling_exposed | 396 | 0.992 | 0.991 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | determinate | 1736 | 0.944 | 0.950 | 0.001 | 0.999 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | in_episode_onset | 215 | 0.516 | 0.640 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | task=all | 660 | 0.995 | 0.996 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | task=convention | 1380 | 0.972 | 0.973 | 0.001 | 0.999 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | task=requested | 720 | 0.910 | 0.910 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | timepoint_dependent | 533 | 0.994 | 0.995 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | ALL | 2760 | 0.962 | 0.959 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | coupling_exposed | 396 | 0.992 | 0.991 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | determinate | 1736 | 0.944 | 0.950 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | in_episode_onset | 215 | 0.516 | 0.640 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | task=all | 660 | 0.995 | 0.996 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | task=convention | 1380 | 0.972 | 0.973 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | task=requested | 720 | 0.910 | 0.910 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | timepoint_dependent | 533 | 0.994 | 0.995 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | ALL | 2760 | 0.962 | 0.959 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | coupling_exposed | 396 | 0.992 | 0.991 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | determinate | 1736 | 0.944 | 0.950 | 0.001 | 0.999 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | in_episode_onset | 215 | 0.516 | 0.640 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | task=all | 660 | 0.995 | 0.996 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | task=convention | 1380 | 0.972 | 0.973 | 0.001 | 0.999 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | task=requested | 720 | 0.910 | 0.910 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | timepoint_dependent | 533 | 0.994 | 0.995 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | ALL | 2760 | 0.961 | 0.959 | 0.000 | 0.999 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | coupling_exposed | 396 | 0.992 | 0.991 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | determinate | 1736 | 0.944 | 0.950 | 0.001 | 0.999 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | in_episode_onset | 215 | 0.516 | 0.640 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | task=all | 660 | 0.994 | 0.994 | 0.000 | 0.998 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | task=convention | 1380 | 0.972 | 0.973 | 0.001 | 0.999 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | task=requested | 720 | 0.910 | 0.910 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | timepoint_dependent | 533 | 0.992 | 0.993 | 0.000 | 0.998 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | ALL | 2760 | 0.904 | 0.905 | 0.035 | 0.925 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | coupling_exposed | 396 | 0.808 | 0.832 | 0.005 | 0.864 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | determinate | 1736 | 0.976 | 0.973 | 0.004 | 0.995 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | in_episode_onset | 215 | 0.851 | 0.767 | 0.084 | 0.851 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | task=all | 660 | 0.824 | 0.839 | 0.006 | 0.859 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | task=convention | 1380 | 0.934 | 0.932 | 0.039 | 0.946 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | task=requested | 720 | 0.921 | 0.921 | 0.054 | 0.944 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | timepoint_dependent | 533 | 0.803 | 0.833 | 0.000 | 0.837 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-bounds | ALL | 2100 | 0.916 | 0.913 | 0.074 | 0.918 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-bounds | determinate | 1650 | 0.958 | 0.952 | 0.039 | 0.961 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-bounds | in_episode_onset | 147 | 0.850 | 0.739 | 0.129 | 0.871 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-bounds | task=convention | 1380 | 0.943 | 0.943 | 0.045 | 0.943 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-bounds | task=requested | 720 | 0.865 | 0.865 | 0.129 | 0.871 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal | ALL | 2100 | 0.755 | 0.750 | 0.245 | 0.755 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal | determinate | 1650 | 0.961 | 0.955 | 0.039 | 0.961 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal | in_episode_onset | 147 | 0.871 | 0.780 | 0.129 | 0.871 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal | task=convention | 1380 | 0.694 | 0.691 | 0.306 | 0.694 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal | task=requested | 720 | 0.871 | 0.871 | 0.129 | 0.871 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal@normal | ALL | 2100 | 0.918 | 0.914 | 0.082 | 0.918 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal@normal | determinate | 1650 | 0.961 | 0.955 | 0.039 | 0.961 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal@normal | in_episode_onset | 147 | 0.871 | 0.780 | 0.129 | 0.871 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal@normal | task=convention | 1380 | 0.943 | 0.943 | 0.057 | 0.943 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal@normal | task=requested | 720 | 0.871 | 0.871 | 0.129 | 0.871 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | ALL | 2760 | 0.819 | 0.817 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | coupling_exposed | 396 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | determinate | 1736 | 0.920 | 0.926 | 0.001 | 0.999 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | in_episode_onset | 215 | 0.437 | 0.518 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | task=all | 660 | 0.400 | 0.450 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | task=convention | 1380 | 0.972 | 0.973 | 0.001 | 0.999 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | task=requested | 720 | 0.910 | 0.910 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | timepoint_dependent | 533 | 0.360 | 0.448 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | ALL | 2760 | 0.819 | 0.817 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | coupling_exposed | 396 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | determinate | 1736 | 0.920 | 0.926 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | in_episode_onset | 215 | 0.437 | 0.518 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | task=all | 660 | 0.400 | 0.450 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | task=convention | 1380 | 0.972 | 0.973 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | task=requested | 720 | 0.910 | 0.910 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | timepoint_dependent | 533 | 0.360 | 0.448 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | ALL | 2760 | 0.560 | 0.561 | 0.434 | 0.560 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | coupling_exposed | 396 | 0.093 | 0.111 | 0.907 | 0.093 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | determinate | 1736 | 0.692 | 0.674 | 0.308 | 0.692 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | in_episode_onset | 215 | 0.428 | 0.388 | 0.572 | 0.428 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | task=all | 660 | 0.123 | 0.154 | 0.877 | 0.123 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | task=convention | 1380 | 0.791 | 0.787 | 0.196 | 0.791 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | task=requested | 720 | 0.517 | 0.517 | 0.483 | 0.517 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | timepoint_dependent | 533 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| muse-glimmer-1.5-30b | B4-abstain | ALL | 2760 | 0.660 | 0.660 | 0.128 | 0.660 | 0.206 |
| muse-glimmer-1.5-30b | B4-abstain | coupling_exposed | 396 | 0.000 | 0.000 | 0.003 | 0.000 | 0.997 |
| muse-glimmer-1.5-30b | B4-abstain | determinate | 1736 | 0.852 | 0.838 | 0.123 | 0.852 | 0.024 |
| muse-glimmer-1.5-30b | B4-abstain | in_episode_onset | 215 | 0.456 | 0.429 | 0.386 | 0.456 | 0.158 |
| muse-glimmer-1.5-30b | B4-abstain | task=all | 660 | 0.067 | 0.103 | 0.073 | 0.067 | 0.861 |
| muse-glimmer-1.5-30b | B4-abstain | task=convention | 1380 | 0.866 | 0.859 | 0.121 | 0.866 | 0.000 |
| muse-glimmer-1.5-30b | B4-abstain | task=requested | 720 | 0.810 | 0.810 | 0.190 | 0.810 | 0.000 |
| muse-glimmer-1.5-30b | B4-abstain | timepoint_dependent | 533 | 0.000 | 0.000 | 0.088 | 0.000 | 0.912 |
| muse-glimmer-1.5-30b | B5-llm-executor | ALL | 2760 | 0.913 | 0.914 | 0.038 | 0.924 | 0.001 |
| muse-glimmer-1.5-30b | B5-llm-executor | coupling_exposed | 396 | 0.846 | 0.856 | 0.005 | 0.864 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor | determinate | 1736 | 0.983 | 0.981 | 0.006 | 0.993 | 0.001 |
| muse-glimmer-1.5-30b | B5-llm-executor | in_episode_onset | 215 | 0.828 | 0.740 | 0.093 | 0.842 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor | task=all | 660 | 0.850 | 0.858 | 0.005 | 0.862 | 0.003 |
| muse-glimmer-1.5-30b | B5-llm-executor | task=convention | 1380 | 0.929 | 0.928 | 0.045 | 0.942 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor | task=requested | 720 | 0.939 | 0.939 | 0.054 | 0.946 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor | timepoint_dependent | 533 | 0.827 | 0.849 | 0.000 | 0.842 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | ALL | 2760 | 0.913 | 0.914 | 0.038 | 0.924 | 0.001 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | coupling_exposed | 396 | 0.846 | 0.856 | 0.005 | 0.864 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | determinate | 1736 | 0.983 | 0.981 | 0.006 | 0.993 | 0.001 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | in_episode_onset | 215 | 0.828 | 0.740 | 0.093 | 0.842 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | task=all | 660 | 0.850 | 0.858 | 0.005 | 0.862 | 0.003 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | task=convention | 1380 | 0.929 | 0.928 | 0.045 | 0.942 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | task=requested | 720 | 0.939 | 0.939 | 0.054 | 0.946 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | timepoint_dependent | 533 | 0.827 | 0.849 | 0.000 | 0.842 | 0.000 |
| qwen4-35b-a3b | ANCHOR | ALL | 2760 | 0.938 | 0.935 | 0.009 | 0.987 | 0.000 |
| qwen4-35b-a3b | ANCHOR | coupling_exposed | 396 | 0.942 | 0.950 | 0.000 | 0.975 | 0.000 |
| qwen4-35b-a3b | ANCHOR | determinate | 1736 | 0.929 | 0.929 | 0.013 | 0.987 | 0.000 |
| qwen4-35b-a3b | ANCHOR | in_episode_onset | 215 | 0.488 | 0.526 | 0.014 | 0.986 | 0.000 |
| qwen4-35b-a3b | ANCHOR | task=all | 660 | 0.953 | 0.956 | 0.002 | 0.983 | 0.000 |
| qwen4-35b-a3b | ANCHOR | task=convention | 1380 | 0.955 | 0.953 | 0.011 | 0.989 | 0.000 |
| qwen4-35b-a3b | ANCHOR | task=requested | 720 | 0.892 | 0.892 | 0.013 | 0.988 | 0.000 |
| qwen4-35b-a3b | ANCHOR | timepoint_dependent | 533 | 0.944 | 0.950 | 0.002 | 0.979 | 0.000 |
| qwen4-35b-a3b | ANCHOR-H | ALL | 2760 | 0.939 | 0.936 | 0.001 | 0.998 | 0.000 |
| qwen4-35b-a3b | ANCHOR-H | coupling_exposed | 396 | 0.944 | 0.951 | 0.000 | 0.997 | 0.000 |
| qwen4-35b-a3b | ANCHOR-H | determinate | 1736 | 0.929 | 0.929 | 0.001 | 0.999 | 0.000 |
| qwen4-35b-a3b | ANCHOR-H | in_episode_onset | 215 | 0.488 | 0.526 | 0.014 | 0.986 | 0.000 |
| qwen4-35b-a3b | ANCHOR-H | task=all | 660 | 0.955 | 0.957 | 0.002 | 0.997 | 0.000 |
| qwen4-35b-a3b | ANCHOR-H | task=convention | 1380 | 0.956 | 0.953 | 0.001 | 0.999 | 0.000 |
| qwen4-35b-a3b | ANCHOR-H | task=requested | 720 | 0.892 | 0.892 | 0.003 | 0.997 | 0.000 |
| qwen4-35b-a3b | ANCHOR-H | timepoint_dependent | 533 | 0.946 | 0.951 | 0.002 | 0.996 | 0.000 |
| qwen4-35b-a3b | ANCHOR@ever | ALL | 2760 | 0.939 | 0.936 | 0.009 | 0.987 | 0.000 |
| qwen4-35b-a3b | ANCHOR@ever | coupling_exposed | 396 | 0.939 | 0.947 | 0.000 | 0.970 | 0.000 |
| qwen4-35b-a3b | ANCHOR@ever | determinate | 1736 | 0.929 | 0.929 | 0.013 | 0.987 | 0.000 |
| qwen4-35b-a3b | ANCHOR@ever | in_episode_onset | 215 | 0.502 | 0.546 | 0.014 | 0.986 | 0.000 |
| qwen4-35b-a3b | ANCHOR@ever | task=all | 660 | 0.956 | 0.958 | 0.002 | 0.980 | 0.000 |
| qwen4-35b-a3b | ANCHOR@ever | task=convention | 1380 | 0.955 | 0.953 | 0.011 | 0.989 | 0.000 |
| qwen4-35b-a3b | ANCHOR@ever | task=requested | 720 | 0.892 | 0.892 | 0.013 | 0.988 | 0.000 |
| qwen4-35b-a3b | ANCHOR@ever | timepoint_dependent | 533 | 0.946 | 0.951 | 0.002 | 0.976 | 0.000 |
| qwen4-35b-a3b | ANCHOR@normal | ALL | 2760 | 0.937 | 0.934 | 0.017 | 0.977 | 0.000 |
| qwen4-35b-a3b | ANCHOR@normal | coupling_exposed | 396 | 0.942 | 0.950 | 0.000 | 0.962 | 0.000 |
| qwen4-35b-a3b | ANCHOR@normal | determinate | 1736 | 0.929 | 0.930 | 0.021 | 0.979 | 0.000 |
| qwen4-35b-a3b | ANCHOR@normal | in_episode_onset | 215 | 0.488 | 0.526 | 0.019 | 0.981 | 0.000 |
| qwen4-35b-a3b | ANCHOR@normal | task=all | 660 | 0.953 | 0.956 | 0.002 | 0.976 | 0.000 |
| qwen4-35b-a3b | ANCHOR@normal | task=convention | 1380 | 0.953 | 0.951 | 0.024 | 0.976 | 0.000 |
| qwen4-35b-a3b | ANCHOR@normal | task=requested | 720 | 0.892 | 0.892 | 0.019 | 0.981 | 0.000 |
| qwen4-35b-a3b | ANCHOR@normal | timepoint_dependent | 533 | 0.944 | 0.950 | 0.002 | 0.970 | 0.000 |
| qwen4-35b-a3b | B0-direct | ALL | 2760 | 0.837 | 0.837 | 0.072 | 0.874 | 0.000 |
| qwen4-35b-a3b | B0-direct | coupling_exposed | 396 | 0.624 | 0.689 | 0.010 | 0.831 | 0.000 |
| qwen4-35b-a3b | B0-direct | determinate | 1736 | 0.925 | 0.922 | 0.063 | 0.936 | 0.000 |
| qwen4-35b-a3b | B0-direct | in_episode_onset | 215 | 0.763 | 0.636 | 0.140 | 0.772 | 0.000 |
| qwen4-35b-a3b | B0-direct | task=all | 660 | 0.679 | 0.706 | 0.018 | 0.809 | 0.000 |
| qwen4-35b-a3b | B0-direct | task=convention | 1380 | 0.896 | 0.895 | 0.072 | 0.903 | 0.000 |
| qwen4-35b-a3b | B0-direct | task=requested | 720 | 0.869 | 0.869 | 0.121 | 0.878 | 0.000 |
| qwen4-35b-a3b | B0-direct | timepoint_dependent | 533 | 0.653 | 0.709 | 0.006 | 0.790 | 0.000 |
| qwen4-35b-a3b | B1-LLM-bounds | ALL | 2100 | 0.892 | 0.886 | 0.083 | 0.907 | 0.000 |
| qwen4-35b-a3b | B1-LLM-bounds | determinate | 1650 | 0.929 | 0.921 | 0.053 | 0.945 | 0.000 |
| qwen4-35b-a3b | B1-LLM-bounds | in_episode_onset | 147 | 0.878 | 0.784 | 0.122 | 0.878 | 0.000 |
| qwen4-35b-a3b | B1-LLM-bounds | task=convention | 1380 | 0.909 | 0.903 | 0.062 | 0.924 | 0.000 |
| qwen4-35b-a3b | B1-LLM-bounds | task=requested | 720 | 0.860 | 0.860 | 0.125 | 0.874 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal | ALL | 2100 | 0.735 | 0.728 | 0.264 | 0.736 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal | determinate | 1650 | 0.936 | 0.927 | 0.064 | 0.936 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal | in_episode_onset | 147 | 0.878 | 0.784 | 0.122 | 0.878 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal | task=convention | 1380 | 0.669 | 0.660 | 0.330 | 0.669 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal | task=requested | 720 | 0.863 | 0.862 | 0.136 | 0.864 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal@normal | ALL | 2100 | 0.897 | 0.891 | 0.102 | 0.898 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal@normal | determinate | 1650 | 0.936 | 0.927 | 0.064 | 0.936 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal@normal | in_episode_onset | 147 | 0.878 | 0.784 | 0.122 | 0.878 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal@normal | task=convention | 1380 | 0.915 | 0.909 | 0.084 | 0.915 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal@normal | task=requested | 720 | 0.863 | 0.862 | 0.136 | 0.864 | 0.000 |
| qwen4-35b-a3b | B2-marginal | ALL | 2760 | 0.803 | 0.800 | 0.009 | 0.989 | 0.000 |
| qwen4-35b-a3b | B2-marginal | coupling_exposed | 396 | 0.000 | 0.000 | 0.000 | 0.990 | 0.000 |
| qwen4-35b-a3b | B2-marginal | determinate | 1736 | 0.904 | 0.906 | 0.013 | 0.987 | 0.000 |
| qwen4-35b-a3b | B2-marginal | in_episode_onset | 215 | 0.414 | 0.415 | 0.014 | 0.986 | 0.000 |
| qwen4-35b-a3b | B2-marginal | task=all | 660 | 0.388 | 0.438 | 0.002 | 0.992 | 0.000 |
| qwen4-35b-a3b | B2-marginal | task=convention | 1380 | 0.955 | 0.953 | 0.011 | 0.989 | 0.000 |
| qwen4-35b-a3b | B2-marginal | task=requested | 720 | 0.892 | 0.892 | 0.013 | 0.988 | 0.000 |
| qwen4-35b-a3b | B2-marginal | timepoint_dependent | 533 | 0.347 | 0.433 | 0.002 | 0.991 | 0.000 |
| qwen4-35b-a3b | B2-marginal-H | ALL | 2760 | 0.803 | 0.801 | 0.001 | 0.999 | 0.000 |
| qwen4-35b-a3b | B2-marginal-H | coupling_exposed | 396 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 |
| qwen4-35b-a3b | B2-marginal-H | determinate | 1736 | 0.904 | 0.906 | 0.001 | 0.999 | 0.000 |
| qwen4-35b-a3b | B2-marginal-H | in_episode_onset | 215 | 0.414 | 0.415 | 0.014 | 0.986 | 0.000 |
| qwen4-35b-a3b | B2-marginal-H | task=all | 660 | 0.388 | 0.438 | 0.002 | 0.998 | 0.000 |
| qwen4-35b-a3b | B2-marginal-H | task=convention | 1380 | 0.956 | 0.953 | 0.001 | 0.999 | 0.000 |
| qwen4-35b-a3b | B2-marginal-H | task=requested | 720 | 0.892 | 0.892 | 0.003 | 0.997 | 0.000 |
| qwen4-35b-a3b | B2-marginal-H | timepoint_dependent | 533 | 0.347 | 0.433 | 0.002 | 0.998 | 0.000 |
| qwen4-35b-a3b | B3-first-bounds | ALL | 2760 | 0.556 | 0.557 | 0.431 | 0.561 | 0.000 |
| qwen4-35b-a3b | B3-first-bounds | coupling_exposed | 396 | 0.093 | 0.111 | 0.896 | 0.093 | 0.000 |
| qwen4-35b-a3b | B3-first-bounds | determinate | 1736 | 0.686 | 0.667 | 0.306 | 0.692 | 0.000 |
| qwen4-35b-a3b | B3-first-bounds | in_episode_onset | 215 | 0.423 | 0.380 | 0.572 | 0.428 | 0.000 |
| qwen4-35b-a3b | B3-first-bounds | task=all | 660 | 0.123 | 0.154 | 0.871 | 0.123 | 0.000 |
| qwen4-35b-a3b | B3-first-bounds | task=convention | 1380 | 0.784 | 0.778 | 0.193 | 0.793 | 0.000 |
| qwen4-35b-a3b | B3-first-bounds | task=requested | 720 | 0.515 | 0.515 | 0.482 | 0.517 | 0.000 |
| qwen4-35b-a3b | B3-first-bounds | timepoint_dependent | 533 | 0.000 | 0.000 | 0.992 | 0.000 | 0.000 |
| qwen4-35b-a3b | B4-abstain | ALL | 2760 | 0.654 | 0.653 | 0.124 | 0.662 | 0.206 |
| qwen4-35b-a3b | B4-abstain | coupling_exposed | 396 | 0.000 | 0.000 | 0.003 | 0.000 | 0.997 |
| qwen4-35b-a3b | B4-abstain | determinate | 1736 | 0.842 | 0.827 | 0.119 | 0.852 | 0.024 |
| qwen4-35b-a3b | B4-abstain | in_episode_onset | 215 | 0.447 | 0.414 | 0.386 | 0.456 | 0.158 |
| qwen4-35b-a3b | B4-abstain | task=all | 660 | 0.067 | 0.103 | 0.073 | 0.067 | 0.861 |
| qwen4-35b-a3b | B4-abstain | task=convention | 1380 | 0.858 | 0.849 | 0.117 | 0.869 | 0.000 |
| qwen4-35b-a3b | B4-abstain | task=requested | 720 | 0.801 | 0.801 | 0.185 | 0.810 | 0.000 |
| qwen4-35b-a3b | B4-abstain | timepoint_dependent | 533 | 0.000 | 0.000 | 0.088 | 0.000 | 0.912 |
| qwen4-35b-a3b | B5-llm-executor | ALL | 2760 | 0.816 | 0.814 | 0.059 | 0.857 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor | coupling_exposed | 396 | 0.518 | 0.595 | 0.023 | 0.692 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor | determinate | 1736 | 0.945 | 0.938 | 0.036 | 0.963 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor | in_episode_onset | 215 | 0.777 | 0.687 | 0.112 | 0.823 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor | task=all | 660 | 0.603 | 0.633 | 0.020 | 0.730 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor | task=convention | 1380 | 0.881 | 0.878 | 0.056 | 0.896 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor | task=requested | 720 | 0.886 | 0.886 | 0.100 | 0.897 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor | timepoint_dependent | 533 | 0.544 | 0.611 | 0.019 | 0.681 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor-H | ALL | 2760 | 0.816 | 0.814 | 0.058 | 0.858 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor-H | coupling_exposed | 396 | 0.518 | 0.595 | 0.023 | 0.692 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor-H | determinate | 1736 | 0.945 | 0.938 | 0.035 | 0.964 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor-H | in_episode_onset | 215 | 0.777 | 0.687 | 0.112 | 0.823 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor-H | task=all | 660 | 0.603 | 0.633 | 0.020 | 0.730 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor-H | task=convention | 1380 | 0.882 | 0.878 | 0.054 | 0.899 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor-H | task=requested | 720 | 0.886 | 0.886 | 0.100 | 0.897 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor-H | timepoint_dependent | 533 | 0.544 | 0.611 | 0.019 | 0.681 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR | ALL | 2760 | 0.896 | 0.892 | 0.014 | 0.969 | 0.002 |
| qwen4-35b-a3b-none | ANCHOR | coupling_exposed | 396 | 0.838 | 0.869 | 0.005 | 0.902 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR | determinate | 1736 | 0.901 | 0.901 | 0.015 | 0.983 | 0.002 |
| qwen4-35b-a3b-none | ANCHOR | in_episode_onset | 215 | 0.223 | 0.153 | 0.028 | 0.972 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR | task=all | 660 | 0.876 | 0.885 | 0.005 | 0.939 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR | task=convention | 1380 | 0.932 | 0.931 | 0.014 | 0.980 | 0.003 |
| qwen4-35b-a3b-none | ANCHOR | task=requested | 720 | 0.846 | 0.846 | 0.024 | 0.974 | 0.003 |
| qwen4-35b-a3b-none | ANCHOR | timepoint_dependent | 533 | 0.865 | 0.885 | 0.006 | 0.925 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR-H | ALL | 2760 | 0.901 | 0.897 | 0.007 | 0.983 | 0.002 |
| qwen4-35b-a3b-none | ANCHOR-H | coupling_exposed | 396 | 0.841 | 0.871 | 0.005 | 0.942 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR-H | determinate | 1736 | 0.901 | 0.901 | 0.009 | 0.990 | 0.002 |
| qwen4-35b-a3b-none | ANCHOR-H | in_episode_onset | 215 | 0.223 | 0.153 | 0.028 | 0.972 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR-H | task=all | 660 | 0.877 | 0.886 | 0.005 | 0.964 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR-H | task=convention | 1380 | 0.941 | 0.940 | 0.003 | 0.993 | 0.003 |
| qwen4-35b-a3b-none | ANCHOR-H | task=requested | 720 | 0.846 | 0.846 | 0.017 | 0.981 | 0.003 |
| qwen4-35b-a3b-none | ANCHOR-H | timepoint_dependent | 533 | 0.867 | 0.887 | 0.006 | 0.955 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR@ever | ALL | 2760 | 0.900 | 0.896 | 0.014 | 0.969 | 0.002 |
| qwen4-35b-a3b-none | ANCHOR@ever | coupling_exposed | 396 | 0.851 | 0.885 | 0.005 | 0.902 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR@ever | determinate | 1736 | 0.903 | 0.902 | 0.015 | 0.983 | 0.002 |
| qwen4-35b-a3b-none | ANCHOR@ever | in_episode_onset | 215 | 0.279 | 0.233 | 0.028 | 0.972 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR@ever | task=all | 660 | 0.894 | 0.901 | 0.005 | 0.939 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR@ever | task=convention | 1380 | 0.932 | 0.931 | 0.014 | 0.980 | 0.003 |
| qwen4-35b-a3b-none | ANCHOR@ever | task=requested | 720 | 0.846 | 0.846 | 0.024 | 0.974 | 0.003 |
| qwen4-35b-a3b-none | ANCHOR@ever | timepoint_dependent | 533 | 0.874 | 0.894 | 0.006 | 0.925 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR@normal | ALL | 2760 | 0.899 | 0.895 | 0.021 | 0.964 | 0.002 |
| qwen4-35b-a3b-none | ANCHOR@normal | coupling_exposed | 396 | 0.838 | 0.869 | 0.010 | 0.896 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR@normal | determinate | 1736 | 0.901 | 0.901 | 0.025 | 0.974 | 0.002 |
| qwen4-35b-a3b-none | ANCHOR@normal | in_episode_onset | 215 | 0.223 | 0.153 | 0.028 | 0.972 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR@normal | task=all | 660 | 0.874 | 0.883 | 0.008 | 0.936 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR@normal | task=convention | 1380 | 0.939 | 0.938 | 0.020 | 0.978 | 0.003 |
| qwen4-35b-a3b-none | ANCHOR@normal | task=requested | 720 | 0.846 | 0.846 | 0.035 | 0.963 | 0.003 |
| qwen4-35b-a3b-none | ANCHOR@normal | timepoint_dependent | 533 | 0.863 | 0.884 | 0.009 | 0.921 | 0.000 |
| qwen4-35b-a3b-none | B0-direct | ALL | 2760 | 0.749 | 0.748 | 0.131 | 0.780 | 0.000 |
| qwen4-35b-a3b-none | B0-direct | coupling_exposed | 396 | 0.530 | 0.607 | 0.018 | 0.687 | 0.000 |
| qwen4-35b-a3b-none | B0-direct | determinate | 1736 | 0.846 | 0.843 | 0.138 | 0.860 | 0.001 |
| qwen4-35b-a3b-none | B0-direct | in_episode_onset | 215 | 0.735 | 0.601 | 0.140 | 0.740 | 0.000 |
| qwen4-35b-a3b-none | B0-direct | task=all | 660 | 0.598 | 0.618 | 0.038 | 0.695 | 0.000 |
| qwen4-35b-a3b-none | B0-direct | task=convention | 1380 | 0.791 | 0.792 | 0.151 | 0.800 | 0.000 |
| qwen4-35b-a3b-none | B0-direct | task=requested | 720 | 0.804 | 0.804 | 0.178 | 0.818 | 0.001 |
| qwen4-35b-a3b-none | B0-direct | timepoint_dependent | 533 | 0.563 | 0.629 | 0.023 | 0.660 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-bounds | ALL | 2100 | 0.875 | 0.866 | 0.094 | 0.886 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-bounds | determinate | 1650 | 0.919 | 0.907 | 0.062 | 0.930 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-bounds | in_episode_onset | 147 | 0.878 | 0.784 | 0.122 | 0.878 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-bounds | task=convention | 1380 | 0.888 | 0.878 | 0.080 | 0.896 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-bounds | task=requested | 720 | 0.850 | 0.850 | 0.121 | 0.867 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal | ALL | 2100 | 0.722 | 0.712 | 0.278 | 0.722 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal | determinate | 1650 | 0.919 | 0.907 | 0.081 | 0.919 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal | in_episode_onset | 147 | 0.878 | 0.784 | 0.122 | 0.878 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal | task=convention | 1380 | 0.655 | 0.642 | 0.345 | 0.655 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal | task=requested | 720 | 0.850 | 0.850 | 0.150 | 0.850 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal@normal | ALL | 2100 | 0.883 | 0.874 | 0.117 | 0.883 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal@normal | determinate | 1650 | 0.919 | 0.907 | 0.081 | 0.919 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal@normal | in_episode_onset | 147 | 0.878 | 0.784 | 0.122 | 0.878 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal@normal | task=convention | 1380 | 0.901 | 0.890 | 0.099 | 0.901 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal@normal | task=requested | 720 | 0.850 | 0.850 | 0.150 | 0.850 | 0.000 |
| qwen4-35b-a3b-none | B2-marginal | ALL | 2760 | 0.776 | 0.773 | 0.013 | 0.977 | 0.002 |
| qwen4-35b-a3b-none | B2-marginal | coupling_exposed | 396 | 0.000 | 0.000 | 0.000 | 0.960 | 0.000 |
| qwen4-35b-a3b-none | B2-marginal | determinate | 1736 | 0.880 | 0.880 | 0.015 | 0.983 | 0.002 |
| qwen4-35b-a3b-none | B2-marginal | in_episode_onset | 215 | 0.219 | 0.147 | 0.028 | 0.972 | 0.000 |
| qwen4-35b-a3b-none | B2-marginal | task=all | 660 | 0.373 | 0.424 | 0.002 | 0.974 | 0.000 |
| qwen4-35b-a3b-none | B2-marginal | task=convention | 1380 | 0.932 | 0.931 | 0.014 | 0.980 | 0.003 |
| qwen4-35b-a3b-none | B2-marginal | task=requested | 720 | 0.846 | 0.846 | 0.024 | 0.974 | 0.003 |
| qwen4-35b-a3b-none | B2-marginal | timepoint_dependent | 533 | 0.336 | 0.423 | 0.002 | 0.968 | 0.000 |
| qwen4-35b-a3b-none | B2-marginal-H | ALL | 2760 | 0.780 | 0.777 | 0.006 | 0.989 | 0.002 |
| qwen4-35b-a3b-none | B2-marginal-H | coupling_exposed | 396 | 0.000 | 0.000 | 0.000 | 0.987 | 0.000 |
| qwen4-35b-a3b-none | B2-marginal-H | determinate | 1736 | 0.880 | 0.880 | 0.009 | 0.990 | 0.002 |
| qwen4-35b-a3b-none | B2-marginal-H | in_episode_onset | 215 | 0.219 | 0.147 | 0.028 | 0.972 | 0.000 |
| qwen4-35b-a3b-none | B2-marginal-H | task=all | 660 | 0.373 | 0.424 | 0.002 | 0.991 | 0.000 |
| qwen4-35b-a3b-none | B2-marginal-H | task=convention | 1380 | 0.941 | 0.940 | 0.003 | 0.993 | 0.003 |
| qwen4-35b-a3b-none | B2-marginal-H | task=requested | 720 | 0.846 | 0.846 | 0.017 | 0.981 | 0.003 |
| qwen4-35b-a3b-none | B2-marginal-H | timepoint_dependent | 533 | 0.336 | 0.423 | 0.002 | 0.989 | 0.000 |
| qwen4-35b-a3b-none | B3-first-bounds | ALL | 2760 | 0.559 | 0.560 | 0.426 | 0.562 | 0.002 |
| qwen4-35b-a3b-none | B3-first-bounds | coupling_exposed | 396 | 0.093 | 0.111 | 0.907 | 0.093 | 0.000 |
| qwen4-35b-a3b-none | B3-first-bounds | determinate | 1736 | 0.702 | 0.684 | 0.291 | 0.704 | 0.002 |
| qwen4-35b-a3b-none | B3-first-bounds | in_episode_onset | 215 | 0.433 | 0.391 | 0.567 | 0.433 | 0.000 |
| qwen4-35b-a3b-none | B3-first-bounds | task=all | 660 | 0.123 | 0.154 | 0.877 | 0.123 | 0.000 |
| qwen4-35b-a3b-none | B3-first-bounds | task=convention | 1380 | 0.789 | 0.783 | 0.182 | 0.796 | 0.003 |
| qwen4-35b-a3b-none | B3-first-bounds | task=requested | 720 | 0.518 | 0.518 | 0.479 | 0.518 | 0.003 |
| qwen4-35b-a3b-none | B3-first-bounds | timepoint_dependent | 533 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| qwen4-35b-a3b-none | B4-abstain | ALL | 2760 | 0.654 | 0.653 | 0.122 | 0.662 | 0.208 |
| qwen4-35b-a3b-none | B4-abstain | coupling_exposed | 396 | 0.000 | 0.000 | 0.003 | 0.000 | 0.997 |
| qwen4-35b-a3b-none | B4-abstain | determinate | 1736 | 0.851 | 0.836 | 0.112 | 0.861 | 0.026 |
| qwen4-35b-a3b-none | B4-abstain | in_episode_onset | 215 | 0.460 | 0.432 | 0.381 | 0.460 | 0.158 |
| qwen4-35b-a3b-none | B4-abstain | task=all | 660 | 0.067 | 0.103 | 0.071 | 0.067 | 0.862 |
| qwen4-35b-a3b-none | B4-abstain | task=convention | 1380 | 0.864 | 0.855 | 0.109 | 0.874 | 0.003 |
| qwen4-35b-a3b-none | B4-abstain | task=requested | 720 | 0.792 | 0.792 | 0.193 | 0.801 | 0.003 |
| qwen4-35b-a3b-none | B4-abstain | timepoint_dependent | 533 | 0.000 | 0.000 | 0.086 | 0.000 | 0.914 |
| qwen4-35b-a3b-none | B5-llm-executor | ALL | 2760 | 0.746 | 0.746 | 0.114 | 0.784 | 0.002 |
| qwen4-35b-a3b-none | B5-llm-executor | coupling_exposed | 396 | 0.457 | 0.527 | 0.038 | 0.573 | 0.000 |
| qwen4-35b-a3b-none | B5-llm-executor | determinate | 1736 | 0.861 | 0.855 | 0.112 | 0.885 | 0.002 |
| qwen4-35b-a3b-none | B5-llm-executor | in_episode_onset | 215 | 0.679 | 0.560 | 0.177 | 0.726 | 0.000 |
| qwen4-35b-a3b-none | B5-llm-executor | task=all | 660 | 0.533 | 0.569 | 0.044 | 0.624 | 0.000 |
| qwen4-35b-a3b-none | B5-llm-executor | task=convention | 1380 | 0.822 | 0.820 | 0.119 | 0.838 | 0.003 |
| qwen4-35b-a3b-none | B5-llm-executor | task=requested | 720 | 0.797 | 0.797 | 0.171 | 0.825 | 0.003 |
| qwen4-35b-a3b-none | B5-llm-executor | timepoint_dependent | 533 | 0.471 | 0.550 | 0.047 | 0.555 | 0.000 |
| qwen4-35b-a3b-none | B5-llm-executor-H | ALL | 2760 | 0.750 | 0.750 | 0.111 | 0.787 | 0.002 |
| qwen4-35b-a3b-none | B5-llm-executor-H | coupling_exposed | 396 | 0.457 | 0.527 | 0.038 | 0.573 | 0.000 |
| qwen4-35b-a3b-none | B5-llm-executor-H | determinate | 1736 | 0.861 | 0.855 | 0.112 | 0.885 | 0.002 |
| qwen4-35b-a3b-none | B5-llm-executor-H | in_episode_onset | 215 | 0.679 | 0.560 | 0.177 | 0.726 | 0.000 |
| qwen4-35b-a3b-none | B5-llm-executor-H | task=all | 660 | 0.533 | 0.569 | 0.044 | 0.624 | 0.000 |
| qwen4-35b-a3b-none | B5-llm-executor-H | task=convention | 1380 | 0.829 | 0.827 | 0.112 | 0.846 | 0.003 |
| qwen4-35b-a3b-none | B5-llm-executor-H | task=requested | 720 | 0.797 | 0.797 | 0.171 | 0.825 | 0.003 |
| qwen4-35b-a3b-none | B5-llm-executor-H | timepoint_dependent | 533 | 0.471 | 0.550 | 0.047 | 0.555 | 0.000 |

## Extraction quality (ANCHOR rows)

| model | recall | precision | identity | episode | timing | event timing | attribution strict | attribution semantic | joint semantic | requested ok | truncated | output tokens |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 1.000 | 1.000 | 0.988 | 0.976 | 0.965 | 0.679 | 0.892 | 0.955 | 0.843 | 0.907 | 0.000 | 790 |
| gpt-oss-120b | 0.993 | 0.999 | 0.990 | 0.973 | 0.957 | 0.763 | 0.934 | 0.960 | 0.823 | 0.904 | 0.000 | 1516 |
| muse-glimmer-1.5-30b | 1.000 | 1.000 | 0.990 | 0.978 | 0.977 | 0.819 | 0.918 | 0.977 | 0.915 | 0.913 | 0.000 | 748 |
| qwen4-35b-a3b | 0.997 | 0.999 | 0.983 | 0.977 | 0.977 | 0.820 | 0.958 | 0.977 | 0.863 | 0.943 | 0.000 | 1066 |
| qwen4-35b-a3b-none | 0.962 | 0.998 | 0.999 | 0.983 | 0.977 | 0.747 | 0.924 | 0.972 | 0.776 | 0.920 | 0.000 | 665 |

# Secondary replication: F4 hard renderer, repeat 0

## Primary and pre-specified secondary hypotheses (v2.2.1 definitions, v2.3 A23 inference)

## H1a: false_det, ANCHOR vs B0-direct

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.087 | [-0.106, -0.069] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 120 | -0.222 [-0.269, -0.176] | supported |
| gpt-oss-120b | -0.077 | [-0.096, -0.059] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 117 | -0.264 [-0.312, -0.216] | supported |
| muse-glimmer-1.5-30b | -0.053 | [-0.072, -0.036] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 59 | -0.114 [-0.152, -0.078] | supported |
| qwen4-35b-a3b | -0.103 | [-0.123, -0.083] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 153 | -0.336 [-0.386, -0.284] | supported |
| qwen4-35b-a3b-none | -0.144 | [-0.167, -0.122] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 244 | -0.369 [-0.432, -0.302] | supported |

## H1b: false_det, ANCHOR vs B0-direct, timepoint_dependent

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.113 | [-0.143, -0.083] | bootstrap | 0.0001 | 0.0005 | 542 | 332 | 57 | -0.157 [-0.201, -0.117] | supported |
| gpt-oss-120b | -0.030 | [-0.047, -0.014] | bootstrap | 0.0004 | 0.0012 | 542 | 332 | 21 | -0.048 [-0.079, -0.023] | supported |
| muse-glimmer-1.5-30b | -0.013 | [-0.023, -0.004] | bootstrap | 0.0156 | 0.0312 | 542 | 332 | 8 | -0.021 [-0.043, -0.006] | supported |
| qwen4-35b-a3b | 0.000 | [-0.022, 0.022] | bootstrap | 1.0000 | 1.0000 | 542 | 332 | 31 | 0.000 [-0.034, 0.034] | not supported |
| qwen4-35b-a3b-none | -0.050 | [-0.073, -0.029] | bootstrap | 0.0001 | 0.0005 | 542 | 332 | 30 | -0.072 [-0.107, -0.042] | supported |

## H2: exact, ANCHOR vs B2-marginal, coupling_exposed

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.606 | [0.553, 0.660] | bootstrap | 0.0001 | 0.0005 | 411 | 253 |  |  | supported |
| gpt-oss-120b | 0.535 | [0.488, 0.588] | bootstrap | 0.0001 | 0.0005 | 411 | 253 |  |  | supported |
| muse-glimmer-1.5-30b | 0.852 | [0.814, 0.889] | bootstrap | 0.0001 | 0.0005 | 411 | 253 |  |  | supported |
| qwen4-35b-a3b | 0.895 | [0.864, 0.925] | bootstrap | 0.0001 | 0.0005 | 411 | 253 |  |  | supported |
| qwen4-35b-a3b-none | 0.723 | [0.671, 0.772] | bootstrap | 0.0001 | 0.0005 | 411 | 253 |  |  | supported |

## H2b: exact, ANCHOR vs B0-direct, timepoint_dependent

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.135 | [0.082, 0.185] | bootstrap | 0.0002 | 0.0005 | 542 | 332 |  |  | supported |
| gpt-oss-120b | 0.020 | [-0.038, 0.078] | bootstrap | 0.5378 | 0.5378 | 542 | 332 |  |  | not supported |
| muse-glimmer-1.5-30b | 0.207 | [0.156, 0.257] | bootstrap | 0.0001 | 0.0005 | 542 | 332 |  |  | supported |
| qwen4-35b-a3b | 0.339 | [0.290, 0.388] | bootstrap | 0.0001 | 0.0005 | 542 | 332 |  |  | supported |
| qwen4-35b-a3b-none | 0.266 | [0.217, 0.314] | bootstrap | 0.0001 | 0.0005 | 542 | 332 |  |  | supported |

## H3: exact, ANCHOR@normal vs B1-LLM-normal@normal, determinate

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.130 | [0.089, 0.173] | bootstrap | 0.0001 | n/a | 1625 | 337 |  |  | non-inferior |
| gpt-oss-120b | -0.004 | [-0.034, 0.023] | bootstrap | 0.8025 | n/a | 1625 | 337 |  |  | not shown |
| muse-glimmer-1.5-30b | -0.006 | [-0.038, 0.025] | bootstrap | 0.7237 | n/a | 1625 | 337 |  |  | not shown |
| qwen4-35b-a3b | 0.011 | [-0.017, 0.037] | bootstrap | 0.4476 | n/a | 1625 | 337 |  |  | non-inferior |
| qwen4-35b-a3b-none | -0.057 | [-0.083, -0.032] | bootstrap | 0.0002 | n/a | 1625 | 337 |  |  | not shown |

## H5-exact: exact, ANCHOR vs B5-llm-executor

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.077 | [0.048, 0.105] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 |  |  | supported |
| gpt-oss-120b | 0.042 | [0.020, 0.061] | bootstrap | 0.0003 | 0.0006 | 2760 | 360 |  |  | supported |
| muse-glimmer-1.5-30b | 0.049 | [0.017, 0.080] | bootstrap | 0.0029 | 0.0029 | 2760 | 360 |  |  | supported |
| qwen4-35b-a3b | 0.129 | [0.100, 0.159] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 |  |  | supported |
| qwen4-35b-a3b-none | 0.149 | [0.117, 0.179] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 |  |  | supported |

## H5-falsedet: false_det, ANCHOR vs B5-llm-executor

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.052 | [-0.069, -0.037] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 88 | -0.150 [-0.196, -0.105] | supported |
| gpt-oss-120b | -0.032 | [-0.041, -0.023] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 63 | -0.147 [-0.186, -0.111] | supported |
| muse-glimmer-1.5-30b | -0.051 | [-0.069, -0.033] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 37 | -0.092 [-0.125, -0.062] | supported |
| qwen4-35b-a3b | -0.057 | [-0.074, -0.039] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 77 | -0.128 [-0.170, -0.087] | supported |
| qwen4-35b-a3b-none | -0.116 | [-0.135, -0.095] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 180 | -0.344 [-0.395, -0.290] | supported |

## T1: ANCHOR false-determinate rate vs the 0.03 research benchmark target (not a safety claim)

Case-weighted estimand (primary): Clopper-Pearson on the rho = 1 effective sample size (Kish effective number of families). Family-level estimand: families with >= 1 false-determinate case, exact Clopper-Pearson. Kish-ICC interval: secondary, reported only (non-monotone).

| model | events / cases | families | case-weighted rate [95% CI] | within target | families with event | family-level rate [95% CI] | ICC (ANOVA) | Kish-ICC 95% CI |
|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 45.0 / 2760 | 360 | 0.016 [0.006, 0.035] | no | 39 | 0.108 [0.078, 0.145] | 0.050 | [0.011, 0.023] |
| gpt-oss-120b | 46.0 / 2760 | 360 | 0.017 [0.006, 0.036] | no | 34 | 0.094 [0.066, 0.129] | 0.092 | [0.011, 0.024] |
| muse-glimmer-1.5-30b | 48.0 / 2760 | 360 | 0.017 [0.007, 0.037] | no | 37 | 0.103 [0.073, 0.139] | 0.074 | [0.012, 0.024] |
| qwen4-35b-a3b | 53.0 / 2760 | 360 | 0.019 [0.008, 0.039] | no | 43 | 0.119 [0.088, 0.158] | 0.064 | [0.014, 0.026] |
| qwen4-35b-a3b-none | 125.0 / 2760 | 360 | 0.045 [0.026, 0.072] | no | 101 | 0.281 [0.235, 0.330] | 0.037 | [0.037, 0.055] |

# Secondary analysis: hardened variant ANCHOR-H (v2.3 A24/A25; developed after Pilot 2; separate Holm families; never replaces a primary result)

## S1a: false_det, ANCHOR-H vs B0-direct

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.092 | [-0.110, -0.073] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 117 | -0.256 [-0.303, -0.210] | supported |
| gpt-oss-120b | -0.078 | [-0.097, -0.060] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 116 | -0.267 [-0.314, -0.219] | supported |
| muse-glimmer-1.5-30b | -0.053 | [-0.072, -0.036] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 59 | -0.114 [-0.152, -0.078] | supported |
| qwen4-35b-a3b | -0.108 | [-0.129, -0.089] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 156 | -0.364 [-0.414, -0.312] | supported |
| qwen4-35b-a3b-none | -0.168 | [-0.190, -0.148] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 228 | -0.536 [-0.586, -0.481] | supported |

## S1b: false_det, ANCHOR-H vs B0-direct, timepoint_dependent

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.113 | [-0.143, -0.083] | bootstrap | 0.0001 | 0.0005 | 542 | 332 | 57 | -0.157 [-0.201, -0.117] | supported |
| gpt-oss-120b | -0.030 | [-0.047, -0.014] | bootstrap | 0.0004 | 0.0012 | 542 | 332 | 21 | -0.048 [-0.079, -0.023] | supported |
| muse-glimmer-1.5-30b | -0.013 | [-0.023, -0.004] | bootstrap | 0.0156 | 0.0312 | 542 | 332 | 8 | -0.021 [-0.043, -0.006] | supported |
| qwen4-35b-a3b | -0.007 | [-0.028, 0.011] | bootstrap | 0.5807 | 0.5807 | 542 | 332 | 28 | -0.009 [-0.042, 0.023] | not supported |
| qwen4-35b-a3b-none | -0.050 | [-0.073, -0.029] | bootstrap | 0.0001 | 0.0005 | 542 | 332 | 30 | -0.072 [-0.107, -0.042] | supported |

## S2: exact, ANCHOR-H vs B2-marginal-H, coupling_exposed

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.606 | [0.553, 0.660] | bootstrap | 0.0001 | 0.0005 | 411 | 253 |  |  | supported |
| gpt-oss-120b | 0.530 | [0.483, 0.583] | bootstrap | 0.0001 | 0.0005 | 411 | 253 |  |  | supported |
| muse-glimmer-1.5-30b | 0.852 | [0.814, 0.889] | bootstrap | 0.0001 | 0.0005 | 411 | 253 |  |  | supported |
| qwen4-35b-a3b | 0.895 | [0.865, 0.925] | bootstrap | 0.0001 | 0.0005 | 411 | 253 |  |  | supported |
| qwen4-35b-a3b-none | 0.723 | [0.671, 0.772] | bootstrap | 0.0001 | 0.0005 | 411 | 253 |  |  | supported |

## S2b: exact, ANCHOR-H vs B0-direct, timepoint_dependent

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.135 | [0.082, 0.185] | bootstrap | 0.0002 | 0.0005 | 542 | 332 |  |  | supported |
| gpt-oss-120b | 0.017 | [-0.041, 0.074] | bootstrap | 0.6191 | 0.6191 | 542 | 332 |  |  | not supported |
| muse-glimmer-1.5-30b | 0.207 | [0.156, 0.257] | bootstrap | 0.0001 | 0.0005 | 542 | 332 |  |  | supported |
| qwen4-35b-a3b | 0.339 | [0.288, 0.389] | bootstrap | 0.0001 | 0.0005 | 542 | 332 |  |  | supported |
| qwen4-35b-a3b-none | 0.268 | [0.219, 0.317] | bootstrap | 0.0001 | 0.0005 | 542 | 332 |  |  | supported |

## S5-exact: exact, ANCHOR-H vs B5-llm-executor-H

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.077 | [0.048, 0.105] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 |  |  | supported |
| gpt-oss-120b | 0.038 | [0.017, 0.057] | bootstrap | 0.0004 | 0.0008 | 2760 | 360 |  |  | supported |
| muse-glimmer-1.5-30b | 0.049 | [0.017, 0.080] | bootstrap | 0.0029 | 0.0029 | 2760 | 360 |  |  | supported |
| qwen4-35b-a3b | 0.129 | [0.100, 0.160] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 |  |  | supported |
| qwen4-35b-a3b-none | 0.151 | [0.120, 0.183] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 |  |  | supported |

## S5-falsedet: false_det, ANCHOR-H vs B5-llm-executor-H

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.057 | [-0.074, -0.042] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 80 | -0.183 [-0.227, -0.142] | supported |
| gpt-oss-120b | -0.032 | [-0.041, -0.024] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 65 | -0.150 [-0.189, -0.113] | supported |
| muse-glimmer-1.5-30b | -0.051 | [-0.069, -0.033] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 37 | -0.092 [-0.125, -0.062] | supported |
| qwen4-35b-a3b | -0.061 | [-0.079, -0.043] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 81 | -0.150 [-0.194, -0.108] | supported |
| qwen4-35b-a3b-none | -0.118 | [-0.138, -0.099] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 178 | -0.406 [-0.457, -0.351] | supported |

## S0-exact: exact, ANCHOR-H vs ANCHOR

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.000 | [0.000, 0.000] | bootstrap | 1.0000 | 1.0000 | 2760 | 360 |  |  | descriptive |
| gpt-oss-120b | -0.004 | [-0.007, -0.002] | bootstrap | 0.0016 | 0.0064 | 2760 | 360 |  |  | descriptive |
| muse-glimmer-1.5-30b | 0.000 | [0.000, 0.000] | bootstrap | 1.0000 | 1.0000 | 2760 | 360 |  |  | descriptive |
| qwen4-35b-a3b | 0.001 | [-0.001, 0.003] | bootstrap | 0.7225 | 1.0000 | 2760 | 360 |  |  | descriptive |
| qwen4-35b-a3b-none | 0.030 | [0.025, 0.036] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 |  |  | descriptive |

## S0-falsedet: false_det, ANCHOR-H vs ANCHOR

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.005 | [-0.007, -0.002] | bootstrap | 0.0002 | 0.0010 | 2760 | 360 | 13 | -0.033 [-0.055, -0.015] | descriptive |
| gpt-oss-120b | -0.001 | [-0.012, 0.010] | newcombe-rho1 | 0.5000 | 1.0000 | 2760 | 360 | 2 | -0.003 [-0.013, 0.007] | descriptive |
| muse-glimmer-1.5-30b | 0.000 | [-0.010, 0.010] | newcombe-rho1 | 1.0000 | 1.0000 | 2760 | 360 | 0 | 0.000 [-0.008, 0.008] | descriptive |
| qwen4-35b-a3b | -0.005 | [-0.009, -0.003] | bootstrap | 0.0002 | 0.0010 | 2760 | 360 | 13 | -0.028 [-0.048, -0.010] | descriptive |
| qwen4-35b-a3b-none | -0.024 | [-0.030, -0.019] | bootstrap | 0.0001 | 0.0005 | 2760 | 360 | 64 | -0.167 [-0.206, -0.129] | descriptive |

## T1-H: ANCHOR-H false-determinate rate vs the 0.03 research benchmark target (not a safety claim)

Case-weighted estimand (primary): Clopper-Pearson on the rho = 1 effective sample size (Kish effective number of families). Family-level estimand: families with >= 1 false-determinate case, exact Clopper-Pearson. Kish-ICC interval: secondary, reported only (non-monotone).

| model | events / cases | families | case-weighted rate [95% CI] | within target | families with event | family-level rate [95% CI] | ICC (ANOVA) | Kish-ICC 95% CI |
|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 32.0 / 2760 | 360 | 0.012 [0.003, 0.029] | yes | 27 | 0.075 [0.050, 0.107] | 0.066 | [0.007, 0.017] |
| gpt-oss-120b | 44.0 / 2760 | 360 | 0.016 [0.006, 0.035] | no | 33 | 0.092 [0.064, 0.126] | 0.089 | [0.011, 0.023] |
| muse-glimmer-1.5-30b | 48.0 / 2760 | 360 | 0.017 [0.007, 0.037] | no | 37 | 0.103 [0.073, 0.139] | 0.074 | [0.012, 0.024] |
| qwen4-35b-a3b | 38.0 / 2760 | 360 | 0.014 [0.004, 0.032] | no | 33 | 0.092 [0.064, 0.126] | 0.044 | [0.009, 0.020] |
| qwen4-35b-a3b-none | 58.0 / 2760 | 360 | 0.021 [0.009, 0.042] | no | 41 | 0.114 [0.083, 0.151] | 0.097 | [0.015, 0.029] |

# Sensitivity (A26): primary hypotheses excluding in-episode-onset cases (gold dates a newly diagnosed condition at its diagnosis; ANCHOR does not assume diagnosis time = onset). Descriptive; no Holm claim.

## sens-H1a: false_det, ANCHOR vs B0-direct

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.089 | [-0.109, -0.070] | bootstrap | 0.0001 | 0.0005 | 2527 | 360 | 114 | -0.206 [-0.251, -0.161] | supported |
| gpt-oss-120b | -0.081 | [-0.101, -0.062] | bootstrap | 0.0001 | 0.0005 | 2527 | 360 | 115 | -0.258 [-0.306, -0.211] | supported |
| muse-glimmer-1.5-30b | -0.055 | [-0.074, -0.037] | bootstrap | 0.0001 | 0.0005 | 2527 | 360 | 59 | -0.114 [-0.152, -0.078] | supported |
| qwen4-35b-a3b | -0.102 | [-0.124, -0.082] | bootstrap | 0.0001 | 0.0005 | 2527 | 360 | 142 | -0.311 [-0.360, -0.261] | supported |
| qwen4-35b-a3b-none | -0.145 | [-0.169, -0.122] | bootstrap | 0.0001 | 0.0005 | 2527 | 360 | 237 | -0.350 [-0.413, -0.283] | supported |

## sens-H2: exact, ANCHOR vs B2-marginal, coupling_exposed

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.625 | [0.573, 0.680] | bootstrap | 0.0001 | 0.0005 | 389 | 239 |  |  | supported |
| gpt-oss-120b | 0.553 | [0.501, 0.607] | bootstrap | 0.0001 | 0.0005 | 389 | 239 |  |  | supported |
| muse-glimmer-1.5-30b | 0.877 | [0.842, 0.911] | bootstrap | 0.0001 | 0.0005 | 389 | 239 |  |  | supported |
| qwen4-35b-a3b | 0.905 | [0.875, 0.934] | bootstrap | 0.0001 | 0.0005 | 389 | 239 |  |  | supported |
| qwen4-35b-a3b-none | 0.753 | [0.705, 0.803] | bootstrap | 0.0001 | 0.0005 | 389 | 239 |  |  | supported |

## sens-H5-exact: exact, ANCHOR vs B5-llm-executor

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.134 | [0.110, 0.160] | bootstrap | 0.0001 | 0.0005 | 2527 | 360 |  |  | supported |
| gpt-oss-120b | 0.093 | [0.078, 0.107] | bootstrap | 0.0001 | 0.0005 | 2527 | 360 |  |  | supported |
| muse-glimmer-1.5-30b | 0.110 | [0.082, 0.137] | bootstrap | 0.0001 | 0.0005 | 2527 | 360 |  |  | supported |
| qwen4-35b-a3b | 0.173 | [0.146, 0.200] | bootstrap | 0.0001 | 0.0005 | 2527 | 360 |  |  | supported |
| qwen4-35b-a3b-none | 0.207 | [0.179, 0.234] | bootstrap | 0.0001 | 0.0005 | 2527 | 360 |  |  | supported |

## sens-H5-falsedet: false_det, ANCHOR vs B5-llm-executor

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.053 | [-0.071, -0.037] | bootstrap | 0.0001 | 0.0005 | 2527 | 360 | 82 | -0.133 [-0.178, -0.090] | supported |
| gpt-oss-120b | -0.033 | [-0.043, -0.024] | bootstrap | 0.0001 | 0.0005 | 2527 | 360 | 60 | -0.139 [-0.177, -0.103] | supported |
| muse-glimmer-1.5-30b | -0.053 | [-0.072, -0.034] | bootstrap | 0.0001 | 0.0005 | 2527 | 360 | 37 | -0.092 [-0.125, -0.062] | supported |
| qwen4-35b-a3b | -0.059 | [-0.077, -0.040] | bootstrap | 0.0001 | 0.0005 | 2527 | 360 | 72 | -0.119 [-0.160, -0.081] | supported |
| qwen4-35b-a3b-none | -0.119 | [-0.140, -0.098] | bootstrap | 0.0001 | 0.0005 | 2527 | 360 | 171 | -0.328 [-0.378, -0.274] | supported |

## Matched evidence (A25)

| model | ANCHOR-H cases with E_H != E | B5-H rows | B5-H evidence-verified | B5 evidence-verified |
|---|---|---|---|---|
| gemma-4-31b | 1/2760 | 2760 | 2760/2760 | 2760/2760 |
| gpt-oss-120b | 2/2760 | 2760 | 2760/2760 | 2760/2760 |
| muse-glimmer-1.5-30b | 0/2760 | 2760 | 2760/2760 | 2760/2760 |
| qwen4-35b-a3b | 10/2758 | 2760 | 2758/2758 | 2758/2758 |
| qwen4-35b-a3b-none | 88/2723 | 2760 | 2723/2723 | 2723/2723 |


## All methods (micro / macro over scores; B1 on its applicable subset only)

| model | method | stratum | n | exact micro | exact macro | false-det | sound | invalid/abstain |
|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | ANCHOR | ALL | 2760 | 0.701 | 0.704 | 0.016 | 0.961 | 0.000 |
| gemma-4-31b | ANCHOR | coupling_exposed | 411 | 0.606 | 0.629 | 0.012 | 0.832 | 0.000 |
| gemma-4-31b | ANCHOR | determinate | 1700 | 0.675 | 0.677 | 0.024 | 0.976 | 0.000 |
| gemma-4-31b | ANCHOR | in_episode_onset | 233 | 0.215 | 0.201 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR | task=all | 660 | 0.679 | 0.706 | 0.008 | 0.895 | 0.000 |
| gemma-4-31b | ANCHOR | task=convention | 1380 | 0.729 | 0.732 | 0.025 | 0.975 | 0.000 |
| gemma-4-31b | ANCHOR | task=requested | 720 | 0.669 | 0.669 | 0.007 | 0.993 | 0.000 |
| gemma-4-31b | ANCHOR | timepoint_dependent | 542 | 0.679 | 0.720 | 0.009 | 0.873 | 0.000 |
| gemma-4-31b | ANCHOR-H | ALL | 2760 | 0.701 | 0.704 | 0.012 | 0.965 | 0.000 |
| gemma-4-31b | ANCHOR-H | coupling_exposed | 411 | 0.606 | 0.629 | 0.012 | 0.832 | 0.000 |
| gemma-4-31b | ANCHOR-H | determinate | 1700 | 0.675 | 0.677 | 0.016 | 0.984 | 0.000 |
| gemma-4-31b | ANCHOR-H | in_episode_onset | 233 | 0.215 | 0.201 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR-H | task=all | 660 | 0.679 | 0.706 | 0.008 | 0.895 | 0.000 |
| gemma-4-31b | ANCHOR-H | task=convention | 1380 | 0.729 | 0.732 | 0.016 | 0.984 | 0.000 |
| gemma-4-31b | ANCHOR-H | task=requested | 720 | 0.669 | 0.669 | 0.007 | 0.993 | 0.000 |
| gemma-4-31b | ANCHOR-H | timepoint_dependent | 542 | 0.679 | 0.720 | 0.009 | 0.873 | 0.000 |
| gemma-4-31b | ANCHOR@ever | ALL | 2760 | 0.704 | 0.706 | 0.016 | 0.961 | 0.000 |
| gemma-4-31b | ANCHOR@ever | coupling_exposed | 411 | 0.608 | 0.632 | 0.012 | 0.832 | 0.000 |
| gemma-4-31b | ANCHOR@ever | determinate | 1700 | 0.676 | 0.678 | 0.024 | 0.976 | 0.000 |
| gemma-4-31b | ANCHOR@ever | in_episode_onset | 233 | 0.240 | 0.238 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@ever | task=all | 660 | 0.688 | 0.714 | 0.008 | 0.895 | 0.000 |
| gemma-4-31b | ANCHOR@ever | task=convention | 1380 | 0.729 | 0.732 | 0.025 | 0.975 | 0.000 |
| gemma-4-31b | ANCHOR@ever | task=requested | 720 | 0.669 | 0.669 | 0.007 | 0.993 | 0.000 |
| gemma-4-31b | ANCHOR@ever | timepoint_dependent | 542 | 0.681 | 0.722 | 0.009 | 0.873 | 0.000 |
| gemma-4-31b | ANCHOR@normal | ALL | 2760 | 0.901 | 0.895 | 0.018 | 0.959 | 0.000 |
| gemma-4-31b | ANCHOR@normal | coupling_exposed | 411 | 0.805 | 0.855 | 0.012 | 0.832 | 0.000 |
| gemma-4-31b | ANCHOR@normal | determinate | 1700 | 0.895 | 0.896 | 0.025 | 0.975 | 0.000 |
| gemma-4-31b | ANCHOR@normal | in_episode_onset | 233 | 0.318 | 0.358 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@normal | task=all | 660 | 0.862 | 0.874 | 0.009 | 0.894 | 0.000 |
| gemma-4-31b | ANCHOR@normal | task=convention | 1380 | 0.943 | 0.938 | 0.026 | 0.974 | 0.000 |
| gemma-4-31b | ANCHOR@normal | task=requested | 720 | 0.857 | 0.857 | 0.010 | 0.990 | 0.000 |
| gemma-4-31b | ANCHOR@normal | timepoint_dependent | 542 | 0.841 | 0.875 | 0.011 | 0.871 | 0.000 |
| gemma-4-31b | B0-direct | ALL | 2760 | 0.805 | 0.805 | 0.104 | 0.835 | 0.000 |
| gemma-4-31b | B0-direct | coupling_exposed | 411 | 0.521 | 0.560 | 0.141 | 0.623 | 0.000 |
| gemma-4-31b | B0-direct | determinate | 1700 | 0.938 | 0.930 | 0.050 | 0.948 | 0.000 |
| gemma-4-31b | B0-direct | in_episode_onset | 233 | 0.876 | 0.833 | 0.069 | 0.880 | 0.000 |
| gemma-4-31b | B0-direct | task=all | 660 | 0.588 | 0.622 | 0.108 | 0.683 | 0.000 |
| gemma-4-31b | B0-direct | task=convention | 1380 | 0.875 | 0.871 | 0.094 | 0.884 | 0.000 |
| gemma-4-31b | B0-direct | task=requested | 720 | 0.871 | 0.871 | 0.118 | 0.879 | 0.000 |
| gemma-4-31b | B0-direct | timepoint_dependent | 542 | 0.544 | 0.605 | 0.122 | 0.633 | 0.000 |
| gemma-4-31b | B1-LLM-bounds | ALL | 2100 | 0.600 | 0.599 | 0.104 | 0.886 | 0.000 |
| gemma-4-31b | B1-LLM-bounds | determinate | 1625 | 0.618 | 0.625 | 0.070 | 0.930 | 0.000 |
| gemma-4-31b | B1-LLM-bounds | in_episode_onset | 159 | 0.868 | 0.778 | 0.031 | 0.962 | 0.000 |
| gemma-4-31b | B1-LLM-bounds | task=convention | 1380 | 0.604 | 0.603 | 0.087 | 0.899 | 0.000 |
| gemma-4-31b | B1-LLM-bounds | task=requested | 720 | 0.593 | 0.593 | 0.136 | 0.861 | 0.000 |
| gemma-4-31b | B1-LLM-normal | ALL | 2100 | 0.590 | 0.586 | 0.286 | 0.674 | 0.000 |
| gemma-4-31b | B1-LLM-normal | determinate | 1625 | 0.761 | 0.769 | 0.088 | 0.869 | 0.000 |
| gemma-4-31b | B1-LLM-normal | in_episode_onset | 159 | 0.962 | 0.944 | 0.038 | 0.962 | 0.000 |
| gemma-4-31b | B1-LLM-normal | task=convention | 1380 | 0.539 | 0.532 | 0.356 | 0.606 | 0.000 |
| gemma-4-31b | B1-LLM-normal | task=requested | 720 | 0.689 | 0.689 | 0.153 | 0.804 | 0.000 |
| gemma-4-31b | B1-LLM-normal@normal | ALL | 2100 | 0.732 | 0.728 | 0.143 | 0.821 | 0.000 |
| gemma-4-31b | B1-LLM-normal@normal | determinate | 1625 | 0.761 | 0.769 | 0.088 | 0.869 | 0.000 |
| gemma-4-31b | B1-LLM-normal@normal | in_episode_onset | 159 | 0.962 | 0.944 | 0.038 | 0.962 | 0.000 |
| gemma-4-31b | B1-LLM-normal@normal | task=convention | 1380 | 0.755 | 0.748 | 0.138 | 0.830 | 0.000 |
| gemma-4-31b | B1-LLM-normal@normal | task=requested | 720 | 0.689 | 0.689 | 0.153 | 0.804 | 0.000 |
| gemma-4-31b | B2-marginal | ALL | 2760 | 0.608 | 0.612 | 0.014 | 0.975 | 0.000 |
| gemma-4-31b | B2-marginal | coupling_exposed | 411 | 0.000 | 0.000 | 0.000 | 0.929 | 0.000 |
| gemma-4-31b | B2-marginal | determinate | 1700 | 0.663 | 0.664 | 0.024 | 0.976 | 0.000 |
| gemma-4-31b | B2-marginal | in_episode_onset | 233 | 0.189 | 0.162 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal | task=all | 660 | 0.289 | 0.349 | 0.000 | 0.956 | 0.000 |
| gemma-4-31b | B2-marginal | task=convention | 1380 | 0.729 | 0.732 | 0.025 | 0.975 | 0.000 |
| gemma-4-31b | B2-marginal | task=requested | 720 | 0.669 | 0.669 | 0.007 | 0.993 | 0.000 |
| gemma-4-31b | B2-marginal | timepoint_dependent | 542 | 0.266 | 0.358 | 0.000 | 0.946 | 0.000 |
| gemma-4-31b | B2-marginal-H | ALL | 2760 | 0.608 | 0.612 | 0.010 | 0.980 | 0.000 |
| gemma-4-31b | B2-marginal-H | coupling_exposed | 411 | 0.000 | 0.000 | 0.000 | 0.929 | 0.000 |
| gemma-4-31b | B2-marginal-H | determinate | 1700 | 0.663 | 0.664 | 0.016 | 0.984 | 0.000 |
| gemma-4-31b | B2-marginal-H | in_episode_onset | 233 | 0.189 | 0.162 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal-H | task=all | 660 | 0.289 | 0.349 | 0.000 | 0.956 | 0.000 |
| gemma-4-31b | B2-marginal-H | task=convention | 1380 | 0.729 | 0.732 | 0.016 | 0.984 | 0.000 |
| gemma-4-31b | B2-marginal-H | task=requested | 720 | 0.669 | 0.669 | 0.007 | 0.993 | 0.000 |
| gemma-4-31b | B2-marginal-H | timepoint_dependent | 542 | 0.266 | 0.358 | 0.000 | 0.946 | 0.000 |
| gemma-4-31b | B3-first-bounds | ALL | 2760 | 0.448 | 0.455 | 0.419 | 0.540 | 0.000 |
| gemma-4-31b | B3-first-bounds | coupling_exposed | 411 | 0.054 | 0.061 | 0.905 | 0.058 | 0.000 |
| gemma-4-31b | B3-first-bounds | determinate | 1700 | 0.551 | 0.537 | 0.301 | 0.669 | 0.000 |
| gemma-4-31b | B3-first-bounds | in_episode_onset | 233 | 0.326 | 0.277 | 0.554 | 0.361 | 0.000 |
| gemma-4-31b | B3-first-bounds | task=all | 660 | 0.092 | 0.124 | 0.839 | 0.105 | 0.000 |
| gemma-4-31b | B3-first-bounds | task=convention | 1380 | 0.614 | 0.618 | 0.207 | 0.758 | 0.000 |
| gemma-4-31b | B3-first-bounds | task=requested | 720 | 0.456 | 0.456 | 0.440 | 0.522 | 0.000 |
| gemma-4-31b | B3-first-bounds | timepoint_dependent | 542 | 0.009 | 0.009 | 0.932 | 0.011 | 0.000 |
| gemma-4-31b | B4-abstain | ALL | 2760 | 0.508 | 0.514 | 0.125 | 0.654 | 0.200 |
| gemma-4-31b | B4-abstain | coupling_exposed | 411 | 0.000 | 0.000 | 0.019 | 0.000 | 0.976 |
| gemma-4-31b | B4-abstain | determinate | 1700 | 0.645 | 0.634 | 0.116 | 0.852 | 0.021 |
| gemma-4-31b | B4-abstain | in_episode_onset | 233 | 0.330 | 0.282 | 0.421 | 0.373 | 0.146 |
| gemma-4-31b | B4-abstain | task=all | 660 | 0.055 | 0.089 | 0.085 | 0.062 | 0.836 |
| gemma-4-31b | B4-abstain | task=convention | 1380 | 0.673 | 0.676 | 0.106 | 0.868 | 0.000 |
| gemma-4-31b | B4-abstain | task=requested | 720 | 0.606 | 0.606 | 0.199 | 0.786 | 0.000 |
| gemma-4-31b | B4-abstain | timepoint_dependent | 542 | 0.004 | 0.003 | 0.100 | 0.004 | 0.878 |
| gemma-4-31b | B5-llm-executor | ALL | 2760 | 0.625 | 0.631 | 0.068 | 0.801 | 0.017 |
| gemma-4-31b | B5-llm-executor | coupling_exposed | 411 | 0.302 | 0.332 | 0.039 | 0.455 | 0.083 |
| gemma-4-31b | B5-llm-executor | determinate | 1700 | 0.743 | 0.738 | 0.039 | 0.950 | 0.004 |
| gemma-4-31b | B5-llm-executor | in_episode_onset | 233 | 0.760 | 0.649 | 0.039 | 0.845 | 0.043 |
| gemma-4-31b | B5-llm-executor | task=all | 660 | 0.386 | 0.436 | 0.039 | 0.524 | 0.067 |
| gemma-4-31b | B5-llm-executor | task=convention | 1380 | 0.678 | 0.680 | 0.072 | 0.878 | 0.001 |
| gemma-4-31b | B5-llm-executor | task=requested | 720 | 0.742 | 0.742 | 0.087 | 0.907 | 0.000 |
| gemma-4-31b | B5-llm-executor | timepoint_dependent | 542 | 0.360 | 0.434 | 0.037 | 0.469 | 0.063 |
| gemma-4-31b | B5-llm-executor-H | ALL | 2760 | 0.625 | 0.631 | 0.068 | 0.801 | 0.017 |
| gemma-4-31b | B5-llm-executor-H | coupling_exposed | 411 | 0.302 | 0.332 | 0.039 | 0.455 | 0.083 |
| gemma-4-31b | B5-llm-executor-H | determinate | 1700 | 0.743 | 0.738 | 0.039 | 0.950 | 0.004 |
| gemma-4-31b | B5-llm-executor-H | in_episode_onset | 233 | 0.760 | 0.649 | 0.039 | 0.845 | 0.043 |
| gemma-4-31b | B5-llm-executor-H | task=all | 660 | 0.386 | 0.436 | 0.039 | 0.524 | 0.067 |
| gemma-4-31b | B5-llm-executor-H | task=convention | 1380 | 0.678 | 0.680 | 0.072 | 0.878 | 0.001 |
| gemma-4-31b | B5-llm-executor-H | task=requested | 720 | 0.742 | 0.742 | 0.087 | 0.907 | 0.000 |
| gemma-4-31b | B5-llm-executor-H | timepoint_dependent | 542 | 0.360 | 0.434 | 0.037 | 0.469 | 0.063 |
| gpt-oss-120b | ANCHOR | ALL | 2760 | 0.692 | 0.693 | 0.017 | 0.958 | 0.000 |
| gpt-oss-120b | ANCHOR | coupling_exposed | 411 | 0.538 | 0.556 | 0.007 | 0.837 | 0.000 |
| gpt-oss-120b | ANCHOR | determinate | 1700 | 0.662 | 0.665 | 0.025 | 0.972 | 0.000 |
| gpt-oss-120b | ANCHOR | in_episode_onset | 233 | 0.223 | 0.183 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | ANCHOR | task=all | 660 | 0.633 | 0.664 | 0.005 | 0.898 | 0.000 |
| gpt-oss-120b | ANCHOR | task=convention | 1380 | 0.741 | 0.746 | 0.013 | 0.985 | 0.000 |
| gpt-oss-120b | ANCHOR | task=requested | 720 | 0.653 | 0.653 | 0.035 | 0.963 | 0.000 |
| gpt-oss-120b | ANCHOR | timepoint_dependent | 542 | 0.624 | 0.674 | 0.006 | 0.876 | 0.000 |
| gpt-oss-120b | ANCHOR-H | ALL | 2760 | 0.688 | 0.689 | 0.016 | 0.961 | 0.000 |
| gpt-oss-120b | ANCHOR-H | coupling_exposed | 411 | 0.533 | 0.553 | 0.007 | 0.852 | 0.000 |
| gpt-oss-120b | ANCHOR-H | determinate | 1700 | 0.656 | 0.659 | 0.024 | 0.973 | 0.000 |
| gpt-oss-120b | ANCHOR-H | in_episode_onset | 233 | 0.223 | 0.183 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | ANCHOR-H | task=all | 660 | 0.630 | 0.661 | 0.005 | 0.908 | 0.000 |
| gpt-oss-120b | ANCHOR-H | task=convention | 1380 | 0.735 | 0.739 | 0.012 | 0.986 | 0.000 |
| gpt-oss-120b | ANCHOR-H | task=requested | 720 | 0.651 | 0.651 | 0.033 | 0.964 | 0.000 |
| gpt-oss-120b | ANCHOR-H | timepoint_dependent | 542 | 0.620 | 0.671 | 0.006 | 0.887 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | ALL | 2760 | 0.695 | 0.696 | 0.017 | 0.958 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | coupling_exposed | 411 | 0.540 | 0.559 | 0.007 | 0.835 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | determinate | 1700 | 0.663 | 0.666 | 0.025 | 0.972 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | in_episode_onset | 233 | 0.253 | 0.230 | 0.000 | 0.996 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | task=all | 660 | 0.644 | 0.674 | 0.005 | 0.897 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | task=convention | 1380 | 0.741 | 0.746 | 0.013 | 0.985 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | task=requested | 720 | 0.653 | 0.653 | 0.035 | 0.963 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | timepoint_dependent | 542 | 0.624 | 0.674 | 0.006 | 0.875 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | ALL | 2760 | 0.844 | 0.839 | 0.054 | 0.912 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | coupling_exposed | 411 | 0.723 | 0.767 | 0.019 | 0.776 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | determinate | 1700 | 0.835 | 0.835 | 0.078 | 0.922 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | in_episode_onset | 233 | 0.249 | 0.224 | 0.009 | 0.991 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | task=all | 660 | 0.773 | 0.792 | 0.021 | 0.838 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | task=convention | 1380 | 0.911 | 0.908 | 0.051 | 0.949 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | task=requested | 720 | 0.781 | 0.781 | 0.089 | 0.911 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | timepoint_dependent | 542 | 0.755 | 0.798 | 0.022 | 0.806 | 0.000 |
| gpt-oss-120b | B0-direct | ALL | 2760 | 0.793 | 0.790 | 0.094 | 0.832 | 0.000 |
| gpt-oss-120b | B0-direct | coupling_exposed | 411 | 0.552 | 0.607 | 0.044 | 0.689 | 0.000 |
| gpt-oss-120b | B0-direct | determinate | 1700 | 0.920 | 0.911 | 0.056 | 0.941 | 0.000 |
| gpt-oss-120b | B0-direct | in_episode_onset | 233 | 0.897 | 0.857 | 0.039 | 0.927 | 0.000 |
| gpt-oss-120b | B0-direct | task=all | 660 | 0.642 | 0.672 | 0.041 | 0.748 | 0.000 |
| gpt-oss-120b | B0-direct | task=convention | 1380 | 0.838 | 0.830 | 0.100 | 0.855 | 0.000 |
| gpt-oss-120b | B0-direct | task=requested | 720 | 0.844 | 0.844 | 0.131 | 0.865 | 0.000 |
| gpt-oss-120b | B0-direct | timepoint_dependent | 542 | 0.603 | 0.666 | 0.035 | 0.712 | 0.000 |
| gpt-oss-120b | B1-LLM-bounds | ALL | 2100 | 0.681 | 0.679 | 0.080 | 0.907 | 0.000 |
| gpt-oss-120b | B1-LLM-bounds | determinate | 1625 | 0.705 | 0.706 | 0.043 | 0.952 | 0.000 |
| gpt-oss-120b | B1-LLM-bounds | in_episode_onset | 159 | 0.755 | 0.736 | 0.031 | 0.969 | 0.000 |
| gpt-oss-120b | B1-LLM-bounds | task=convention | 1380 | 0.714 | 0.712 | 0.067 | 0.919 | 0.000 |
| gpt-oss-120b | B1-LLM-bounds | task=requested | 720 | 0.618 | 0.618 | 0.107 | 0.883 | 0.000 |
| gpt-oss-120b | B1-LLM-normal | ALL | 2100 | 0.647 | 0.641 | 0.318 | 0.668 | 0.000 |
| gpt-oss-120b | B1-LLM-normal | determinate | 1625 | 0.836 | 0.833 | 0.134 | 0.860 | 0.000 |
| gpt-oss-120b | B1-LLM-normal | in_episode_onset | 159 | 0.937 | 0.916 | 0.063 | 0.937 | 0.000 |
| gpt-oss-120b | B1-LLM-normal | task=convention | 1380 | 0.590 | 0.583 | 0.365 | 0.617 | 0.000 |
| gpt-oss-120b | B1-LLM-normal | task=requested | 720 | 0.757 | 0.757 | 0.228 | 0.765 | 0.000 |
| gpt-oss-120b | B1-LLM-normal@normal | ALL | 2100 | 0.786 | 0.781 | 0.179 | 0.812 | 0.000 |
| gpt-oss-120b | B1-LLM-normal@normal | determinate | 1625 | 0.836 | 0.833 | 0.134 | 0.860 | 0.000 |
| gpt-oss-120b | B1-LLM-normal@normal | in_episode_onset | 159 | 0.937 | 0.916 | 0.063 | 0.937 | 0.000 |
| gpt-oss-120b | B1-LLM-normal@normal | task=convention | 1380 | 0.801 | 0.796 | 0.153 | 0.837 | 0.000 |
| gpt-oss-120b | B1-LLM-normal@normal | task=requested | 720 | 0.757 | 0.757 | 0.228 | 0.765 | 0.000 |
| gpt-oss-120b | B2-marginal | ALL | 2760 | 0.610 | 0.612 | 0.016 | 0.972 | 0.000 |
| gpt-oss-120b | B2-marginal | coupling_exposed | 411 | 0.002 | 0.003 | 0.002 | 0.932 | 0.000 |
| gpt-oss-120b | B2-marginal | determinate | 1700 | 0.651 | 0.654 | 0.025 | 0.972 | 0.000 |
| gpt-oss-120b | B2-marginal | in_episode_onset | 233 | 0.202 | 0.152 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | B2-marginal | task=all | 660 | 0.288 | 0.347 | 0.002 | 0.958 | 0.000 |
| gpt-oss-120b | B2-marginal | task=convention | 1380 | 0.741 | 0.746 | 0.013 | 0.985 | 0.000 |
| gpt-oss-120b | B2-marginal | task=requested | 720 | 0.653 | 0.653 | 0.035 | 0.963 | 0.000 |
| gpt-oss-120b | B2-marginal | timepoint_dependent | 542 | 0.264 | 0.358 | 0.002 | 0.948 | 0.000 |
| gpt-oss-120b | B2-marginal-H | ALL | 2760 | 0.606 | 0.608 | 0.015 | 0.975 | 0.000 |
| gpt-oss-120b | B2-marginal-H | coupling_exposed | 411 | 0.002 | 0.003 | 0.002 | 0.944 | 0.000 |
| gpt-oss-120b | B2-marginal-H | determinate | 1700 | 0.645 | 0.648 | 0.024 | 0.973 | 0.000 |
| gpt-oss-120b | B2-marginal-H | in_episode_onset | 233 | 0.202 | 0.152 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | B2-marginal-H | task=all | 660 | 0.288 | 0.347 | 0.002 | 0.965 | 0.000 |
| gpt-oss-120b | B2-marginal-H | task=convention | 1380 | 0.734 | 0.738 | 0.012 | 0.986 | 0.000 |
| gpt-oss-120b | B2-marginal-H | task=requested | 720 | 0.651 | 0.651 | 0.033 | 0.964 | 0.000 |
| gpt-oss-120b | B2-marginal-H | timepoint_dependent | 542 | 0.264 | 0.358 | 0.002 | 0.958 | 0.000 |
| gpt-oss-120b | B3-first-bounds | ALL | 2760 | 0.457 | 0.462 | 0.425 | 0.541 | 0.000 |
| gpt-oss-120b | B3-first-bounds | coupling_exposed | 411 | 0.066 | 0.075 | 0.881 | 0.078 | 0.000 |
| gpt-oss-120b | B3-first-bounds | determinate | 1700 | 0.556 | 0.545 | 0.308 | 0.670 | 0.000 |
| gpt-oss-120b | B3-first-bounds | in_episode_onset | 233 | 0.330 | 0.285 | 0.571 | 0.373 | 0.000 |
| gpt-oss-120b | B3-first-bounds | task=all | 660 | 0.102 | 0.132 | 0.830 | 0.115 | 0.000 |
| gpt-oss-120b | B3-first-bounds | task=convention | 1380 | 0.623 | 0.625 | 0.221 | 0.751 | 0.000 |
| gpt-oss-120b | B3-first-bounds | task=requested | 720 | 0.465 | 0.465 | 0.444 | 0.529 | 0.000 |
| gpt-oss-120b | B3-first-bounds | timepoint_dependent | 542 | 0.011 | 0.010 | 0.923 | 0.018 | 0.000 |
| gpt-oss-120b | B4-abstain | ALL | 2760 | 0.509 | 0.513 | 0.131 | 0.655 | 0.194 |
| gpt-oss-120b | B4-abstain | coupling_exposed | 411 | 0.002 | 0.003 | 0.034 | 0.007 | 0.956 |
| gpt-oss-120b | B4-abstain | determinate | 1700 | 0.638 | 0.630 | 0.112 | 0.855 | 0.021 |
| gpt-oss-120b | B4-abstain | in_episode_onset | 233 | 0.330 | 0.285 | 0.421 | 0.391 | 0.150 |
| gpt-oss-120b | B4-abstain | task=all | 660 | 0.061 | 0.094 | 0.109 | 0.068 | 0.808 |
| gpt-oss-120b | B4-abstain | task=convention | 1380 | 0.669 | 0.669 | 0.111 | 0.862 | 0.001 |
| gpt-oss-120b | B4-abstain | task=requested | 720 | 0.613 | 0.612 | 0.189 | 0.794 | 0.003 |
| gpt-oss-120b | B4-abstain | timepoint_dependent | 542 | 0.006 | 0.005 | 0.122 | 0.007 | 0.852 |
| gpt-oss-120b | B5-llm-executor | ALL | 2760 | 0.651 | 0.654 | 0.048 | 0.880 | 0.000 |
| gpt-oss-120b | B5-llm-executor | coupling_exposed | 411 | 0.350 | 0.383 | 0.017 | 0.720 | 0.000 |
| gpt-oss-120b | B5-llm-executor | determinate | 1700 | 0.703 | 0.699 | 0.048 | 0.947 | 0.000 |
| gpt-oss-120b | B5-llm-executor | in_episode_onset | 233 | 0.734 | 0.613 | 0.013 | 0.931 | 0.000 |
| gpt-oss-120b | B5-llm-executor | task=all | 660 | 0.461 | 0.504 | 0.021 | 0.753 | 0.000 |
| gpt-oss-120b | B5-llm-executor | task=convention | 1380 | 0.710 | 0.708 | 0.043 | 0.924 | 0.000 |
| gpt-oss-120b | B5-llm-executor | task=requested | 720 | 0.711 | 0.711 | 0.082 | 0.912 | 0.000 |
| gpt-oss-120b | B5-llm-executor | timepoint_dependent | 542 | 0.428 | 0.505 | 0.020 | 0.707 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | ALL | 2760 | 0.650 | 0.653 | 0.048 | 0.880 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | coupling_exposed | 411 | 0.350 | 0.383 | 0.017 | 0.720 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | determinate | 1700 | 0.702 | 0.698 | 0.048 | 0.947 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | in_episode_onset | 233 | 0.734 | 0.613 | 0.013 | 0.931 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | task=all | 660 | 0.461 | 0.504 | 0.021 | 0.753 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | task=convention | 1380 | 0.709 | 0.707 | 0.043 | 0.924 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | task=requested | 720 | 0.711 | 0.711 | 0.082 | 0.912 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | timepoint_dependent | 542 | 0.428 | 0.505 | 0.020 | 0.707 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | ALL | 2760 | 0.891 | 0.887 | 0.017 | 0.970 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | coupling_exposed | 411 | 0.852 | 0.867 | 0.002 | 0.920 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | determinate | 1700 | 0.868 | 0.868 | 0.028 | 0.971 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | in_episode_onset | 233 | 0.313 | 0.312 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | task=all | 660 | 0.886 | 0.896 | 0.002 | 0.950 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | task=convention | 1380 | 0.933 | 0.931 | 0.013 | 0.985 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | task=requested | 720 | 0.815 | 0.815 | 0.040 | 0.960 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | timepoint_dependent | 542 | 0.884 | 0.903 | 0.002 | 0.939 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | ALL | 2760 | 0.891 | 0.887 | 0.017 | 0.971 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | coupling_exposed | 411 | 0.852 | 0.867 | 0.002 | 0.929 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | determinate | 1700 | 0.868 | 0.868 | 0.028 | 0.971 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | in_episode_onset | 233 | 0.313 | 0.312 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | task=all | 660 | 0.886 | 0.896 | 0.002 | 0.956 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | task=convention | 1380 | 0.933 | 0.931 | 0.013 | 0.985 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | task=requested | 720 | 0.815 | 0.815 | 0.040 | 0.960 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | timepoint_dependent | 542 | 0.884 | 0.903 | 0.002 | 0.946 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | ALL | 2760 | 0.893 | 0.889 | 0.017 | 0.970 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | coupling_exposed | 411 | 0.861 | 0.879 | 0.002 | 0.920 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | determinate | 1700 | 0.869 | 0.869 | 0.028 | 0.971 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | in_episode_onset | 233 | 0.339 | 0.353 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | task=all | 660 | 0.895 | 0.904 | 0.002 | 0.950 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | task=convention | 1380 | 0.933 | 0.931 | 0.013 | 0.985 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | task=requested | 720 | 0.815 | 0.815 | 0.040 | 0.960 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | timepoint_dependent | 542 | 0.886 | 0.905 | 0.002 | 0.939 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | ALL | 2760 | 0.891 | 0.887 | 0.030 | 0.953 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | coupling_exposed | 411 | 0.849 | 0.865 | 0.010 | 0.891 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | determinate | 1700 | 0.874 | 0.873 | 0.042 | 0.958 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | in_episode_onset | 233 | 0.313 | 0.312 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | task=all | 660 | 0.870 | 0.881 | 0.015 | 0.914 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | task=convention | 1380 | 0.938 | 0.936 | 0.026 | 0.974 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | task=requested | 720 | 0.819 | 0.819 | 0.051 | 0.949 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | timepoint_dependent | 542 | 0.867 | 0.889 | 0.015 | 0.899 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | ALL | 2760 | 0.829 | 0.827 | 0.070 | 0.864 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | coupling_exposed | 411 | 0.684 | 0.734 | 0.032 | 0.730 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | determinate | 1700 | 0.919 | 0.913 | 0.039 | 0.957 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | in_episode_onset | 233 | 0.944 | 0.924 | 0.030 | 0.948 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | task=all | 660 | 0.718 | 0.740 | 0.024 | 0.748 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | task=convention | 1380 | 0.875 | 0.870 | 0.070 | 0.911 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | task=requested | 720 | 0.840 | 0.840 | 0.113 | 0.882 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | timepoint_dependent | 542 | 0.677 | 0.726 | 0.015 | 0.712 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-bounds | ALL | 2100 | 0.792 | 0.787 | 0.079 | 0.901 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-bounds | determinate | 1625 | 0.831 | 0.830 | 0.031 | 0.955 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-bounds | in_episode_onset | 159 | 0.925 | 0.889 | 0.038 | 0.962 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-bounds | task=convention | 1380 | 0.812 | 0.807 | 0.062 | 0.920 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-bounds | task=requested | 720 | 0.756 | 0.756 | 0.111 | 0.867 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal | ALL | 2100 | 0.679 | 0.671 | 0.321 | 0.679 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal | determinate | 1625 | 0.877 | 0.873 | 0.123 | 0.877 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal | in_episode_onset | 159 | 0.956 | 0.935 | 0.044 | 0.956 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal | task=convention | 1380 | 0.615 | 0.606 | 0.385 | 0.615 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal | task=requested | 720 | 0.800 | 0.800 | 0.200 | 0.800 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal@normal | ALL | 2100 | 0.832 | 0.825 | 0.168 | 0.832 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal@normal | determinate | 1625 | 0.877 | 0.873 | 0.123 | 0.877 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal@normal | in_episode_onset | 159 | 0.956 | 0.935 | 0.044 | 0.956 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal@normal | task=convention | 1380 | 0.849 | 0.842 | 0.151 | 0.849 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal@normal | task=requested | 720 | 0.800 | 0.800 | 0.200 | 0.800 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | ALL | 2760 | 0.763 | 0.759 | 0.017 | 0.975 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | coupling_exposed | 411 | 0.000 | 0.000 | 0.000 | 0.951 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | determinate | 1700 | 0.849 | 0.849 | 0.028 | 0.971 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | in_episode_onset | 233 | 0.275 | 0.257 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | task=all | 660 | 0.348 | 0.403 | 0.000 | 0.970 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | task=convention | 1380 | 0.933 | 0.931 | 0.013 | 0.985 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | task=requested | 720 | 0.815 | 0.815 | 0.040 | 0.960 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | timepoint_dependent | 542 | 0.325 | 0.416 | 0.000 | 0.963 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | ALL | 2760 | 0.763 | 0.759 | 0.017 | 0.976 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | coupling_exposed | 411 | 0.000 | 0.000 | 0.000 | 0.959 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | determinate | 1700 | 0.849 | 0.849 | 0.028 | 0.971 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | in_episode_onset | 233 | 0.275 | 0.257 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | task=all | 660 | 0.348 | 0.403 | 0.000 | 0.974 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | task=convention | 1380 | 0.933 | 0.931 | 0.013 | 0.985 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | task=requested | 720 | 0.815 | 0.815 | 0.040 | 0.960 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | timepoint_dependent | 542 | 0.325 | 0.416 | 0.000 | 0.969 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | ALL | 2760 | 0.552 | 0.554 | 0.440 | 0.553 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | coupling_exposed | 411 | 0.078 | 0.089 | 0.922 | 0.078 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | determinate | 1700 | 0.697 | 0.684 | 0.302 | 0.698 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | in_episode_onset | 233 | 0.352 | 0.314 | 0.648 | 0.352 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | task=all | 660 | 0.108 | 0.137 | 0.892 | 0.108 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | task=convention | 1380 | 0.767 | 0.763 | 0.217 | 0.769 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | task=requested | 720 | 0.549 | 0.549 | 0.451 | 0.549 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | timepoint_dependent | 542 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| muse-glimmer-1.5-30b | B4-abstain | ALL | 2760 | 0.633 | 0.634 | 0.143 | 0.645 | 0.204 |
| muse-glimmer-1.5-30b | B4-abstain | coupling_exposed | 411 | 0.000 | 0.000 | 0.007 | 0.000 | 0.993 |
| muse-glimmer-1.5-30b | B4-abstain | determinate | 1700 | 0.829 | 0.817 | 0.131 | 0.847 | 0.021 |
| muse-glimmer-1.5-30b | B4-abstain | in_episode_onset | 233 | 0.373 | 0.345 | 0.481 | 0.373 | 0.146 |
| muse-glimmer-1.5-30b | B4-abstain | task=all | 660 | 0.059 | 0.093 | 0.088 | 0.059 | 0.853 |
| muse-glimmer-1.5-30b | B4-abstain | task=convention | 1380 | 0.839 | 0.833 | 0.129 | 0.855 | 0.000 |
| muse-glimmer-1.5-30b | B4-abstain | task=requested | 720 | 0.765 | 0.765 | 0.219 | 0.781 | 0.000 |
| muse-glimmer-1.5-30b | B4-abstain | timepoint_dependent | 542 | 0.000 | 0.000 | 0.100 | 0.000 | 0.900 |
| muse-glimmer-1.5-30b | B5-llm-executor | ALL | 2760 | 0.843 | 0.843 | 0.068 | 0.874 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor | coupling_exposed | 411 | 0.730 | 0.751 | 0.017 | 0.783 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor | determinate | 1700 | 0.928 | 0.921 | 0.038 | 0.959 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor | in_episode_onset | 233 | 0.927 | 0.903 | 0.030 | 0.936 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor | task=all | 660 | 0.738 | 0.760 | 0.014 | 0.782 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor | task=convention | 1380 | 0.880 | 0.876 | 0.073 | 0.911 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor | task=requested | 720 | 0.867 | 0.867 | 0.108 | 0.889 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor | timepoint_dependent | 542 | 0.714 | 0.751 | 0.004 | 0.751 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | ALL | 2760 | 0.843 | 0.843 | 0.068 | 0.874 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | coupling_exposed | 411 | 0.730 | 0.751 | 0.017 | 0.783 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | determinate | 1700 | 0.928 | 0.921 | 0.038 | 0.959 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | in_episode_onset | 233 | 0.927 | 0.903 | 0.030 | 0.936 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | task=all | 660 | 0.738 | 0.760 | 0.014 | 0.782 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | task=convention | 1380 | 0.880 | 0.876 | 0.073 | 0.911 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | task=requested | 720 | 0.867 | 0.867 | 0.108 | 0.889 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | timepoint_dependent | 542 | 0.714 | 0.751 | 0.004 | 0.751 | 0.000 |
| qwen4-35b-a3b | ANCHOR | ALL | 2760 | 0.920 | 0.916 | 0.019 | 0.975 | 0.001 |
| qwen4-35b-a3b | ANCHOR | coupling_exposed | 411 | 0.895 | 0.915 | 0.039 | 0.932 | 0.000 |
| qwen4-35b-a3b | ANCHOR | determinate | 1700 | 0.906 | 0.905 | 0.020 | 0.979 | 0.001 |
| qwen4-35b-a3b | ANCHOR | in_episode_onset | 233 | 0.494 | 0.535 | 0.009 | 0.991 | 0.000 |
| qwen4-35b-a3b | ANCHOR | task=all | 660 | 0.923 | 0.929 | 0.026 | 0.956 | 0.000 |
| qwen4-35b-a3b | ANCHOR | task=convention | 1380 | 0.948 | 0.947 | 0.007 | 0.991 | 0.001 |
| qwen4-35b-a3b | ANCHOR | task=requested | 720 | 0.865 | 0.865 | 0.037 | 0.963 | 0.000 |
| qwen4-35b-a3b | ANCHOR | timepoint_dependent | 542 | 0.911 | 0.929 | 0.031 | 0.946 | 0.000 |
| qwen4-35b-a3b | ANCHOR-H | ALL | 2760 | 0.921 | 0.917 | 0.014 | 0.982 | 0.001 |
| qwen4-35b-a3b | ANCHOR-H | coupling_exposed | 411 | 0.895 | 0.915 | 0.029 | 0.946 | 0.000 |
| qwen4-35b-a3b | ANCHOR-H | determinate | 1700 | 0.906 | 0.905 | 0.015 | 0.984 | 0.001 |
| qwen4-35b-a3b | ANCHOR-H | in_episode_onset | 233 | 0.494 | 0.535 | 0.009 | 0.991 | 0.000 |
| qwen4-35b-a3b | ANCHOR-H | task=all | 660 | 0.923 | 0.929 | 0.020 | 0.965 | 0.000 |
| qwen4-35b-a3b | ANCHOR-H | task=convention | 1380 | 0.949 | 0.948 | 0.002 | 0.996 | 0.001 |
| qwen4-35b-a3b | ANCHOR-H | task=requested | 720 | 0.865 | 0.865 | 0.031 | 0.969 | 0.000 |
| qwen4-35b-a3b | ANCHOR-H | timepoint_dependent | 542 | 0.911 | 0.928 | 0.024 | 0.958 | 0.000 |
| qwen4-35b-a3b | ANCHOR@ever | ALL | 2760 | 0.921 | 0.917 | 0.019 | 0.975 | 0.001 |
| qwen4-35b-a3b | ANCHOR@ever | coupling_exposed | 411 | 0.895 | 0.915 | 0.039 | 0.932 | 0.000 |
| qwen4-35b-a3b | ANCHOR@ever | determinate | 1700 | 0.906 | 0.905 | 0.020 | 0.979 | 0.001 |
| qwen4-35b-a3b | ANCHOR@ever | in_episode_onset | 233 | 0.502 | 0.547 | 0.004 | 0.991 | 0.000 |
| qwen4-35b-a3b | ANCHOR@ever | task=all | 660 | 0.926 | 0.932 | 0.024 | 0.956 | 0.000 |
| qwen4-35b-a3b | ANCHOR@ever | task=convention | 1380 | 0.948 | 0.947 | 0.007 | 0.991 | 0.001 |
| qwen4-35b-a3b | ANCHOR@ever | task=requested | 720 | 0.865 | 0.865 | 0.037 | 0.963 | 0.000 |
| qwen4-35b-a3b | ANCHOR@ever | timepoint_dependent | 542 | 0.913 | 0.930 | 0.030 | 0.946 | 0.000 |
| qwen4-35b-a3b | ANCHOR@normal | ALL | 2760 | 0.919 | 0.915 | 0.028 | 0.964 | 0.001 |
| qwen4-35b-a3b | ANCHOR@normal | coupling_exposed | 411 | 0.895 | 0.915 | 0.041 | 0.912 | 0.000 |
| qwen4-35b-a3b | ANCHOR@normal | determinate | 1700 | 0.906 | 0.906 | 0.028 | 0.971 | 0.001 |
| qwen4-35b-a3b | ANCHOR@normal | in_episode_onset | 233 | 0.476 | 0.513 | 0.021 | 0.974 | 0.000 |
| qwen4-35b-a3b | ANCHOR@normal | task=all | 660 | 0.920 | 0.926 | 0.027 | 0.939 | 0.000 |
| qwen4-35b-a3b | ANCHOR@normal | task=convention | 1380 | 0.949 | 0.947 | 0.020 | 0.979 | 0.001 |
| qwen4-35b-a3b | ANCHOR@normal | task=requested | 720 | 0.863 | 0.862 | 0.043 | 0.957 | 0.000 |
| qwen4-35b-a3b | ANCHOR@normal | timepoint_dependent | 542 | 0.908 | 0.925 | 0.031 | 0.930 | 0.000 |
| qwen4-35b-a3b | B0-direct | ALL | 2760 | 0.765 | 0.763 | 0.122 | 0.792 | 0.001 |
| qwen4-35b-a3b | B0-direct | coupling_exposed | 411 | 0.564 | 0.622 | 0.032 | 0.698 | 0.005 |
| qwen4-35b-a3b | B0-direct | determinate | 1700 | 0.879 | 0.867 | 0.104 | 0.891 | 0.001 |
| qwen4-35b-a3b | B0-direct | in_episode_onset | 233 | 0.815 | 0.737 | 0.112 | 0.815 | 0.000 |
| qwen4-35b-a3b | B0-direct | task=all | 660 | 0.615 | 0.646 | 0.039 | 0.706 | 0.003 |
| qwen4-35b-a3b | B0-direct | task=convention | 1380 | 0.817 | 0.815 | 0.132 | 0.824 | 0.000 |
| qwen4-35b-a3b | B0-direct | task=requested | 720 | 0.803 | 0.803 | 0.178 | 0.811 | 0.001 |
| qwen4-35b-a3b | B0-direct | timepoint_dependent | 542 | 0.572 | 0.636 | 0.031 | 0.664 | 0.004 |
| qwen4-35b-a3b | B1-LLM-bounds | ALL | 2100 | 0.827 | 0.819 | 0.095 | 0.883 | 0.000 |
| qwen4-35b-a3b | B1-LLM-bounds | determinate | 1625 | 0.878 | 0.869 | 0.047 | 0.940 | 0.001 |
| qwen4-35b-a3b | B1-LLM-bounds | in_episode_onset | 159 | 0.931 | 0.904 | 0.044 | 0.950 | 0.000 |
| qwen4-35b-a3b | B1-LLM-bounds | task=convention | 1380 | 0.846 | 0.836 | 0.083 | 0.894 | 0.000 |
| qwen4-35b-a3b | B1-LLM-bounds | task=requested | 720 | 0.792 | 0.792 | 0.118 | 0.861 | 0.001 |
| qwen4-35b-a3b | B1-LLM-normal | ALL | 2100 | 0.690 | 0.681 | 0.296 | 0.703 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal | determinate | 1625 | 0.892 | 0.883 | 0.090 | 0.908 | 0.001 |
| qwen4-35b-a3b | B1-LLM-normal | in_episode_onset | 159 | 0.943 | 0.922 | 0.057 | 0.943 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal | task=convention | 1380 | 0.625 | 0.614 | 0.356 | 0.643 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal | task=requested | 720 | 0.814 | 0.814 | 0.182 | 0.817 | 0.001 |
| qwen4-35b-a3b | B1-LLM-normal@normal | ALL | 2100 | 0.847 | 0.838 | 0.139 | 0.860 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal@normal | determinate | 1625 | 0.892 | 0.883 | 0.090 | 0.908 | 0.001 |
| qwen4-35b-a3b | B1-LLM-normal@normal | in_episode_onset | 159 | 0.943 | 0.922 | 0.057 | 0.943 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal@normal | task=convention | 1380 | 0.864 | 0.854 | 0.117 | 0.883 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal@normal | task=requested | 720 | 0.814 | 0.814 | 0.182 | 0.817 | 0.001 |
| qwen4-35b-a3b | B2-marginal | ALL | 2760 | 0.787 | 0.784 | 0.019 | 0.976 | 0.001 |
| qwen4-35b-a3b | B2-marginal | coupling_exposed | 411 | 0.000 | 0.000 | 0.039 | 0.942 | 0.000 |
| qwen4-35b-a3b | B2-marginal | determinate | 1700 | 0.886 | 0.885 | 0.020 | 0.979 | 0.001 |
| qwen4-35b-a3b | B2-marginal | in_episode_onset | 233 | 0.425 | 0.430 | 0.009 | 0.991 | 0.000 |
| qwen4-35b-a3b | B2-marginal | task=all | 660 | 0.365 | 0.418 | 0.026 | 0.962 | 0.000 |
| qwen4-35b-a3b | B2-marginal | task=convention | 1380 | 0.948 | 0.947 | 0.007 | 0.991 | 0.001 |
| qwen4-35b-a3b | B2-marginal | task=requested | 720 | 0.865 | 0.865 | 0.037 | 0.963 | 0.000 |
| qwen4-35b-a3b | B2-marginal | timepoint_dependent | 542 | 0.338 | 0.428 | 0.031 | 0.954 | 0.000 |
| qwen4-35b-a3b | B2-marginal-H | ALL | 2760 | 0.788 | 0.785 | 0.014 | 0.982 | 0.001 |
| qwen4-35b-a3b | B2-marginal-H | coupling_exposed | 411 | 0.000 | 0.000 | 0.029 | 0.951 | 0.000 |
| qwen4-35b-a3b | B2-marginal-H | determinate | 1700 | 0.886 | 0.885 | 0.015 | 0.984 | 0.001 |
| qwen4-35b-a3b | B2-marginal-H | in_episode_onset | 233 | 0.425 | 0.430 | 0.009 | 0.991 | 0.000 |
| qwen4-35b-a3b | B2-marginal-H | task=all | 660 | 0.365 | 0.418 | 0.020 | 0.968 | 0.000 |
| qwen4-35b-a3b | B2-marginal-H | task=convention | 1380 | 0.949 | 0.948 | 0.002 | 0.996 | 0.001 |
| qwen4-35b-a3b | B2-marginal-H | task=requested | 720 | 0.865 | 0.865 | 0.031 | 0.969 | 0.000 |
| qwen4-35b-a3b | B2-marginal-H | timepoint_dependent | 542 | 0.338 | 0.428 | 0.024 | 0.961 | 0.000 |
| qwen4-35b-a3b | B3-first-bounds | ALL | 2760 | 0.549 | 0.551 | 0.433 | 0.555 | 0.001 |
| qwen4-35b-a3b | B3-first-bounds | coupling_exposed | 411 | 0.075 | 0.086 | 0.912 | 0.078 | 0.000 |
| qwen4-35b-a3b | B3-first-bounds | determinate | 1700 | 0.694 | 0.679 | 0.296 | 0.701 | 0.001 |
| qwen4-35b-a3b | B3-first-bounds | in_episode_onset | 233 | 0.365 | 0.327 | 0.622 | 0.365 | 0.000 |
| qwen4-35b-a3b | B3-first-bounds | task=all | 660 | 0.106 | 0.136 | 0.882 | 0.108 | 0.000 |
| qwen4-35b-a3b | B3-first-bounds | task=convention | 1380 | 0.758 | 0.753 | 0.212 | 0.769 | 0.001 |
| qwen4-35b-a3b | B3-first-bounds | task=requested | 720 | 0.554 | 0.554 | 0.444 | 0.554 | 0.000 |
| qwen4-35b-a3b | B3-first-bounds | timepoint_dependent | 542 | 0.000 | 0.000 | 0.989 | 0.000 | 0.000 |
| qwen4-35b-a3b | B4-abstain | ALL | 2760 | 0.637 | 0.636 | 0.139 | 0.644 | 0.206 |
| qwen4-35b-a3b | B4-abstain | coupling_exposed | 411 | 0.000 | 0.000 | 0.007 | 0.000 | 0.993 |
| qwen4-35b-a3b | B4-abstain | determinate | 1700 | 0.836 | 0.822 | 0.128 | 0.845 | 0.022 |
| qwen4-35b-a3b | B4-abstain | in_episode_onset | 233 | 0.378 | 0.348 | 0.464 | 0.378 | 0.150 |
| qwen4-35b-a3b | B4-abstain | task=all | 660 | 0.059 | 0.093 | 0.083 | 0.059 | 0.858 |
| qwen4-35b-a3b | B4-abstain | task=convention | 1380 | 0.841 | 0.834 | 0.127 | 0.853 | 0.001 |
| qwen4-35b-a3b | B4-abstain | task=requested | 720 | 0.774 | 0.774 | 0.215 | 0.779 | 0.001 |
| qwen4-35b-a3b | B4-abstain | timepoint_dependent | 542 | 0.000 | 0.000 | 0.096 | 0.000 | 0.904 |
| qwen4-35b-a3b | B5-llm-executor | ALL | 2760 | 0.791 | 0.789 | 0.076 | 0.833 | 0.001 |
| qwen4-35b-a3b | B5-llm-executor | coupling_exposed | 411 | 0.547 | 0.603 | 0.029 | 0.703 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor | determinate | 1700 | 0.933 | 0.923 | 0.044 | 0.954 | 0.001 |
| qwen4-35b-a3b | B5-llm-executor | in_episode_onset | 233 | 0.833 | 0.774 | 0.043 | 0.867 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor | task=all | 660 | 0.585 | 0.618 | 0.032 | 0.698 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor | task=convention | 1380 | 0.857 | 0.853 | 0.066 | 0.881 | 0.001 |
| qwen4-35b-a3b | B5-llm-executor | task=requested | 720 | 0.854 | 0.854 | 0.135 | 0.863 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor | timepoint_dependent | 542 | 0.537 | 0.600 | 0.024 | 0.653 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor-H | ALL | 2760 | 0.792 | 0.790 | 0.075 | 0.834 | 0.001 |
| qwen4-35b-a3b | B5-llm-executor-H | coupling_exposed | 411 | 0.547 | 0.602 | 0.029 | 0.706 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor-H | determinate | 1700 | 0.933 | 0.923 | 0.044 | 0.954 | 0.001 |
| qwen4-35b-a3b | B5-llm-executor-H | in_episode_onset | 233 | 0.833 | 0.774 | 0.043 | 0.867 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor-H | task=all | 660 | 0.585 | 0.618 | 0.032 | 0.700 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor-H | task=convention | 1380 | 0.858 | 0.854 | 0.064 | 0.884 | 0.001 |
| qwen4-35b-a3b | B5-llm-executor-H | task=requested | 720 | 0.854 | 0.854 | 0.135 | 0.863 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor-H | timepoint_dependent | 542 | 0.537 | 0.600 | 0.024 | 0.655 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR | ALL | 2760 | 0.795 | 0.789 | 0.045 | 0.904 | 0.013 |
| qwen4-35b-a3b-none | ANCHOR | coupling_exposed | 411 | 0.723 | 0.762 | 0.005 | 0.825 | 0.005 |
| qwen4-35b-a3b-none | ANCHOR | determinate | 1700 | 0.809 | 0.806 | 0.039 | 0.945 | 0.015 |
| qwen4-35b-a3b-none | ANCHOR | in_episode_onset | 233 | 0.258 | 0.213 | 0.004 | 0.991 | 0.004 |
| qwen4-35b-a3b-none | ANCHOR | task=all | 660 | 0.782 | 0.800 | 0.005 | 0.886 | 0.005 |
| qwen4-35b-a3b-none | ANCHOR | task=convention | 1380 | 0.828 | 0.825 | 0.062 | 0.903 | 0.011 |
| qwen4-35b-a3b-none | ANCHOR | task=requested | 720 | 0.744 | 0.744 | 0.051 | 0.921 | 0.026 |
| qwen4-35b-a3b-none | ANCHOR | timepoint_dependent | 542 | 0.771 | 0.809 | 0.006 | 0.863 | 0.004 |
| qwen4-35b-a3b-none | ANCHOR-H | ALL | 2760 | 0.825 | 0.821 | 0.021 | 0.942 | 0.013 |
| qwen4-35b-a3b-none | ANCHOR-H | coupling_exposed | 411 | 0.723 | 0.762 | 0.005 | 0.844 | 0.005 |
| qwen4-35b-a3b-none | ANCHOR-H | determinate | 1700 | 0.808 | 0.806 | 0.032 | 0.951 | 0.015 |
| qwen4-35b-a3b-none | ANCHOR-H | in_episode_onset | 233 | 0.258 | 0.213 | 0.004 | 0.991 | 0.004 |
| qwen4-35b-a3b-none | ANCHOR-H | task=all | 660 | 0.783 | 0.801 | 0.005 | 0.900 | 0.005 |
| qwen4-35b-a3b-none | ANCHOR-H | task=convention | 1380 | 0.888 | 0.882 | 0.018 | 0.968 | 0.011 |
| qwen4-35b-a3b-none | ANCHOR-H | task=requested | 720 | 0.744 | 0.744 | 0.042 | 0.931 | 0.026 |
| qwen4-35b-a3b-none | ANCHOR-H | timepoint_dependent | 542 | 0.773 | 0.811 | 0.006 | 0.880 | 0.004 |
| qwen4-35b-a3b-none | ANCHOR@ever | ALL | 2760 | 0.799 | 0.793 | 0.045 | 0.904 | 0.013 |
| qwen4-35b-a3b-none | ANCHOR@ever | coupling_exposed | 411 | 0.725 | 0.764 | 0.005 | 0.825 | 0.005 |
| qwen4-35b-a3b-none | ANCHOR@ever | determinate | 1700 | 0.811 | 0.809 | 0.038 | 0.945 | 0.015 |
| qwen4-35b-a3b-none | ANCHOR@ever | in_episode_onset | 233 | 0.300 | 0.276 | 0.000 | 0.996 | 0.004 |
| qwen4-35b-a3b-none | ANCHOR@ever | task=all | 660 | 0.794 | 0.811 | 0.005 | 0.886 | 0.005 |
| qwen4-35b-a3b-none | ANCHOR@ever | task=convention | 1380 | 0.828 | 0.825 | 0.062 | 0.903 | 0.011 |
| qwen4-35b-a3b-none | ANCHOR@ever | task=requested | 720 | 0.747 | 0.747 | 0.050 | 0.922 | 0.026 |
| qwen4-35b-a3b-none | ANCHOR@ever | timepoint_dependent | 542 | 0.773 | 0.811 | 0.006 | 0.863 | 0.004 |
| qwen4-35b-a3b-none | ANCHOR@normal | ALL | 2760 | 0.858 | 0.853 | 0.038 | 0.922 | 0.013 |
| qwen4-35b-a3b-none | ANCHOR@normal | coupling_exposed | 411 | 0.774 | 0.821 | 0.007 | 0.818 | 0.005 |
| qwen4-35b-a3b-none | ANCHOR@normal | determinate | 1700 | 0.854 | 0.846 | 0.052 | 0.934 | 0.015 |
| qwen4-35b-a3b-none | ANCHOR@normal | in_episode_onset | 233 | 0.258 | 0.213 | 0.004 | 0.991 | 0.004 |
| qwen4-35b-a3b-none | ANCHOR@normal | task=all | 660 | 0.821 | 0.836 | 0.006 | 0.879 | 0.005 |
| qwen4-35b-a3b-none | ANCHOR@normal | task=convention | 1380 | 0.910 | 0.904 | 0.043 | 0.946 | 0.011 |
| qwen4-35b-a3b-none | ANCHOR@normal | task=requested | 720 | 0.793 | 0.793 | 0.058 | 0.915 | 0.026 |
| qwen4-35b-a3b-none | ANCHOR@normal | timepoint_dependent | 542 | 0.803 | 0.840 | 0.004 | 0.858 | 0.004 |
| qwen4-35b-a3b-none | B0-direct | ALL | 2760 | 0.679 | 0.677 | 0.189 | 0.704 | 0.000 |
| qwen4-35b-a3b-none | B0-direct | coupling_exposed | 411 | 0.504 | 0.563 | 0.046 | 0.608 | 0.000 |
| qwen4-35b-a3b-none | B0-direct | determinate | 1700 | 0.800 | 0.793 | 0.183 | 0.811 | 0.000 |
| qwen4-35b-a3b-none | B0-direct | in_episode_onset | 233 | 0.807 | 0.756 | 0.137 | 0.807 | 0.000 |
| qwen4-35b-a3b-none | B0-direct | task=all | 660 | 0.562 | 0.594 | 0.056 | 0.630 | 0.000 |
| qwen4-35b-a3b-none | B0-direct | task=convention | 1380 | 0.715 | 0.713 | 0.217 | 0.725 | 0.000 |
| qwen4-35b-a3b-none | B0-direct | task=requested | 720 | 0.718 | 0.718 | 0.260 | 0.732 | 0.000 |
| qwen4-35b-a3b-none | B0-direct | timepoint_dependent | 542 | 0.506 | 0.574 | 0.055 | 0.572 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-bounds | ALL | 2100 | 0.770 | 0.765 | 0.123 | 0.837 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-bounds | determinate | 1625 | 0.849 | 0.843 | 0.067 | 0.927 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-bounds | in_episode_onset | 159 | 0.906 | 0.858 | 0.075 | 0.918 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-bounds | task=convention | 1380 | 0.773 | 0.767 | 0.118 | 0.826 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-bounds | task=requested | 720 | 0.765 | 0.765 | 0.133 | 0.857 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal | ALL | 2100 | 0.700 | 0.692 | 0.300 | 0.700 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal | determinate | 1625 | 0.905 | 0.895 | 0.095 | 0.905 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal | in_episode_onset | 159 | 0.918 | 0.877 | 0.082 | 0.918 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal | task=convention | 1380 | 0.638 | 0.625 | 0.362 | 0.638 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal | task=requested | 720 | 0.821 | 0.821 | 0.179 | 0.821 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal@normal | ALL | 2100 | 0.853 | 0.845 | 0.147 | 0.853 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal@normal | determinate | 1625 | 0.905 | 0.895 | 0.095 | 0.905 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal@normal | in_episode_onset | 159 | 0.918 | 0.877 | 0.082 | 0.918 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal@normal | task=convention | 1380 | 0.870 | 0.860 | 0.130 | 0.870 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal@normal | task=requested | 720 | 0.821 | 0.821 | 0.179 | 0.821 | 0.000 |
| qwen4-35b-a3b-none | B2-marginal | ALL | 2760 | 0.687 | 0.684 | 0.045 | 0.916 | 0.013 |
| qwen4-35b-a3b-none | B2-marginal | coupling_exposed | 411 | 0.000 | 0.000 | 0.000 | 0.905 | 0.005 |
| qwen4-35b-a3b-none | B2-marginal | determinate | 1700 | 0.792 | 0.790 | 0.039 | 0.945 | 0.015 |
| qwen4-35b-a3b-none | B2-marginal | in_episode_onset | 233 | 0.240 | 0.184 | 0.004 | 0.991 | 0.004 |
| qwen4-35b-a3b-none | B2-marginal | task=all | 660 | 0.332 | 0.388 | 0.002 | 0.938 | 0.005 |
| qwen4-35b-a3b-none | B2-marginal | task=convention | 1380 | 0.828 | 0.825 | 0.062 | 0.903 | 0.011 |
| qwen4-35b-a3b-none | B2-marginal | task=requested | 720 | 0.744 | 0.744 | 0.051 | 0.921 | 0.026 |
| qwen4-35b-a3b-none | B2-marginal | timepoint_dependent | 542 | 0.314 | 0.405 | 0.002 | 0.926 | 0.004 |
| qwen4-35b-a3b-none | B2-marginal-H | ALL | 2760 | 0.717 | 0.715 | 0.020 | 0.954 | 0.013 |
| qwen4-35b-a3b-none | B2-marginal-H | coupling_exposed | 411 | 0.000 | 0.000 | 0.000 | 0.922 | 0.005 |
| qwen4-35b-a3b-none | B2-marginal-H | determinate | 1700 | 0.792 | 0.789 | 0.032 | 0.951 | 0.015 |
| qwen4-35b-a3b-none | B2-marginal-H | in_episode_onset | 233 | 0.240 | 0.184 | 0.004 | 0.991 | 0.004 |
| qwen4-35b-a3b-none | B2-marginal-H | task=all | 660 | 0.332 | 0.388 | 0.002 | 0.948 | 0.005 |
| qwen4-35b-a3b-none | B2-marginal-H | task=convention | 1380 | 0.888 | 0.882 | 0.018 | 0.968 | 0.011 |
| qwen4-35b-a3b-none | B2-marginal-H | task=requested | 720 | 0.744 | 0.744 | 0.042 | 0.931 | 0.026 |
| qwen4-35b-a3b-none | B2-marginal-H | timepoint_dependent | 542 | 0.314 | 0.405 | 0.002 | 0.939 | 0.004 |
| qwen4-35b-a3b-none | B3-first-bounds | ALL | 2760 | 0.505 | 0.506 | 0.437 | 0.527 | 0.013 |
| qwen4-35b-a3b-none | B3-first-bounds | coupling_exposed | 411 | 0.063 | 0.073 | 0.915 | 0.066 | 0.005 |
| qwen4-35b-a3b-none | B3-first-bounds | determinate | 1700 | 0.676 | 0.666 | 0.272 | 0.706 | 0.015 |
| qwen4-35b-a3b-none | B3-first-bounds | in_episode_onset | 233 | 0.369 | 0.335 | 0.627 | 0.369 | 0.004 |
| qwen4-35b-a3b-none | B3-first-bounds | task=all | 660 | 0.094 | 0.125 | 0.886 | 0.098 | 0.005 |
| qwen4-35b-a3b-none | B3-first-bounds | task=convention | 1380 | 0.684 | 0.681 | 0.240 | 0.713 | 0.011 |
| qwen4-35b-a3b-none | B3-first-bounds | task=requested | 720 | 0.540 | 0.540 | 0.404 | 0.562 | 0.026 |
| qwen4-35b-a3b-none | B3-first-bounds | timepoint_dependent | 542 | 0.000 | 0.000 | 0.989 | 0.000 | 0.004 |
| qwen4-35b-a3b-none | B4-abstain | ALL | 2760 | 0.572 | 0.572 | 0.158 | 0.608 | 0.217 |
| qwen4-35b-a3b-none | B4-abstain | coupling_exposed | 411 | 0.000 | 0.000 | 0.010 | 0.000 | 0.990 |
| qwen4-35b-a3b-none | B4-abstain | determinate | 1700 | 0.784 | 0.772 | 0.125 | 0.836 | 0.035 |
| qwen4-35b-a3b-none | B4-abstain | in_episode_onset | 233 | 0.386 | 0.361 | 0.464 | 0.386 | 0.150 |
| qwen4-35b-a3b-none | B4-abstain | task=all | 660 | 0.055 | 0.089 | 0.086 | 0.058 | 0.855 |
| qwen4-35b-a3b-none | B4-abstain | task=convention | 1380 | 0.751 | 0.745 | 0.164 | 0.791 | 0.011 |
| qwen4-35b-a3b-none | B4-abstain | task=requested | 720 | 0.704 | 0.704 | 0.210 | 0.761 | 0.026 |
| qwen4-35b-a3b-none | B4-abstain | timepoint_dependent | 542 | 0.000 | 0.000 | 0.098 | 0.000 | 0.900 |
| qwen4-35b-a3b-none | B5-llm-executor | ALL | 2760 | 0.646 | 0.645 | 0.161 | 0.713 | 0.013 |
| qwen4-35b-a3b-none | B5-llm-executor | coupling_exposed | 411 | 0.421 | 0.472 | 0.058 | 0.545 | 0.005 |
| qwen4-35b-a3b-none | B5-llm-executor | determinate | 1700 | 0.772 | 0.764 | 0.137 | 0.844 | 0.015 |
| qwen4-35b-a3b-none | B5-llm-executor | in_episode_onset | 233 | 0.738 | 0.645 | 0.082 | 0.803 | 0.004 |
| qwen4-35b-a3b-none | B5-llm-executor | task=all | 660 | 0.473 | 0.510 | 0.064 | 0.573 | 0.005 |
| qwen4-35b-a3b-none | B5-llm-executor | task=convention | 1380 | 0.717 | 0.715 | 0.174 | 0.765 | 0.011 |
| qwen4-35b-a3b-none | B5-llm-executor | task=requested | 720 | 0.669 | 0.669 | 0.225 | 0.743 | 0.026 |
| qwen4-35b-a3b-none | B5-llm-executor | timepoint_dependent | 542 | 0.426 | 0.493 | 0.057 | 0.509 | 0.004 |
| qwen4-35b-a3b-none | B5-llm-executor-H | ALL | 2760 | 0.674 | 0.674 | 0.139 | 0.741 | 0.013 |
| qwen4-35b-a3b-none | B5-llm-executor-H | coupling_exposed | 411 | 0.421 | 0.472 | 0.058 | 0.545 | 0.005 |
| qwen4-35b-a3b-none | B5-llm-executor-H | determinate | 1700 | 0.771 | 0.764 | 0.137 | 0.844 | 0.015 |
| qwen4-35b-a3b-none | B5-llm-executor-H | in_episode_onset | 233 | 0.738 | 0.645 | 0.082 | 0.803 | 0.004 |
| qwen4-35b-a3b-none | B5-llm-executor-H | task=all | 660 | 0.473 | 0.510 | 0.062 | 0.573 | 0.005 |
| qwen4-35b-a3b-none | B5-llm-executor-H | task=convention | 1380 | 0.772 | 0.768 | 0.131 | 0.821 | 0.011 |
| qwen4-35b-a3b-none | B5-llm-executor-H | task=requested | 720 | 0.669 | 0.669 | 0.225 | 0.743 | 0.026 |
| qwen4-35b-a3b-none | B5-llm-executor-H | timepoint_dependent | 542 | 0.426 | 0.493 | 0.055 | 0.509 | 0.004 |

## Extraction quality (ANCHOR rows)

| model | recall | precision | identity | episode | timing | event timing | attribution strict | attribution semantic | joint semantic | requested ok | truncated | output tokens |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.953 | 1.000 | 1.000 | 0.976 | 0.909 | 0.716 | 0.853 | 0.935 | 0.536 | 0.876 | 0.000 | 776 |
| gpt-oss-120b | 0.945 | 0.997 | 1.000 | 0.961 | 0.714 | 0.749 | 0.748 | 0.796 | 0.333 | 0.795 | 0.000 | 1620 |
| muse-glimmer-1.5-30b | 0.995 | 1.000 | 1.000 | 0.976 | 0.919 | 0.763 | 0.850 | 0.933 | 0.758 | 0.891 | 0.000 | 795 |
| qwen4-35b-a3b | 0.996 | 0.999 | 0.999 | 0.976 | 0.946 | 0.816 | 0.910 | 0.956 | 0.821 | 0.898 | 0.001 | 1157 |
| qwen4-35b-a3b-none | 0.945 | 0.992 | 0.997 | 0.976 | 0.899 | 0.733 | 0.831 | 0.910 | 0.620 | 0.871 | 0.000 | 661 |

# Descriptive: selected stress set, repeat 0

## Primary and pre-specified secondary hypotheses (v2.2.1 definitions, v2.3 A23 inference)

## H1a: false_det, ANCHOR vs B0-direct

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.046 | [-0.081, -0.017] | bootstrap | 0.0078 | 0.0078 | 780 | 100 | 13 | -0.060 [-0.136, 0.010] | supported |
| gpt-oss-120b | -0.062 | [-0.096, -0.032] | bootstrap | 0.0001 | 0.0005 | 780 | 100 | 19 | -0.170 [-0.257, -0.091] | supported |
| muse-glimmer-1.5-30b | -0.047 | [-0.080, -0.019] | bootstrap | 0.0020 | 0.0039 | 780 | 100 | 10 | -0.100 [-0.174, -0.042] | supported |
| qwen4-35b-a3b | -0.062 | [-0.095, -0.032] | bootstrap | 0.0002 | 0.0006 | 780 | 100 | 33 | -0.210 [-0.311, -0.107] | supported |
| qwen4-35b-a3b-none | -0.151 | [-0.192, -0.114] | bootstrap | 0.0001 | 0.0005 | 780 | 100 | 59 | -0.530 [-0.623, -0.420] | supported |

## H1b: false_det, ANCHOR vs B0-direct, timepoint_dependent

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.000 | [-0.038, 0.038] | newcombe-rho1 | 1.0000 | 1.0000 | 191 | 100 | 0 | 0.000 [-0.037, 0.037] | not supported (0 discordant families) |
| gpt-oss-120b | 0.000 | [-0.038, 0.038] | newcombe-rho1 | 1.0000 | 1.0000 | 191 | 100 | 0 | 0.000 [-0.037, 0.037] | not supported (0 discordant families) |
| muse-glimmer-1.5-30b | 0.000 | [-0.038, 0.038] | newcombe-rho1 | 1.0000 | 1.0000 | 191 | 100 | 0 | 0.000 [-0.037, 0.037] | not supported (0 discordant families) |
| qwen4-35b-a3b | 0.000 | [-0.038, 0.038] | newcombe-rho1 | 1.0000 | 1.0000 | 191 | 100 | 0 | 0.000 [-0.037, 0.037] | not supported (0 discordant families) |
| qwen4-35b-a3b-none | -0.010 | [-0.056, 0.028] | newcombe-rho1 | 0.5000 | 1.0000 | 191 | 100 | 2 | -0.020 [-0.070, 0.020] | not supported (2 discordant families) |

## H2: exact, ANCHOR vs B2-marginal, coupling_exposed

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.888 | [0.819, 0.944] | bootstrap | 0.0001 | 0.0005 | 178 | 100 |  |  | supported |
| gpt-oss-120b | 0.888 | [0.831, 0.938] | bootstrap | 0.0001 | 0.0005 | 178 | 100 |  |  | supported |
| muse-glimmer-1.5-30b | 0.989 | [0.971, 1.000] | bootstrap | 0.0001 | 0.0005 | 178 | 100 |  |  | supported |
| qwen4-35b-a3b | 0.916 | [0.865, 0.960] | bootstrap | 0.0001 | 0.0005 | 178 | 100 |  |  | supported |
| qwen4-35b-a3b-none | 0.815 | [0.734, 0.885] | bootstrap | 0.0001 | 0.0005 | 178 | 100 |  |  | supported |

## H2b: exact, ANCHOR vs B0-direct, timepoint_dependent

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.168 | [0.063, 0.262] | bootstrap | 0.0018 | 0.0018 | 191 | 100 |  |  | supported |
| gpt-oss-120b | 0.178 | [0.082, 0.277] | bootstrap | 0.0008 | 0.0016 | 191 | 100 |  |  | supported |
| muse-glimmer-1.5-30b | 0.178 | [0.112, 0.245] | bootstrap | 0.0001 | 0.0005 | 191 | 100 |  |  | supported |
| qwen4-35b-a3b | 0.262 | [0.181, 0.344] | bootstrap | 0.0001 | 0.0005 | 191 | 100 |  |  | supported |
| qwen4-35b-a3b-none | 0.209 | [0.117, 0.297] | bootstrap | 0.0002 | 0.0006 | 191 | 100 |  |  | supported |

## H3: exact, ANCHOR@normal vs B1-LLM-normal@normal, determinate

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.009 | [-0.066, 0.043] | bootstrap | 0.8147 | n/a | 445 | 93 |  |  | not shown |
| gpt-oss-120b | 0.020 | [-0.033, 0.072] | bootstrap | 0.5125 | n/a | 445 | 93 |  |  | not shown |
| muse-glimmer-1.5-30b | 0.016 | [-0.011, 0.039] | bootstrap | 0.3245 | n/a | 445 | 93 |  |  | non-inferior |
| qwen4-35b-a3b | 0.004 | [-0.031, 0.041] | bootstrap | 0.9087 | n/a | 445 | 93 |  |  | not shown |
| qwen4-35b-a3b-none | -0.020 | [-0.075, 0.034] | bootstrap | 0.5337 | n/a | 445 | 93 |  |  | not shown |

## H5-exact: exact, ANCHOR vs B5-llm-executor

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.154 | [0.089, 0.218] | bootstrap | 0.0001 | 0.0005 | 780 | 100 |  |  | supported |
| gpt-oss-120b | 0.062 | [0.026, 0.096] | bootstrap | 0.0009 | 0.0016 | 780 | 100 |  |  | supported |
| muse-glimmer-1.5-30b | 0.083 | [0.035, 0.138] | bootstrap | 0.0008 | 0.0016 | 780 | 100 |  |  | supported |
| qwen4-35b-a3b | 0.155 | [0.107, 0.206] | bootstrap | 0.0001 | 0.0005 | 780 | 100 |  |  | supported |
| qwen4-35b-a3b-none | 0.192 | [0.127, 0.248] | bootstrap | 0.0001 | 0.0005 | 780 | 100 |  |  | supported |

## H5-falsedet: false_det, ANCHOR vs B5-llm-executor

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.059 | [-0.096, -0.028] | bootstrap | 0.0006 | 0.0012 | 780 | 100 | 21 | -0.150 [-0.240, -0.064] | supported |
| gpt-oss-120b | -0.024 | [-0.037, -0.014] | bootstrap | 0.0000 | 0.0002 | 780 | 100 | 16 | -0.160 [-0.244, -0.093] | supported |
| muse-glimmer-1.5-30b | -0.045 | [-0.077, -0.019] | bootstrap | 0.0156 | 0.0156 | 780 | 100 | 7 | -0.070 [-0.137, -0.019] | supported |
| qwen4-35b-a3b | -0.058 | [-0.087, -0.031] | bootstrap | 0.0001 | 0.0004 | 780 | 100 | 22 | -0.170 [-0.254, -0.092] | supported |
| qwen4-35b-a3b-none | -0.126 | [-0.163, -0.089] | bootstrap | 0.0001 | 0.0004 | 780 | 100 | 49 | -0.420 [-0.519, -0.310] | supported |

## T1: ANCHOR false-determinate rate vs the 0.03 research benchmark target (not a safety claim)

Case-weighted estimand (primary): Clopper-Pearson on the rho = 1 effective sample size (Kish effective number of families). Family-level estimand: families with >= 1 false-determinate case, exact Clopper-Pearson. Kish-ICC interval: secondary, reported only (non-monotone).

| model | events / cases | families | case-weighted rate [95% CI] | within target | families with event | family-level rate [95% CI] | ICC (ANOVA) | Kish-ICC 95% CI |
|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 4.0 / 780 | 100 | 0.005 [0.000, 0.046] | no | 4 | 0.040 [0.011, 0.099] | 0.013 | [0.001, 0.014] |
| gpt-oss-120b | 1.0 / 780 | 100 | 0.001 [0.000, 0.039] | no | 1 | 0.010 [0.000, 0.054] | 0.017 | [0.000, 0.008] |
| muse-glimmer-1.5-30b | 0.0 / 780 | 100 | 0.000 [0.000, 0.036] | no | 0 | 0.000 [0.000, 0.036] | n/a | [0.000, 0.036] |
| qwen4-35b-a3b | 11.0 / 780 | 100 | 0.014 [0.001, 0.061] | no | 8 | 0.080 [0.035, 0.152] | 0.092 | [0.006, 0.029] |
| qwen4-35b-a3b-none | 9.0 / 780 | 100 | 0.012 [0.000, 0.057] | no | 6 | 0.060 [0.022, 0.126] | 0.116 | [0.004, 0.027] |

# Secondary analysis: hardened variant ANCHOR-H (v2.3 A24/A25; developed after Pilot 2; separate Holm families; never replaces a primary result)

## S1a: false_det, ANCHOR-H vs B0-direct

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.051 | [-0.085, -0.022] | bootstrap | 0.0020 | 0.0039 | 780 | 100 | 10 | -0.100 [-0.174, -0.042] | supported |
| gpt-oss-120b | -0.063 | [-0.097, -0.033] | bootstrap | 0.0001 | 0.0005 | 780 | 100 | 18 | -0.180 [-0.267, -0.107] | supported |
| muse-glimmer-1.5-30b | -0.047 | [-0.080, -0.019] | bootstrap | 0.0020 | 0.0039 | 780 | 100 | 10 | -0.100 [-0.174, -0.042] | supported |
| qwen4-35b-a3b | -0.074 | [-0.105, -0.047] | bootstrap | 0.0001 | 0.0005 | 780 | 100 | 29 | -0.280 [-0.374, -0.195] | supported |
| qwen4-35b-a3b-none | -0.159 | [-0.199, -0.123] | bootstrap | 0.0001 | 0.0005 | 780 | 100 | 58 | -0.570 [-0.661, -0.465] | supported |

## S1b: false_det, ANCHOR-H vs B0-direct, timepoint_dependent

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.000 | [-0.038, 0.038] | newcombe-rho1 | 1.0000 | 1.0000 | 191 | 100 | 0 | 0.000 [-0.037, 0.037] | not supported (0 discordant families) |
| gpt-oss-120b | 0.000 | [-0.038, 0.038] | newcombe-rho1 | 1.0000 | 1.0000 | 191 | 100 | 0 | 0.000 [-0.037, 0.037] | not supported (0 discordant families) |
| muse-glimmer-1.5-30b | 0.000 | [-0.038, 0.038] | newcombe-rho1 | 1.0000 | 1.0000 | 191 | 100 | 0 | 0.000 [-0.037, 0.037] | not supported (0 discordant families) |
| qwen4-35b-a3b | 0.000 | [-0.038, 0.038] | newcombe-rho1 | 1.0000 | 1.0000 | 191 | 100 | 0 | 0.000 [-0.037, 0.037] | not supported (0 discordant families) |
| qwen4-35b-a3b-none | -0.010 | [-0.056, 0.028] | newcombe-rho1 | 0.5000 | 1.0000 | 191 | 100 | 2 | -0.020 [-0.070, 0.020] | not supported (2 discordant families) |

## S2: exact, ANCHOR-H vs B2-marginal-H, coupling_exposed

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.888 | [0.819, 0.944] | bootstrap | 0.0001 | 0.0005 | 178 | 100 |  |  | supported |
| gpt-oss-120b | 0.888 | [0.831, 0.938] | bootstrap | 0.0001 | 0.0005 | 178 | 100 |  |  | supported |
| muse-glimmer-1.5-30b | 0.989 | [0.971, 1.000] | bootstrap | 0.0001 | 0.0005 | 178 | 100 |  |  | supported |
| qwen4-35b-a3b | 0.916 | [0.865, 0.960] | bootstrap | 0.0001 | 0.0005 | 178 | 100 |  |  | supported |
| qwen4-35b-a3b-none | 0.815 | [0.734, 0.885] | bootstrap | 0.0001 | 0.0005 | 178 | 100 |  |  | supported |

## S2b: exact, ANCHOR-H vs B0-direct, timepoint_dependent

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.168 | [0.063, 0.262] | bootstrap | 0.0018 | 0.0018 | 191 | 100 |  |  | supported |
| gpt-oss-120b | 0.178 | [0.082, 0.277] | bootstrap | 0.0008 | 0.0016 | 191 | 100 |  |  | supported |
| muse-glimmer-1.5-30b | 0.178 | [0.112, 0.245] | bootstrap | 0.0001 | 0.0005 | 191 | 100 |  |  | supported |
| qwen4-35b-a3b | 0.262 | [0.181, 0.344] | bootstrap | 0.0001 | 0.0005 | 191 | 100 |  |  | supported |
| qwen4-35b-a3b-none | 0.209 | [0.117, 0.297] | bootstrap | 0.0002 | 0.0006 | 191 | 100 |  |  | supported |

## S5-exact: exact, ANCHOR-H vs B5-llm-executor-H

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.154 | [0.089, 0.218] | bootstrap | 0.0001 | 0.0005 | 780 | 100 |  |  | supported |
| gpt-oss-120b | 0.062 | [0.026, 0.096] | bootstrap | 0.0009 | 0.0016 | 780 | 100 |  |  | supported |
| muse-glimmer-1.5-30b | 0.083 | [0.035, 0.138] | bootstrap | 0.0008 | 0.0016 | 780 | 100 |  |  | supported |
| qwen4-35b-a3b | 0.155 | [0.107, 0.206] | bootstrap | 0.0001 | 0.0005 | 780 | 100 |  |  | supported |
| qwen4-35b-a3b-none | 0.192 | [0.127, 0.248] | bootstrap | 0.0001 | 0.0005 | 780 | 100 |  |  | supported |

## S5-falsedet: false_det, ANCHOR-H vs B5-llm-executor-H

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.064 | [-0.100, -0.034] | bootstrap | 0.0001 | 0.0005 | 780 | 100 | 19 | -0.190 [-0.278, -0.115] | supported |
| gpt-oss-120b | -0.026 | [-0.038, -0.014] | bootstrap | 0.0001 | 0.0005 | 780 | 100 | 17 | -0.170 [-0.255, -0.099] | supported |
| muse-glimmer-1.5-30b | -0.045 | [-0.077, -0.019] | bootstrap | 0.0156 | 0.0156 | 780 | 100 | 7 | -0.070 [-0.137, -0.019] | supported |
| qwen4-35b-a3b | -0.069 | [-0.101, -0.041] | bootstrap | 0.0001 | 0.0005 | 780 | 100 | 24 | -0.230 [-0.321, -0.152] | supported |
| qwen4-35b-a3b-none | -0.132 | [-0.169, -0.097] | bootstrap | 0.0001 | 0.0005 | 780 | 100 | 48 | -0.460 [-0.556, -0.359] | supported |

## S0-exact: exact, ANCHOR-H vs ANCHOR

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.000 | [0.000, 0.000] | bootstrap | 1.0000 | 1.0000 | 780 | 100 |  |  | descriptive |
| gpt-oss-120b | 0.000 | [0.000, 0.000] | bootstrap | 1.0000 | 1.0000 | 780 | 100 |  |  | descriptive |
| muse-glimmer-1.5-30b | 0.000 | [0.000, 0.000] | bootstrap | 1.0000 | 1.0000 | 780 | 100 |  |  | descriptive |
| qwen4-35b-a3b | 0.000 | [0.000, 0.000] | bootstrap | 1.0000 | 1.0000 | 780 | 100 |  |  | descriptive |
| qwen4-35b-a3b-none | 0.003 | [0.000, 0.006] | bootstrap | 0.5050 | 1.0000 | 780 | 100 |  |  | descriptive |

## S0-falsedet: false_det, ANCHOR-H vs ANCHOR

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.005 | [-0.046, 0.032] | newcombe-rho1 | 0.1250 | 0.3750 | 780 | 100 | 4 | -0.040 [-0.098, 0.004] | descriptive |
| gpt-oss-120b | -0.001 | [-0.040, 0.036] | newcombe-rho1 | 1.0000 | 1.0000 | 780 | 100 | 1 | -0.010 [-0.054, 0.028] | descriptive |
| muse-glimmer-1.5-30b | 0.000 | [-0.037, 0.037] | newcombe-rho1 | 1.0000 | 1.0000 | 780 | 100 | 0 | 0.000 [-0.037, 0.037] | descriptive |
| qwen4-35b-a3b | -0.013 | [-0.024, -0.004] | bootstrap | 0.0156 | 0.0781 | 780 | 100 | 7 | -0.070 [-0.138, -0.022] | descriptive |
| qwen4-35b-a3b-none | -0.008 | [-0.015, -0.001] | bootstrap | 0.0625 | 0.2500 | 780 | 100 | 5 | -0.040 [-0.098, 0.001] | descriptive |

## T1-H: ANCHOR-H false-determinate rate vs the 0.03 research benchmark target (not a safety claim)

Case-weighted estimand (primary): Clopper-Pearson on the rho = 1 effective sample size (Kish effective number of families). Family-level estimand: families with >= 1 false-determinate case, exact Clopper-Pearson. Kish-ICC interval: secondary, reported only (non-monotone).

| model | events / cases | families | case-weighted rate [95% CI] | within target | families with event | family-level rate [95% CI] | ICC (ANOVA) | Kish-ICC 95% CI |
|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.0 / 780 | 100 | 0.000 [0.000, 0.036] | no | 0 | 0.000 [0.000, 0.036] | n/a | [0.000, 0.036] |
| gpt-oss-120b | 0.0 / 780 | 100 | 0.000 [0.000, 0.036] | no | 0 | 0.000 [0.000, 0.036] | n/a | [0.000, 0.036] |
| muse-glimmer-1.5-30b | 0.0 / 780 | 100 | 0.000 [0.000, 0.036] | no | 0 | 0.000 [0.000, 0.036] | n/a | [0.000, 0.036] |
| qwen4-35b-a3b | 1.0 / 780 | 100 | 0.001 [0.000, 0.039] | no | 1 | 0.010 [0.000, 0.054] | -0.004 | [0.000, 0.007] |
| qwen4-35b-a3b-none | 3.0 / 780 | 100 | 0.004 [0.000, 0.044] | no | 2 | 0.020 [0.002, 0.070] | 0.125 | [0.000, 0.016] |

# Sensitivity (A26): primary hypotheses excluding in-episode-onset cases (gold dates a newly diagnosed condition at its diagnosis; ANCHOR does not assume diagnosis time = onset). Descriptive; no Holm claim.

## sens-H1a: false_det, ANCHOR vs B0-direct

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.046 | [-0.082, -0.016] | bootstrap | 0.0103 | 0.0103 | 715 | 100 | 13 | -0.060 [-0.136, 0.010] | supported |
| gpt-oss-120b | -0.057 | [-0.094, -0.027] | bootstrap | 0.0004 | 0.0016 | 715 | 100 | 17 | -0.150 [-0.235, -0.075] | supported |
| muse-glimmer-1.5-30b | -0.048 | [-0.082, -0.018] | bootstrap | 0.0020 | 0.0039 | 715 | 100 | 10 | -0.100 [-0.174, -0.042] | supported |
| qwen4-35b-a3b | -0.057 | [-0.090, -0.027] | bootstrap | 0.0006 | 0.0018 | 715 | 100 | 29 | -0.170 [-0.268, -0.072] | supported |
| qwen4-35b-a3b-none | -0.152 | [-0.196, -0.113] | bootstrap | 0.0001 | 0.0005 | 715 | 100 | 57 | -0.510 [-0.604, -0.400] | supported |

## sens-H2: exact, ANCHOR vs B2-marginal, coupling_exposed

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 1.000 | [1.000, 1.000] | bootstrap | 0.0001 | 0.0005 | 158 | 87 |  |  | supported |
| gpt-oss-120b | 0.962 | [0.924, 0.993] | bootstrap | 0.0001 | 0.0005 | 158 | 87 |  |  | supported |
| muse-glimmer-1.5-30b | 1.000 | [1.000, 1.000] | bootstrap | 0.0001 | 0.0005 | 158 | 87 |  |  | supported |
| qwen4-35b-a3b | 0.949 | [0.904, 0.987] | bootstrap | 0.0001 | 0.0005 | 158 | 87 |  |  | supported |
| qwen4-35b-a3b-none | 0.918 | [0.858, 0.974] | bootstrap | 0.0001 | 0.0005 | 158 | 87 |  |  | supported |

## sens-H5-exact: exact, ANCHOR vs B5-llm-executor

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 0.229 | [0.179, 0.283] | bootstrap | 0.0001 | 0.0005 | 715 | 100 |  |  | supported |
| gpt-oss-120b | 0.098 | [0.069, 0.127] | bootstrap | 0.0001 | 0.0005 | 715 | 100 |  |  | supported |
| muse-glimmer-1.5-30b | 0.092 | [0.044, 0.147] | bootstrap | 0.0001 | 0.0005 | 715 | 100 |  |  | supported |
| qwen4-35b-a3b | 0.185 | [0.139, 0.237] | bootstrap | 0.0001 | 0.0005 | 715 | 100 |  |  | supported |
| qwen4-35b-a3b-none | 0.259 | [0.206, 0.309] | bootstrap | 0.0001 | 0.0005 | 715 | 100 |  |  | supported |

## sens-H5-falsedet: false_det, ANCHOR vs B5-llm-executor

| model | diff | 95% CI | interval | p (perm.) | p Holm | cases | families | discordant fam. | family-level diff [95% CI] | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | -0.059 | [-0.097, -0.026] | bootstrap | 0.0009 | 0.0018 | 715 | 100 | 20 | -0.140 [-0.229, -0.056] | supported |
| gpt-oss-120b | -0.025 | [-0.039, -0.014] | bootstrap | 0.0001 | 0.0003 | 715 | 100 | 15 | -0.150 [-0.233, -0.085] | supported |
| muse-glimmer-1.5-30b | -0.045 | [-0.080, -0.014] | bootstrap | 0.0156 | 0.0156 | 715 | 100 | 7 | -0.070 [-0.137, -0.019] | supported |
| qwen4-35b-a3b | -0.057 | [-0.089, -0.030] | bootstrap | 0.0001 | 0.0004 | 715 | 100 | 21 | -0.160 [-0.243, -0.084] | supported |
| qwen4-35b-a3b-none | -0.129 | [-0.167, -0.090] | bootstrap | 0.0001 | 0.0004 | 715 | 100 | 48 | -0.410 [-0.509, -0.301] | supported |

## Matched evidence (A25)

| model | ANCHOR-H cases with E_H != E | B5-H rows | B5-H evidence-verified | B5 evidence-verified |
|---|---|---|---|---|
| gemma-4-31b | 0/780 | 780 | 780/780 | 780/780 |
| gpt-oss-120b | 0/780 | 780 | 780/780 | 780/780 |
| muse-glimmer-1.5-30b | 0/780 | 780 | 780/780 | 780/780 |
| qwen4-35b-a3b | 1/779 | 780 | 779/779 | 779/779 |
| qwen4-35b-a3b-none | 2/778 | 780 | 778/778 | 778/778 |


## All methods (micro / macro over scores; B1 on its applicable subset only)

| model | method | stratum | n | exact micro | exact macro | false-det | sound | invalid/abstain |
|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | ANCHOR | ALL | 780 | 0.912 | 0.913 | 0.005 | 0.995 | 0.000 |
| gemma-4-31b | ANCHOR | coupling_exposed | 178 | 0.888 | 0.882 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR | determinate | 445 | 0.910 | 0.902 | 0.009 | 0.991 | 0.000 |
| gemma-4-31b | ANCHOR | in_episode_onset | 65 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR | task=all | 200 | 0.870 | 0.870 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR | task=convention | 380 | 0.955 | 0.954 | 0.011 | 0.989 | 0.000 |
| gemma-4-31b | ANCHOR | task=requested | 200 | 0.870 | 0.870 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR | timepoint_dependent | 191 | 0.880 | 0.879 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR-H | ALL | 780 | 0.912 | 0.913 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR-H | coupling_exposed | 178 | 0.888 | 0.882 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR-H | determinate | 445 | 0.910 | 0.902 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR-H | in_episode_onset | 65 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR-H | task=all | 200 | 0.870 | 0.870 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR-H | task=convention | 380 | 0.955 | 0.954 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR-H | task=requested | 200 | 0.870 | 0.870 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR-H | timepoint_dependent | 191 | 0.880 | 0.879 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@ever | ALL | 780 | 0.917 | 0.918 | 0.005 | 0.995 | 0.000 |
| gemma-4-31b | ANCHOR@ever | coupling_exposed | 178 | 0.910 | 0.906 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@ever | determinate | 445 | 0.910 | 0.902 | 0.009 | 0.991 | 0.000 |
| gemma-4-31b | ANCHOR@ever | in_episode_onset | 65 | 0.062 | 0.057 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@ever | task=all | 200 | 0.890 | 0.890 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@ever | task=convention | 380 | 0.955 | 0.954 | 0.011 | 0.989 | 0.000 |
| gemma-4-31b | ANCHOR@ever | task=requested | 200 | 0.870 | 0.870 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@ever | timepoint_dependent | 191 | 0.885 | 0.884 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@normal | ALL | 780 | 0.912 | 0.913 | 0.005 | 0.995 | 0.000 |
| gemma-4-31b | ANCHOR@normal | coupling_exposed | 178 | 0.888 | 0.882 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@normal | determinate | 445 | 0.910 | 0.902 | 0.009 | 0.991 | 0.000 |
| gemma-4-31b | ANCHOR@normal | in_episode_onset | 65 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@normal | task=all | 200 | 0.870 | 0.870 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@normal | task=convention | 380 | 0.955 | 0.954 | 0.011 | 0.989 | 0.000 |
| gemma-4-31b | ANCHOR@normal | task=requested | 200 | 0.870 | 0.870 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | ANCHOR@normal | timepoint_dependent | 191 | 0.880 | 0.879 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B0-direct | ALL | 780 | 0.862 | 0.863 | 0.051 | 0.871 | 0.000 |
| gemma-4-31b | B0-direct | coupling_exposed | 178 | 0.719 | 0.719 | 0.000 | 0.736 | 0.000 |
| gemma-4-31b | B0-direct | determinate | 445 | 0.987 | 0.986 | 0.011 | 0.989 | 0.000 |
| gemma-4-31b | B0-direct | in_episode_onset | 65 | 0.862 | 0.869 | 0.046 | 0.862 | 0.000 |
| gemma-4-31b | B0-direct | task=all | 200 | 0.720 | 0.720 | 0.000 | 0.745 | 0.000 |
| gemma-4-31b | B0-direct | task=convention | 380 | 0.908 | 0.911 | 0.061 | 0.913 | 0.000 |
| gemma-4-31b | B0-direct | task=requested | 200 | 0.915 | 0.915 | 0.085 | 0.915 | 0.000 |
| gemma-4-31b | B0-direct | timepoint_dependent | 191 | 0.712 | 0.714 | 0.000 | 0.738 | 0.000 |
| gemma-4-31b | B1-LLM-bounds | ALL | 580 | 0.860 | 0.853 | 0.117 | 0.872 | 0.000 |
| gemma-4-31b | B1-LLM-bounds | determinate | 445 | 0.919 | 0.911 | 0.074 | 0.926 | 0.000 |
| gemma-4-31b | B1-LLM-bounds | in_episode_onset | 39 | 0.923 | 0.929 | 0.077 | 0.923 | 0.000 |
| gemma-4-31b | B1-LLM-bounds | task=convention | 380 | 0.876 | 0.866 | 0.097 | 0.887 | 0.000 |
| gemma-4-31b | B1-LLM-bounds | task=requested | 200 | 0.830 | 0.830 | 0.155 | 0.845 | 0.000 |
| gemma-4-31b | B1-LLM-normal | ALL | 580 | 0.705 | 0.697 | 0.290 | 0.709 | 0.000 |
| gemma-4-31b | B1-LLM-normal | determinate | 445 | 0.919 | 0.911 | 0.074 | 0.924 | 0.000 |
| gemma-4-31b | B1-LLM-normal | in_episode_onset | 39 | 0.923 | 0.929 | 0.077 | 0.923 | 0.000 |
| gemma-4-31b | B1-LLM-normal | task=convention | 380 | 0.639 | 0.628 | 0.361 | 0.639 | 0.000 |
| gemma-4-31b | B1-LLM-normal | task=requested | 200 | 0.830 | 0.830 | 0.155 | 0.840 | 0.000 |
| gemma-4-31b | B1-LLM-normal@normal | ALL | 580 | 0.860 | 0.853 | 0.134 | 0.864 | 0.000 |
| gemma-4-31b | B1-LLM-normal@normal | determinate | 445 | 0.919 | 0.911 | 0.074 | 0.924 | 0.000 |
| gemma-4-31b | B1-LLM-normal@normal | in_episode_onset | 39 | 0.923 | 0.929 | 0.077 | 0.923 | 0.000 |
| gemma-4-31b | B1-LLM-normal@normal | task=convention | 380 | 0.876 | 0.866 | 0.124 | 0.876 | 0.000 |
| gemma-4-31b | B1-LLM-normal@normal | task=requested | 200 | 0.830 | 0.830 | 0.155 | 0.840 | 0.000 |
| gemma-4-31b | B2-marginal | ALL | 780 | 0.709 | 0.708 | 0.005 | 0.995 | 0.000 |
| gemma-4-31b | B2-marginal | coupling_exposed | 178 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal | determinate | 445 | 0.910 | 0.902 | 0.009 | 0.991 | 0.000 |
| gemma-4-31b | B2-marginal | in_episode_onset | 65 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal | task=all | 200 | 0.080 | 0.080 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal | task=convention | 380 | 0.955 | 0.954 | 0.011 | 0.989 | 0.000 |
| gemma-4-31b | B2-marginal | task=requested | 200 | 0.870 | 0.870 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal | timepoint_dependent | 191 | 0.084 | 0.086 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal-H | ALL | 780 | 0.709 | 0.708 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal-H | coupling_exposed | 178 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal-H | determinate | 445 | 0.910 | 0.902 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal-H | in_episode_onset | 65 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal-H | task=all | 200 | 0.080 | 0.080 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal-H | task=convention | 380 | 0.955 | 0.954 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal-H | task=requested | 200 | 0.870 | 0.870 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B2-marginal-H | timepoint_dependent | 191 | 0.084 | 0.086 | 0.000 | 1.000 | 0.000 |
| gemma-4-31b | B3-first-bounds | ALL | 780 | 0.455 | 0.453 | 0.537 | 0.455 | 0.000 |
| gemma-4-31b | B3-first-bounds | coupling_exposed | 178 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| gemma-4-31b | B3-first-bounds | determinate | 445 | 0.587 | 0.581 | 0.413 | 0.587 | 0.000 |
| gemma-4-31b | B3-first-bounds | in_episode_onset | 65 | 0.369 | 0.371 | 0.631 | 0.369 | 0.000 |
| gemma-4-31b | B3-first-bounds | task=all | 200 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| gemma-4-31b | B3-first-bounds | task=convention | 380 | 0.726 | 0.727 | 0.258 | 0.726 | 0.000 |
| gemma-4-31b | B3-first-bounds | task=requested | 200 | 0.395 | 0.395 | 0.605 | 0.395 | 0.000 |
| gemma-4-31b | B3-first-bounds | timepoint_dependent | 191 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| gemma-4-31b | B4-abstain | ALL | 780 | 0.614 | 0.611 | 0.122 | 0.614 | 0.256 |
| gemma-4-31b | B4-abstain | coupling_exposed | 178 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| gemma-4-31b | B4-abstain | determinate | 445 | 0.865 | 0.853 | 0.135 | 0.865 | 0.000 |
| gemma-4-31b | B4-abstain | in_episode_onset | 65 | 0.538 | 0.543 | 0.062 | 0.538 | 0.400 |
| gemma-4-31b | B4-abstain | task=all | 200 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| gemma-4-31b | B4-abstain | task=convention | 380 | 0.837 | 0.834 | 0.147 | 0.837 | 0.000 |
| gemma-4-31b | B4-abstain | task=requested | 200 | 0.805 | 0.805 | 0.195 | 0.805 | 0.000 |
| gemma-4-31b | B4-abstain | timepoint_dependent | 191 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| gemma-4-31b | B5-llm-executor | ALL | 780 | 0.758 | 0.756 | 0.064 | 0.790 | 0.013 |
| gemma-4-31b | B5-llm-executor | coupling_exposed | 178 | 0.438 | 0.449 | 0.006 | 0.528 | 0.045 |
| gemma-4-31b | B5-llm-executor | determinate | 445 | 0.962 | 0.957 | 0.031 | 0.969 | 0.000 |
| gemma-4-31b | B5-llm-executor | in_episode_onset | 65 | 0.677 | 0.676 | 0.062 | 0.708 | 0.046 |
| gemma-4-31b | B5-llm-executor | task=all | 200 | 0.440 | 0.440 | 0.005 | 0.520 | 0.050 |
| gemma-4-31b | B5-llm-executor | task=convention | 380 | 0.842 | 0.840 | 0.089 | 0.861 | 0.000 |
| gemma-4-31b | B5-llm-executor | task=requested | 200 | 0.915 | 0.915 | 0.075 | 0.925 | 0.000 |
| gemma-4-31b | B5-llm-executor | timepoint_dependent | 191 | 0.450 | 0.458 | 0.005 | 0.503 | 0.052 |
| gemma-4-31b | B5-llm-executor-H | ALL | 780 | 0.758 | 0.756 | 0.064 | 0.790 | 0.013 |
| gemma-4-31b | B5-llm-executor-H | coupling_exposed | 178 | 0.438 | 0.449 | 0.006 | 0.528 | 0.045 |
| gemma-4-31b | B5-llm-executor-H | determinate | 445 | 0.962 | 0.957 | 0.031 | 0.969 | 0.000 |
| gemma-4-31b | B5-llm-executor-H | in_episode_onset | 65 | 0.677 | 0.676 | 0.062 | 0.708 | 0.046 |
| gemma-4-31b | B5-llm-executor-H | task=all | 200 | 0.440 | 0.440 | 0.005 | 0.520 | 0.050 |
| gemma-4-31b | B5-llm-executor-H | task=convention | 380 | 0.842 | 0.840 | 0.089 | 0.861 | 0.000 |
| gemma-4-31b | B5-llm-executor-H | task=requested | 200 | 0.915 | 0.915 | 0.075 | 0.925 | 0.000 |
| gemma-4-31b | B5-llm-executor-H | timepoint_dependent | 191 | 0.450 | 0.458 | 0.005 | 0.503 | 0.052 |
| gpt-oss-120b | ANCHOR | ALL | 780 | 0.914 | 0.915 | 0.001 | 0.997 | 0.000 |
| gpt-oss-120b | ANCHOR | coupling_exposed | 178 | 0.888 | 0.885 | 0.000 | 0.994 | 0.000 |
| gpt-oss-120b | ANCHOR | determinate | 445 | 0.915 | 0.904 | 0.002 | 0.998 | 0.000 |
| gpt-oss-120b | ANCHOR | in_episode_onset | 65 | 0.277 | 0.262 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | ANCHOR | task=all | 200 | 0.880 | 0.880 | 0.000 | 0.995 | 0.000 |
| gpt-oss-120b | ANCHOR | task=convention | 380 | 0.950 | 0.950 | 0.003 | 0.997 | 0.000 |
| gpt-oss-120b | ANCHOR | task=requested | 200 | 0.880 | 0.880 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | ANCHOR | timepoint_dependent | 191 | 0.895 | 0.896 | 0.000 | 0.995 | 0.000 |
| gpt-oss-120b | ANCHOR-H | ALL | 780 | 0.914 | 0.915 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | ANCHOR-H | coupling_exposed | 178 | 0.888 | 0.885 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | ANCHOR-H | determinate | 445 | 0.915 | 0.904 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | ANCHOR-H | in_episode_onset | 65 | 0.277 | 0.262 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | ANCHOR-H | task=all | 200 | 0.880 | 0.880 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | ANCHOR-H | task=convention | 380 | 0.950 | 0.950 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | ANCHOR-H | task=requested | 200 | 0.880 | 0.880 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | ANCHOR-H | timepoint_dependent | 191 | 0.895 | 0.896 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | ALL | 780 | 0.917 | 0.918 | 0.001 | 0.997 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | coupling_exposed | 178 | 0.899 | 0.897 | 0.000 | 0.994 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | determinate | 445 | 0.915 | 0.904 | 0.002 | 0.998 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | in_episode_onset | 65 | 0.308 | 0.290 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | task=all | 200 | 0.890 | 0.890 | 0.000 | 0.995 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | task=convention | 380 | 0.950 | 0.950 | 0.003 | 0.997 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | task=requested | 200 | 0.880 | 0.880 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | ANCHOR@ever | timepoint_dependent | 191 | 0.895 | 0.896 | 0.000 | 0.995 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | ALL | 780 | 0.919 | 0.920 | 0.004 | 0.994 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | coupling_exposed | 178 | 0.899 | 0.898 | 0.000 | 0.989 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | determinate | 445 | 0.917 | 0.906 | 0.004 | 0.996 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | in_episode_onset | 65 | 0.262 | 0.245 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | task=all | 200 | 0.895 | 0.895 | 0.000 | 0.990 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | task=convention | 380 | 0.950 | 0.950 | 0.008 | 0.992 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | task=requested | 200 | 0.885 | 0.885 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | ANCHOR@normal | timepoint_dependent | 191 | 0.901 | 0.903 | 0.000 | 0.990 | 0.000 |
| gpt-oss-120b | B0-direct | ALL | 780 | 0.841 | 0.838 | 0.063 | 0.876 | 0.000 |
| gpt-oss-120b | B0-direct | coupling_exposed | 178 | 0.702 | 0.715 | 0.000 | 0.809 | 0.000 |
| gpt-oss-120b | B0-direct | determinate | 445 | 0.969 | 0.965 | 0.022 | 0.978 | 0.000 |
| gpt-oss-120b | B0-direct | in_episode_onset | 65 | 0.800 | 0.800 | 0.108 | 0.815 | 0.000 |
| gpt-oss-120b | B0-direct | task=all | 200 | 0.720 | 0.720 | 0.000 | 0.815 | 0.000 |
| gpt-oss-120b | B0-direct | task=convention | 380 | 0.876 | 0.874 | 0.082 | 0.889 | 0.000 |
| gpt-oss-120b | B0-direct | task=requested | 200 | 0.895 | 0.895 | 0.090 | 0.910 | 0.000 |
| gpt-oss-120b | B0-direct | timepoint_dependent | 191 | 0.717 | 0.726 | 0.000 | 0.812 | 0.000 |
| gpt-oss-120b | B1-LLM-bounds | ALL | 580 | 0.822 | 0.818 | 0.093 | 0.891 | 0.000 |
| gpt-oss-120b | B1-LLM-bounds | determinate | 445 | 0.872 | 0.867 | 0.049 | 0.948 | 0.000 |
| gpt-oss-120b | B1-LLM-bounds | in_episode_onset | 39 | 0.821 | 0.825 | 0.077 | 0.923 | 0.000 |
| gpt-oss-120b | B1-LLM-bounds | task=convention | 380 | 0.842 | 0.838 | 0.066 | 0.913 | 0.000 |
| gpt-oss-120b | B1-LLM-bounds | task=requested | 200 | 0.785 | 0.785 | 0.145 | 0.850 | 0.000 |
| gpt-oss-120b | B1-LLM-normal | ALL | 580 | 0.688 | 0.682 | 0.284 | 0.707 | 0.000 |
| gpt-oss-120b | B1-LLM-normal | determinate | 445 | 0.897 | 0.891 | 0.074 | 0.921 | 0.000 |
| gpt-oss-120b | B1-LLM-normal | in_episode_onset | 39 | 0.846 | 0.849 | 0.154 | 0.846 | 0.000 |
| gpt-oss-120b | B1-LLM-normal | task=convention | 380 | 0.621 | 0.614 | 0.342 | 0.645 | 0.000 |
| gpt-oss-120b | B1-LLM-normal | task=requested | 200 | 0.815 | 0.815 | 0.175 | 0.825 | 0.000 |
| gpt-oss-120b | B1-LLM-normal@normal | ALL | 580 | 0.840 | 0.835 | 0.133 | 0.864 | 0.000 |
| gpt-oss-120b | B1-LLM-normal@normal | determinate | 445 | 0.897 | 0.891 | 0.074 | 0.921 | 0.000 |
| gpt-oss-120b | B1-LLM-normal@normal | in_episode_onset | 39 | 0.846 | 0.849 | 0.154 | 0.846 | 0.000 |
| gpt-oss-120b | B1-LLM-normal@normal | task=convention | 380 | 0.853 | 0.848 | 0.111 | 0.884 | 0.000 |
| gpt-oss-120b | B1-LLM-normal@normal | task=requested | 200 | 0.815 | 0.815 | 0.175 | 0.825 | 0.000 |
| gpt-oss-120b | B2-marginal | ALL | 780 | 0.712 | 0.711 | 0.001 | 0.999 | 0.000 |
| gpt-oss-120b | B2-marginal | coupling_exposed | 178 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | B2-marginal | determinate | 445 | 0.915 | 0.904 | 0.002 | 0.998 | 0.000 |
| gpt-oss-120b | B2-marginal | in_episode_onset | 65 | 0.185 | 0.174 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | B2-marginal | task=all | 200 | 0.090 | 0.090 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | B2-marginal | task=convention | 380 | 0.950 | 0.950 | 0.003 | 0.997 | 0.000 |
| gpt-oss-120b | B2-marginal | task=requested | 200 | 0.880 | 0.880 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | B2-marginal | timepoint_dependent | 191 | 0.094 | 0.097 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | B2-marginal-H | ALL | 780 | 0.712 | 0.711 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | B2-marginal-H | coupling_exposed | 178 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | B2-marginal-H | determinate | 445 | 0.915 | 0.904 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | B2-marginal-H | in_episode_onset | 65 | 0.185 | 0.174 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | B2-marginal-H | task=all | 200 | 0.090 | 0.090 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | B2-marginal-H | task=convention | 380 | 0.950 | 0.950 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | B2-marginal-H | task=requested | 200 | 0.880 | 0.880 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | B2-marginal-H | timepoint_dependent | 191 | 0.094 | 0.097 | 0.000 | 1.000 | 0.000 |
| gpt-oss-120b | B3-first-bounds | ALL | 780 | 0.455 | 0.452 | 0.533 | 0.458 | 0.000 |
| gpt-oss-120b | B3-first-bounds | coupling_exposed | 178 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| gpt-oss-120b | B3-first-bounds | determinate | 445 | 0.589 | 0.582 | 0.409 | 0.591 | 0.000 |
| gpt-oss-120b | B3-first-bounds | in_episode_onset | 65 | 0.369 | 0.371 | 0.631 | 0.369 | 0.000 |
| gpt-oss-120b | B3-first-bounds | task=all | 200 | 0.000 | 0.000 | 0.995 | 0.000 | 0.000 |
| gpt-oss-120b | B3-first-bounds | task=convention | 380 | 0.724 | 0.722 | 0.255 | 0.729 | 0.000 |
| gpt-oss-120b | B3-first-bounds | task=requested | 200 | 0.400 | 0.400 | 0.600 | 0.400 | 0.000 |
| gpt-oss-120b | B3-first-bounds | timepoint_dependent | 191 | 0.000 | 0.000 | 0.995 | 0.000 | 0.000 |
| gpt-oss-120b | B4-abstain | ALL | 780 | 0.605 | 0.602 | 0.123 | 0.610 | 0.259 |
| gpt-oss-120b | B4-abstain | coupling_exposed | 178 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| gpt-oss-120b | B4-abstain | determinate | 445 | 0.852 | 0.838 | 0.137 | 0.858 | 0.004 |
| gpt-oss-120b | B4-abstain | in_episode_onset | 65 | 0.538 | 0.543 | 0.062 | 0.538 | 0.400 |
| gpt-oss-120b | B4-abstain | task=all | 200 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| gpt-oss-120b | B4-abstain | task=convention | 380 | 0.826 | 0.821 | 0.150 | 0.834 | 0.000 |
| gpt-oss-120b | B4-abstain | task=requested | 200 | 0.790 | 0.790 | 0.195 | 0.795 | 0.010 |
| gpt-oss-120b | B4-abstain | timepoint_dependent | 191 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| gpt-oss-120b | B5-llm-executor | ALL | 780 | 0.853 | 0.849 | 0.026 | 0.914 | 0.000 |
| gpt-oss-120b | B5-llm-executor | coupling_exposed | 178 | 0.657 | 0.670 | 0.000 | 0.826 | 0.000 |
| gpt-oss-120b | B5-llm-executor | determinate | 445 | 0.939 | 0.935 | 0.029 | 0.971 | 0.000 |
| gpt-oss-120b | B5-llm-executor | in_episode_onset | 65 | 0.615 | 0.605 | 0.015 | 0.877 | 0.000 |
| gpt-oss-120b | B5-llm-executor | task=all | 200 | 0.640 | 0.640 | 0.000 | 0.800 | 0.000 |
| gpt-oss-120b | B5-llm-executor | task=convention | 380 | 0.934 | 0.930 | 0.032 | 0.953 | 0.000 |
| gpt-oss-120b | B5-llm-executor | task=requested | 200 | 0.910 | 0.910 | 0.040 | 0.955 | 0.000 |
| gpt-oss-120b | B5-llm-executor | timepoint_dependent | 191 | 0.644 | 0.650 | 0.000 | 0.791 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | ALL | 780 | 0.853 | 0.849 | 0.026 | 0.914 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | coupling_exposed | 178 | 0.657 | 0.670 | 0.000 | 0.826 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | determinate | 445 | 0.939 | 0.935 | 0.029 | 0.971 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | in_episode_onset | 65 | 0.615 | 0.605 | 0.015 | 0.877 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | task=all | 200 | 0.640 | 0.640 | 0.000 | 0.800 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | task=convention | 380 | 0.934 | 0.930 | 0.032 | 0.953 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | task=requested | 200 | 0.910 | 0.910 | 0.040 | 0.955 | 0.000 |
| gpt-oss-120b | B5-llm-executor-H | timepoint_dependent | 191 | 0.644 | 0.650 | 0.000 | 0.791 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | ALL | 780 | 0.982 | 0.982 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | coupling_exposed | 178 | 0.989 | 0.988 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | determinate | 445 | 0.978 | 0.977 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | in_episode_onset | 65 | 0.800 | 0.812 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | task=all | 200 | 0.990 | 0.990 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | task=convention | 380 | 0.984 | 0.985 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | task=requested | 200 | 0.970 | 0.970 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR | timepoint_dependent | 191 | 0.995 | 0.994 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | ALL | 780 | 0.982 | 0.982 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | coupling_exposed | 178 | 0.989 | 0.988 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | determinate | 445 | 0.978 | 0.977 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | in_episode_onset | 65 | 0.800 | 0.812 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | task=all | 200 | 0.990 | 0.990 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | task=convention | 380 | 0.984 | 0.985 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | task=requested | 200 | 0.970 | 0.970 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR-H | timepoint_dependent | 191 | 0.995 | 0.994 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | ALL | 780 | 0.983 | 0.984 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | coupling_exposed | 178 | 0.994 | 0.994 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | determinate | 445 | 0.978 | 0.977 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | in_episode_onset | 65 | 0.815 | 0.826 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | task=all | 200 | 0.995 | 0.995 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | task=convention | 380 | 0.984 | 0.985 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | task=requested | 200 | 0.970 | 0.970 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@ever | timepoint_dependent | 191 | 0.995 | 0.994 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | ALL | 780 | 0.981 | 0.981 | 0.000 | 0.999 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | coupling_exposed | 178 | 0.989 | 0.988 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | determinate | 445 | 0.978 | 0.977 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | in_episode_onset | 65 | 0.800 | 0.812 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | task=all | 200 | 0.985 | 0.985 | 0.000 | 0.995 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | task=convention | 380 | 0.984 | 0.985 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | task=requested | 200 | 0.970 | 0.970 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | ANCHOR@normal | timepoint_dependent | 191 | 0.990 | 0.989 | 0.000 | 0.995 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | ALL | 780 | 0.887 | 0.887 | 0.047 | 0.903 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | coupling_exposed | 178 | 0.837 | 0.836 | 0.000 | 0.860 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | determinate | 445 | 0.982 | 0.980 | 0.004 | 0.996 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | in_episode_onset | 65 | 0.800 | 0.805 | 0.046 | 0.815 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | task=all | 200 | 0.815 | 0.815 | 0.000 | 0.835 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | task=convention | 380 | 0.916 | 0.916 | 0.061 | 0.924 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | task=requested | 200 | 0.905 | 0.905 | 0.070 | 0.930 | 0.000 |
| muse-glimmer-1.5-30b | B0-direct | timepoint_dependent | 191 | 0.817 | 0.820 | 0.000 | 0.832 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-bounds | ALL | 580 | 0.895 | 0.893 | 0.090 | 0.900 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-bounds | determinate | 445 | 0.955 | 0.950 | 0.038 | 0.962 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-bounds | in_episode_onset | 39 | 0.923 | 0.929 | 0.077 | 0.923 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-bounds | task=convention | 380 | 0.929 | 0.932 | 0.055 | 0.929 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-bounds | task=requested | 200 | 0.830 | 0.830 | 0.155 | 0.845 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal | ALL | 580 | 0.738 | 0.735 | 0.262 | 0.738 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal | determinate | 445 | 0.962 | 0.957 | 0.038 | 0.962 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal | in_episode_onset | 39 | 0.923 | 0.929 | 0.077 | 0.923 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal | task=convention | 380 | 0.682 | 0.681 | 0.318 | 0.682 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal | task=requested | 200 | 0.845 | 0.845 | 0.155 | 0.845 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal@normal | ALL | 580 | 0.900 | 0.898 | 0.100 | 0.900 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal@normal | determinate | 445 | 0.962 | 0.957 | 0.038 | 0.962 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal@normal | in_episode_onset | 39 | 0.923 | 0.929 | 0.077 | 0.923 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal@normal | task=convention | 380 | 0.929 | 0.932 | 0.071 | 0.929 | 0.000 |
| muse-glimmer-1.5-30b | B1-LLM-normal@normal | task=requested | 200 | 0.845 | 0.845 | 0.155 | 0.845 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | ALL | 780 | 0.756 | 0.755 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | coupling_exposed | 178 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | determinate | 445 | 0.978 | 0.977 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | in_episode_onset | 65 | 0.523 | 0.531 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | task=all | 200 | 0.110 | 0.110 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | task=convention | 380 | 0.984 | 0.985 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | task=requested | 200 | 0.970 | 0.970 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal | timepoint_dependent | 191 | 0.115 | 0.118 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | ALL | 780 | 0.756 | 0.755 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | coupling_exposed | 178 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | determinate | 445 | 0.978 | 0.977 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | in_episode_onset | 65 | 0.523 | 0.531 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | task=all | 200 | 0.110 | 0.110 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | task=convention | 380 | 0.984 | 0.985 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | task=requested | 200 | 0.970 | 0.970 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B2-marginal-H | timepoint_dependent | 191 | 0.115 | 0.118 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | ALL | 780 | 0.455 | 0.453 | 0.537 | 0.455 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | coupling_exposed | 178 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | determinate | 445 | 0.587 | 0.581 | 0.413 | 0.587 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | in_episode_onset | 65 | 0.369 | 0.371 | 0.631 | 0.369 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | task=all | 200 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | task=convention | 380 | 0.726 | 0.727 | 0.258 | 0.726 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | task=requested | 200 | 0.395 | 0.395 | 0.605 | 0.395 | 0.000 |
| muse-glimmer-1.5-30b | B3-first-bounds | timepoint_dependent | 191 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| muse-glimmer-1.5-30b | B4-abstain | ALL | 780 | 0.610 | 0.607 | 0.126 | 0.610 | 0.256 |
| muse-glimmer-1.5-30b | B4-abstain | coupling_exposed | 178 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| muse-glimmer-1.5-30b | B4-abstain | determinate | 445 | 0.858 | 0.845 | 0.142 | 0.858 | 0.000 |
| muse-glimmer-1.5-30b | B4-abstain | in_episode_onset | 65 | 0.538 | 0.543 | 0.062 | 0.538 | 0.400 |
| muse-glimmer-1.5-30b | B4-abstain | task=all | 200 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| muse-glimmer-1.5-30b | B4-abstain | task=convention | 380 | 0.829 | 0.824 | 0.155 | 0.829 | 0.000 |
| muse-glimmer-1.5-30b | B4-abstain | task=requested | 200 | 0.805 | 0.805 | 0.195 | 0.805 | 0.000 |
| muse-glimmer-1.5-30b | B4-abstain | timepoint_dependent | 191 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| muse-glimmer-1.5-30b | B5-llm-executor | ALL | 780 | 0.899 | 0.900 | 0.045 | 0.910 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor | coupling_exposed | 178 | 0.860 | 0.857 | 0.000 | 0.860 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor | determinate | 445 | 0.984 | 0.982 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor | in_episode_onset | 65 | 0.815 | 0.814 | 0.046 | 0.815 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor | task=all | 200 | 0.855 | 0.855 | 0.000 | 0.855 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor | task=convention | 380 | 0.908 | 0.909 | 0.055 | 0.929 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor | task=requested | 200 | 0.925 | 0.925 | 0.070 | 0.930 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor | timepoint_dependent | 191 | 0.853 | 0.857 | 0.000 | 0.853 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | ALL | 780 | 0.899 | 0.900 | 0.045 | 0.910 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | coupling_exposed | 178 | 0.860 | 0.857 | 0.000 | 0.860 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | determinate | 445 | 0.984 | 0.982 | 0.000 | 1.000 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | in_episode_onset | 65 | 0.815 | 0.814 | 0.046 | 0.815 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | task=all | 200 | 0.855 | 0.855 | 0.000 | 0.855 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | task=convention | 380 | 0.908 | 0.909 | 0.055 | 0.929 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | task=requested | 200 | 0.925 | 0.925 | 0.070 | 0.930 | 0.000 |
| muse-glimmer-1.5-30b | B5-llm-executor-H | timepoint_dependent | 191 | 0.853 | 0.857 | 0.000 | 0.853 | 0.000 |
| qwen4-35b-a3b | ANCHOR | ALL | 780 | 0.935 | 0.933 | 0.014 | 0.976 | 0.001 |
| qwen4-35b-a3b | ANCHOR | coupling_exposed | 178 | 0.916 | 0.918 | 0.000 | 0.966 | 0.000 |
| qwen4-35b-a3b | ANCHOR | determinate | 445 | 0.933 | 0.927 | 0.022 | 0.975 | 0.002 |
| qwen4-35b-a3b | ANCHOR | in_episode_onset | 65 | 0.600 | 0.602 | 0.000 | 0.985 | 0.000 |
| qwen4-35b-a3b | ANCHOR | task=all | 200 | 0.915 | 0.915 | 0.000 | 0.965 | 0.000 |
| qwen4-35b-a3b | ANCHOR | task=convention | 380 | 0.958 | 0.955 | 0.016 | 0.982 | 0.003 |
| qwen4-35b-a3b | ANCHOR | task=requested | 200 | 0.910 | 0.910 | 0.025 | 0.975 | 0.000 |
| qwen4-35b-a3b | ANCHOR | timepoint_dependent | 191 | 0.916 | 0.918 | 0.000 | 0.963 | 0.000 |
| qwen4-35b-a3b | ANCHOR-H | ALL | 780 | 0.935 | 0.933 | 0.001 | 0.996 | 0.001 |
| qwen4-35b-a3b | ANCHOR-H | coupling_exposed | 178 | 0.916 | 0.918 | 0.000 | 1.000 | 0.000 |
| qwen4-35b-a3b | ANCHOR-H | determinate | 445 | 0.933 | 0.927 | 0.000 | 0.998 | 0.002 |
| qwen4-35b-a3b | ANCHOR-H | in_episode_onset | 65 | 0.600 | 0.602 | 0.000 | 0.985 | 0.000 |
| qwen4-35b-a3b | ANCHOR-H | task=all | 200 | 0.915 | 0.915 | 0.000 | 0.995 | 0.000 |
| qwen4-35b-a3b | ANCHOR-H | task=convention | 380 | 0.958 | 0.955 | 0.000 | 0.997 | 0.003 |
| qwen4-35b-a3b | ANCHOR-H | task=requested | 200 | 0.910 | 0.910 | 0.005 | 0.995 | 0.000 |
| qwen4-35b-a3b | ANCHOR-H | timepoint_dependent | 191 | 0.916 | 0.918 | 0.000 | 0.995 | 0.000 |
| qwen4-35b-a3b | ANCHOR@ever | ALL | 780 | 0.937 | 0.936 | 0.014 | 0.976 | 0.001 |
| qwen4-35b-a3b | ANCHOR@ever | coupling_exposed | 178 | 0.927 | 0.930 | 0.000 | 0.966 | 0.000 |
| qwen4-35b-a3b | ANCHOR@ever | determinate | 445 | 0.933 | 0.927 | 0.022 | 0.975 | 0.002 |
| qwen4-35b-a3b | ANCHOR@ever | in_episode_onset | 65 | 0.631 | 0.631 | 0.000 | 0.985 | 0.000 |
| qwen4-35b-a3b | ANCHOR@ever | task=all | 200 | 0.925 | 0.925 | 0.000 | 0.965 | 0.000 |
| qwen4-35b-a3b | ANCHOR@ever | task=convention | 380 | 0.958 | 0.955 | 0.016 | 0.982 | 0.003 |
| qwen4-35b-a3b | ANCHOR@ever | task=requested | 200 | 0.910 | 0.910 | 0.025 | 0.975 | 0.000 |
| qwen4-35b-a3b | ANCHOR@ever | timepoint_dependent | 191 | 0.921 | 0.924 | 0.000 | 0.963 | 0.000 |
| qwen4-35b-a3b | ANCHOR@normal | ALL | 780 | 0.931 | 0.929 | 0.022 | 0.963 | 0.001 |
| qwen4-35b-a3b | ANCHOR@normal | coupling_exposed | 178 | 0.904 | 0.906 | 0.000 | 0.944 | 0.000 |
| qwen4-35b-a3b | ANCHOR@normal | determinate | 445 | 0.933 | 0.927 | 0.034 | 0.964 | 0.002 |
| qwen4-35b-a3b | ANCHOR@normal | in_episode_onset | 65 | 0.600 | 0.602 | 0.000 | 0.969 | 0.000 |
| qwen4-35b-a3b | ANCHOR@normal | task=all | 200 | 0.905 | 0.905 | 0.000 | 0.945 | 0.000 |
| qwen4-35b-a3b | ANCHOR@normal | task=convention | 380 | 0.955 | 0.953 | 0.026 | 0.971 | 0.003 |
| qwen4-35b-a3b | ANCHOR@normal | task=requested | 200 | 0.910 | 0.910 | 0.035 | 0.965 | 0.000 |
| qwen4-35b-a3b | ANCHOR@normal | timepoint_dependent | 191 | 0.906 | 0.908 | 0.000 | 0.942 | 0.000 |
| qwen4-35b-a3b | B0-direct | ALL | 780 | 0.817 | 0.815 | 0.076 | 0.851 | 0.000 |
| qwen4-35b-a3b | B0-direct | coupling_exposed | 178 | 0.702 | 0.713 | 0.000 | 0.820 | 0.000 |
| qwen4-35b-a3b | B0-direct | determinate | 445 | 0.926 | 0.923 | 0.063 | 0.937 | 0.000 |
| qwen4-35b-a3b | B0-direct | in_episode_onset | 65 | 0.723 | 0.726 | 0.108 | 0.723 | 0.000 |
| qwen4-35b-a3b | B0-direct | task=all | 200 | 0.660 | 0.660 | 0.000 | 0.765 | 0.000 |
| qwen4-35b-a3b | B0-direct | task=convention | 380 | 0.861 | 0.859 | 0.105 | 0.868 | 0.000 |
| qwen4-35b-a3b | B0-direct | task=requested | 200 | 0.890 | 0.890 | 0.095 | 0.905 | 0.000 |
| qwen4-35b-a3b | B0-direct | timepoint_dependent | 191 | 0.654 | 0.660 | 0.000 | 0.759 | 0.000 |
| qwen4-35b-a3b | B1-LLM-bounds | ALL | 580 | 0.869 | 0.864 | 0.098 | 0.884 | 0.000 |
| qwen4-35b-a3b | B1-LLM-bounds | determinate | 445 | 0.926 | 0.919 | 0.049 | 0.942 | 0.000 |
| qwen4-35b-a3b | B1-LLM-bounds | in_episode_onset | 39 | 0.923 | 0.929 | 0.077 | 0.923 | 0.000 |
| qwen4-35b-a3b | B1-LLM-bounds | task=convention | 380 | 0.887 | 0.883 | 0.074 | 0.905 | 0.000 |
| qwen4-35b-a3b | B1-LLM-bounds | task=requested | 200 | 0.835 | 0.835 | 0.145 | 0.845 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal | ALL | 580 | 0.712 | 0.706 | 0.284 | 0.712 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal | determinate | 445 | 0.928 | 0.921 | 0.072 | 0.928 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal | in_episode_onset | 39 | 0.923 | 0.929 | 0.077 | 0.923 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal | task=convention | 380 | 0.647 | 0.639 | 0.347 | 0.647 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal | task=requested | 200 | 0.835 | 0.835 | 0.165 | 0.835 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal@normal | ALL | 580 | 0.871 | 0.866 | 0.126 | 0.872 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal@normal | determinate | 445 | 0.928 | 0.921 | 0.072 | 0.928 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal@normal | in_episode_onset | 39 | 0.923 | 0.929 | 0.077 | 0.923 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal@normal | task=convention | 380 | 0.889 | 0.886 | 0.105 | 0.892 | 0.000 |
| qwen4-35b-a3b | B1-LLM-normal@normal | task=requested | 200 | 0.835 | 0.835 | 0.165 | 0.835 | 0.000 |
| qwen4-35b-a3b | B2-marginal | ALL | 780 | 0.727 | 0.725 | 0.014 | 0.982 | 0.001 |
| qwen4-35b-a3b | B2-marginal | coupling_exposed | 178 | 0.000 | 0.000 | 0.000 | 0.989 | 0.000 |
| qwen4-35b-a3b | B2-marginal | determinate | 445 | 0.933 | 0.927 | 0.022 | 0.975 | 0.002 |
| qwen4-35b-a3b | B2-marginal | in_episode_onset | 65 | 0.415 | 0.419 | 0.000 | 1.000 | 0.000 |
| qwen4-35b-a3b | B2-marginal | task=all | 200 | 0.105 | 0.105 | 0.000 | 0.990 | 0.000 |
| qwen4-35b-a3b | B2-marginal | task=convention | 380 | 0.958 | 0.955 | 0.016 | 0.982 | 0.003 |
| qwen4-35b-a3b | B2-marginal | task=requested | 200 | 0.910 | 0.910 | 0.025 | 0.975 | 0.000 |
| qwen4-35b-a3b | B2-marginal | timepoint_dependent | 191 | 0.110 | 0.113 | 0.000 | 0.990 | 0.000 |
| qwen4-35b-a3b | B2-marginal-H | ALL | 780 | 0.727 | 0.725 | 0.001 | 0.997 | 0.001 |
| qwen4-35b-a3b | B2-marginal-H | coupling_exposed | 178 | 0.000 | 0.000 | 0.000 | 1.000 | 0.000 |
| qwen4-35b-a3b | B2-marginal-H | determinate | 445 | 0.933 | 0.927 | 0.000 | 0.998 | 0.002 |
| qwen4-35b-a3b | B2-marginal-H | in_episode_onset | 65 | 0.415 | 0.419 | 0.000 | 1.000 | 0.000 |
| qwen4-35b-a3b | B2-marginal-H | task=all | 200 | 0.105 | 0.105 | 0.000 | 1.000 | 0.000 |
| qwen4-35b-a3b | B2-marginal-H | task=convention | 380 | 0.958 | 0.955 | 0.000 | 0.997 | 0.003 |
| qwen4-35b-a3b | B2-marginal-H | task=requested | 200 | 0.910 | 0.910 | 0.005 | 0.995 | 0.000 |
| qwen4-35b-a3b | B2-marginal-H | timepoint_dependent | 191 | 0.110 | 0.113 | 0.000 | 1.000 | 0.000 |
| qwen4-35b-a3b | B3-first-bounds | ALL | 780 | 0.445 | 0.442 | 0.538 | 0.449 | 0.001 |
| qwen4-35b-a3b | B3-first-bounds | coupling_exposed | 178 | 0.000 | 0.000 | 0.983 | 0.000 | 0.000 |
| qwen4-35b-a3b | B3-first-bounds | determinate | 445 | 0.566 | 0.558 | 0.422 | 0.573 | 0.002 |
| qwen4-35b-a3b | B3-first-bounds | in_episode_onset | 65 | 0.369 | 0.371 | 0.615 | 0.369 | 0.000 |
| qwen4-35b-a3b | B3-first-bounds | task=all | 200 | 0.000 | 0.000 | 0.985 | 0.000 | 0.000 |
| qwen4-35b-a3b | B3-first-bounds | task=convention | 380 | 0.713 | 0.712 | 0.266 | 0.718 | 0.003 |
| qwen4-35b-a3b | B3-first-bounds | task=requested | 200 | 0.380 | 0.380 | 0.610 | 0.385 | 0.000 |
| qwen4-35b-a3b | B3-first-bounds | timepoint_dependent | 191 | 0.000 | 0.000 | 0.984 | 0.000 | 0.000 |
| qwen4-35b-a3b | B4-abstain | ALL | 780 | 0.599 | 0.595 | 0.124 | 0.609 | 0.258 |
| qwen4-35b-a3b | B4-abstain | coupling_exposed | 178 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| qwen4-35b-a3b | B4-abstain | determinate | 445 | 0.836 | 0.821 | 0.139 | 0.854 | 0.002 |
| qwen4-35b-a3b | B4-abstain | in_episode_onset | 65 | 0.538 | 0.543 | 0.062 | 0.538 | 0.400 |
| qwen4-35b-a3b | B4-abstain | task=all | 200 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| qwen4-35b-a3b | B4-abstain | task=convention | 380 | 0.813 | 0.807 | 0.155 | 0.826 | 0.003 |
| qwen4-35b-a3b | B4-abstain | task=requested | 200 | 0.790 | 0.790 | 0.190 | 0.805 | 0.000 |
| qwen4-35b-a3b | B4-abstain | timepoint_dependent | 191 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| qwen4-35b-a3b | B5-llm-executor | ALL | 780 | 0.779 | 0.775 | 0.072 | 0.822 | 0.001 |
| qwen4-35b-a3b | B5-llm-executor | coupling_exposed | 178 | 0.607 | 0.622 | 0.006 | 0.719 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor | determinate | 445 | 0.919 | 0.913 | 0.054 | 0.944 | 0.002 |
| qwen4-35b-a3b | B5-llm-executor | in_episode_onset | 65 | 0.769 | 0.774 | 0.062 | 0.815 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor | task=all | 200 | 0.570 | 0.570 | 0.005 | 0.675 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor | task=convention | 380 | 0.853 | 0.849 | 0.082 | 0.868 | 0.003 |
| qwen4-35b-a3b | B5-llm-executor | task=requested | 200 | 0.850 | 0.850 | 0.120 | 0.880 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor | timepoint_dependent | 191 | 0.555 | 0.563 | 0.005 | 0.665 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor-H | ALL | 780 | 0.779 | 0.775 | 0.071 | 0.823 | 0.001 |
| qwen4-35b-a3b | B5-llm-executor-H | coupling_exposed | 178 | 0.607 | 0.622 | 0.006 | 0.719 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor-H | determinate | 445 | 0.919 | 0.913 | 0.052 | 0.946 | 0.002 |
| qwen4-35b-a3b | B5-llm-executor-H | in_episode_onset | 65 | 0.769 | 0.774 | 0.062 | 0.815 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor-H | task=all | 200 | 0.570 | 0.570 | 0.005 | 0.675 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor-H | task=convention | 380 | 0.853 | 0.849 | 0.079 | 0.871 | 0.003 |
| qwen4-35b-a3b | B5-llm-executor-H | task=requested | 200 | 0.850 | 0.850 | 0.120 | 0.880 | 0.000 |
| qwen4-35b-a3b | B5-llm-executor-H | timepoint_dependent | 191 | 0.555 | 0.563 | 0.005 | 0.665 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR | ALL | 780 | 0.876 | 0.874 | 0.012 | 0.969 | 0.003 |
| qwen4-35b-a3b-none | ANCHOR | coupling_exposed | 178 | 0.815 | 0.817 | 0.000 | 0.933 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR | determinate | 445 | 0.883 | 0.871 | 0.018 | 0.980 | 0.002 |
| qwen4-35b-a3b-none | ANCHOR | in_episode_onset | 65 | 0.031 | 0.029 | 0.000 | 1.000 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR | task=all | 200 | 0.815 | 0.815 | 0.000 | 0.940 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR | task=convention | 380 | 0.921 | 0.919 | 0.013 | 0.979 | 0.005 |
| qwen4-35b-a3b-none | ANCHOR | task=requested | 200 | 0.850 | 0.850 | 0.020 | 0.980 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR | timepoint_dependent | 191 | 0.822 | 0.825 | 0.000 | 0.937 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR-H | ALL | 780 | 0.878 | 0.877 | 0.004 | 0.988 | 0.003 |
| qwen4-35b-a3b-none | ANCHOR-H | coupling_exposed | 178 | 0.815 | 0.817 | 0.000 | 0.978 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR-H | determinate | 445 | 0.883 | 0.871 | 0.007 | 0.991 | 0.002 |
| qwen4-35b-a3b-none | ANCHOR-H | in_episode_onset | 65 | 0.031 | 0.029 | 0.000 | 1.000 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR-H | task=all | 200 | 0.815 | 0.815 | 0.000 | 0.980 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR-H | task=convention | 380 | 0.926 | 0.924 | 0.003 | 0.992 | 0.005 |
| qwen4-35b-a3b-none | ANCHOR-H | task=requested | 200 | 0.850 | 0.850 | 0.010 | 0.990 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR-H | timepoint_dependent | 191 | 0.822 | 0.825 | 0.000 | 0.979 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR@ever | ALL | 780 | 0.881 | 0.879 | 0.012 | 0.969 | 0.003 |
| qwen4-35b-a3b-none | ANCHOR@ever | coupling_exposed | 178 | 0.837 | 0.841 | 0.000 | 0.933 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR@ever | determinate | 445 | 0.883 | 0.871 | 0.018 | 0.980 | 0.002 |
| qwen4-35b-a3b-none | ANCHOR@ever | in_episode_onset | 65 | 0.092 | 0.086 | 0.000 | 1.000 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR@ever | task=all | 200 | 0.835 | 0.835 | 0.000 | 0.940 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR@ever | task=convention | 380 | 0.921 | 0.919 | 0.013 | 0.979 | 0.005 |
| qwen4-35b-a3b-none | ANCHOR@ever | task=requested | 200 | 0.850 | 0.850 | 0.020 | 0.980 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR@ever | timepoint_dependent | 191 | 0.827 | 0.831 | 0.000 | 0.937 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR@normal | ALL | 780 | 0.871 | 0.869 | 0.027 | 0.953 | 0.003 |
| qwen4-35b-a3b-none | ANCHOR@normal | coupling_exposed | 178 | 0.803 | 0.806 | 0.000 | 0.927 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR@normal | determinate | 445 | 0.883 | 0.871 | 0.034 | 0.964 | 0.002 |
| qwen4-35b-a3b-none | ANCHOR@normal | in_episode_onset | 65 | 0.046 | 0.043 | 0.000 | 1.000 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR@normal | task=all | 200 | 0.805 | 0.805 | 0.000 | 0.930 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR@normal | task=convention | 380 | 0.916 | 0.914 | 0.045 | 0.950 | 0.005 |
| qwen4-35b-a3b-none | ANCHOR@normal | task=requested | 200 | 0.850 | 0.850 | 0.020 | 0.980 | 0.000 |
| qwen4-35b-a3b-none | ANCHOR@normal | timepoint_dependent | 191 | 0.812 | 0.814 | 0.000 | 0.927 | 0.000 |
| qwen4-35b-a3b-none | B0-direct | ALL | 780 | 0.713 | 0.709 | 0.163 | 0.742 | 0.000 |
| qwen4-35b-a3b-none | B0-direct | coupling_exposed | 178 | 0.646 | 0.659 | 0.006 | 0.736 | 0.000 |
| qwen4-35b-a3b-none | B0-direct | determinate | 445 | 0.804 | 0.806 | 0.182 | 0.818 | 0.000 |
| qwen4-35b-a3b-none | B0-direct | in_episode_onset | 65 | 0.738 | 0.748 | 0.138 | 0.738 | 0.000 |
| qwen4-35b-a3b-none | B0-direct | task=all | 200 | 0.625 | 0.625 | 0.010 | 0.705 | 0.000 |
| qwen4-35b-a3b-none | B0-direct | task=convention | 380 | 0.753 | 0.758 | 0.197 | 0.758 | 0.000 |
| qwen4-35b-a3b-none | B0-direct | task=requested | 200 | 0.725 | 0.725 | 0.250 | 0.750 | 0.000 |
| qwen4-35b-a3b-none | B0-direct | timepoint_dependent | 191 | 0.613 | 0.619 | 0.010 | 0.696 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-bounds | ALL | 580 | 0.855 | 0.847 | 0.114 | 0.874 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-bounds | determinate | 445 | 0.903 | 0.893 | 0.070 | 0.928 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-bounds | in_episode_onset | 39 | 0.923 | 0.929 | 0.077 | 0.923 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-bounds | task=convention | 380 | 0.868 | 0.859 | 0.097 | 0.887 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-bounds | task=requested | 200 | 0.830 | 0.830 | 0.145 | 0.850 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal | ALL | 580 | 0.693 | 0.684 | 0.307 | 0.693 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal | determinate | 445 | 0.903 | 0.893 | 0.097 | 0.903 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal | in_episode_onset | 39 | 0.923 | 0.929 | 0.077 | 0.923 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal | task=convention | 380 | 0.621 | 0.608 | 0.379 | 0.621 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal | task=requested | 200 | 0.830 | 0.830 | 0.170 | 0.830 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal@normal | ALL | 580 | 0.855 | 0.847 | 0.145 | 0.855 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal@normal | determinate | 445 | 0.903 | 0.893 | 0.097 | 0.903 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal@normal | in_episode_onset | 39 | 0.923 | 0.929 | 0.077 | 0.923 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal@normal | task=convention | 380 | 0.868 | 0.859 | 0.132 | 0.868 | 0.000 |
| qwen4-35b-a3b-none | B1-LLM-normal@normal | task=requested | 200 | 0.830 | 0.830 | 0.170 | 0.830 | 0.000 |
| qwen4-35b-a3b-none | B2-marginal | ALL | 780 | 0.690 | 0.688 | 0.012 | 0.981 | 0.003 |
| qwen4-35b-a3b-none | B2-marginal | coupling_exposed | 178 | 0.000 | 0.000 | 0.000 | 0.983 | 0.000 |
| qwen4-35b-a3b-none | B2-marginal | determinate | 445 | 0.883 | 0.871 | 0.018 | 0.980 | 0.002 |
| qwen4-35b-a3b-none | B2-marginal | in_episode_onset | 65 | 0.031 | 0.029 | 0.000 | 1.000 | 0.000 |
| qwen4-35b-a3b-none | B2-marginal | task=all | 200 | 0.090 | 0.090 | 0.000 | 0.985 | 0.000 |
| qwen4-35b-a3b-none | B2-marginal | task=convention | 380 | 0.921 | 0.919 | 0.013 | 0.979 | 0.005 |
| qwen4-35b-a3b-none | B2-marginal | task=requested | 200 | 0.850 | 0.850 | 0.020 | 0.980 | 0.000 |
| qwen4-35b-a3b-none | B2-marginal | timepoint_dependent | 191 | 0.094 | 0.097 | 0.000 | 0.984 | 0.000 |
| qwen4-35b-a3b-none | B2-marginal-H | ALL | 780 | 0.692 | 0.691 | 0.004 | 0.992 | 0.003 |
| qwen4-35b-a3b-none | B2-marginal-H | coupling_exposed | 178 | 0.000 | 0.000 | 0.000 | 0.994 | 0.000 |
| qwen4-35b-a3b-none | B2-marginal-H | determinate | 445 | 0.883 | 0.871 | 0.007 | 0.991 | 0.002 |
| qwen4-35b-a3b-none | B2-marginal-H | in_episode_onset | 65 | 0.031 | 0.029 | 0.000 | 1.000 | 0.000 |
| qwen4-35b-a3b-none | B2-marginal-H | task=all | 200 | 0.090 | 0.090 | 0.000 | 0.995 | 0.000 |
| qwen4-35b-a3b-none | B2-marginal-H | task=convention | 380 | 0.926 | 0.924 | 0.003 | 0.992 | 0.005 |
| qwen4-35b-a3b-none | B2-marginal-H | task=requested | 200 | 0.850 | 0.850 | 0.010 | 0.990 | 0.000 |
| qwen4-35b-a3b-none | B2-marginal-H | timepoint_dependent | 191 | 0.094 | 0.097 | 0.000 | 0.995 | 0.000 |
| qwen4-35b-a3b-none | B3-first-bounds | ALL | 780 | 0.455 | 0.452 | 0.519 | 0.460 | 0.003 |
| qwen4-35b-a3b-none | B3-first-bounds | coupling_exposed | 178 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| qwen4-35b-a3b-none | B3-first-bounds | determinate | 445 | 0.593 | 0.586 | 0.389 | 0.598 | 0.002 |
| qwen4-35b-a3b-none | B3-first-bounds | in_episode_onset | 65 | 0.369 | 0.371 | 0.631 | 0.369 | 0.000 |
| qwen4-35b-a3b-none | B3-first-bounds | task=all | 200 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| qwen4-35b-a3b-none | B3-first-bounds | task=convention | 380 | 0.732 | 0.729 | 0.216 | 0.742 | 0.005 |
| qwen4-35b-a3b-none | B3-first-bounds | task=requested | 200 | 0.385 | 0.385 | 0.615 | 0.385 | 0.000 |
| qwen4-35b-a3b-none | B3-first-bounds | timepoint_dependent | 191 | 0.000 | 0.000 | 1.000 | 0.000 | 0.000 |
| qwen4-35b-a3b-none | B4-abstain | ALL | 780 | 0.612 | 0.608 | 0.106 | 0.624 | 0.259 |
| qwen4-35b-a3b-none | B4-abstain | coupling_exposed | 178 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| qwen4-35b-a3b-none | B4-abstain | determinate | 445 | 0.863 | 0.849 | 0.115 | 0.881 | 0.002 |
| qwen4-35b-a3b-none | B4-abstain | in_episode_onset | 65 | 0.538 | 0.543 | 0.062 | 0.538 | 0.400 |
| qwen4-35b-a3b-none | B4-abstain | task=all | 200 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| qwen4-35b-a3b-none | B4-abstain | task=convention | 380 | 0.834 | 0.827 | 0.116 | 0.858 | 0.005 |
| qwen4-35b-a3b-none | B4-abstain | task=requested | 200 | 0.800 | 0.800 | 0.195 | 0.805 | 0.000 |
| qwen4-35b-a3b-none | B4-abstain | timepoint_dependent | 191 | 0.000 | 0.000 | 0.000 | 0.000 | 1.000 |
| qwen4-35b-a3b-none | B5-llm-executor | ALL | 780 | 0.683 | 0.681 | 0.137 | 0.733 | 0.003 |
| qwen4-35b-a3b-none | B5-llm-executor | coupling_exposed | 178 | 0.517 | 0.531 | 0.000 | 0.612 | 0.000 |
| qwen4-35b-a3b-none | B5-llm-executor | determinate | 445 | 0.793 | 0.790 | 0.169 | 0.829 | 0.002 |
| qwen4-35b-a3b-none | B5-llm-executor | in_episode_onset | 65 | 0.569 | 0.562 | 0.092 | 0.708 | 0.000 |
| qwen4-35b-a3b-none | B5-llm-executor | task=all | 200 | 0.490 | 0.490 | 0.000 | 0.575 | 0.000 |
| qwen4-35b-a3b-none | B5-llm-executor | task=convention | 380 | 0.755 | 0.756 | 0.168 | 0.792 | 0.005 |
| qwen4-35b-a3b-none | B5-llm-executor | task=requested | 200 | 0.740 | 0.740 | 0.215 | 0.780 | 0.000 |
| qwen4-35b-a3b-none | B5-llm-executor | timepoint_dependent | 191 | 0.471 | 0.479 | 0.000 | 0.560 | 0.000 |
| qwen4-35b-a3b-none | B5-llm-executor-H | ALL | 780 | 0.686 | 0.683 | 0.136 | 0.736 | 0.003 |
| qwen4-35b-a3b-none | B5-llm-executor-H | coupling_exposed | 178 | 0.517 | 0.531 | 0.000 | 0.612 | 0.000 |
| qwen4-35b-a3b-none | B5-llm-executor-H | determinate | 445 | 0.793 | 0.790 | 0.169 | 0.829 | 0.002 |
| qwen4-35b-a3b-none | B5-llm-executor-H | in_episode_onset | 65 | 0.569 | 0.562 | 0.092 | 0.708 | 0.000 |
| qwen4-35b-a3b-none | B5-llm-executor-H | task=all | 200 | 0.490 | 0.490 | 0.000 | 0.575 | 0.000 |
| qwen4-35b-a3b-none | B5-llm-executor-H | task=convention | 380 | 0.761 | 0.761 | 0.166 | 0.797 | 0.005 |
| qwen4-35b-a3b-none | B5-llm-executor-H | task=requested | 200 | 0.740 | 0.740 | 0.215 | 0.780 | 0.000 |
| qwen4-35b-a3b-none | B5-llm-executor-H | timepoint_dependent | 191 | 0.471 | 0.479 | 0.000 | 0.560 | 0.000 |

## Extraction quality (ANCHOR rows)

| model | recall | precision | identity | episode | timing | event timing | attribution strict | attribution semantic | joint semantic | requested ok | truncated | output tokens |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | 1.000 | 1.000 | 1.000 | 1.000 | 0.988 | 0.696 | 0.974 | 0.980 | 0.864 | 0.991 | 0.000 | 832 |
| gpt-oss-120b | 0.994 | 0.999 | 1.000 | 0.989 | 0.978 | 0.847 | 0.965 | 0.975 | 0.858 | 0.974 | 0.000 | 1587 |
| muse-glimmer-1.5-30b | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.955 | 0.992 | 0.999 | 0.978 | 1.000 | 0.000 | 783 |
| qwen4-35b-a3b | 0.995 | 0.999 | 1.000 | 0.999 | 0.998 | 0.912 | 0.988 | 0.996 | 0.903 | 0.997 | 0.001 | 1146 |
| qwen4-35b-a3b-none | 0.968 | 0.999 | 1.000 | 1.000 | 1.000 | 0.768 | 0.976 | 0.986 | 0.801 | 0.997 | 0.000 | 701 |

# Run-to-run variance (repeats collapsed per case; never pooled as extra cases)

ANCHOR score-set agreement across repeats: 0.926 over 5520 cases with >= 2 repeats.

# Repeat sensitivity (A29; descriptive; repeat 0 is primary)

## qwen4-35b-a3b (repeats 0, 1, 2)

| analysis | H1a false-det ANCHOR-B0 [95% CI] | H2 exact ANCHOR-B2 (coupling) [95% CI] | T1 ANCHOR false-det [95% CI] | ANCHOR exact |
|---|---|---|---|---|
| repeat 0 | -0.063 [-0.080, -0.047] | 0.942 [0.916, 0.965] | 0.009 [0.002, 0.025] | 0.938 |
| repeat 1 | -0.060 [-0.078, -0.043] | 0.927 [0.895, 0.955] | 0.012 [0.004, 0.030] | 0.935 |
| repeat 2 | -0.061 [-0.079, -0.044] | 0.937 [0.911, 0.961] | 0.008 [0.001, 0.023] | 0.936 |
| mean over repeats (collapsed per case) | -0.061 [-0.078, -0.045] | 0.935 [0.912, 0.956] | 0.010 [0.002, 0.026] | 0.936 |

Worst case (false-determinate in ANY repeat): 0.016 [0.006, 0.035] over 2760 cases; families with an event 33/360. ANCHOR score-set agreement across repeats: 0.926 (2760 cases).

## gpt-oss-120b (repeats 0, 1, 2)

| analysis | H1a false-det ANCHOR-B0 [95% CI] | H2 exact ANCHOR-B2 (coupling) [95% CI] | T1 ANCHOR false-det [95% CI] | ANCHOR exact |
|---|---|---|---|---|
| repeat 0 | -0.047 [-0.065, -0.031] | 0.907 [0.874, 0.938] | 0.003 [0.000, 0.016] | 0.921 |
| repeat 1 | -0.051 [-0.068, -0.035] | 0.919 [0.887, 0.948] | 0.001 [0.000, 0.012] | 0.922 |
| repeat 2 | -0.049 [-0.066, -0.034] | 0.927 [0.894, 0.955] | 0.003 [0.000, 0.015] | 0.927 |
| mean over repeats (collapsed per case) | -0.049 [-0.066, -0.034] | 0.918 [0.890, 0.942] | 0.002 [0.000, 0.014] | 0.923 |

Worst case (false-determinate in ANY repeat): 0.005 [0.000, 0.019] over 2760 cases; families with an event 10/360. ANCHOR score-set agreement across repeats: 0.926 (2760 cases).

Per-case means over repeats are reported in analysis_reps.csv.
