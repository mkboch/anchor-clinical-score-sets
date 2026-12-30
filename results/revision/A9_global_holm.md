# REVISION R1 — post hoc analysis of archived outputs (Phase A/B)

## A9. Global-Holm sensitivity (post hoc): one Holm correction over the 30 natural superiority decisions

H1a, H2, H1b, H2b, H5-exact, H5-falsedet × 5 configurations; archived raw p (verified in A6); verdict = CI wholly in the intended direction (archived) and global-Holm p < 0.05. H3 (non-inferiority, no Holm) excluded.

| hypothesis | config | raw p | archived Holm p (within hypothesis) | archived verdict | global-Holm p | global verdict | changed |
|---|---|---|---|---|---|---|---|
| H1a | Gemma | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H1a | gpt-oss | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H1a | Glimmer | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H1a | Qwen low | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H1a | Qwen none | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H1b | Gemma | 0.0078 | 0.0391 | supported | 0.0391 | supported | no |
| H1b | gpt-oss | 0.0312 | 0.1250 | not supported | 0.1250 | not supported | no |
| H1b | Glimmer | 1.0000 | 1.0000 | not supported (0 discordant families) | 1.0000 | not supported | no |
| H1b | Qwen low | 0.6250 | 1.0000 | not supported (4 discordant families) | 1.0000 | not supported | no |
| H1b | Qwen none | 0.0352 | 0.1250 | not supported | 0.1250 | not supported | no |
| H2 | Gemma | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H2 | gpt-oss | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H2 | Glimmer | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H2 | Qwen low | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H2 | Qwen none | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H2b | Gemma | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H2b | gpt-oss | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H2b | Glimmer | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H2b | Qwen low | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H2b | Qwen none | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H5-exact | Gemma | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H5-exact | gpt-oss | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H5-exact | Glimmer | 0.0003 | 0.0005 | supported | 0.0030 | supported | no |
| H5-exact | Qwen low | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H5-exact | Qwen none | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H5-falsedet | Gemma | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H5-falsedet | gpt-oss | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H5-falsedet | Glimmer | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H5-falsedet | Qwen low | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |
| H5-falsedet | Qwen none | 0.0001 | 0.0005 | supported | 0.0030 | supported | no |

Verdicts changed by the global correction: **0** of 30.

### Multiplicity map (counts of reported decisions by class)

| class | decisions |
|---|---|
| co-primary | 10 |
| descriptive (stress) | 85 |
| descriptive sensitivity (A26; no Holm claim) | 60 |
| exploratory | 2 |
| prespecified secondary | 25 |
| prespecified secondary (hardened ANCHOR-H) | 40 |
| prespecified secondary target (research benchmark, not safety) | 10 |
| secondary replication (hard) | 85 |

Full enumeration: `A9_multiplicity_map.csv`. Co-primary claims: H1a and H2 on the natural test (5 configurations each, Holm within hypothesis). Everything else is prespecified secondary, secondary replication, descriptive or exploratory as labelled.
