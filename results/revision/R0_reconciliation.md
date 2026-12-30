# REVISION R1 — post hoc analysis of archived outputs (Phase A/B)

## Phase 0 reconciliation (natural test, repeat 0; external post-study case file)

| configuration | ANCHOR exact | H1a diff | H2 diff | onset n | onset exact |
|---|---|---|---|---|---|
| Gemma | 0.930 | -0.044 | 0.960 (n=396) | 215 | 0.163 |
| gpt-oss | 0.921 | -0.047 | 0.907 (n=396) | 215 | 0.284 |
| Glimmer | 0.962 | -0.035 | 0.992 (n=396) | 215 | 0.516 |
| Qwen low | 0.938 | -0.063 | 0.942 (n=396) | 215 | 0.488 |
| Qwen none | 0.896 | -0.117 | 0.838 (n=396) | 215 | 0.223 |

Consistency: archived `exact` equals [parse(pred) == case gold] in 41387/41387 valid rows (ANCHOR, B0, B2; repeat 0).

| configuration | ANCHOR registry | ANCHOR MedCalc | B0-C registry | B0-C MedCalc |
|---|---|---|---|---|
| Gemma | 69 | 77 | 100 | 99 |
| gpt-oss | 67 | 69 | 99 | 106 |
| Glimmer | 65 | 70 | 101 | 110 |
| Qwen low | 64 | 69 | 102 | 110 |
| Qwen none | 68 | 73 | 97 | 98 |

| headline | manuscript | recomputed | match |
|---|---|---|---|
| natural ANCHOR exact | 0.896 to 0.962 | 0.896 to 0.962 | yes |
| H1a (ANCHOR - B0 FD) | -0.117 to -0.035 | -0.117 to -0.035 | yes |
| H2 (ANCHOR - B2 exact, coupling-exposed) | 0.838 to 0.992 | 0.838 to 0.992 | yes |
| onset subgroup ANCHOR exact (215 cases) | 0.163 to 0.516 | 0.163 to 0.516 | yes |
| external frozen ANCHOR (both profiles) | 64 to 77 | 64 to 77 | yes |
| external B0-C (both profiles) | 97 to 110 | 97 to 110 | yes |

Onset subgroup size per configuration: [215] (manuscript: 215).

**Reconciliation: PASS**
