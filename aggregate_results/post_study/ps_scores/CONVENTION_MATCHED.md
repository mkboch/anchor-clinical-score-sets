# Convention-matched comparison (POST HOC, descriptive; not a confirmatory test)

Same timepoint convention, criteria and missing-input profile for every method. Pairs over the 120 notes per configuration: a = ANCHOR exact and B0-C not, b = B0-C exact and ANCHOR not.

| configuration | profile | ANCHOR-C1 exact | ANCHOR-D exact | B1-D exact | B0-C exact | ANCHOR-D vs B0-C (a / b) |
|---|---|---|---|---|---|---|
| gemma-4-31b | normal | 69/120 | 80/120 | 74/120 | 100/120 | 9 / 29 |
| gemma-4-31b | medcalc | 77/120 | 88/120 | 76/120 | 99/120 | 10 / 21 |
| gpt-oss-120b | normal | 67/120 | 77/120 | 59/120 | 99/120 | 3 / 25 |
| gpt-oss-120b | medcalc | 69/120 | 79/120 | 61/120 | 106/120 | 3 / 30 |
| muse-glimmer-1.5-30b | normal | 65/120 | 72/120 | 70/120 | 101/120 | 4 / 33 |
| muse-glimmer-1.5-30b | medcalc | 70/120 | 77/120 | 72/120 | 110/120 | 5 / 38 |
| qwen4-35b-a3b | normal | 64/120 | 67/120 | 68/120 | 102/120 | 2 / 37 |
| qwen4-35b-a3b | medcalc | 69/120 | 72/120 | 71/120 | 110/120 | 1 / 39 |
| qwen4-35b-a3b-none | normal | 68/120 | 71/120 | 76/120 | 97/120 | 7 / 33 |
| qwen4-35b-a3b-none | medcalc | 73/120 | 76/120 | 77/120 | 98/120 | 8 / 30 |
