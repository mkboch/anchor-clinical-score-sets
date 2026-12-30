# REVISION R1 — post hoc analysis of archived outputs (Phase A/B)

## A7. External comparison uncertainty (EXPLORATORY: post-study analysis of previously inspected cases)

120 MedCalc-Bench Verified cases per configuration; exact = predicted set equals {official label}. Clopper–Pearson 95% CIs; exact two-sided McNemar on discordant cases (b = first method only exact, c = second only), mid-p also shown. 'original B0' is the unknown-aware singleton match (same in both profiles).

### Counts with Clopper–Pearson 95% CI

| configuration | profile | ANCHOR | B1 | ANCHOR-D | B1-D | B0-C | original B0 |
|---|---|---|---|---|---|---|---|
| Gemma | registry | 69 [58–80] | 67 [56–78] | 80 [69–90] | 74 [63–84] | 100 [91–107] | 40 [30–51] |
| Gemma | MedCalc | 77 [66–87] | 69 [58–80] | 88 [77–97] | 76 [65–86] | 99 [89–107] | 40 [30–51] |
| gpt-oss | registry | 67 [56–78] | 58 [47–69] | 77 [66–87] | 59 [48–70] | 99 [89–107] | 37 [27–48] |
| gpt-oss | MedCalc | 69 [58–80] | 60 [49–71] | 79 [68–89] | 61 [50–72] | 106 [97–112] | 37 [27–48] |
| Glimmer | registry | 65 [54–76] | 68 [57–79] | 72 [61–83] | 70 [59–81] | 101 [92–108] | 28 [19–38] |
| Glimmer | MedCalc | 70 [59–81] | 70 [59–81] | 77 [66–87] | 72 [61–83] | 110 [102–115] | 28 [19–38] |
| Qwen low | registry | 64 [53–75] | 66 [55–77] | 67 [56–78] | 68 [57–79] | 102 [93–109] | 50 [39–61] |
| Qwen low | MedCalc | 69 [58–80] | 69 [58–80] | 72 [61–83] | 71 [60–82] | 110 [102–115] | 50 [39–61] |
| Qwen none | registry | 68 [57–79] | 74 [63–84] | 71 [60–82] | 76 [65–86] | 97 [87–105] | 64 [53–75] |
| Qwen none | MedCalc | 73 [62–84] | 75 [64–85] | 76 [65–86] | 77 [66–87] | 98 [88–106] | 64 [53–75] |

Bracketed values are the CI limits expressed as counts of 120.

### Exact McNemar tests

| configuration | profile | comparison | exact (first / second) | b | c | p exact | mid-p |
|---|---|---|---|---|---|---|---|
| Gemma | registry | ANCHOR vs B0-C | 69 / 100 | 4 | 35 | 3.4e-07 | 1.9e-07 |
| Gemma | registry | ANCHOR-D vs B0-C | 80 / 100 | 9 | 29 | 0.0017 | 0.0011 |
| Gemma | registry | ANCHOR vs B1 | 69 / 67 | 10 | 8 | 0.81 | 0.65 |
| Gemma | MedCalc | ANCHOR vs B0-C | 77 / 99 | 5 | 27 | 0.00011 | 6.6e-05 |
| Gemma | MedCalc | ANCHOR-D vs B0-C | 88 / 99 | 10 | 21 | 0.071 | 0.05 |
| Gemma | MedCalc | ANCHOR vs B1 | 77 / 69 | 18 | 10 | 0.18 | 0.14 |
| gpt-oss | registry | ANCHOR vs B0-C | 67 / 99 | 2 | 34 | 1.9e-08 | 1e-08 |
| gpt-oss | registry | ANCHOR-D vs B0-C | 77 / 99 | 3 | 25 | 2.7e-05 | 1.5e-05 |
| gpt-oss | registry | ANCHOR vs B1 | 67 / 58 | 15 | 6 | 0.078 | 0.052 |
| gpt-oss | MedCalc | ANCHOR vs B0-C | 69 / 106 | 2 | 39 | 7.8e-10 | 4.1e-10 |
| gpt-oss | MedCalc | ANCHOR-D vs B0-C | 79 / 106 | 3 | 30 | 1.4e-06 | 7.7e-07 |
| gpt-oss | MedCalc | ANCHOR vs B1 | 69 / 60 | 15 | 6 | 0.078 | 0.052 |
| Glimmer | registry | ANCHOR vs B0-C | 65 / 101 | 4 | 40 | 1.7e-08 | 9.3e-09 |
| Glimmer | registry | ANCHOR-D vs B0-C | 72 / 101 | 4 | 33 | 1.1e-06 | 6e-07 |
| Glimmer | registry | ANCHOR vs B1 | 65 / 68 | 6 | 9 | 0.61 | 0.45 |
| Glimmer | MedCalc | ANCHOR vs B0-C | 70 / 110 | 5 | 45 | 4.2e-09 | 2.3e-09 |
| Glimmer | MedCalc | ANCHOR-D vs B0-C | 77 / 110 | 5 | 38 | 2.5e-07 | 1.4e-07 |
| Glimmer | MedCalc | ANCHOR vs B1 | 70 / 70 | 8 | 8 | 1 | 1 |
| Qwen low | registry | ANCHOR vs B0-C | 64 / 102 | 2 | 40 | 4.1e-10 | 2.2e-10 |
| Qwen low | registry | ANCHOR-D vs B0-C | 67 / 102 | 2 | 37 | 2.8e-09 | 1.5e-09 |
| Qwen low | registry | ANCHOR vs B1 | 64 / 66 | 16 | 18 | 0.86 | 0.74 |
| Qwen low | MedCalc | ANCHOR vs B0-C | 69 / 110 | 1 | 42 | 1e-11 | 5.1e-12 |
| Qwen low | MedCalc | ANCHOR-D vs B0-C | 72 / 110 | 1 | 39 | 7.5e-11 | 3.8e-11 |
| Qwen low | MedCalc | ANCHOR vs B1 | 69 / 69 | 17 | 17 | 1 | 1 |
| Qwen none | registry | ANCHOR vs B0-C | 68 / 97 | 7 | 36 | 9e-06 | 5.3e-06 |
| Qwen none | registry | ANCHOR-D vs B0-C | 71 / 97 | 7 | 33 | 4.2e-05 | 2.5e-05 |
| Qwen none | registry | ANCHOR vs B1 | 68 / 74 | 7 | 13 | 0.26 | 0.19 |
| Qwen none | MedCalc | ANCHOR vs B0-C | 73 / 98 | 8 | 33 | 0.00011 | 6.9e-05 |
| Qwen none | MedCalc | ANCHOR-D vs B0-C | 76 / 98 | 8 | 30 | 0.00047 | 0.00029 |
| Qwen none | MedCalc | ANCHOR vs B1 | 73 / 75 | 9 | 11 | 0.82 | 0.66 |

Per-calculator Wilson CIs (n = 20 each): `A7_external_per_calculator.csv`. Figure: `fig4_with_ci.pdf`.
