# ANCHOR — Final amended experimental protocol v2.3 (candidate for the final freeze)

Status: **final amendment after Pilot 2**, prepared on 2026-12-21 on the investigators' instruction of the same day
(proceed toward the final freeze with all five configurations, subject to one targeted amendment). It becomes
binding only when the investigators approve the final freeze (§12). **Until then nothing in §8–§11 is
authorized.** No held-out note was opened, no test case was generated or regenerated, and no
confirmatory, hard-test, stress, external or MIMIC run was made in preparing it.

Amendment history: A1–A15 (v2.2, after Pilot 1), A16–A21 (v2.2.1, after the external audit), **A22–A29 (v2.3,
this amendment, after Pilot 2)**; details and evidence in `CHANGELOG_v2.3.md`. Earlier protocols, freezes, briefs
and results are preserved unchanged: v2.1 in `archive/v2.1/`, v2.2 in `archive/v2.2/`, v2.2.1 (with the Pilot 2
freeze `b17167b8…`) in `archive/v2.2.1/`. Pilot 1 and Pilot 2 findings, including every failure, are kept in
`FINDINGS_REGISTER.md`.

**Unchanged by v2.3:** the ANCHOR method and its parser, prompts, executor and declared assumptions; all
baselines (B0–B5); datasets, gold labels and case selection; hypotheses H1a–H5 and T1 with their comparisons,
strata and thresholds; the five model configurations, revisions, token budgets, reasoning settings and context
lengths; the exact-quote requirement; repeat 0 as the confirmatory repeat.
**Changed by v2.3:** inference for rare events (A23), one gate-report defect (A22), pinned CPU dependencies
(A28), a pre-specified secondary hardened variant with matched baselines (A24, A25), one descriptive stratum
and its sensitivity analysis (A26), the freeze procedure (A27) and repeat-based sensitivity analyses (A29).

## 1. Objective and claim
ANCHOR computes the exact set of clinical scores that a note supports across its admissible temporal
interpretations, from quote-grounded, value-checked evidence extracted by a local LLM, following each input's
published time semantics. Claim (bounded): *exact, provenance-constrained score computation across admissible
timepoints, with determinacy certified when it holds, under the declared assumptions (§3).* ANCHOR is not claimed
to be the first temporal verification method (MedCalc-Enforce detects temporal misattribution).

## 2. Scores and rule registry
CURB-65, PERC, Wells PE, CHA2DS2-VASc, McIsaac (modified Centor), SOFA (with urine output). Specifications,
sources, deviations DV1–DV4 and A1: `RULE_AUDIT.md`. Two independent implementations (declarative tables,
imperative code) agree exhaustively (tests). Source verification status (§14): MDCalc and MedCalc-Bench
Verified row by row; derivation papers at abstract level only (full texts not accessible from the study
environment; investigator-supplied PDFs needed).

## 3. Time semantics and declared assumptions (unchanged)
Scopes: INDEX, WINDOW (24 h, SOFA), EVER_BEFORE, PRIOR_TO_EPISODE (A1), LOOKBACK (4 weeks), ACTIVE_AT, AS_OF.
Tasks: *requested* (question names a timepoint), *convention* (the score's standard timepoint, named in the
question), *all* (every supported score across current-episode timepoints).
- **A-closed:** no undocumented event or status change in `[cur0, cur_end]`.
- **A-window:** documented SOFA values are the window's values.
- **A-undated:** undated history statements count as documented at the earliest current timepoint.
- **A-quote:** extraction is quote-grounded; value support is checked lexically, not semantically.
- **A1 (operational assumption):** "prior/previous PE or DVT" in PERC and Wells means before the current
  episode; the EVER reading is a pre-specified sensitivity analysis.
Contradictions are resolved by repairs (union over maximal consistent statement subsets).
**Documented temporal-semantics limitation (A26).** A condition "newly diagnosed" during the stay is extracted
by every Pilot 2 model as a positive status at the diagnosis timepoint without an event time. ANCHOR does not
equate diagnosis time with disease onset: under A-closed and an earlier documented negative, such evidence is
inconsistent and the repair returns a sound but wider set. The generator's gold dates the event at the
diagnosis timepoint, so on these cases "exact" partly measures agreement with that gold convention. The
primary prompt is not changed; the stratum and a sensitivity analysis are pre-specified (§9).

## 4. Data (unchanged; all hashes in data/MANIFEST.json)
| set | role | families | cases | renderer |
|---|---|---|---|---|
| dev | prompt development (closed after A2) | 120 | 920 | F1, F2 |
| pilot2 | Pilot 2 (done) | 24 | 184 | F1, F2, F4 |
| dev_hard | F4 development checks only | 60 | 460 | F4 |
| test | **confirmatory** | 360 | 2,760 | F1–F3 (F3 held out) |
| test_hard | secondary replication | 360 | 2,760 | F4 |
| test_stress | descriptive (selected) | 100 | 780 | F1–F3 |
Every case stores `gold`, `gold_missing_normal`, `gold_sens_ever` and post-hoc strata determinate,
timepoint_dependent, coupling_exposed; v2.3 derives `in_episode_onset` at scoring time from the gold facts (A26).
No test, test_hard or test_stress note has been inspected; none may be inspected before the runs finish.

## 5. Model configurations (unchanged; configs/models.yaml, revisions pinned)
Qwen4-35B-A3B reasoning *low* (primary) and *none* (ablation); gpt-oss-120b *medium*; Muse Glimmer 1.5 30B *low*
(text-only); Gemma 4 31B (TP=2, 32k context, max_tokens 8,192). Temperature 0; max_tokens per registry. All five
passed G1–G4 in Pilot 2 and are retained by the investigators' D-b decision (2026-12-21). Within-model
comparisons only.

## 6. Routes and methods
| route | methods | input |
|---|---|---|
| extract | **ANCHOR** (primary); B2 marginal; B3 first value + bounds; B4 abstain-on-conflict; ANCHOR@normal; ANCHOR@ever; **secondary: ANCHOR-H, B2-marginal-H** (A24/A25) | one extraction per case and repeat (matched evidence) |
| point | B1-LLM (missing = normal / bounds / @normal); not applicable to task *all* | single value per variable |
| direct | B0 (open-book; may list several scores) | note + the rule-semantics block shared with B5 |
| executor | B5 LLM executor | exactly the parsed, verified evidence ANCHOR executes on + the same rule-semantics block |
| executor_h (new, A25) | **B5-llm-executor-H** (secondary) | the hardened evidence E_H in the frozen B5 prompt |
Parsing (unchanged): both keys required; unique timepoint ids; numeric finite hours; episode in {current, prior};
exact-quote check; lexical value support; accepted alternative units converted exactly; anything else rejected
and counted.

### 6.1 Hardened variant ANCHOR-H (A24; secondary; `anchorcalc/hardened.py`, version 1.1)
ANCHOR-H reads the same raw extraction text of the same repeat as ANCHOR, parses it with the unchanged parser and
adds three deterministic safeguards, one per false-determinate mechanism found in Pilot 2:
- **H-1 SOFA rejections propagate uncertainty.** Every SOFA observation the parser (or H-2) rejects is kept as a
  "rejected observation" with its timepoint. If it may lie in a scoring window (its timepoint is in
  `[t, t+24 h)`, or its time is null or unresolvable), A-window no longer certifies that organ's worst value
  there: the organ's points range from the worst documented points up to the maximum (all points if nothing
  valid is documented). Composite sub-variable names (`cardio.map`, `pf_ratio`, …) map to their organ;
  unmappable rejections are counted, not used.
- **H-2 Variable-specific quote support and negation scope.** A kept observation must quote a term naming its
  variable (lexicon written from the variable definitions). A boolean *false* needs the term inside a negation
  scope (NegEx-style cue before the term in the same clause, or a post-cue within 40 characters; pseudo-negations
  such as "time not documented" excluded) or a variable-specific normal-state term (e.g. "oriented" for
  confusion); a boolean *true* needs a term outside every negation scope. Failing observations are dropped, as
  the parser drops unsupported values, and counted (`h_drop_support`, `h_drop_negation`). The exact-quote
  requirement is unchanged.
- **H-3 Conventional scoring timepoint.** When the question explicitly names the score's conventional timepoint
  (frozen question templates: "at its standard timepoint, X" or "at X", X = emergency department presentation,
  admission, the initial clinic visit, (the first 24 hours of) ICU admission), the frozen semantics fix it as the
  earliest current-episode timepoint. If the extracted requested timepoint is a different timepoint, the
  mismatch is not resolved in either direction: the score set is the union over both (`h_tp_mismatch`).
H-1 and H-3 only widen score sets; H-2 removes unsupported statements, which usually widens a set and can narrow
it only when the removed statement was the sole conflicting one.
**Provenance.** ANCHOR-H was designed after Pilot 2, from its failures. Its lexicon 1.0 was revised once (1.1:
pseudo-negation list) after the H-2 drops on Pilot 2 outputs were reviewed; at 1.1 it keeps all 15,452 gold
evidence quotes of dev, dev_hard and pilot2 (test `test_h2_keeps_every_gold_evidence_quote_in_dev`). On Pilot 2
it removes 16 of 17 false-determinate case-repeats without changing exact match on F1/F2. Those Pilot 2
numbers are development estimates, optimistic by construction; the only evidence for ANCHOR-H is the
pre-specified secondary analysis on `test` (§9.1). The residual Pilot 2 mechanism (a model's wrong event timing:
"6 weeks ago" → 420 h) is outside H-1–H-3 by design and is not addressed.

### 6.2 Matched evidence (A25)
- E = the parsed, verified evidence of a repeat; E_H = E minus H-2 drops. Both are serialized with the frozen
  `evidence_json`; their sha256 identifies them.
- ANCHOR, B2–B4 and B5 use E. ANCHOR-H and B2-marginal-H use E_H with H-1 and H-3. B5-llm-executor-H receives
  E_H in the frozen B5 prompt.
- **Additional B5 runs.** Route `executor_h` makes a new B5 call only for cases where E_H ≠ E (Pilot 2 rate:
  0–3 per 552 case-repeats, i.e. about 0–15 calls per configuration on `test`). For every other case, the record
  points to the B5 output on byte-identical evidence ("reused"). Every executor and executor_h record stores
  `evidence_sha256`; `score_runs.py` re-derives the evidence from the same repeat's extraction and stops with an
  error on any mismatch. The number of new calls and of verified records is reported.
- **Asymmetry (reported).** H-1 and H-3 are executor semantics that the frozen B5 prompt cannot express without
  a prompt change, which this protocol forbids. ANCHOR-H vs B5-H therefore compares the same evidence under
  different executors; this is the intended contrast, and the asymmetry is stated with the results.

## 7. Pilot 2 (completed 2026-12-21; v2.2.1 freeze `b17167b8…`)
Design, gates G1–G4 (≥ 0.95, ≤ 0.05, ≥ 0.90, ≥ 0.85), the all-case rule (A16), coverage (A18) and decision rules
D-a–D-d are unchanged; results in `archive/v2.2.1/` and `results/pilot2/`. All five configurations passed;
D-b = proceed; the investigators approved proceeding with all five. v2.3 corrects the reported checks:
- **M5 (A22, defect fixed):** B5 valid output among B5 calls made on valid evidence, counted per repeat from
  the raw records (v2.2.1 computed it after collapsing repeats; the failing test is now a regression test).
- **M2 and M3 (A23):** paired interval for ANCHOR − B2 (never upper(A) − estimate(B)); M3 case-weighted with the
  family-level estimand beside it.
Pilot 2 rescored with v2.3 (`results/pilot2_v2.3_rescore/`): every v2.2.1 primary row value reproduced exactly;
gates and eligibility unchanged.

## 8. Confirmatory analysis (scripts/analysis.py; only after the final freeze)
Set: `test`, **repeat 0**. Paired by case; Holm across the five configurations within each hypothesis
(m = 5 always, A23); α = 0.05.
| id | metric | comparison | cases | role |
|---|---|---|---|---|
| H1a | false-determinate | ANCHOR < B0 | all | co-primary |
| H2 | exact set | ANCHOR > B2 | coupling-exposed | co-primary |
| H1b | false-determinate | ANCHOR < B0 | timepoint-dependent | secondary |
| H2b | exact set | ANCHOR > B0 | timepoint-dependent | secondary |
| H3 | exact (undocumented = normal, both) | ANCHOR@normal vs B1@normal, non-inferiority margin −0.02 | determinate ∩ B1-applicable | secondary |
| H5 | exact; false-determinate | ANCHOR vs B5 | all | secondary (ablation) |
| T1 | false-determinate upper 95% CI ≤ 0.03 | ANCHOR | all | research benchmark target, **not evidence of clinical safety** |
B1 against ANCHOR on timepoint-dependent cases is descriptive only.
**Exact-set comparisons** (H2, H2b, H3, H5-exact): case-weighted mean difference, family-clustered bootstrap 95% CI
(2,000), family-level sign-flip permutation p (10,000), unchanged.
**Rare events (A23, supersedes A20).** Two estimands, always reported together:
- *case-weighted* θ_C = share of cases with the event (the estimand of T1 and of H1a/H1b/H5-falsedet);
- *family-level* θ_F = share of families with ≥ 1 event (families are the independent units).
Single rates: θ_F has an exact Clopper–Pearson interval on family counts. θ_C has a Clopper–Pearson interval on
the ρ = 1 effective sample size n* = (Σ m_f)² / Σ m_f² (Kish effective number of families; equals the number of
families when families are equal-sized, which reproduces the v2.2.1 bound: 0 events in 360 families → 0.0102).
It needs no ICC estimate and is monotone in events. The Kish interval with the ANOVA ICC is reported as
secondary only (non-monotone).
Paired differences A − B (H1a, H1b, H5-falsedet; M2 in the pilot): **never upper(A) − estimate(B)**, which is not
a confidence bound for a difference.
- Case-weighted difference: family-clustered bootstrap CI when ≥ 5 families contain a discordant case; otherwise
  Newcombe's hybrid score interval for paired proportions (method 10) on the case-weighted proportions, with
  the ρ = 1 effective sample size and the case-level correlation of the paired values.
- Family-level difference (reported): Newcombe method 10 on the per-family any-event indicators.
- p-value: family-level sign-flip permutation, enumerated exactly when ≤ 16 families differ. **Every
  configuration's p enters Holm**; with fewer than 5 discordant families the smallest attainable p (≥ 0.125) cannot reach
  significance, and the table says so.
- Verdict "supported" for a *lower* hypothesis requires upper CI < 0 and Holm p < 0.05 (*higher*: lower CI > 0 and
  Holm p < 0.05); for H3, lower CI > −0.02.
T1 is evaluated on θ_C; θ_F is reported beside it.
**Replication:** the same tables on `test_hard`, repeat 0. **Descriptive:** `test_stress`, repeat 0.

## 9. Secondary and sensitivity analyses (pre-specified)
### 9.1 Hardened variant (A24/A25; secondary, separate Holm family per hypothesis, never pooled with §8)
| id | metric | comparison | cases |
|---|---|---|---|
| S1a | false-determinate | ANCHOR-H < B0 | all |
| S1b | false-determinate | ANCHOR-H < B0 | timepoint-dependent |
| S2 | exact | ANCHOR-H > B2-marginal-H | coupling-exposed |
| S2b | exact | ANCHOR-H > B0 | timepoint-dependent |
| S5 | exact; false-determinate | ANCHOR-H vs B5-llm-executor-H | all |
| S0 | exact; false-determinate | ANCHOR-H vs ANCHOR (cost and benefit of hardening) | all; descriptive |
| T1-H | false-determinate upper 95% CI ≤ 0.03 | ANCHOR-H | all; same target, same caveat |
Same inference as §8. Also reported: per-configuration counts of H-1 openings, H-2 drops, H-3 mismatches, new
B5-H calls and evidence-verified records. ANCHOR-H results never replace a primary result; if ANCHOR fails T1
and ANCHOR-H meets it, both are reported as such.
### 9.2 Other sensitivity analyses
- **A1:** EVER reading (`ANCHOR@ever` vs `gold_sens_ever`).
- **Undocumented = normal:** ANCHOR@normal.
- **Closed-episode axiom dropped:** the oracle study.
- **Wells excluded:** DV1.
- **MedCalc missing profile and SOFA boundaries:** external (§10).
- **In-episode onset (A26).** Every method's exact and sound rates by the stratum `in_episode_onset` (a gold
  event fact of an EVER/PRIOR/LOOKBACK variable dated at or after the start of the current episode). H1a, H2 and
  H5 are recomputed excluding the stratum (descriptive; no Holm claim). Pilot 2 (F1/F2, 8 cases) found ANCHOR
  exact 0.25–0.38 in the stratum against 0.92–1.00 for B0 and B5; this is reported, not tuned.
- **Repeats (A29).** Repeat 0 is primary for every configuration. On `test`, Qwen4 (low) and gpt-oss-120b also run
  repeats 1 and 2 (their Pilot 2 score-set agreement was 0.935 and 0.946). Reported for each: H1a, H2, T1 and
  ANCHOR exact per repeat; the same on per-case means over repeats (`collapse_reps`); the worst case
  (false-determinate in any repeat); score-set agreement. Nothing from repeats 1–2 enters a primary verdict or a
  Holm family.

## 10. External validation (after the final freeze; unchanged)
MedCalc-Bench Verified **test** overlap (120 cases): accuracy under the benchmark convention, profiles `normal`
and `medcalc`, unit conversion, SOFA boundary flags and MedCalc-boundary sensitivity, label coverage of ANCHOR's
set, set size, timepoint prevalence. **Train** overlap (1,273): timepoint prevalence only, in a separate file and
report, never pooled with test. Single-score labels cannot validate score sets. Local models only.

## 11. Optional MIMIC-IV (unchanged)
Only after the investigators confirm credentialed PhysioNet access and the data-use agreement in writing.
Local models only; no MIMIC data, notes or row-level outputs leave the server or enter the repository or any
external service. SOFA rule validation against mimic-code `first_day_sofa`; end-to-end on rendered structured
data; reported separately from free-text claims.

## 12. Freeze procedure (A27)
1. This package carries `FREEZE_FINAL.json` with stage **final-candidate**: hashes of the code (including
   `anchorcalc/hardened.py`), prompts, gates, analysis, model registry, `requirements-cpu.txt`, this protocol, the
   full-study runner and instruction (`server_tools/full_run.sh`, `CLAUDE_CODE_FULL.md`), and every data file.
2. The investigators review the package. If they accept it, they run `python -I scripts/freeze.py approve --by
   "<name>"`, which re-verifies every hash and sets stage **final** with their name and time, then commit and tag
   `v2.3-final-freeze`. Any change requested in review means a new candidate and a new review.
3. `run_vllm.py` refuses frozen runs unless the freeze verifies **and** its stage is final. The Pilot 2 freeze
   (`archive/v2.2.1/FREEZE_PILOT2.json`) no longer verifies against this tree by design.
4. After approval: no change to any frozen file. A defect found during the full study is proven by a failing
   test and reported; the study stops for the investigators (no self-fix).

## 13. Safeguards (investigators, 2026-12-21; carried forward and extended)
1–10 as in v2.2.1: A1 an operational assumption with sensitivity analysis; earlier packages, results and hashes
preserved; everything frozen before runs; B1 on identical subsets; B5 on exactly ANCHOR's evidence; repeats are
repeated measurements; external train separate from test; 0.03 a research target, not safety evidence; F4 never
tuned on test performance; all negative findings reported.
11 (v2.3) The primary method and comparisons are those of v2.2.1; the hardened variant is secondary and labelled
as developed after Pilot 2. 12 Matched evidence is verified by hash, not assumed. 13 Every configuration enters
Holm; rare-event differences use paired intervals. 14 Newly diagnosed conditions are a documented limitation,
not a prompt change. 15 CPU analysis dependencies are pinned and checked before any scoring.

## 14. Limitations carried into the full study
- **Synthetic, templated notes.** F4 is harder but still synthetic. External relevance rests on MedCalc-Bench
  Verified (single-score labels) and optional MIMIC.
- **Source review incomplete.** Derivation papers were checked at abstract level only; full texts could not be
  accessed from the study environment on 2026-12-20 or 2026-12-21 (RULE_AUDIT.md §C, §E).
- **A1 untested.** A1 is an operational assumption; Pilot 2 had no case that distinguishes it.
- **Strict exact-quote rule.** It penalizes per-variable paraphrases of grouped negations (F4; Gemma B0 > ANCHOR
  in Pilot 2).
- **Non-determinism at temperature 0** (vLLM batching).
- **Gemma B5 truncation.** B5 truncates at Gemma's frozen max_tokens.
- **Runtime support.** Qwen4 needs a nightly vLLM; Glimmer 1.5 has partial architecture support.
- **In-episode onset convention** (§3, A26).
- **ANCHOR-H is post hoc.** Its pilot gains are development estimates.
- **Not a safety claim.** T1 is not evidence of clinical safety.
