# Post-study external follow-up: v2.3 vs correction-only (C1) vs derivation-enabled (ANCHOR-D)

POST-STUDY, POST HOC, EXPLORATORY. C1 (v2.3-ps.1); ANCHOR-D (v2.3-ps.1). MedCalc-Bench Verified test, 120 notes (20 per calculator), repeat 0. The MedCalc outcomes had been inspected before this follow-up was specified: no result here is independent validation and no hypothesis test is made. 'exact' = output set equals {official label}. Derivation affects SOFA only; for the other five calculators ANCHOR-D/B1-D equal C1 by construction (identical prompt and execution, outputs reused). The original v2.3 SOFA result (0/20) stays in every table.

## Exact match, missing = normal (registry convention)

| configuration | method | CHA2DS2-VASc | CURB-65 | McIsaac (modified Centor) | PERC | SOFA | Wells PE | all |
|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | ANCHOR v2.3 | 12/20 | 18/20 | 8/20 | 17/20 | 0/20 | 14/20 | 69/120 |
| gemma-4-31b | ANCHOR-C1 | 12/20 | 18/20 | 8/20 | 17/20 | 0/20 | 14/20 | 69/120 |
| gemma-4-31b | ANCHOR-D | 12/20 | 18/20 | 8/20 | 17/20 | 11/20 | 14/20 | 80/120 |
| gemma-4-31b | B1 v2.3 | 10/20 | 17/20 | 3/20 | 19/20 | 0/20 | 18/20 | 67/120 |
| gemma-4-31b | B1-C1 | 10/20 | 17/20 | 3/20 | 19/20 | 0/20 | 18/20 | 67/120 |
| gemma-4-31b | B1-D | 10/20 | 17/20 | 3/20 | 19/20 | 7/20 | 18/20 | 74/120 |
| gemma-4-31b | B0-C (convention-matched) | 13/20 | 19/20 | 18/20 | 20/20 | 12/20 | 18/20 | 100/120 |
| gpt-oss-120b | ANCHOR v2.3 | 10/20 | 19/20 | 5/20 | 20/20 | 0/20 | 13/20 | 67/120 |
| gpt-oss-120b | ANCHOR-C1 | 10/20 | 19/20 | 5/20 | 20/20 | 0/20 | 13/20 | 67/120 |
| gpt-oss-120b | ANCHOR-D | 10/20 | 19/20 | 5/20 | 20/20 | 10/20 | 13/20 | 77/120 |
| gpt-oss-120b | B1 v2.3 | 10/20 | 11/20 | 1/20 | 19/20 | 0/20 | 17/20 | 58/120 |
| gpt-oss-120b | B1-C1 | 10/20 | 11/20 | 1/20 | 19/20 | 0/20 | 17/20 | 58/120 |
| gpt-oss-120b | B1-D | 10/20 | 11/20 | 1/20 | 19/20 | 1/20 | 17/20 | 59/120 |
| gpt-oss-120b | B0-C (convention-matched) | 16/20 | 19/20 | 9/20 | 19/20 | 18/20 | 18/20 | 99/120 |
| muse-glimmer-1.5-30b | ANCHOR v2.3 | 14/20 | 18/20 | 6/20 | 17/20 | 0/20 | 10/20 | 65/120 |
| muse-glimmer-1.5-30b | ANCHOR-C1 | 14/20 | 18/20 | 6/20 | 17/20 | 0/20 | 10/20 | 65/120 |
| muse-glimmer-1.5-30b | ANCHOR-D | 14/20 | 18/20 | 6/20 | 17/20 | 7/20 | 10/20 | 72/120 |
| muse-glimmer-1.5-30b | B1 v2.3 | 11/20 | 19/20 | 5/20 | 18/20 | 0/20 | 15/20 | 68/120 |
| muse-glimmer-1.5-30b | B1-C1 | 11/20 | 19/20 | 5/20 | 18/20 | 0/20 | 15/20 | 68/120 |
| muse-glimmer-1.5-30b | B1-D | 11/20 | 19/20 | 5/20 | 18/20 | 2/20 | 15/20 | 70/120 |
| muse-glimmer-1.5-30b | B0-C (convention-matched) | 16/20 | 20/20 | 9/20 | 19/20 | 20/20 | 17/20 | 101/120 |
| qwen4-35b-a3b | ANCHOR v2.3 | 14/20 | 19/20 | 6/20 | 14/20 | 0/20 | 11/20 | 64/120 |
| qwen4-35b-a3b | ANCHOR-C1 | 14/20 | 19/20 | 6/20 | 14/20 | 0/20 | 11/20 | 64/120 |
| qwen4-35b-a3b | ANCHOR-D | 14/20 | 19/20 | 6/20 | 14/20 | 3/20 | 11/20 | 67/120 |
| qwen4-35b-a3b | B1 v2.3 | 15/20 | 8/20 | 5/20 | 20/20 | 0/20 | 18/20 | 66/120 |
| qwen4-35b-a3b | B1-C1 | 15/20 | 8/20 | 5/20 | 20/20 | 0/20 | 18/20 | 66/120 |
| qwen4-35b-a3b | B1-D | 15/20 | 8/20 | 5/20 | 20/20 | 2/20 | 18/20 | 68/120 |
| qwen4-35b-a3b | B0-C (convention-matched) | 17/20 | 20/20 | 9/20 | 20/20 | 20/20 | 16/20 | 102/120 |
| qwen4-35b-a3b-none | ANCHOR v2.3 | 13/20 | 18/20 | 9/20 | 16/20 | 0/20 | 12/20 | 68/120 |
| qwen4-35b-a3b-none | ANCHOR-C1 | 13/20 | 18/20 | 9/20 | 16/20 | 0/20 | 12/20 | 68/120 |
| qwen4-35b-a3b-none | ANCHOR-D | 13/20 | 18/20 | 9/20 | 16/20 | 3/20 | 12/20 | 71/120 |
| qwen4-35b-a3b-none | B1 v2.3 | 13/20 | 18/20 | 7/20 | 19/20 | 0/20 | 17/20 | 74/120 |
| qwen4-35b-a3b-none | B1-C1 | 13/20 | 18/20 | 7/20 | 19/20 | 0/20 | 17/20 | 74/120 |
| qwen4-35b-a3b-none | B1-D | 13/20 | 18/20 | 7/20 | 19/20 | 2/20 | 17/20 | 76/120 |
| qwen4-35b-a3b-none | B0-C (convention-matched) | 14/20 | 18/20 | 15/20 | 20/20 | 12/20 | 18/20 | 97/120 |

## Exact match, missing = medcalc (MedCalc-Bench Verified profile)

| configuration | method | CHA2DS2-VASc | CURB-65 | McIsaac (modified Centor) | PERC | SOFA | Wells PE | all |
|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | ANCHOR v2.3 | 12/20 | 18/20 | 16/20 | 17/20 | 0/20 | 14/20 | 77/120 |
| gemma-4-31b | ANCHOR-C1 | 12/20 | 18/20 | 16/20 | 17/20 | 0/20 | 14/20 | 77/120 |
| gemma-4-31b | ANCHOR-D | 12/20 | 18/20 | 16/20 | 17/20 | 11/20 | 14/20 | 88/120 |
| gemma-4-31b | B1 v2.3 | 10/20 | 17/20 | 5/20 | 19/20 | 0/20 | 18/20 | 69/120 |
| gemma-4-31b | B1-C1 | 10/20 | 17/20 | 5/20 | 19/20 | 0/20 | 18/20 | 69/120 |
| gemma-4-31b | B1-D | 10/20 | 17/20 | 5/20 | 19/20 | 7/20 | 18/20 | 76/120 |
| gemma-4-31b | B0-C (convention-matched) | 13/20 | 19/20 | 17/20 | 20/20 | 12/20 | 18/20 | 99/120 |
| gpt-oss-120b | ANCHOR v2.3 | 10/20 | 19/20 | 7/20 | 20/20 | 0/20 | 13/20 | 69/120 |
| gpt-oss-120b | ANCHOR-C1 | 10/20 | 19/20 | 7/20 | 20/20 | 0/20 | 13/20 | 69/120 |
| gpt-oss-120b | ANCHOR-D | 10/20 | 19/20 | 7/20 | 20/20 | 10/20 | 13/20 | 79/120 |
| gpt-oss-120b | B1 v2.3 | 10/20 | 11/20 | 3/20 | 19/20 | 0/20 | 17/20 | 60/120 |
| gpt-oss-120b | B1-C1 | 10/20 | 11/20 | 3/20 | 19/20 | 0/20 | 17/20 | 60/120 |
| gpt-oss-120b | B1-D | 10/20 | 11/20 | 3/20 | 19/20 | 1/20 | 17/20 | 61/120 |
| gpt-oss-120b | B0-C (convention-matched) | 16/20 | 19/20 | 16/20 | 19/20 | 18/20 | 18/20 | 106/120 |
| muse-glimmer-1.5-30b | ANCHOR v2.3 | 14/20 | 18/20 | 11/20 | 17/20 | 0/20 | 10/20 | 70/120 |
| muse-glimmer-1.5-30b | ANCHOR-C1 | 14/20 | 18/20 | 11/20 | 17/20 | 0/20 | 10/20 | 70/120 |
| muse-glimmer-1.5-30b | ANCHOR-D | 14/20 | 18/20 | 11/20 | 17/20 | 7/20 | 10/20 | 77/120 |
| muse-glimmer-1.5-30b | B1 v2.3 | 11/20 | 19/20 | 7/20 | 18/20 | 0/20 | 15/20 | 70/120 |
| muse-glimmer-1.5-30b | B1-C1 | 11/20 | 19/20 | 7/20 | 18/20 | 0/20 | 15/20 | 70/120 |
| muse-glimmer-1.5-30b | B1-D | 11/20 | 19/20 | 7/20 | 18/20 | 2/20 | 15/20 | 72/120 |
| muse-glimmer-1.5-30b | B0-C (convention-matched) | 16/20 | 20/20 | 18/20 | 19/20 | 20/20 | 17/20 | 110/120 |
| qwen4-35b-a3b | ANCHOR v2.3 | 14/20 | 19/20 | 11/20 | 14/20 | 0/20 | 11/20 | 69/120 |
| qwen4-35b-a3b | ANCHOR-C1 | 14/20 | 19/20 | 11/20 | 14/20 | 0/20 | 11/20 | 69/120 |
| qwen4-35b-a3b | ANCHOR-D | 14/20 | 19/20 | 11/20 | 14/20 | 3/20 | 11/20 | 72/120 |
| qwen4-35b-a3b | B1 v2.3 | 15/20 | 8/20 | 8/20 | 20/20 | 0/20 | 18/20 | 69/120 |
| qwen4-35b-a3b | B1-C1 | 15/20 | 8/20 | 8/20 | 20/20 | 0/20 | 18/20 | 69/120 |
| qwen4-35b-a3b | B1-D | 15/20 | 8/20 | 8/20 | 20/20 | 2/20 | 18/20 | 71/120 |
| qwen4-35b-a3b | B0-C (convention-matched) | 17/20 | 20/20 | 17/20 | 20/20 | 20/20 | 16/20 | 110/120 |
| qwen4-35b-a3b-none | ANCHOR v2.3 | 13/20 | 18/20 | 14/20 | 16/20 | 0/20 | 12/20 | 73/120 |
| qwen4-35b-a3b-none | ANCHOR-C1 | 13/20 | 18/20 | 14/20 | 16/20 | 0/20 | 12/20 | 73/120 |
| qwen4-35b-a3b-none | ANCHOR-D | 13/20 | 18/20 | 14/20 | 16/20 | 3/20 | 12/20 | 76/120 |
| qwen4-35b-a3b-none | B1 v2.3 | 13/20 | 18/20 | 8/20 | 19/20 | 0/20 | 17/20 | 75/120 |
| qwen4-35b-a3b-none | B1-C1 | 13/20 | 18/20 | 8/20 | 19/20 | 0/20 | 17/20 | 75/120 |
| qwen4-35b-a3b-none | B1-D | 13/20 | 18/20 | 8/20 | 19/20 | 2/20 | 17/20 | 77/120 |
| qwen4-35b-a3b-none | B0-C (convention-matched) | 14/20 | 18/20 | 16/20 | 20/20 | 12/20 | 18/20 | 98/120 |

## Original B0 (v2.3 direct prompt: possible-score sets; singleton equal to the label)

| configuration | method | CHA2DS2-VASc | CURB-65 | McIsaac (modified Centor) | PERC | SOFA | Wells PE | all |
|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | B0 v2.3 | 4/20 | 7/20 | 3/20 | 9/20 | 15/20 | 2/20 | 40/120 |
| gpt-oss-120b | B0 v2.3 | 1/20 | 8/20 | 2/20 | 3/20 | 17/20 | 6/20 | 37/120 |
| muse-glimmer-1.5-30b | B0 v2.3 | 1/20 | 6/20 | 2/20 | 1/20 | 18/20 | 0/20 | 28/120 |
| qwen4-35b-a3b | B0 v2.3 | 6/20 | 9/20 | 3/20 | 5/20 | 19/20 | 8/20 | 50/120 |
| qwen4-35b-a3b-none | B0 v2.3 | 6/20 | 13/20 | 6/20 | 17/20 | 12/20 | 10/20 | 64/120 |

## Unknown-is-not-normal (ANCHOR only): exact / label in set / mean set size

Label containment and set size are reported jointly; containment of one official label does not validate a set.

| configuration | method | CHA2DS2-VASc | CURB-65 | McIsaac (modified Centor) | PERC | SOFA | Wells PE | all |
|---|---|---|---|---|---|---|---|---|
| gemma-4-31b | ANCHOR v2.3 | 0 / 18 / 5.16 | 5 / 19 / 1.79 | 4 / 19 / 2.37 | 3 / 17 / 4.00 | 0 / 20 / 11.40 | 0 / 17 / 17.05 | 12 / 110 / 7.00 |
| gemma-4-31b | ANCHOR-C1 | 0 / 18 / 5.16 | 5 / 19 / 1.79 | 4 / 19 / 2.37 | 3 / 17 / 4.00 | 0 / 20 / 10.80 | 0 / 17 / 17.05 | 12 / 110 / 6.90 |
| gemma-4-31b | ANCHOR-D | 0 / 18 / 5.16 | 5 / 19 / 1.79 | 4 / 19 / 2.37 | 3 / 17 / 4.00 | 5 / 20 / 4.40 | 0 / 17 / 17.05 | 17 / 110 / 5.78 |
| gpt-oss-120b | ANCHOR v2.3 | 0 / 20 / 5.65 | 6 / 20 / 1.75 | 0 / 20 / 3.45 | 0 / 20 / 5.35 | 0 / 20 / 12.00 | 0 / 19 / 19.15 | 6 / 119 / 7.89 |
| gpt-oss-120b | ANCHOR-C1 | 0 / 20 / 5.65 | 6 / 20 / 1.75 | 0 / 20 / 3.45 | 0 / 20 / 5.35 | 0 / 20 / 11.80 | 0 / 19 / 19.15 | 6 / 119 / 7.86 |
| gpt-oss-120b | ANCHOR-D | 0 / 20 / 5.65 | 6 / 20 / 1.75 | 0 / 20 / 3.45 | 0 / 20 / 5.35 | 1 / 20 / 6.10 | 0 / 19 / 19.15 | 7 / 119 / 6.91 |
| muse-glimmer-1.5-30b | ANCHOR v2.3 | 0 / 20 / 5.25 | 6 / 20 / 1.80 | 1 / 20 / 3.00 | 0 / 19 / 4.60 | 0 / 20 / 16.00 | 0 / 14 / 16.10 | 7 / 113 / 7.79 |
| muse-glimmer-1.5-30b | ANCHOR-C1 | 0 / 20 / 5.25 | 6 / 20 / 1.80 | 1 / 20 / 3.00 | 0 / 19 / 4.60 | 0 / 20 / 15.20 | 0 / 14 / 16.10 | 7 / 113 / 7.66 |
| muse-glimmer-1.5-30b | ANCHOR-D | 0 / 20 / 5.25 | 6 / 20 / 1.80 | 1 / 20 / 3.00 | 0 / 19 / 4.60 | 3 / 20 / 13.50 | 0 / 14 / 16.10 | 10 / 113 / 7.38 |
| qwen4-35b-a3b | ANCHOR v2.3 | 0 / 20 / 5.15 | 7 / 20 / 1.70 | 1 / 19 / 2.90 | 0 / 19 / 4.65 | 0 / 20 / 19.00 | 0 / 17 / 14.35 | 8 / 115 / 7.96 |
| qwen4-35b-a3b | ANCHOR-C1 | 0 / 20 / 5.15 | 7 / 20 / 1.70 | 1 / 19 / 2.90 | 0 / 19 / 4.65 | 0 / 20 / 19.60 | 0 / 17 / 14.35 | 8 / 115 / 8.06 |
| qwen4-35b-a3b | ANCHOR-D | 0 / 20 / 5.15 | 7 / 20 / 1.70 | 1 / 19 / 2.90 | 0 / 19 / 4.65 | 0 / 20 / 17.40 | 0 / 17 / 14.35 | 8 / 115 / 7.69 |
| qwen4-35b-a3b-none | ANCHOR v2.3 | 3 / 17 / 3.85 | 18 / 20 / 1.15 | 3 / 19 / 2.50 | 8 / 18 / 2.50 | 0 / 20 / 18.40 | 5 / 13 / 3.89 | 37 / 107 / 5.39 |
| qwen4-35b-a3b-none | ANCHOR-C1 | 3 / 17 / 3.85 | 18 / 20 / 1.15 | 3 / 19 / 2.50 | 8 / 18 / 2.50 | 0 / 20 / 20.00 | 5 / 13 / 3.89 | 37 / 107 / 5.66 |
| qwen4-35b-a3b-none | ANCHOR-D | 3 / 17 / 3.85 | 18 / 20 / 1.15 | 3 / 19 / 2.50 | 8 / 18 / 2.50 | 0 / 20 / 18.25 | 5 / 13 / 3.89 | 37 / 107 / 5.37 |

## SOFA with MedCalc-Bench boundaries (E5/E6 sensitivity), missing = medcalc

| configuration | ANCHOR v2.3 | ANCHOR-C1 | ANCHOR-D |
|---|---|---|---|
| gemma-4-31b | 0/20 | 0/20 | 11/20 |
| gpt-oss-120b | 0/20 | 0/20 | 10/20 |
| muse-glimmer-1.5-30b | 0/20 | 0/20 | 7/20 |
| qwen4-35b-a3b | 0/20 | 0/20 | 3/20 |
| qwen4-35b-a3b-none | 0/20 | 0/20 | 3/20 |

## Output validity of the new routes

| configuration | B0-C valid (normal, 120) | B0-C valid (medcalc, McIsaac 20) | ANCHOR-D SOFA valid extraction (20) |
|---|---|---|---|
| gemma-4-31b | 120/120 | 20/20 | 20/20 |
| gpt-oss-120b | 120/120 | 20/20 | 20/20 |
| muse-glimmer-1.5-30b | 120/120 | 20/20 | 20/20 |
| qwen4-35b-a3b | 120/120 | 20/20 | 20/20 |
| qwen4-35b-a3b-none | 120/120 | 20/20 | 20/20 |
