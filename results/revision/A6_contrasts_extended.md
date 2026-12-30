# REVISION R1 — post hoc analysis of archived outputs (Phase A/B)

## A6. Prespecified contrasts with raw p, discordant families and relative reductions

Estimates, CIs, raw and Holm p are the frozen values, recomputed with the frozen procedure (seed 0) and checked against every printed archived value: **225/225 match**. Relative reduction (FD contrasts) = (FD_comparator − FD_ANCHOR)/FD_comparator with a family-bootstrap 95% CI (2,000 resamples, seed 20261228; new, post hoc). Floor binding = raw p equals the Monte Carlo floor 1/10,001 (printed 0.0001; Holm ×5 = 0.0005).


### test

| hypothesis | config | diff [95% CI] | raw p | Holm p | floor binding | discordant fam. | relative reduction [95% CI] | archived verdict |
|---|---|---|---|---|---|---|---|---|
| H1a | Gemma | -0.044 [-0.060, -0.028] | 0.0001 | 0.0005 | yes | 56 | 0.910 [0.832, 0.958] | supported |
| H1a | gpt-oss | -0.047 [-0.065, -0.031] | 0.0001 | 0.0005 | yes | 58 | 0.942 [0.876, 0.983] | supported |
| H1a | Glimmer | -0.035 [-0.050, -0.020] | 0.0001 | 0.0005 | yes | 26 | 0.990 [0.961, 1.000] | supported |
| H1a | Qwen low | -0.063 [-0.080, -0.047] | 0.0001 | 0.0005 | yes | 113 | 0.874 [0.800, 0.929] | supported |
| H1a | Qwen none | -0.117 [-0.136, -0.097] | 0.0001 | 0.0005 | yes | 201 | 0.892 [0.842, 0.932] | supported |
| H1b | Gemma | -0.015 [-0.026, -0.006] | 0.0078 | 0.0391 | no | 8 | 1.000 [1.000, 1.000] | supported |
| H1b | gpt-oss | -0.011 [-0.021, -0.004] | 0.0312 | 0.1250 | no | 6 | 1.000 [1.000, 1.000] | not supported |
| H1b | Glimmer | 0.000 [-0.013, 0.013] | 1.0000 | 1.0000 | no | 0 |  | not supported (0 discordant families) |
| H1b | Qwen low | -0.004 [-0.020, 0.011] | 0.6250 | 1.0000 | no | 4 | 0.667 [-1.000, 1.000] | not supported (4 discordant families) |
| H1b | Qwen none | -0.017 [-0.032, -0.004] | 0.0352 | 0.1250 | no | 15 | 0.750 [0.250, 1.000] | not supported |
| H2 | Gemma | 0.960 [0.933, 0.982] | 0.0001 | 0.0005 | yes | 229 |  | supported |
| H2 | gpt-oss | 0.907 [0.874, 0.938] | 0.0001 | 0.0005 | yes | 226 |  | supported |
| H2 | Glimmer | 0.992 [0.983, 1.000] | 0.0001 | 0.0005 | yes | 236 |  | supported |
| H2 | Qwen low | 0.942 [0.916, 0.965] | 0.0001 | 0.0005 | yes | 231 |  | supported |
| H2 | Qwen none | 0.838 [0.787, 0.887] | 0.0001 | 0.0005 | yes | 205 |  | supported |
| H2b | Gemma | 0.265 [0.220, 0.309] | 0.0001 | 0.0005 | yes | 135 |  | supported |
| H2b | gpt-oss | 0.263 [0.213, 0.310] | 0.0001 | 0.0005 | yes | 134 |  | supported |
| H2b | Glimmer | 0.191 [0.153, 0.230] | 0.0001 | 0.0005 | yes | 79 |  | supported |
| H2b | Qwen low | 0.291 [0.244, 0.337] | 0.0001 | 0.0005 | yes | 140 |  | supported |
| H2b | Qwen none | 0.302 [0.253, 0.346] | 0.0001 | 0.0005 | yes | 140 |  | supported |
| H3 | Gemma | -0.015 [-0.042, 0.013] | 0.3438 | n/a | no | 103 |  | not shown |
| H3 | gpt-oss | 0.003 [-0.024, 0.029] | 0.8619 | n/a | no | 158 |  | not shown |
| H3 | Glimmer | -0.019 [-0.042, 0.002] | 0.0933 | n/a | no | 92 |  | not shown |
| H3 | Qwen low | -0.010 [-0.033, 0.013] | 0.4164 | n/a | no | 113 |  | not shown |
| H3 | Qwen none | -0.019 [-0.047, 0.010] | 0.2014 | n/a | no | 110 |  | not shown |
| H5-exact | Gemma | 0.126 [0.096, 0.155] | 0.0001 | 0.0005 | yes | 278 |  | supported |
| H5-exact | gpt-oss | 0.070 [0.048, 0.091] | 0.0001 | 0.0005 | yes | 234 |  | supported |
| H5-exact | Glimmer | 0.049 [0.023, 0.075] | 0.0003 | 0.0005 | no | 122 |  | supported |
| H5-exact | Qwen low | 0.122 [0.097, 0.147] | 0.0001 | 0.0005 | yes | 236 |  | supported |
| H5-exact | Qwen none | 0.150 [0.122, 0.177] | 0.0001 | 0.0005 | yes | 288 |  | supported |
| H5-falsedet | Gemma | -0.052 [-0.069, -0.036] | 0.0001 | 0.0005 | yes | 70 | 0.923 [0.863, 0.963] | supported |
| H5-falsedet | gpt-oss | -0.028 [-0.036, -0.020] | 0.0001 | 0.0005 | yes | 60 | 0.905 [0.822, 0.972] | supported |
| H5-falsedet | Glimmer | -0.037 [-0.053, -0.022] | 0.0001 | 0.0005 | yes | 26 | 0.990 [0.965, 1.000] | supported |
| H5-falsedet | Qwen low | -0.050 [-0.065, -0.035] | 0.0001 | 0.0005 | yes | 66 | 0.846 [0.762, 0.908] | supported |
| H5-falsedet | Qwen none | -0.100 [-0.119, -0.083] | 0.0001 | 0.0005 | yes | 162 | 0.877 [0.823, 0.920] | supported |
| S1a | Gemma | -0.048 [-0.065, -0.032] | 0.0001 | 0.0005 | yes | 47 | 1.000 [1.000, 1.000] | supported |
| S1a | gpt-oss | -0.049 [-0.067, -0.033] | 0.0001 | 0.0005 | yes | 55 | 0.986 [0.958, 1.000] | supported |
| S1a | Glimmer | -0.035 [-0.050, -0.020] | 0.0001 | 0.0005 | yes | 25 | 1.000 [1.000, 1.000] | supported |
| S1a | Qwen low | -0.071 [-0.087, -0.055] | 0.0001 | 0.0005 | yes | 101 | 0.980 [0.957, 0.995] | supported |
| S1a | Qwen none | -0.124 [-0.143, -0.105] | 0.0001 | 0.0005 | yes | 195 | 0.948 [0.917, 0.972] | supported |
| S1b | Gemma | -0.015 [-0.026, -0.006] | 0.0078 | 0.0391 | no | 8 | 1.000 [1.000, 1.000] | supported |
| S1b | gpt-oss | -0.011 [-0.021, -0.004] | 0.0312 | 0.1250 | no | 6 | 1.000 [1.000, 1.000] | not supported |
| S1b | Glimmer | 0.000 [-0.013, 0.013] | 1.0000 | 1.0000 | no | 0 |  | not supported (0 discordant families) |
| S1b | Qwen low | -0.004 [-0.020, 0.011] | 0.6250 | 1.0000 | no | 4 | 0.667 [-1.000, 1.000] | not supported (4 discordant families) |
| S1b | Qwen none | -0.017 [-0.032, -0.004] | 0.0352 | 0.1250 | no | 15 | 0.750 [0.250, 1.000] | not supported |
| S2 | Gemma | 0.960 [0.933, 0.982] | 0.0001 | 0.0005 | yes | 229 |  | supported |
| S2 | gpt-oss | 0.907 [0.874, 0.938] | 0.0001 | 0.0005 | yes | 226 |  | supported |
| S2 | Glimmer | 0.992 [0.983, 1.000] | 0.0001 | 0.0005 | yes | 236 |  | supported |
| S2 | Qwen low | 0.944 [0.919, 0.967] | 0.0001 | 0.0005 | yes | 231 |  | supported |
| S2 | Qwen none | 0.841 [0.791, 0.889] | 0.0001 | 0.0005 | yes | 206 |  | supported |
| S2b | Gemma | 0.265 [0.220, 0.309] | 0.0001 | 0.0005 | yes | 135 |  | supported |
| S2b | gpt-oss | 0.263 [0.213, 0.310] | 0.0001 | 0.0005 | yes | 134 |  | supported |
| S2b | Glimmer | 0.191 [0.153, 0.230] | 0.0001 | 0.0005 | yes | 79 |  | supported |
| S2b | Qwen low | 0.293 [0.246, 0.338] | 0.0001 | 0.0005 | yes | 139 |  | supported |
| S2b | Qwen none | 0.304 [0.256, 0.349] | 0.0001 | 0.0005 | yes | 141 |  | supported |
| S5-exact | Gemma | 0.126 [0.096, 0.155] | 0.0001 | 0.0005 | yes | 278 |  | supported |
| S5-exact | gpt-oss | 0.070 [0.048, 0.091] | 0.0001 | 0.0005 | yes | 234 |  | supported |
| S5-exact | Glimmer | 0.049 [0.023, 0.075] | 0.0003 | 0.0005 | no | 122 |  | supported |
| S5-exact | Qwen low | 0.122 [0.098, 0.148] | 0.0001 | 0.0005 | yes | 236 |  | supported |
| S5-exact | Qwen none | 0.151 [0.122, 0.178] | 0.0001 | 0.0005 | yes | 288 |  | supported |
| S5-falsedet | Gemma | -0.057 [-0.073, -0.041] | 0.0001 | 0.0005 | yes | 68 | 1.000 [1.000, 1.000] | supported |
| S5-falsedet | gpt-oss | -0.030 [-0.038, -0.022] | 0.0001 | 0.0005 | yes | 63 | 0.976 [0.937, 1.000] | supported |
| S5-falsedet | Glimmer | -0.038 [-0.054, -0.022] | 0.0001 | 0.0005 | yes | 27 | 1.000 [1.000, 1.000] | supported |
| S5-falsedet | Qwen low | -0.056 [-0.071, -0.041] | 0.0001 | 0.0005 | yes | 73 | 0.975 [0.947, 0.994] | supported |
| S5-falsedet | Qwen none | -0.104 [-0.122, -0.086] | 0.0001 | 0.0005 | yes | 165 | 0.938 [0.903, 0.966] | supported |
| S0-exact | Gemma | 0.000 [0.000, 0.000] | 1.0000 | 1.0000 | no | 0 |  | descriptive |
| S0-exact | gpt-oss | 0.000 [0.000, 0.000] | 1.0000 | 1.0000 | no | 0 |  | descriptive |
| S0-exact | Glimmer | 0.000 [0.000, 0.000] | 1.0000 | 1.0000 | no | 0 |  | descriptive |
| S0-exact | Qwen low | 0.001 [0.000, 0.002] | 0.4910 | 1.0000 | no | 2 |  | descriptive |
| S0-exact | Qwen none | 0.005 [0.002, 0.008] | 0.0002 | 0.0010 | no | 13 |  | descriptive |
| S0-falsedet | Gemma | -0.004 [-0.007, -0.002] | 0.0005 | 0.0015 | no | 12 | 1.000 [1.000, 1.000] | descriptive |
| S0-falsedet | gpt-oss | -0.002 [-0.005, -0.000] | 0.0625 | 0.1250 | no | 5 | 0.750 [0.333, 1.000] | descriptive |
| S0-falsedet | Glimmer | -0.000 [-0.011, 0.010] | 1.0000 | 1.0000 | no | 1 | 1.000 [1.000, 1.000] | descriptive |
| S0-falsedet | Qwen low | -0.008 [-0.012, -0.004] | 0.0000 | 0.0002 | no | 16 | 0.840 [0.679, 0.964] | descriptive |
| S0-falsedet | Qwen none | -0.007 [-0.011, -0.004] | 0.0000 | 0.0002 | no | 16 | 0.513 [0.333, 0.677] | descriptive |

### test_hard

| hypothesis | config | diff [95% CI] | raw p | Holm p | floor binding | discordant fam. | relative reduction [95% CI] | archived verdict |
|---|---|---|---|---|---|---|---|---|
| H1a | Gemma | -0.087 [-0.106, -0.069] | 0.0001 | 0.0005 | yes | 120 | 0.843 [0.786, 0.890] | supported |
| H1a | gpt-oss | -0.077 [-0.096, -0.059] | 0.0001 | 0.0005 | yes | 117 | 0.822 [0.749, 0.880] | supported |
| H1a | Glimmer | -0.053 [-0.072, -0.036] | 0.0001 | 0.0005 | yes | 59 | 0.753 [0.649, 0.833] | supported |
| H1a | Qwen low | -0.103 [-0.123, -0.083] | 0.0001 | 0.0005 | yes | 153 | 0.842 [0.787, 0.889] | supported |
| H1a | Qwen none | -0.144 [-0.167, -0.122] | 0.0001 | 0.0005 | yes | 244 | 0.761 [0.706, 0.811] | supported |
| H1b | Gemma | -0.113 [-0.143, -0.083] | 0.0001 | 0.0005 | yes | 57 | 0.924 [0.840, 0.986] | supported |
| H1b | gpt-oss | -0.030 [-0.047, -0.014] | 0.0004 | 0.0012 | no | 21 | 0.842 [0.600, 1.000] | supported |
| H1b | Glimmer | -0.013 [-0.023, -0.004] | 0.0156 | 0.0312 | no | 8 | 0.875 [0.571, 1.000] | supported |
| H1b | Qwen low | 0.000 [-0.022, 0.022] | 1.0000 | 1.0000 | no | 31 | 0.000 [-1.000, 0.522] | not supported |
| H1b | Qwen none | -0.050 [-0.073, -0.029] | 0.0001 | 0.0005 | yes | 30 | 0.900 [0.727, 1.000] | supported |
| H2 | Gemma | 0.606 [0.553, 0.660] | 0.0001 | 0.0005 | yes | 179 |  | supported |
| H2 | gpt-oss | 0.535 [0.488, 0.588] | 0.0001 | 0.0005 | yes | 169 |  | supported |
| H2 | Glimmer | 0.852 [0.814, 0.889] | 0.0001 | 0.0005 | yes | 233 |  | supported |
| H2 | Qwen low | 0.895 [0.864, 0.925] | 0.0001 | 0.0005 | yes | 248 |  | supported |
| H2 | Qwen none | 0.723 [0.671, 0.772] | 0.0001 | 0.0005 | yes | 207 |  | supported |
| H2b | Gemma | 0.135 [0.082, 0.185] | 0.0002 | 0.0005 | no | 163 |  | supported |
| H2b | gpt-oss | 0.020 [-0.038, 0.078] | 0.5378 | 0.5378 | no | 173 |  | not supported |
| H2b | Glimmer | 0.207 [0.156, 0.257] | 0.0001 | 0.0005 | yes | 136 |  | supported |
| H2b | Qwen low | 0.339 [0.290, 0.388] | 0.0001 | 0.0005 | yes | 160 |  | supported |
| H2b | Qwen none | 0.266 [0.217, 0.314] | 0.0001 | 0.0005 | yes | 170 |  | supported |
| H3 | Gemma | 0.130 [0.089, 0.173] | 0.0001 | n/a | yes | 206 |  | non-inferior |
| H3 | gpt-oss | -0.004 [-0.034, 0.023] | 0.8025 | n/a | no | 179 |  | not shown |
| H3 | Glimmer | -0.006 [-0.038, 0.025] | 0.7237 | n/a | no | 128 |  | not shown |
| H3 | Qwen low | 0.011 [-0.017, 0.037] | 0.4476 | n/a | no | 147 |  | non-inferior |
| H3 | Qwen none | -0.057 [-0.083, -0.032] | 0.0002 | n/a | no | 132 |  | not shown |
| H5-exact | Gemma | 0.077 [0.048, 0.105] | 0.0001 | 0.0005 | yes | 251 |  | supported |
| H5-exact | gpt-oss | 0.042 [0.020, 0.061] | 0.0003 | 0.0006 | no | 210 |  | supported |
| H5-exact | Glimmer | 0.049 [0.017, 0.080] | 0.0029 | 0.0029 | no | 155 |  | supported |
| H5-exact | Qwen low | 0.129 [0.100, 0.159] | 0.0001 | 0.0005 | yes | 246 |  | supported |
| H5-exact | Qwen none | 0.149 [0.117, 0.179] | 0.0001 | 0.0005 | yes | 282 |  | supported |
| H5-falsedet | Gemma | -0.052 [-0.069, -0.037] | 0.0001 | 0.0005 | yes | 88 | 0.762 [0.659, 0.841] | supported |
| H5-falsedet | gpt-oss | -0.032 [-0.041, -0.023] | 0.0001 | 0.0005 | yes | 63 | 0.654 [0.553, 0.756] | supported |
| H5-falsedet | Glimmer | -0.051 [-0.069, -0.033] | 0.0001 | 0.0005 | yes | 37 | 0.745 [0.630, 0.831] | supported |
| H5-falsedet | Qwen low | -0.057 [-0.074, -0.039] | 0.0001 | 0.0005 | yes | 77 | 0.746 [0.638, 0.824] | supported |
| H5-falsedet | Qwen none | -0.116 [-0.135, -0.095] | 0.0001 | 0.0005 | yes | 180 | 0.718 [0.660, 0.774] | supported |
| S1a | Gemma | -0.092 [-0.110, -0.073] | 0.0001 | 0.0005 | yes | 117 | 0.888 [0.842, 0.927] | supported |
| S1a | gpt-oss | -0.078 [-0.097, -0.060] | 0.0001 | 0.0005 | yes | 116 | 0.830 [0.759, 0.887] | supported |
| S1a | Glimmer | -0.053 [-0.072, -0.036] | 0.0001 | 0.0005 | yes | 59 | 0.753 [0.649, 0.833] | supported |
| S1a | Qwen low | -0.108 [-0.129, -0.089] | 0.0001 | 0.0005 | yes | 156 | 0.887 [0.845, 0.924] | supported |
| S1a | Qwen none | -0.168 [-0.190, -0.148] | 0.0001 | 0.0005 | yes | 228 | 0.889 [0.854, 0.924] | supported |
| S1b | Gemma | -0.113 [-0.143, -0.083] | 0.0001 | 0.0005 | yes | 57 | 0.924 [0.840, 0.986] | supported |
| S1b | gpt-oss | -0.030 [-0.047, -0.014] | 0.0004 | 0.0012 | no | 21 | 0.842 [0.600, 1.000] | supported |
| S1b | Glimmer | -0.013 [-0.023, -0.004] | 0.0156 | 0.0312 | no | 8 | 0.875 [0.571, 1.000] | supported |
| S1b | Qwen low | -0.007 [-0.028, 0.011] | 0.5807 | 0.5807 | no | 28 | 0.235 [-0.545, 0.667] | not supported |
| S1b | Qwen none | -0.050 [-0.073, -0.029] | 0.0001 | 0.0005 | yes | 30 | 0.900 [0.727, 1.000] | supported |
| S2 | Gemma | 0.606 [0.553, 0.660] | 0.0001 | 0.0005 | yes | 179 |  | supported |
| S2 | gpt-oss | 0.530 [0.483, 0.583] | 0.0001 | 0.0005 | yes | 168 |  | supported |
| S2 | Glimmer | 0.852 [0.814, 0.889] | 0.0001 | 0.0005 | yes | 233 |  | supported |
| S2 | Qwen low | 0.895 [0.865, 0.925] | 0.0001 | 0.0005 | yes | 248 |  | supported |
| S2 | Qwen none | 0.723 [0.671, 0.772] | 0.0001 | 0.0005 | yes | 207 |  | supported |
| S2b | Gemma | 0.135 [0.082, 0.185] | 0.0002 | 0.0005 | no | 163 |  | supported |
| S2b | gpt-oss | 0.017 [-0.041, 0.074] | 0.6191 | 0.6191 | no | 174 |  | not supported |
| S2b | Glimmer | 0.207 [0.156, 0.257] | 0.0001 | 0.0005 | yes | 136 |  | supported |
| S2b | Qwen low | 0.339 [0.288, 0.389] | 0.0001 | 0.0005 | yes | 161 |  | supported |
| S2b | Qwen none | 0.268 [0.219, 0.317] | 0.0001 | 0.0005 | yes | 171 |  | supported |
| S5-exact | Gemma | 0.077 [0.048, 0.105] | 0.0001 | 0.0005 | yes | 251 |  | supported |
| S5-exact | gpt-oss | 0.038 [0.017, 0.057] | 0.0004 | 0.0008 | no | 213 |  | supported |
| S5-exact | Glimmer | 0.049 [0.017, 0.080] | 0.0029 | 0.0029 | no | 155 |  | supported |
| S5-exact | Qwen low | 0.129 [0.100, 0.160] | 0.0001 | 0.0005 | yes | 245 |  | supported |
| S5-exact | Qwen none | 0.151 [0.120, 0.183] | 0.0001 | 0.0005 | yes | 284 |  | supported |
| S5-falsedet | Gemma | -0.057 [-0.074, -0.042] | 0.0001 | 0.0005 | yes | 80 | 0.831 [0.749, 0.893] | supported |
| S5-falsedet | gpt-oss | -0.032 [-0.041, -0.024] | 0.0001 | 0.0005 | yes | 65 | 0.669 [0.571, 0.771] | supported |
| S5-falsedet | Glimmer | -0.051 [-0.069, -0.033] | 0.0001 | 0.0005 | yes | 37 | 0.745 [0.630, 0.831] | supported |
| S5-falsedet | Qwen low | -0.061 [-0.079, -0.043] | 0.0001 | 0.0005 | yes | 81 | 0.816 [0.733, 0.877] | supported |
| S5-falsedet | Qwen none | -0.118 [-0.138, -0.099] | 0.0001 | 0.0005 | yes | 178 | 0.849 [0.799, 0.897] | supported |
| S0-exact | Gemma | 0.000 [0.000, 0.000] | 1.0000 | 1.0000 | no | 0 |  | descriptive |
| S0-exact | gpt-oss | -0.004 [-0.007, -0.002] | 0.0016 | 0.0064 | no | 10 |  | descriptive |
| S0-exact | Glimmer | 0.000 [0.000, 0.000] | 1.0000 | 1.0000 | no | 0 |  | descriptive |
| S0-exact | Qwen low | 0.001 [-0.001, 0.003] | 0.7225 | 1.0000 | no | 8 |  | descriptive |
| S0-exact | Qwen none | 0.030 [0.025, 0.036] | 0.0001 | 0.0005 | yes | 86 |  | descriptive |
| S0-falsedet | Gemma | -0.005 [-0.007, -0.002] | 0.0002 | 0.0010 | no | 13 | 0.289 [0.158, 0.434] | descriptive |
| S0-falsedet | gpt-oss | -0.001 [-0.012, 0.010] | 0.5000 | 1.0000 | no | 2 | 0.043 [0.000, 0.111] | descriptive |
| S0-falsedet | Glimmer | 0.000 [-0.010, 0.010] | 1.0000 | 1.0000 | no | 0 | 0.000 [0.000, 0.000] | descriptive |
| S0-falsedet | Qwen low | -0.005 [-0.009, -0.003] | 0.0002 | 0.0010 | no | 13 | 0.283 [0.158, 0.413] | descriptive |
| S0-falsedet | Qwen none | -0.024 [-0.030, -0.019] | 0.0001 | 0.0005 | yes | 64 | 0.536 [0.440, 0.644] | descriptive |

### test_stress

| hypothesis | config | diff [95% CI] | raw p | Holm p | floor binding | discordant fam. | relative reduction [95% CI] | archived verdict |
|---|---|---|---|---|---|---|---|---|
| H1a | Gemma | -0.046 [-0.081, -0.017] | 0.0078 | 0.0078 | no | 13 | 0.900 [0.706, 0.983] | supported |
| H1a | gpt-oss | -0.062 [-0.096, -0.032] | 0.0001 | 0.0005 | yes | 19 | 0.980 [0.914, 1.000] | supported |
| H1a | Glimmer | -0.047 [-0.080, -0.019] | 0.0020 | 0.0039 | no | 10 | 1.000 [1.000, 1.000] | supported |
| H1a | Qwen low | -0.062 [-0.095, -0.032] | 0.0002 | 0.0006 | no | 33 | 0.814 [0.619, 0.932] | supported |
| H1a | Qwen none | -0.151 [-0.192, -0.114] | 0.0001 | 0.0005 | yes | 59 | 0.929 [0.857, 0.982] | supported |
| H1b | Gemma | 0.000 [-0.038, 0.038] | 1.0000 | 1.0000 | no | 0 |  | not supported (0 discordant families) |
| H1b | gpt-oss | 0.000 [-0.038, 0.038] | 1.0000 | 1.0000 | no | 0 |  | not supported (0 discordant families) |
| H1b | Glimmer | 0.000 [-0.038, 0.038] | 1.0000 | 1.0000 | no | 0 |  | not supported (0 discordant families) |
| H1b | Qwen low | 0.000 [-0.038, 0.038] | 1.0000 | 1.0000 | no | 0 |  | not supported (0 discordant families) |
| H1b | Qwen none | -0.010 [-0.056, 0.028] | 0.5000 | 1.0000 | no | 2 | 1.000 [1.000, 1.000] | not supported (2 discordant families) |
| H2 | Gemma | 0.888 [0.819, 0.944] | 0.0001 | 0.0005 | yes | 87 |  | supported |
| H2 | gpt-oss | 0.888 [0.831, 0.938] | 0.0001 | 0.0005 | yes | 91 |  | supported |
| H2 | Glimmer | 0.989 [0.971, 1.000] | 0.0001 | 0.0005 | yes | 100 |  | supported |
| H2 | Qwen low | 0.916 [0.865, 0.960] | 0.0001 | 0.0005 | yes | 94 |  | supported |
| H2 | Qwen none | 0.815 [0.734, 0.885] | 0.0001 | 0.0005 | yes | 81 |  | supported |
| H2b | Gemma | 0.168 [0.063, 0.262] | 0.0018 | 0.0018 | no | 51 |  | supported |
| H2b | gpt-oss | 0.178 [0.082, 0.277] | 0.0008 | 0.0016 | no | 48 |  | supported |
| H2b | Glimmer | 0.178 [0.112, 0.245] | 0.0001 | 0.0005 | yes | 27 |  | supported |
| H2b | Qwen low | 0.262 [0.181, 0.344] | 0.0001 | 0.0005 | yes | 45 |  | supported |
| H2b | Qwen none | 0.209 [0.117, 0.297] | 0.0002 | 0.0006 | no | 48 |  | supported |
| H3 | Gemma | -0.009 [-0.066, 0.043] | 0.8147 | n/a | no | 32 |  | not shown |
| H3 | gpt-oss | 0.020 [-0.033, 0.072] | 0.5125 | n/a | no | 45 |  | not shown |
| H3 | Glimmer | 0.016 [-0.011, 0.039] | 0.3245 | n/a | no | 24 |  | non-inferior |
| H3 | Qwen low | 0.004 [-0.031, 0.041] | 0.9087 | n/a | no | 32 |  | not shown |
| H3 | Qwen none | -0.020 [-0.075, 0.034] | 0.5337 | n/a | no | 35 |  | not shown |
| H5-exact | Gemma | 0.154 [0.089, 0.218] | 0.0001 | 0.0005 | yes | 86 |  | supported |
| H5-exact | gpt-oss | 0.062 [0.026, 0.096] | 0.0009 | 0.0016 | no | 56 |  | supported |
| H5-exact | Glimmer | 0.083 [0.035, 0.138] | 0.0008 | 0.0016 | no | 27 |  | supported |
| H5-exact | Qwen low | 0.155 [0.107, 0.206] | 0.0001 | 0.0005 | yes | 72 |  | supported |
| H5-exact | Qwen none | 0.192 [0.127, 0.248] | 0.0001 | 0.0005 | yes | 83 |  | supported |
| H5-falsedet | Gemma | -0.059 [-0.096, -0.028] | 0.0006 | 0.0012 | no | 21 | 0.920 [0.786, 0.985] | supported |
| H5-falsedet | gpt-oss | -0.024 [-0.037, -0.014] | 0.0000 | 0.0002 | no | 16 | 0.950 [0.824, 1.000] | supported |
| H5-falsedet | Glimmer | -0.045 [-0.077, -0.019] | 0.0156 | 0.0156 | no | 7 | 1.000 [1.000, 1.000] | supported |
| H5-falsedet | Qwen low | -0.058 [-0.087, -0.031] | 0.0001 | 0.0004 | yes | 22 | 0.804 [0.644, 0.925] | supported |
| H5-falsedet | Qwen none | -0.126 [-0.163, -0.089] | 0.0001 | 0.0004 | yes | 49 | 0.916 [0.831, 0.978] | supported |
| S1a | Gemma | -0.051 [-0.085, -0.022] | 0.0020 | 0.0039 | no | 10 | 1.000 [1.000, 1.000] | supported |
| S1a | gpt-oss | -0.063 [-0.097, -0.033] | 0.0001 | 0.0005 | yes | 18 | 1.000 [1.000, 1.000] | supported |
| S1a | Glimmer | -0.047 [-0.080, -0.019] | 0.0020 | 0.0039 | no | 10 | 1.000 [1.000, 1.000] | supported |
| S1a | Qwen low | -0.074 [-0.105, -0.047] | 0.0001 | 0.0005 | yes | 29 | 0.983 [0.947, 1.000] | supported |
| S1a | Qwen none | -0.159 [-0.199, -0.123] | 0.0001 | 0.0005 | yes | 58 | 0.976 [0.934, 1.000] | supported |
| S1b | Gemma | 0.000 [-0.038, 0.038] | 1.0000 | 1.0000 | no | 0 |  | not supported (0 discordant families) |
| S1b | gpt-oss | 0.000 [-0.038, 0.038] | 1.0000 | 1.0000 | no | 0 |  | not supported (0 discordant families) |
| S1b | Glimmer | 0.000 [-0.038, 0.038] | 1.0000 | 1.0000 | no | 0 |  | not supported (0 discordant families) |
| S1b | Qwen low | 0.000 [-0.038, 0.038] | 1.0000 | 1.0000 | no | 0 |  | not supported (0 discordant families) |
| S1b | Qwen none | -0.010 [-0.056, 0.028] | 0.5000 | 1.0000 | no | 2 | 1.000 [1.000, 1.000] | not supported (2 discordant families) |
| S2 | Gemma | 0.888 [0.819, 0.944] | 0.0001 | 0.0005 | yes | 87 |  | supported |
| S2 | gpt-oss | 0.888 [0.831, 0.938] | 0.0001 | 0.0005 | yes | 91 |  | supported |
| S2 | Glimmer | 0.989 [0.971, 1.000] | 0.0001 | 0.0005 | yes | 100 |  | supported |
| S2 | Qwen low | 0.916 [0.865, 0.960] | 0.0001 | 0.0005 | yes | 94 |  | supported |
| S2 | Qwen none | 0.815 [0.734, 0.885] | 0.0001 | 0.0005 | yes | 81 |  | supported |
| S2b | Gemma | 0.168 [0.063, 0.262] | 0.0018 | 0.0018 | no | 51 |  | supported |
| S2b | gpt-oss | 0.178 [0.082, 0.277] | 0.0008 | 0.0016 | no | 48 |  | supported |
| S2b | Glimmer | 0.178 [0.112, 0.245] | 0.0001 | 0.0005 | yes | 27 |  | supported |
| S2b | Qwen low | 0.262 [0.181, 0.344] | 0.0001 | 0.0005 | yes | 45 |  | supported |
| S2b | Qwen none | 0.209 [0.117, 0.297] | 0.0002 | 0.0006 | no | 48 |  | supported |
| S5-exact | Gemma | 0.154 [0.089, 0.218] | 0.0001 | 0.0005 | yes | 86 |  | supported |
| S5-exact | gpt-oss | 0.062 [0.026, 0.096] | 0.0009 | 0.0016 | no | 56 |  | supported |
| S5-exact | Glimmer | 0.083 [0.035, 0.138] | 0.0008 | 0.0016 | no | 27 |  | supported |
| S5-exact | Qwen low | 0.155 [0.107, 0.206] | 0.0001 | 0.0005 | yes | 72 |  | supported |
| S5-exact | Qwen none | 0.192 [0.127, 0.248] | 0.0001 | 0.0005 | yes | 83 |  | supported |
| S5-falsedet | Gemma | -0.064 [-0.100, -0.034] | 0.0001 | 0.0005 | yes | 19 | 1.000 [1.000, 1.000] | supported |
| S5-falsedet | gpt-oss | -0.026 [-0.038, -0.014] | 0.0001 | 0.0005 | yes | 17 | 1.000 [1.000, 1.000] | supported |
| S5-falsedet | Glimmer | -0.045 [-0.077, -0.019] | 0.0156 | 0.0156 | no | 7 | 1.000 [1.000, 1.000] | supported |
| S5-falsedet | Qwen low | -0.069 [-0.101, -0.041] | 0.0001 | 0.0005 | yes | 24 | 0.982 [0.938, 1.000] | supported |
| S5-falsedet | Qwen none | -0.132 [-0.169, -0.097] | 0.0001 | 0.0005 | yes | 48 | 0.972 [0.921, 1.000] | supported |
| S0-exact | Gemma | 0.000 [0.000, 0.000] | 1.0000 | 1.0000 | no | 0 |  | descriptive |
| S0-exact | gpt-oss | 0.000 [0.000, 0.000] | 1.0000 | 1.0000 | no | 0 |  | descriptive |
| S0-exact | Glimmer | 0.000 [0.000, 0.000] | 1.0000 | 1.0000 | no | 0 |  | descriptive |
| S0-exact | Qwen low | 0.000 [0.000, 0.000] | 1.0000 | 1.0000 | no | 0 |  | descriptive |
| S0-exact | Qwen none | 0.003 [0.000, 0.006] | 0.5050 | 1.0000 | no | 2 |  | descriptive |
| S0-falsedet | Gemma | -0.005 [-0.046, 0.032] | 0.1250 | 0.3750 | no | 4 | 1.000 [1.000, 1.000] | descriptive |
| S0-falsedet | gpt-oss | -0.001 [-0.040, 0.036] | 1.0000 | 1.0000 | no | 1 | 1.000 [1.000, 1.000] | descriptive |
| S0-falsedet | Glimmer | 0.000 [-0.037, 0.037] | 1.0000 | 1.0000 | no | 0 |  | descriptive |
| S0-falsedet | Qwen low | -0.013 [-0.024, -0.004] | 0.0156 | 0.0781 | no | 7 | 0.909 [0.667, 1.000] | descriptive |
| S0-falsedet | Qwen none | -0.008 [-0.015, -0.001] | 0.0625 | 0.2500 | no | 5 | 0.667 [0.273, 1.000] | descriptive |
