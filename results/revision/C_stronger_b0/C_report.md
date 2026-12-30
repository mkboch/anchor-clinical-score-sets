# REVISION R1 — new runs under revision freeze e6d862308e1d97c747a0064328f55086c3ffb27f10140e2e3d2d547018efbfb8 (Phase C)

## Phase C report: stronger direct baselines (prespecified secondary analyses, frozen after the original results were known; the original confirmatory results stand unchanged)

### test (analysis set)

| hypothesis | config | diff [95% CI] | raw p | Holm p | discordant fam. | verdict |
|---|---|---|---|---|---|---|
| H1a-FS | Gemma | -0.037 [-0.053, -0.021] | 0.0001 | 0.0005 | 44 | supported |
| H1a-FS | gpt-oss | -0.060 [-0.077, -0.044] | 0.0001 | 0.0005 | 92 | supported |
| H1a-FS | Glimmer | -0.042 [-0.057, -0.026] | 0.0001 | 0.0005 | 35 | supported |
| H1a-FS | Qwen low | -0.044 [-0.061, -0.029] | 0.0001 | 0.0005 | 76 | supported |
| H1a-FS | Qwen none | -0.133 [-0.154, -0.113] | 0.0001 | 0.0005 | 211 | supported |
| H1a-SC-union | Gemma | -0.033 [-0.049, -0.017] | 0.0001 | 0.0005 | 38 | supported |
| H1a-SC-union | gpt-oss | -0.024 [-0.036, -0.011] | 0.0001 | 0.0005 | 25 | supported |
| H1a-SC-union | Glimmer | -0.031 [-0.045, -0.017] | 0.0001 | 0.0005 | 21 | supported |
| H1a-SC-union | Qwen low | -0.014 [-0.025, -0.003] | 0.0148 | 0.0148 | 42 | supported |
| H1a-SC-union | Qwen none | -0.021 [-0.035, -0.006] | 0.0057 | 0.0114 | 66 | supported |
| H1a-SC-majority | Gemma | -0.042 [-0.058, -0.025] | 0.0001 | 0.0005 | 53 | supported |
| H1a-SC-majority | gpt-oss | -0.037 [-0.053, -0.022] | 0.0001 | 0.0005 | 41 | supported |
| H1a-SC-majority | Glimmer | -0.034 [-0.049, -0.019] | 0.0001 | 0.0005 | 21 | supported |
| H1a-SC-majority | Qwen low | -0.047 [-0.064, -0.030] | 0.0001 | 0.0005 | 77 | supported |
| H1a-SC-majority | Qwen none | -0.090 [-0.108, -0.072] | 0.0001 | 0.0005 | 163 | supported |
| H2b-FS | Gemma | 0.176 [0.134, 0.219] | 0.0001 | 0.0005 |  | supported |
| H2b-FS | gpt-oss | 0.274 [0.222, 0.326] | 0.0001 | 0.0005 |  | supported |
| H2b-FS | Glimmer | 0.191 [0.153, 0.234] | 0.0001 | 0.0005 |  | supported |
| H2b-FS | Qwen low | 0.244 [0.202, 0.287] | 0.0001 | 0.0005 |  | supported |
| H2b-FS | Qwen none | 0.296 [0.249, 0.343] | 0.0001 | 0.0005 |  | supported |
| H2b-SC-union | Gemma | 0.362 [0.310, 0.410] | 0.0001 | 0.0005 |  | supported |
| H2b-SC-union | gpt-oss | 0.355 [0.305, 0.403] | 0.0001 | 0.0005 |  | supported |
| H2b-SC-union | Glimmer | 0.250 [0.205, 0.294] | 0.0001 | 0.0005 |  | supported |
| H2b-SC-union | Qwen low | 0.396 [0.344, 0.443] | 0.0001 | 0.0005 |  | supported |
| H2b-SC-union | Qwen none | 0.368 [0.317, 0.416] | 0.0001 | 0.0005 |  | supported |
| H2b-SC-majority | Gemma | 0.238 [0.194, 0.283] | 0.0001 | 0.0005 |  | supported |
| H2b-SC-majority | gpt-oss | 0.193 [0.148, 0.238] | 0.0001 | 0.0005 |  | supported |
| H2b-SC-majority | Glimmer | 0.189 [0.153, 0.228] | 0.0001 | 0.0005 |  | supported |
| H2b-SC-majority | Qwen low | 0.253 [0.206, 0.298] | 0.0001 | 0.0005 |  | supported |
| H2b-SC-majority | Qwen none | 0.257 [0.210, 0.303] | 0.0001 | 0.0005 |  | supported |

| config | method | exact | FD | sound | invalid |
|---|---|---|---|---|---|
| Gemma | ANCHOR | 0.930 | 0.004 | 0.996 | 0.000 |
| Gemma | B0-direct | 0.875 | 0.048 | 0.891 | 0.000 |
| Gemma | B0-FS | 0.905 | 0.041 | 0.917 | 0.000 |
| Gemma | B0-SC-union | 0.828 | 0.037 | 0.936 | 0.000 |
| Gemma | B0-SC-majority | 0.884 | 0.046 | 0.896 | 0.000 |
| gpt-oss | ANCHOR | 0.921 | 0.003 | 0.993 | 0.000 |
| gpt-oss | B0-direct | 0.857 | 0.050 | 0.896 | 0.000 |
| gpt-oss | B0-FS | 0.830 | 0.063 | 0.859 | 0.000 |
| gpt-oss | B0-SC-union | 0.783 | 0.026 | 0.955 | 0.000 |
| gpt-oss | B0-SC-majority | 0.889 | 0.040 | 0.911 | 0.000 |
| Glimmer | ANCHOR | 0.962 | 0.000 | 1.000 | 0.000 |
| Glimmer | B0-direct | 0.904 | 0.035 | 0.925 | 0.000 |
| Glimmer | B0-FS | 0.904 | 0.042 | 0.921 | 0.000 |
| Glimmer | B0-SC-union | 0.861 | 0.031 | 0.949 | 0.000 |
| Glimmer | B0-SC-majority | 0.908 | 0.034 | 0.929 | 0.000 |
| Qwen low | ANCHOR | 0.938 | 0.009 | 0.987 | 0.000 |
| Qwen low | B0-direct | 0.837 | 0.072 | 0.874 | 0.000 |
| Qwen low | B0-FS | 0.872 | 0.053 | 0.897 | 0.001 |
| Qwen low | B0-SC-union | 0.741 | 0.023 | 0.951 | 0.000 |
| Qwen low | B0-SC-majority | 0.870 | 0.056 | 0.899 | 0.000 |
| Qwen none | ANCHOR | 0.896 | 0.014 | 0.969 | 0.002 |
| Qwen none | B0-direct | 0.749 | 0.131 | 0.780 | 0.000 |
| Qwen none | B0-FS | 0.709 | 0.147 | 0.735 | 0.000 |
| Qwen none | B0-SC-union | 0.552 | 0.035 | 0.930 | 0.000 |
| Qwen none | B0-SC-majority | 0.804 | 0.104 | 0.814 | 0.000 |

### test_hard (descriptive)

| hypothesis | config | diff [95% CI] | raw p | Holm p | discordant fam. | verdict |
|---|---|---|---|---|---|---|
| H1a-FS | Gemma | -0.053 [-0.072, -0.036] | 0.0001 | 0.0005 | 70 | descriptive |
| H1a-FS | gpt-oss | -0.063 [-0.083, -0.045] | 0.0001 | 0.0005 | 112 | descriptive |
| H1a-FS | Glimmer | -0.050 [-0.068, -0.033] | 0.0001 | 0.0005 | 45 | descriptive |
| H1a-FS | Qwen low | -0.063 [-0.081, -0.045] | 0.0001 | 0.0005 | 115 | descriptive |
| H1a-FS | Qwen none | -0.158 [-0.179, -0.138] | 0.0001 | 0.0005 | 253 | descriptive |
| H1a-SC-union | Gemma | -0.045 [-0.063, -0.028] | 0.0001 | 0.0005 | 73 | descriptive |
| H1a-SC-union | gpt-oss | -0.024 [-0.039, -0.010] | 0.0011 | 0.0022 | 58 | descriptive |
| H1a-SC-union | Glimmer | -0.036 [-0.054, -0.019] | 0.0002 | 0.0006 | 46 | descriptive |
| H1a-SC-union | Qwen low | -0.029 [-0.043, -0.015] | 0.0001 | 0.0005 | 85 | descriptive |
| H1a-SC-union | Qwen none | -0.001 [-0.018, 0.015] | 0.9021 | 0.9021 | 133 | descriptive |
| H1a-SC-majority | Gemma | -0.085 [-0.105, -0.067] | 0.0001 | 0.0005 | 113 | descriptive |
| H1a-SC-majority | gpt-oss | -0.074 [-0.093, -0.057] | 0.0001 | 0.0005 | 100 | descriptive |
| H1a-SC-majority | Glimmer | -0.049 [-0.067, -0.032] | 0.0001 | 0.0005 | 43 | descriptive |
| H1a-SC-majority | Qwen low | -0.098 [-0.118, -0.079] | 0.0001 | 0.0005 | 144 | descriptive |
| H1a-SC-majority | Qwen none | -0.122 [-0.145, -0.101] | 0.0001 | 0.0005 | 217 | descriptive |
| H2b-FS | Gemma | -0.007 [-0.062, 0.044] | 0.8369 | 1.0000 |  | descriptive |
| H2b-FS | gpt-oss | -0.017 [-0.074, 0.043] | 0.6189 | 1.0000 |  | descriptive |
| H2b-FS | Glimmer | 0.214 [0.162, 0.264] | 0.0001 | 0.0005 |  | descriptive |
| H2b-FS | Qwen low | 0.247 [0.201, 0.295] | 0.0001 | 0.0005 |  | descriptive |
| H2b-FS | Qwen none | 0.244 [0.194, 0.295] | 0.0001 | 0.0005 |  | descriptive |
| H2b-SC-union | Gemma | 0.256 [0.204, 0.307] | 0.0001 | 0.0005 |  | descriptive |
| H2b-SC-union | gpt-oss | 0.142 [0.089, 0.196] | 0.0001 | 0.0005 |  | descriptive |
| H2b-SC-union | Glimmer | 0.240 [0.187, 0.292] | 0.0001 | 0.0005 |  | descriptive |
| H2b-SC-union | Qwen low | 0.421 [0.373, 0.468] | 0.0001 | 0.0005 |  | descriptive |
| H2b-SC-union | Qwen none | 0.308 [0.257, 0.358] | 0.0001 | 0.0005 |  | descriptive |
| H2b-SC-majority | Gemma | 0.125 [0.074, 0.174] | 0.0002 | 0.0005 |  | descriptive |
| H2b-SC-majority | gpt-oss | -0.052 [-0.107, 0.002] | 0.0790 | 0.0790 |  | descriptive |
| H2b-SC-majority | Glimmer | 0.190 [0.140, 0.240] | 0.0001 | 0.0005 |  | descriptive |
| H2b-SC-majority | Qwen low | 0.317 [0.271, 0.362] | 0.0001 | 0.0005 |  | descriptive |
| H2b-SC-majority | Qwen none | 0.227 [0.178, 0.277] | 0.0001 | 0.0005 |  | descriptive |

| config | method | exact | FD | sound | invalid |
|---|---|---|---|---|---|
| Gemma | ANCHOR | 0.701 | 0.016 | 0.961 | 0.000 |
| Gemma | B0-direct | 0.805 | 0.104 | 0.835 | 0.000 |
| Gemma | B0-FS | 0.855 | 0.069 | 0.868 | 0.000 |
| Gemma | B0-SC-union | 0.739 | 0.061 | 0.888 | 0.000 |
| Gemma | B0-SC-majority | 0.809 | 0.101 | 0.836 | 0.000 |
| gpt-oss | ANCHOR | 0.692 | 0.017 | 0.958 | 0.000 |
| gpt-oss | B0-direct | 0.793 | 0.094 | 0.832 | 0.000 |
| gpt-oss | B0-FS | 0.805 | 0.080 | 0.829 | 0.000 |
| gpt-oss | B0-SC-union | 0.708 | 0.041 | 0.930 | 0.000 |
| gpt-oss | B0-SC-majority | 0.834 | 0.091 | 0.851 | 0.000 |
| Glimmer | ANCHOR | 0.891 | 0.017 | 0.970 | 0.000 |
| Glimmer | B0-direct | 0.829 | 0.070 | 0.864 | 0.000 |
| Glimmer | B0-FS | 0.840 | 0.067 | 0.864 | 0.000 |
| Glimmer | B0-SC-union | 0.776 | 0.053 | 0.901 | 0.000 |
| Glimmer | B0-SC-majority | 0.842 | 0.066 | 0.872 | 0.000 |
| Qwen low | ANCHOR | 0.920 | 0.019 | 0.975 | 0.001 |
| Qwen low | B0-direct | 0.765 | 0.122 | 0.792 | 0.001 |
| Qwen low | B0-FS | 0.822 | 0.082 | 0.850 | 0.011 |
| Qwen low | B0-SC-union | 0.682 | 0.048 | 0.911 | 0.000 |
| Qwen low | B0-SC-majority | 0.787 | 0.117 | 0.808 | 0.000 |
| Qwen none | ANCHOR | 0.795 | 0.045 | 0.904 | 0.013 |
| Qwen none | B0-direct | 0.679 | 0.189 | 0.704 | 0.000 |
| Qwen none | B0-FS | 0.647 | 0.203 | 0.682 | 0.000 |
| Qwen none | B0-SC-union | 0.513 | 0.047 | 0.892 | 0.000 |
| Qwen none | B0-SC-majority | 0.734 | 0.168 | 0.742 | 0.000 |

### test_stress (descriptive)

| hypothesis | config | diff [95% CI] | raw p | Holm p | discordant fam. | verdict |
|---|---|---|---|---|---|---|
| H1a-FS | Gemma | -0.042 [-0.076, -0.013] | 0.0117 | 0.0234 | 13 | descriptive |
| H1a-FS | gpt-oss | -0.072 [-0.109, -0.041] | 0.0001 | 0.0005 | 26 | descriptive |
| H1a-FS | Glimmer | -0.055 [-0.089, -0.026] | 0.0005 | 0.0015 | 12 | descriptive |
| H1a-FS | Qwen low | -0.042 [-0.078, -0.012] | 0.0170 | 0.0234 | 20 | descriptive |
| H1a-FS | Qwen none | -0.144 [-0.180, -0.108] | 0.0001 | 0.0005 | 62 | descriptive |
| H1a-SC-union | Gemma | -0.041 [-0.076, -0.012] | 0.0151 | 0.0605 | 12 | descriptive |
| H1a-SC-union | gpt-oss | -0.026 [-0.050, -0.006] | 0.0234 | 0.0605 | 8 | descriptive |
| H1a-SC-union | Glimmer | -0.040 [-0.069, -0.015] | 0.0078 | 0.0391 | 8 | descriptive |
| H1a-SC-union | Qwen low | -0.021 [-0.050, 0.005] | 0.1608 | 0.1608 | 15 | descriptive |
| H1a-SC-union | Qwen none | -0.036 [-0.067, -0.009] | 0.0195 | 0.0605 | 21 | descriptive |
| H1a-SC-majority | Gemma | -0.049 [-0.084, -0.018] | 0.0051 | 0.0146 | 14 | descriptive |
| H1a-SC-majority | gpt-oss | -0.050 [-0.086, -0.019] | 0.0049 | 0.0146 | 11 | descriptive |
| H1a-SC-majority | Glimmer | -0.045 [-0.078, -0.018] | 0.0078 | 0.0146 | 8 | descriptive |
| H1a-SC-majority | Qwen low | -0.053 [-0.088, -0.021] | 0.0021 | 0.0084 | 30 | descriptive |
| H1a-SC-majority | Qwen none | -0.118 [-0.155, -0.083] | 0.0001 | 0.0005 | 51 | descriptive |
| H2b-FS | Gemma | 0.031 [-0.062, 0.120] | 0.5514 | 0.5514 |  | descriptive |
| H2b-FS | gpt-oss | 0.251 [0.150, 0.354] | 0.0001 | 0.0005 |  | descriptive |
| H2b-FS | Glimmer | 0.215 [0.145, 0.288] | 0.0001 | 0.0005 |  | descriptive |
| H2b-FS | Qwen low | 0.204 [0.130, 0.277] | 0.0001 | 0.0005 |  | descriptive |
| H2b-FS | Qwen none | 0.262 [0.163, 0.356] | 0.0001 | 0.0005 |  | descriptive |
| H2b-SC-union | Gemma | 0.293 [0.183, 0.399] | 0.0001 | 0.0005 |  | descriptive |
| H2b-SC-union | gpt-oss | 0.319 [0.228, 0.414] | 0.0001 | 0.0005 |  | descriptive |
| H2b-SC-union | Glimmer | 0.173 [0.105, 0.243] | 0.0001 | 0.0005 |  | descriptive |
| H2b-SC-union | Qwen low | 0.351 [0.267, 0.435] | 0.0001 | 0.0005 |  | descriptive |
| H2b-SC-union | Qwen none | 0.325 [0.223, 0.415] | 0.0001 | 0.0005 |  | descriptive |
| H2b-SC-majority | Gemma | 0.152 [0.052, 0.245] | 0.0043 | 0.0043 |  | descriptive |
| H2b-SC-majority | gpt-oss | 0.157 [0.069, 0.245] | 0.0005 | 0.0015 |  | descriptive |
| H2b-SC-majority | Glimmer | 0.173 [0.112, 0.238] | 0.0001 | 0.0005 |  | descriptive |
| H2b-SC-majority | Qwen low | 0.241 [0.160, 0.325] | 0.0001 | 0.0005 |  | descriptive |
| H2b-SC-majority | Qwen none | 0.199 [0.097, 0.297] | 0.0005 | 0.0015 |  | descriptive |

| config | method | exact | FD | sound | invalid |
|---|---|---|---|---|---|
| Gemma | ANCHOR | 0.912 | 0.005 | 0.995 | 0.000 |
| Gemma | B0-direct | 0.862 | 0.051 | 0.871 | 0.000 |
| Gemma | B0-FS | 0.901 | 0.047 | 0.910 | 0.000 |
| Gemma | B0-SC-union | 0.800 | 0.046 | 0.918 | 0.000 |
| Gemma | B0-SC-majority | 0.860 | 0.054 | 0.867 | 0.000 |
| gpt-oss | ANCHOR | 0.914 | 0.001 | 0.997 | 0.000 |
| gpt-oss | B0-direct | 0.841 | 0.063 | 0.876 | 0.000 |
| gpt-oss | B0-FS | 0.805 | 0.073 | 0.838 | 0.000 |
| gpt-oss | B0-SC-union | 0.767 | 0.027 | 0.956 | 0.000 |
| gpt-oss | B0-SC-majority | 0.862 | 0.051 | 0.881 | 0.000 |
| Glimmer | ANCHOR | 0.982 | 0.000 | 1.000 | 0.000 |
| Glimmer | B0-direct | 0.887 | 0.047 | 0.903 | 0.000 |
| Glimmer | B0-FS | 0.873 | 0.055 | 0.886 | 0.000 |
| Glimmer | B0-SC-union | 0.877 | 0.040 | 0.936 | 0.000 |
| Glimmer | B0-SC-majority | 0.895 | 0.045 | 0.906 | 0.000 |
| Qwen low | ANCHOR | 0.935 | 0.014 | 0.976 | 0.001 |
| Qwen low | B0-direct | 0.817 | 0.076 | 0.851 | 0.000 |
| Qwen low | B0-FS | 0.855 | 0.056 | 0.878 | 0.003 |
| Qwen low | B0-SC-union | 0.724 | 0.035 | 0.936 | 0.000 |
| Qwen low | B0-SC-majority | 0.840 | 0.067 | 0.867 | 0.000 |
| Qwen none | ANCHOR | 0.876 | 0.012 | 0.969 | 0.003 |
| Qwen none | B0-direct | 0.713 | 0.163 | 0.742 | 0.000 |
| Qwen none | B0-FS | 0.690 | 0.155 | 0.713 | 0.000 |
| Qwen none | B0-SC-union | 0.517 | 0.047 | 0.905 | 0.000 |
| Qwen none | B0-SC-majority | 0.759 | 0.129 | 0.764 | 0.000 |
