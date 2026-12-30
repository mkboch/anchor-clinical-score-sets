# REVISION R1 — post hoc analysis of archived outputs (Phase A/B)

# Phase A/B summary (one page)

**Scope.** Everything here is post hoc, descriptive or exploratory. No frozen file, prompt, gold label or result was changed, and no model was called.

**Phase 0 checks:**
- Both freezes verify.
- 108/108 frozen tests pass.
- The five manuscript headline numbers reconcile exactly: natural ANCHOR exact 0.896–0.962; H1a −0.035 to −0.117; H2 0.838–0.992; onset 0.163–0.516 (215 cases); external 64–77 and 97–110.
- The archived `exact` flag equals [P = G] in 41,387/41,387 valid rows.

| item | finding (natural test unless stated) | helps / hurts the paper |
|---|---|---|
| **A1 bands** (R1.1) | 39.6% of banded-rule cases have a multi-valued gold set, but only 21.0% cross a band boundary; 18.6% are set-ambiguous yet band-determinate (PERC 37.9%, since every PERC score ≥ 1 is "positive"). Natural ANCHOR band-exact is 0.990–0.999 vs B0 0.912–0.972; ANCHOR false band-determinacy is 0.000–0.002 vs B0 0.023–0.067 (paired differences favour ANCHOR in all five configurations). **Hard split:** ANCHOR band-exact is *lower* than B0 for Gemma (−0.079) and gpt-oss (−0.106), and not different for Glimmer and Qwen none | **mixed.** About half of set ambiguity does not matter at band level, and ANCHOR's hard-note deficit persists at band level |
| **A2 initial assessment** (R1.2) | The counts match the manuscript (300 initial / 180 later per rule for PERC and Wells). Restricted to initial-assessment cases (all rules), H1a is −0.041 to −0.145 and H5 favours ANCHOR except gpt-oss H5-exact (−0.003, CI includes 0). H2 and H2b are undefined there (no coupling-exposed or timepoint-dependent case is single-anchor). PERC+Wells initial: H1a −0.117 to −0.197 | **helps.** The FD advantage does not depend on later-timepoint PERC/Wells use |
| **A3 width** (R2.5) | ANCHOR mean excess width is 0.04–0.13 scores per case (B2 0.60–0.67, B0 0.09–0.38). **B0 returns a singleton for 8.7–12.0% of ambiguous-gold cases (collapse)**; ANCHOR does so for 0.0–1.3%. External unknown-aware ANCHOR sets average 5.4–8.0 scores (containment 89–99%), versus 2.2–4.1 for original B0 | **mixed.** The collapse rate supports R2.3; the external sets are wide |
| **A4 scope strata** (R2.6) | Timepoint variation is mostly INDEX (400 cases) and WINDOW/SOFA (120), with ACTIVE_AT+INDEX 36 and EVER_BEFORE 30. H2b and H5 favour ANCHOR within INDEX, WINDOW and ACTIVE_AT+INDEX; within EVER_BEFORE both methods are near ceiling (H2b −0.033 to +0.033) | **helps**, beyond the coupling mechanism |
| **A5 onset** (R1.3) | Oracle exactness is 1.000 on all 513 onset cases (natural, hard, stress). The dominant failure is (c) **status extracted without an event time**: 127–210 of 215 natural cases. Event times are correct in 5–88 cases, and these are almost always exact. **ANCHOR-onset (exploratory, post hoc)** raises natural subgroup exactness from 0.163–0.516 to 0.963–1.000 (all cases 0.954–0.999), with 0–4 changed predictions outside the subgroup and FD unchanged except gpt-oss (+0.023 in the subgroup) | **helps but is partly circular:** ANCHOR-onset encodes the same onset convention as the gold. The clinical convention remains unsettled (A5 note) |
| **A6 contrasts** (R3) | All 225 archived contrasts are reproduced exactly (estimate, raw p, Holm p). The permutation floor binds for most co-primary decisions. Relative FD reduction for H1a is 0.87–0.99 | neutral, reporting only |
| **A7 external** (R3.4) | B0-C exceeds ANCHOR in all 10 configuration × profile comparisons (exact McNemar p ≤ 1.1e-4) and exceeds ANCHOR-D in 9 of 10 at p < 0.05 (Gemma MedCalc p = 0.071). ANCHOR vs B1 shows no difference (p ≥ 0.078) | **hurts, confirmed with uncertainty**. Figure 4 is redrawn with CIs |
| **A8 T1** (R3.3) | The case-weighted CP-on-n* interval is conservative: upper-bound coverage is ≥ 0.9865 in every cell (rate 0.002–0.03, ICC 0–0.9), and two-sided coverage is ≥ 0.9725. The family-level interval covers 0.955–0.993 two-sided | **helps.** T1 bounds are not anti-conservative |
| **A9 multiplicity** (R3.2) | A single Holm correction over the 30 natural superiority decisions changes **0** verdicts. There are 10 co-primary decisions; everything else is labelled secondary, replication, descriptive or exploratory | **helps** |
| **B1 timeline** (R3.1) | All amendments A1–A29 entered git before the first held-out inference (2026-12-21 23:12:50 EST). A1–A15 were in v2.2-pilot2-freeze, A16–A21 in v2.2.1, and A22–A29 in v2.3-final-freeze (22:11, about 1 h before inference). There is no public registry deposit; the deposit zip is prepared and **not uploaded** | neutral; the short gap to inference should be stated |
| **B2 error provenance** (R3.5) | Categories were assigned by a deterministic script (no LLM calls) from metric flags, and the definitions are copied verbatim. Human review of the categories is NOT RECORDED | the author must supply this |
| **B3** | The stress selection rule is quoted from the code (CHA2DS2-VASc yields no stress family). The repeat rationale is recorded (Pilot 2 agreement 0.935/0.946) | neutral |
| **B4** | S32 duplicates S13. S33 duplicates S5 and S14. S26–S31 and S33 were moved, not duplicated | cleanup proposed only |

**Corrections found.**
- The A8 definition originally used a size-weighted family estimand. It was amended (dated) before computing, and both versions are reported.
- No frozen-data discrepancy was found.
