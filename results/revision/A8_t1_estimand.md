# REVISION R1 — post hoc analysis of archived outputs (Phase A/B)

## A8. T1 estimand (verbatim protocol quotes; no reinterpretation)

Source: `PROTOCOL_v2.3.md` (frozen, v2.3-final-freeze). Line numbers in brackets.

> [153] | T1 | false-determinate upper 95% CI ≤ 0.03 | ANCHOR | all | research benchmark target, **not evidence of clinical safety** |
> [158] - *case-weighted* θ_C = share of cases with the event (the estimand of T1 and of H1a/H1b/H5-falsedet);
> [159] - *family-level* θ_F = share of families with ≥ 1 event (families are the independent units).
> [160] Single rates: θ_F has an exact Clopper–Pearson interval on family counts. θ_C has a Clopper–Pearson interval on
> [161] the ρ = 1 effective sample size n* = (Σ m_f)² / Σ m_f² (Kish effective number of families; equals the number of
> [162] families when families are equal-sized, which reproduces the v2.2.1 bound: 0 events in 360 families → 0.0102).
> [176] T1 is evaluated on θ_C; θ_F is reported beside it.
> [203] - **Repeats (A29).** Repeat 0 is primary for every configuration. On `test`, Qwen4 (low) and gpt-oss-120b also run
> [204]   repeats 1 and 2 (their Pilot 2 score-set agreement was 0.935 and 0.946). Reported for each: H1a, H2, T1 and
> [205]   ANCHOR exact per repeat; the same on per-case means over repeats (`collapse_reps`); the worst case
> [206]   (false-determinate in any repeat); score-set agreement. Nothing from repeats 1–2 enters a primary verdict or a
> [207]   Holm family.

Reading aid (not a reinterpretation): T1 is evaluated on the case-weighted θ_C, repeat 0; the 'false-determinate in any repeat' quantity is listed among the A29 repeat-sensitivity reports, and 'Nothing from repeats 1–2 enters a primary verdict or a Holm family'.
