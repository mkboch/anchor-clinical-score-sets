# REVISION R1 — post hoc analysis of archived outputs (Phase A/B)

## B3. Stress-split selection rule and extra repeats

### Stress selection (code path)

**Where it is built.** `scripts/make_dataset.py` (frozen) line 60:

```
"test_stress": generate(a.stress_families, seed=303, families=("F1", "F2", "F3"), stress=True),
```

`--stress-families` defaults to 20 (line 46).

**Selection logic.** `anchorcalc/generator.py` (frozen) `generate()` docstring, lines 410–412: "Every family is sampled without looking at any baseline (natural set), unless stress=True: then families are kept only if the full view is timepoint-dependent and exposes marginal coupling (a disclosed, selected stress set)." The selection itself is in `build_family()`, lines 317–328:

```
for _ in range(300 if stress else 1):
    truth = make_truth(rule, rng)
    ...
    full = next((c for c in cases if c["variant"] == "full_all"), None)
    if full and full["strata"]["timepoint_dependent"] and full["strata"]["coupling_exposed"]:
        return cases
return []
```

**Resulting split.**
- Per rule and family slot, up to 300 latent families are drawn. The first one whose all-scores view is both timepoint-dependent and coupling-exposed is kept; if none qualifies, the slot is empty.
- 20 slots per rule gave 100 families. CURB-65, PERC, Wells PE, McIsaac and SOFA have 20 each. CHA2DS2-VASc has 0: no draw met both criteria, and its gold properties are history-only.
- 780 cases in total.
- The selection uses only gold structure (oracle strata), never model output.

**Two-sentence main-text description (draft):**

> The 100-family stress split was generated with a separate seed by drawing, for each of 20 family slots per calculator, up to 300 latent families and keeping the first whose all-scores view was both timepoint-dependent and coupling-exposed under the gold reference; no model output was used. CHA2DS2-VASc yielded no qualifying family, so the split covers the other five calculators (780 cases) and probes the coupling mechanism rather than estimating prevalence.

### Extra repeats (Qwen low and gpt-oss)

**Documented reason.** `PROTOCOL_v2.3.md` §9, A29, lines 203–207 (frozen): "Repeat 0 is primary for every configuration. On `test`, Qwen4 (low) and gpt-oss-120b also run repeats 1 and 2 (their Pilot 2 score-set agreement was 0.935 and 0.946). … Nothing from repeats 1–2 enters a primary verdict or a Holm family."

**What the archive records.** The protocol records the Pilot 2 agreement values as the stated basis.

**AUTHOR TO CONFIRM.** Whether these were the two lowest Pilot 2 agreements, and why other configurations were not repeated (for example, compute budget), is not stated in the archive beyond this sentence.
