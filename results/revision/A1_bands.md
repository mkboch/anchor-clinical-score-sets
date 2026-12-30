# REVISION R1 — post hoc analysis of archived outputs (Phase A/B)

## A1. Band-level agreement (post hoc, descriptive)

Rules with registry bands only (CURB-65, PERC, Wells PE, McIsaac; 1,920 natural cases per configuration). CHA2DS2-VASc and SOFA have no registry bands and are excluded; no bands were invented. Repeat 0. Family-bootstrap 95% CIs (2,000 resamples, seed 20261228). B1 on applicable cases only.

### Gold properties (how much set ambiguity crosses a band)

| split | rule | cases | set-ambiguous (|G|>1) | band-ambiguous (|B(G)|>1) | set-ambiguous but band-determinate |
|---|---|---|---|---|---|
| test | CURB-65 | 480 | 0.338 | 0.271 | 0.067 |
| test | PERC | 480 | 0.410 | 0.031 | 0.379 |
| test | Wells PE | 480 | 0.496 | 0.312 | 0.183 |
| test | McIsaac (modified Centor) | 480 | 0.340 | 0.225 | 0.115 |
| test | ALL | 1920 | 0.396 | 0.210 | 0.186 |
| test_hard | CURB-65 | 480 | 0.354 | 0.290 | 0.065 |
| test_hard | PERC | 480 | 0.481 | 0.004 | 0.477 |
| test_hard | Wells PE | 480 | 0.471 | 0.283 | 0.188 |
| test_hard | McIsaac (modified Centor) | 480 | 0.340 | 0.215 | 0.125 |
| test_hard | ALL | 1920 | 0.411 | 0.198 | 0.214 |
| test_stress | CURB-65 | 160 | 0.375 | 0.338 | 0.037 |
| test_stress | PERC | 160 | 0.438 | 0.000 | 0.438 |
| test_stress | Wells PE | 160 | 0.531 | 0.350 | 0.181 |
| test_stress | McIsaac (modified Centor) | 160 | 0.375 | 0.300 | 0.075 |
| test_stress | ALL | 640 | 0.430 | 0.247 | 0.183 |

### Main-text summary: test, four banded rules pooled

| configuration | ANCHOR band-exact | B0 band-exact | ANCHOR false band-det. | B0 false band-det. | ANCHOR set-exact | B0 set-exact |
|---|---|---|---|---|---|---|
| Gemma | 0.994 [0.988, 0.999] | 0.943 [0.925, 0.958] | 0.000 [0.000, 0.000] | 0.042 [0.028, 0.058] | 0.953 | 0.856 |
| gpt-oss | 0.992 [0.988, 0.996] | 0.962 [0.945, 0.977] | 0.000 [0.000, 0.000] | 0.027 [0.014, 0.043] | 0.944 | 0.867 |
| Glimmer | 0.999 [0.997, 1.000] | 0.972 [0.957, 0.985] | 0.000 [0.000, 0.000] | 0.023 [0.011, 0.037] | 0.990 | 0.903 |
| Qwen low | 0.996 [0.993, 0.999] | 0.945 [0.928, 0.960] | 0.000 [0.000, 0.000] | 0.039 [0.026, 0.054] | 0.968 | 0.839 |
| Qwen none | 0.990 [0.983, 0.995] | 0.912 [0.892, 0.931] | 0.002 [0.000, 0.004] | 0.067 [0.049, 0.086] | 0.941 | 0.755 |

Paired ANCHOR − B0 (test, pooled; descriptive, raw two-sided permutation p, no Holm):

| configuration | band-exact diff [95% CI] | p | discordant fam. | false band-det. diff [95% CI] | p | discordant fam. |
|---|---|---|---|---|---|---|
| Gemma | 0.052 [0.035, 0.070] | 0.0001 | 65 | -0.042 [-0.058, -0.028] | 0.0001 | 41 |
| gpt-oss | 0.030 [0.016, 0.047] | 0.0002 | 46 | -0.027 [-0.043, -0.014] | 0.0001 | 18 |
| Glimmer | 0.027 [0.014, 0.042] | 0.0002 | 23 | -0.023 [-0.037, -0.011] | 0.0001 | 15 |
| Qwen low | 0.051 [0.035, 0.068] | 0.0001 | 56 | -0.039 [-0.054, -0.026] | 0.0001 | 37 |
| Qwen none | 0.077 [0.058, 0.098] | 0.0001 | 86 | -0.065 [-0.084, -0.047] | 0.0001 | 61 |

### Main-text summary: test_hard, four banded rules pooled

| configuration | ANCHOR band-exact | B0 band-exact | ANCHOR false band-det. | B0 false band-det. | ANCHOR set-exact | B0 set-exact |
|---|---|---|---|---|---|---|
| Gemma | 0.862 [0.830, 0.892] | 0.941 [0.924, 0.955] | 0.000 [0.000, 0.000] | 0.034 [0.022, 0.049] | 0.677 | 0.813 |
| gpt-oss | 0.854 [0.825, 0.879] | 0.960 [0.946, 0.972] | 0.001 [0.000, 0.003] | 0.022 [0.013, 0.034] | 0.682 | 0.827 |
| Glimmer | 0.974 [0.963, 0.984] | 0.970 [0.957, 0.980] | 0.000 [0.000, 0.000] | 0.018 [0.009, 0.029] | 0.936 | 0.846 |
| Qwen low | 0.988 [0.981, 0.994] | 0.956 [0.941, 0.969] | 0.001 [0.000, 0.003] | 0.032 [0.021, 0.045] | 0.964 | 0.789 |
| Qwen none | 0.921 [0.904, 0.938] | 0.908 [0.889, 0.926] | 0.007 [0.004, 0.010] | 0.078 [0.061, 0.095] | 0.854 | 0.706 |

Paired ANCHOR − B0 (test_hard, pooled; descriptive, raw two-sided permutation p, no Holm):

| configuration | band-exact diff [95% CI] | p | discordant fam. | false band-det. diff [95% CI] | p | discordant fam. |
|---|---|---|---|---|---|---|
| Gemma | -0.079 [-0.113, -0.047] | 0.0001 | 118 | -0.034 [-0.049, -0.022] | 0.0001 | 37 |
| gpt-oss | -0.106 [-0.138, -0.078] | 0.0001 | 120 | -0.021 [-0.033, -0.011] | 0.0001 | 29 |
| Glimmer | 0.005 [-0.011, 0.021] | 0.6152 | 61 | -0.018 [-0.029, -0.009] | 0.0001 | 19 |
| Qwen low | 0.032 [0.017, 0.047] | 0.0001 | 58 | -0.031 [-0.044, -0.020] | 0.0001 | 35 |
| Qwen none | 0.013 [-0.009, 0.037] | 0.2940 | 137 | -0.071 [-0.089, -0.055] | 0.0001 | 89 |

### Main-text summary: test_stress, four banded rules pooled

| configuration | ANCHOR band-exact | B0 band-exact | ANCHOR false band-det. | B0 false band-det. | ANCHOR set-exact | B0 set-exact |
|---|---|---|---|---|---|---|
| Gemma | 0.991 [0.978, 1.000] | 0.950 [0.914, 0.980] | 0.000 [0.000, 0.000] | 0.031 [0.011, 0.058] | 0.898 | 0.848 |
| gpt-oss | 0.984 [0.970, 0.995] | 0.966 [0.931, 0.992] | 0.000 [0.000, 0.000] | 0.022 [0.003, 0.047] | 0.903 | 0.869 |
| Glimmer | 0.998 [0.995, 1.000] | 0.972 [0.942, 0.995] | 0.000 [0.000, 0.000] | 0.017 [0.000, 0.042] | 0.978 | 0.886 |
| Qwen low | 0.997 [0.992, 1.000] | 0.959 [0.927, 0.984] | 0.000 [0.000, 0.000] | 0.022 [0.005, 0.045] | 0.947 | 0.831 |
| Qwen none | 0.984 [0.972, 0.994] | 0.925 [0.884, 0.959] | 0.002 [0.000, 0.005] | 0.055 [0.027, 0.087] | 0.886 | 0.744 |

Paired ANCHOR − B0 (test_stress, pooled; descriptive, raw two-sided permutation p, no Holm):

| configuration | band-exact diff [95% CI] | p | discordant fam. | false band-det. diff [95% CI] | p | discordant fam. |
|---|---|---|---|---|---|---|
| Gemma | 0.041 [0.009, 0.078] | 0.0284 | 17 | -0.031 [-0.058, -0.011] | 0.0020 | 10 |
| gpt-oss | 0.019 [-0.013, 0.053] | 0.3447 | 13 | -0.022 [-0.047, -0.003] | 0.0625 | 5 |
| Glimmer | 0.027 [0.003, 0.058] | 0.0781 | 7 | -0.017 [-0.042, 0.000] | 0.2500 | 3 |
| Qwen low | 0.037 [0.013, 0.069] | 0.0022 | 13 | -0.022 [-0.045, -0.005] | 0.0312 | 6 |
| Qwen none | 0.059 [0.023, 0.102] | 0.0021 | 26 | -0.053 [-0.087, -0.025] | 0.0001 | 17 |

Full per-method, per-rule table (supplement): `A1_bands.csv`; all paired contrasts: `A1_bands_contrasts.csv`.
