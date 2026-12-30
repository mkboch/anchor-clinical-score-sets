# REVISION R1 — post hoc analysis of archived outputs (Phase A/B)

## A5. In-episode-onset subgroup (post hoc; ANCHOR-onset is exploratory, designed after seeing the subgroup result)

### Oracle check (frozen executor on gold evidence, onset cases)

| split | onset cases | exact |
|---|---|---|
| test | 215 | 215/215 = 1.000 |
| test_hard | 233 | 233/233 = 1.000 |
| test_stress | 65 | 65/65 = 1.000 |

Oracle exactness 1.000 on every onset case: **yes**.

Reproduction check: frozen executor on re-parsed archived extractions equals the archived ANCHOR prediction in 31500/31500 case × configuration rows.

### Failure decomposition of the onset variable (first onset fact; classes a–e as defined)

| split | configuration | n | a: event time correct | b: event time wrong | c: status, no event time | d: variable missed | e: other (invalid) | ANCHOR exact |
|---|---|---|---|---|---|---|---|---|
| test | Gemma | 215 | 5 (5 exact) | 0 (0 exact) | 210 (30 exact) | 0 (0 exact) | 0 (0 exact) | 0.163 |
| test | gpt-oss | 215 | 32 (32 exact) | 0 (0 exact) | 181 (29 exact) | 2 (0 exact) | 0 (0 exact) | 0.284 |
| test | Glimmer | 215 | 88 (88 exact) | 0 (0 exact) | 127 (23 exact) | 0 (0 exact) | 0 (0 exact) | 0.516 |
| test | Qwen low | 215 | 79 (78 exact) | 0 (0 exact) | 129 (23 exact) | 7 (4 exact) | 0 (0 exact) | 0.488 |
| test | Qwen none | 215 | 6 (6 exact) | 0 (0 exact) | 188 (27 exact) | 21 (15 exact) | 0 (0 exact) | 0.223 |
| test_hard | Gemma | 233 | 42 (18 exact) | 0 (0 exact) | 191 (32 exact) | 0 (0 exact) | 0 (0 exact) | 0.215 |
| test_hard | gpt-oss | 233 | 25 (19 exact) | 0 (0 exact) | 205 (32 exact) | 3 (1 exact) | 0 (0 exact) | 0.223 |
| test_hard | Glimmer | 233 | 41 (41 exact) | 0 (0 exact) | 192 (32 exact) | 0 (0 exact) | 0 (0 exact) | 0.313 |
| test_hard | Qwen low | 233 | 89 (85 exact) | 0 (0 exact) | 142 (28 exact) | 2 (2 exact) | 0 (0 exact) | 0.494 |
| test_hard | Qwen none | 233 | 19 (18 exact) | 2 (2 exact) | 201 (30 exact) | 10 (10 exact) | 1 (0 exact) | 0.258 |
| test_stress | Gemma | 65 | 0 (0 exact) | 0 (0 exact) | 65 (0 exact) | 0 (0 exact) | 0 (0 exact) | 0.000 |
| test_stress | gpt-oss | 65 | 18 (18 exact) | 0 (0 exact) | 47 (0 exact) | 0 (0 exact) | 0 (0 exact) | 0.277 |
| test_stress | Glimmer | 65 | 52 (52 exact) | 0 (0 exact) | 13 (0 exact) | 0 (0 exact) | 0 (0 exact) | 0.800 |
| test_stress | Qwen low | 65 | 41 (39 exact) | 0 (0 exact) | 24 (0 exact) | 0 (0 exact) | 0 (0 exact) | 0.600 |
| test_stress | Qwen none | 65 | 2 (2 exact) | 0 (0 exact) | 63 (0 exact) | 0 (0 exact) | 0 (0 exact) | 0.031 |

Cells: cases in the class (of which ANCHOR exact). Event-time tolerance = frozen max(24 h, 15% of lag).
