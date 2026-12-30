# REVISION R1 — post hoc analysis of archived outputs (Phase A/B)

## A5. ANCHOR-onset (post hoc EXPLORATORY executor; designed after seeing the subgroup result; never replaces the frozen executor)

Same archived extractions as frozen ANCHOR, repeat 0. Primary gold = `gold`; ever-before gold = `gold_sens_ever`. ANCHOR@ever = archived frozen run with the ever-before registry.

### test

| configuration | subset | n | ANCHOR exact | ANCHOR-onset exact | ANCHOR FD | ANCHOR-onset FD | ANCHOR-onset exact vs ever gold | ANCHOR@ever exact vs ever gold | changed preds |
|---|---|---|---|---|---|---|---|---|---|
| Gemma | onset subgroup | 215 | 0.163 | 1.000 | 0.000 | 0.000 | 0.735 | 0.219 | 180 |
| Gemma | outside subgroup | 2545 | 0.995 | 0.995 | 0.005 | 0.005 | 0.995 | 0.995 | 0 |
| Gemma | all cases | 2760 | 0.930 | 0.996 | 0.004 | 0.004 | 0.975 | 0.935 | 180 |
| gpt-oss | onset subgroup | 215 | 0.284 | 0.963 | 0.009 | 0.033 | 0.702 | 0.326 | 157 |
| gpt-oss | outside subgroup | 2545 | 0.974 | 0.976 | 0.002 | 0.002 | 0.976 | 0.974 | 4 |
| gpt-oss | all cases | 2760 | 0.921 | 0.975 | 0.003 | 0.005 | 0.954 | 0.924 | 161 |
| Glimmer | onset subgroup | 215 | 0.516 | 1.000 | 0.000 | 0.000 | 0.735 | 0.516 | 104 |
| Glimmer | outside subgroup | 2545 | 0.999 | 0.999 | 0.000 | 0.000 | 0.999 | 0.999 | 0 |
| Glimmer | all cases | 2760 | 0.962 | 0.999 | 0.000 | 0.000 | 0.979 | 0.962 | 104 |
| Qwen low | onset subgroup | 215 | 0.488 | 0.977 | 0.014 | 0.014 | 0.712 | 0.502 | 106 |
| Qwen low | outside subgroup | 2545 | 0.976 | 0.978 | 0.009 | 0.009 | 0.978 | 0.976 | 4 |
| Qwen low | all cases | 2760 | 0.938 | 0.978 | 0.009 | 0.009 | 0.957 | 0.939 | 110 |
| Qwen none | onset subgroup | 215 | 0.223 | 0.972 | 0.028 | 0.028 | 0.707 | 0.279 | 161 |
| Qwen none | outside subgroup | 2545 | 0.953 | 0.953 | 0.013 | 0.013 | 0.953 | 0.953 | 0 |
| Qwen none | all cases | 2760 | 0.896 | 0.954 | 0.014 | 0.014 | 0.934 | 0.900 | 161 |

### test_hard

| configuration | subset | n | ANCHOR exact | ANCHOR-onset exact | ANCHOR FD | ANCHOR-onset FD | ANCHOR-onset exact vs ever gold | ANCHOR@ever exact vs ever gold | changed preds |
|---|---|---|---|---|---|---|---|---|---|
| Gemma | onset subgroup | 233 | 0.215 | 0.854 | 0.000 | 0.000 | 0.682 | 0.240 | 159 |
| Gemma | outside subgroup | 2527 | 0.746 | 0.746 | 0.018 | 0.018 | 0.746 | 0.746 | 0 |
| Gemma | all cases | 2760 | 0.701 | 0.755 | 0.016 | 0.016 | 0.741 | 0.704 | 159 |
| gpt-oss | onset subgroup | 233 | 0.223 | 0.845 | 0.000 | 0.000 | 0.678 | 0.253 | 172 |
| gpt-oss | outside subgroup | 2527 | 0.736 | 0.736 | 0.018 | 0.018 | 0.736 | 0.736 | 0 |
| gpt-oss | all cases | 2760 | 0.692 | 0.745 | 0.017 | 0.017 | 0.731 | 0.695 | 172 |
| Glimmer | onset subgroup | 233 | 0.313 | 1.000 | 0.000 | 0.000 | 0.730 | 0.339 | 160 |
| Glimmer | outside subgroup | 2527 | 0.945 | 0.945 | 0.019 | 0.019 | 0.945 | 0.945 | 0 |
| Glimmer | all cases | 2760 | 0.891 | 0.949 | 0.017 | 0.017 | 0.926 | 0.893 | 160 |
| Qwen low | onset subgroup | 233 | 0.494 | 0.983 | 0.009 | 0.009 | 0.725 | 0.502 | 114 |
| Qwen low | outside subgroup | 2527 | 0.960 | 0.960 | 0.020 | 0.020 | 0.960 | 0.960 | 0 |
| Qwen low | all cases | 2760 | 0.920 | 0.962 | 0.019 | 0.019 | 0.940 | 0.921 | 114 |
| Qwen none | onset subgroup | 233 | 0.258 | 0.979 | 0.004 | 0.004 | 0.725 | 0.300 | 169 |
| Qwen none | outside subgroup | 2527 | 0.844 | 0.844 | 0.049 | 0.049 | 0.844 | 0.844 | 0 |
| Qwen none | all cases | 2760 | 0.795 | 0.856 | 0.045 | 0.045 | 0.834 | 0.799 | 169 |

### test_stress

| configuration | subset | n | ANCHOR exact | ANCHOR-onset exact | ANCHOR FD | ANCHOR-onset FD | ANCHOR-onset exact vs ever gold | ANCHOR@ever exact vs ever gold | changed preds |
|---|---|---|---|---|---|---|---|---|---|
| Gemma | onset subgroup | 65 | 0.000 | 1.000 | 0.000 | 0.000 | 0.400 | 0.062 | 65 |
| Gemma | outside subgroup | 715 | 0.994 | 0.994 | 0.006 | 0.006 | 0.994 | 0.994 | 0 |
| Gemma | all cases | 780 | 0.912 | 0.995 | 0.005 | 0.005 | 0.945 | 0.917 | 65 |
| gpt-oss | onset subgroup | 65 | 0.277 | 1.000 | 0.000 | 0.000 | 0.400 | 0.308 | 47 |
| gpt-oss | outside subgroup | 715 | 0.972 | 0.973 | 0.001 | 0.001 | 0.973 | 0.972 | 1 |
| gpt-oss | all cases | 780 | 0.914 | 0.976 | 0.001 | 0.001 | 0.926 | 0.917 | 48 |
| Glimmer | onset subgroup | 65 | 0.800 | 1.000 | 0.000 | 0.000 | 0.400 | 0.815 | 13 |
| Glimmer | outside subgroup | 715 | 0.999 | 0.999 | 0.000 | 0.000 | 0.999 | 0.999 | 0 |
| Glimmer | all cases | 780 | 0.982 | 0.999 | 0.000 | 0.000 | 0.949 | 0.983 | 13 |
| Qwen low | onset subgroup | 65 | 0.600 | 0.969 | 0.000 | 0.000 | 0.400 | 0.631 | 24 |
| Qwen low | outside subgroup | 715 | 0.965 | 0.966 | 0.015 | 0.015 | 0.966 | 0.965 | 1 |
| Qwen low | all cases | 780 | 0.935 | 0.967 | 0.014 | 0.014 | 0.919 | 0.937 | 25 |
| Qwen none | onset subgroup | 65 | 0.031 | 0.985 | 0.000 | 0.000 | 0.400 | 0.092 | 63 |
| Qwen none | outside subgroup | 715 | 0.952 | 0.952 | 0.013 | 0.013 | 0.952 | 0.952 | 0 |
| Qwen none | all cases | 780 | 0.876 | 0.955 | 0.012 | 0.012 | 0.906 | 0.881 | 63 |

### Paired ANCHOR-onset − frozen ANCHOR (natural test; descriptive; bootstrap CI, raw p)

| configuration | subset | exact diff [95% CI] | p | FD diff [95% CI] | p |
|---|---|---|---|---|---|
| Gemma | onset subgroup | 0.837 [0.804, 0.869] | 0.0001 | 0.000 [0.000, 0.000] | 1.0000 |
| Gemma | all cases | 0.065 [0.048, 0.082] | 0.0001 | 0.000 [0.000, 0.000] | 1.0000 |
| gpt-oss | onset subgroup | 0.679 [0.636, 0.724] | 0.0001 | 0.023 [0.005, 0.043] | 0.0625 |
| gpt-oss | all cases | 0.054 [0.040, 0.068] | 0.0001 | 0.002 [0.000, 0.004] | 0.0625 |
| Glimmer | onset subgroup | 0.484 [0.401, 0.571] | 0.0001 | 0.000 [0.000, 0.000] | 1.0000 |
| Glimmer | all cases | 0.038 [0.027, 0.049] | 0.0001 | 0.000 [0.000, 0.000] | 1.0000 |
| Qwen low | onset subgroup | 0.488 [0.429, 0.552] | 0.0001 | 0.000 [0.000, 0.000] | 1.0000 |
| Qwen low | all cases | 0.039 [0.029, 0.051] | 0.0001 | 0.000 [0.000, 0.000] | 1.0000 |
| Qwen none | onset subgroup | 0.749 [0.663, 0.824] | 0.0001 | 0.000 [0.000, 0.000] | 1.0000 |
| Qwen none | all cases | 0.058 [0.042, 0.075] | 0.0001 | 0.000 [0.000, 0.000] | 1.0000 |
