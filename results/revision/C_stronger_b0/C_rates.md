# REVISION R1 — new runs under revision freeze e6d862308e1d97c747a0064328f55086c3ffb27f10140e2e3d2d547018efbfb8 (Phase C)

## Phase C truncation and invalid-output rates (definition C-R; descriptive; caps unchanged)

| split | config | level | route / method | n | truncated | truncation rate | invalid | invalid rate |
|---|---|---|---|---|---|---|---|---|
| test | Gemma | raw output | direct_fs | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test | Gemma | raw output | direct_sc s0 | 2760 | 15 | 0.0054 | 0 | 0.0000 |
| test | Gemma | raw output | direct_sc s1 | 2760 | 10 | 0.0036 | 0 | 0.0000 |
| test | Gemma | raw output | direct_sc s2 | 2760 | 13 | 0.0047 | 0 | 0.0000 |
| test | Gemma | raw output | direct_sc s3 | 2760 | 11 | 0.0040 | 0 | 0.0000 |
| test | Gemma | raw output | direct_sc s4 | 2760 | 16 | 0.0058 | 0 | 0.0000 |
| test | Gemma | raw output | direct_sc pooled | 13800 | 65 | 0.0047 | 0 | 0.0000 |
| test | Gemma | aggregated method | B0-FS | 2760 |  |  | 0 | 0.0000 |
| test | Gemma | aggregated method | B0-SC-union | 2760 |  |  | 0 | 0.0000 |
| test | Gemma | aggregated method | B0-SC-majority | 2760 |  |  | 0 | 0.0000 |
| test | gpt-oss | raw output | direct_fs | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test | gpt-oss | raw output | direct_sc s0 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test | gpt-oss | raw output | direct_sc s1 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test | gpt-oss | raw output | direct_sc s2 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test | gpt-oss | raw output | direct_sc s3 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test | gpt-oss | raw output | direct_sc s4 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test | gpt-oss | raw output | direct_sc pooled | 13800 | 0 | 0.0000 | 0 | 0.0000 |
| test | gpt-oss | aggregated method | B0-FS | 2760 |  |  | 0 | 0.0000 |
| test | gpt-oss | aggregated method | B0-SC-union | 2760 |  |  | 0 | 0.0000 |
| test | gpt-oss | aggregated method | B0-SC-majority | 2760 |  |  | 0 | 0.0000 |
| test | Glimmer | raw output | direct_fs | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test | Glimmer | raw output | direct_sc s0 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test | Glimmer | raw output | direct_sc s1 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test | Glimmer | raw output | direct_sc s2 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test | Glimmer | raw output | direct_sc s3 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test | Glimmer | raw output | direct_sc s4 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test | Glimmer | raw output | direct_sc pooled | 13800 | 0 | 0.0000 | 0 | 0.0000 |
| test | Glimmer | aggregated method | B0-FS | 2760 |  |  | 0 | 0.0000 |
| test | Glimmer | aggregated method | B0-SC-union | 2760 |  |  | 0 | 0.0000 |
| test | Glimmer | aggregated method | B0-SC-majority | 2760 |  |  | 0 | 0.0000 |
| test | Qwen low | raw output | direct_fs | 2760 | 4 | 0.0014 | 4 | 0.0014 |
| test | Qwen low | raw output | direct_sc s0 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test | Qwen low | raw output | direct_sc s1 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test | Qwen low | raw output | direct_sc s2 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test | Qwen low | raw output | direct_sc s3 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test | Qwen low | raw output | direct_sc s4 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test | Qwen low | raw output | direct_sc pooled | 13800 | 0 | 0.0000 | 0 | 0.0000 |
| test | Qwen low | aggregated method | B0-FS | 2760 |  |  | 4 | 0.0014 |
| test | Qwen low | aggregated method | B0-SC-union | 2760 |  |  | 0 | 0.0000 |
| test | Qwen low | aggregated method | B0-SC-majority | 2760 |  |  | 0 | 0.0000 |
| test | Qwen none | raw output | direct_fs | 2760 | 0 | 0.0000 | 1 | 0.0004 |
| test | Qwen none | raw output | direct_sc s0 | 2760 | 0 | 0.0000 | 1 | 0.0004 |
| test | Qwen none | raw output | direct_sc s1 | 2760 | 0 | 0.0000 | 2 | 0.0007 |
| test | Qwen none | raw output | direct_sc s2 | 2760 | 0 | 0.0000 | 4 | 0.0014 |
| test | Qwen none | raw output | direct_sc s3 | 2760 | 0 | 0.0000 | 6 | 0.0022 |
| test | Qwen none | raw output | direct_sc s4 | 2760 | 0 | 0.0000 | 3 | 0.0011 |
| test | Qwen none | raw output | direct_sc pooled | 13800 | 0 | 0.0000 | 16 | 0.0012 |
| test | Qwen none | aggregated method | B0-FS | 2760 |  |  | 1 | 0.0004 |
| test | Qwen none | aggregated method | B0-SC-union | 2760 |  |  | 0 | 0.0000 |
| test | Qwen none | aggregated method | B0-SC-majority | 2760 |  |  | 0 | 0.0000 |
| test_hard | Gemma | raw output | direct_fs | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test_hard | Gemma | raw output | direct_sc s0 | 2760 | 16 | 0.0058 | 0 | 0.0000 |
| test_hard | Gemma | raw output | direct_sc s1 | 2760 | 9 | 0.0033 | 0 | 0.0000 |
| test_hard | Gemma | raw output | direct_sc s2 | 2760 | 18 | 0.0065 | 0 | 0.0000 |
| test_hard | Gemma | raw output | direct_sc s3 | 2760 | 18 | 0.0065 | 0 | 0.0000 |
| test_hard | Gemma | raw output | direct_sc s4 | 2760 | 20 | 0.0072 | 0 | 0.0000 |
| test_hard | Gemma | raw output | direct_sc pooled | 13800 | 81 | 0.0059 | 0 | 0.0000 |
| test_hard | Gemma | aggregated method | B0-FS | 2760 |  |  | 0 | 0.0000 |
| test_hard | Gemma | aggregated method | B0-SC-union | 2760 |  |  | 0 | 0.0000 |
| test_hard | Gemma | aggregated method | B0-SC-majority | 2760 |  |  | 0 | 0.0000 |
| test_hard | gpt-oss | raw output | direct_fs | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test_hard | gpt-oss | raw output | direct_sc s0 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test_hard | gpt-oss | raw output | direct_sc s1 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test_hard | gpt-oss | raw output | direct_sc s2 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test_hard | gpt-oss | raw output | direct_sc s3 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test_hard | gpt-oss | raw output | direct_sc s4 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test_hard | gpt-oss | raw output | direct_sc pooled | 13800 | 0 | 0.0000 | 0 | 0.0000 |
| test_hard | gpt-oss | aggregated method | B0-FS | 2760 |  |  | 0 | 0.0000 |
| test_hard | gpt-oss | aggregated method | B0-SC-union | 2760 |  |  | 0 | 0.0000 |
| test_hard | gpt-oss | aggregated method | B0-SC-majority | 2760 |  |  | 0 | 0.0000 |
| test_hard | Glimmer | raw output | direct_fs | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test_hard | Glimmer | raw output | direct_sc s0 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test_hard | Glimmer | raw output | direct_sc s1 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test_hard | Glimmer | raw output | direct_sc s2 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test_hard | Glimmer | raw output | direct_sc s3 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test_hard | Glimmer | raw output | direct_sc s4 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test_hard | Glimmer | raw output | direct_sc pooled | 13800 | 0 | 0.0000 | 0 | 0.0000 |
| test_hard | Glimmer | aggregated method | B0-FS | 2760 |  |  | 0 | 0.0000 |
| test_hard | Glimmer | aggregated method | B0-SC-union | 2760 |  |  | 0 | 0.0000 |
| test_hard | Glimmer | aggregated method | B0-SC-majority | 2760 |  |  | 0 | 0.0000 |
| test_hard | Qwen low | raw output | direct_fs | 2760 | 34 | 0.0123 | 30 | 0.0109 |
| test_hard | Qwen low | raw output | direct_sc s0 | 2760 | 3 | 0.0011 | 1 | 0.0004 |
| test_hard | Qwen low | raw output | direct_sc s1 | 2760 | 2 | 0.0007 | 0 | 0.0000 |
| test_hard | Qwen low | raw output | direct_sc s2 | 2760 | 4 | 0.0014 | 2 | 0.0007 |
| test_hard | Qwen low | raw output | direct_sc s3 | 2760 | 7 | 0.0025 | 2 | 0.0007 |
| test_hard | Qwen low | raw output | direct_sc s4 | 2760 | 5 | 0.0018 | 1 | 0.0004 |
| test_hard | Qwen low | raw output | direct_sc pooled | 13800 | 21 | 0.0015 | 6 | 0.0004 |
| test_hard | Qwen low | aggregated method | B0-FS | 2760 |  |  | 30 | 0.0109 |
| test_hard | Qwen low | aggregated method | B0-SC-union | 2760 |  |  | 0 | 0.0000 |
| test_hard | Qwen low | aggregated method | B0-SC-majority | 2760 |  |  | 0 | 0.0000 |
| test_hard | Qwen none | raw output | direct_fs | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test_hard | Qwen none | raw output | direct_sc s0 | 2760 | 0 | 0.0000 | 2 | 0.0007 |
| test_hard | Qwen none | raw output | direct_sc s1 | 2760 | 0 | 0.0000 | 1 | 0.0004 |
| test_hard | Qwen none | raw output | direct_sc s2 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test_hard | Qwen none | raw output | direct_sc s3 | 2760 | 0 | 0.0000 | 0 | 0.0000 |
| test_hard | Qwen none | raw output | direct_sc s4 | 2760 | 0 | 0.0000 | 2 | 0.0007 |
| test_hard | Qwen none | raw output | direct_sc pooled | 13800 | 0 | 0.0000 | 5 | 0.0004 |
| test_hard | Qwen none | aggregated method | B0-FS | 2760 |  |  | 0 | 0.0000 |
| test_hard | Qwen none | aggregated method | B0-SC-union | 2760 |  |  | 0 | 0.0000 |
| test_hard | Qwen none | aggregated method | B0-SC-majority | 2760 |  |  | 0 | 0.0000 |
| test_stress | Gemma | raw output | direct_fs | 780 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | Gemma | raw output | direct_sc s0 | 780 | 4 | 0.0051 | 0 | 0.0000 |
| test_stress | Gemma | raw output | direct_sc s1 | 780 | 4 | 0.0051 | 0 | 0.0000 |
| test_stress | Gemma | raw output | direct_sc s2 | 780 | 4 | 0.0051 | 0 | 0.0000 |
| test_stress | Gemma | raw output | direct_sc s3 | 780 | 4 | 0.0051 | 0 | 0.0000 |
| test_stress | Gemma | raw output | direct_sc s4 | 780 | 5 | 0.0064 | 0 | 0.0000 |
| test_stress | Gemma | raw output | direct_sc pooled | 3900 | 21 | 0.0054 | 0 | 0.0000 |
| test_stress | Gemma | aggregated method | B0-FS | 780 |  |  | 0 | 0.0000 |
| test_stress | Gemma | aggregated method | B0-SC-union | 780 |  |  | 0 | 0.0000 |
| test_stress | Gemma | aggregated method | B0-SC-majority | 780 |  |  | 0 | 0.0000 |
| test_stress | gpt-oss | raw output | direct_fs | 780 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | gpt-oss | raw output | direct_sc s0 | 780 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | gpt-oss | raw output | direct_sc s1 | 780 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | gpt-oss | raw output | direct_sc s2 | 780 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | gpt-oss | raw output | direct_sc s3 | 780 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | gpt-oss | raw output | direct_sc s4 | 780 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | gpt-oss | raw output | direct_sc pooled | 3900 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | gpt-oss | aggregated method | B0-FS | 780 |  |  | 0 | 0.0000 |
| test_stress | gpt-oss | aggregated method | B0-SC-union | 780 |  |  | 0 | 0.0000 |
| test_stress | gpt-oss | aggregated method | B0-SC-majority | 780 |  |  | 0 | 0.0000 |
| test_stress | Glimmer | raw output | direct_fs | 780 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | Glimmer | raw output | direct_sc s0 | 780 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | Glimmer | raw output | direct_sc s1 | 780 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | Glimmer | raw output | direct_sc s2 | 780 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | Glimmer | raw output | direct_sc s3 | 780 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | Glimmer | raw output | direct_sc s4 | 780 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | Glimmer | raw output | direct_sc pooled | 3900 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | Glimmer | aggregated method | B0-FS | 780 |  |  | 0 | 0.0000 |
| test_stress | Glimmer | aggregated method | B0-SC-union | 780 |  |  | 0 | 0.0000 |
| test_stress | Glimmer | aggregated method | B0-SC-majority | 780 |  |  | 0 | 0.0000 |
| test_stress | Qwen low | raw output | direct_fs | 780 | 3 | 0.0038 | 2 | 0.0026 |
| test_stress | Qwen low | raw output | direct_sc s0 | 780 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | Qwen low | raw output | direct_sc s1 | 780 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | Qwen low | raw output | direct_sc s2 | 780 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | Qwen low | raw output | direct_sc s3 | 780 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | Qwen low | raw output | direct_sc s4 | 780 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | Qwen low | raw output | direct_sc pooled | 3900 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | Qwen low | aggregated method | B0-FS | 780 |  |  | 2 | 0.0026 |
| test_stress | Qwen low | aggregated method | B0-SC-union | 780 |  |  | 0 | 0.0000 |
| test_stress | Qwen low | aggregated method | B0-SC-majority | 780 |  |  | 0 | 0.0000 |
| test_stress | Qwen none | raw output | direct_fs | 780 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | Qwen none | raw output | direct_sc s0 | 780 | 0 | 0.0000 | 0 | 0.0000 |
| test_stress | Qwen none | raw output | direct_sc s1 | 780 | 0 | 0.0000 | 1 | 0.0013 |
| test_stress | Qwen none | raw output | direct_sc s2 | 780 | 0 | 0.0000 | 1 | 0.0013 |
| test_stress | Qwen none | raw output | direct_sc s3 | 780 | 0 | 0.0000 | 1 | 0.0013 |
| test_stress | Qwen none | raw output | direct_sc s4 | 780 | 0 | 0.0000 | 1 | 0.0013 |
| test_stress | Qwen none | raw output | direct_sc pooled | 3900 | 0 | 0.0000 | 4 | 0.0010 |
| test_stress | Qwen none | aggregated method | B0-FS | 780 |  |  | 0 | 0.0000 |
| test_stress | Qwen none | aggregated method | B0-SC-union | 780 |  |  | 0 | 0.0000 |
| test_stress | Qwen none | aggregated method | B0-SC-majority | 780 |  |  | 0 | 0.0000 |
