# ANCHOR v2.2 / v2.2.1 — change log (post-pilot protocol amendments)

## v2.2.1 — targeted corrections after the external audit of v2.2 (2026-12-21, before any Pilot 2 run)

Baseline: the delivered v2.2 package (sha256 `e4a24a82…dc9`, freeze combined `e2dd6248…3cc`), preserved in
`archive/v2.2/`. The audit confirmed both hashes, the 65 tests, the 26 archived Pilot-1 result files, family
separation and the mock pipeline, and found one confirmed defect (A16) plus five issues (A17–A21). **No
dataset, gold label, case, hypothesis, baseline set, threshold or decision rule changed**; no GPU run and
no test-set output was used. Prompts changed (A17, A19), so the Pilot-2 freeze was recreated.

| id | change | files | evidence |
|---|---|---|---|
| A16 | **G4 defect fixed.** Gate metrics are set per repeat for every expected case *before* repeats are averaged: G1 valid 1/0; G3 recall and G4 attribution (semantic and strict) = value if the extraction is valid, **0 if invalid**. v2.2 dropped invalid repeats from the attribution mean, so a model with 95% valid extractions and 0.89 attribution on them passed G4 at 0.890 instead of failing at 0.95 × 0.89 = 0.8455. A valid extraction with nothing gradable stays "not applicable". | `anchorcalc/stats.py` (`add_allcase`, `collapse_reps`), `scripts/pilot_gate.py` | `test_exact_eligibility_reversal` (old rule 0.890 ≥ 0.85 pass; new 0.8455 fail; G1 0.95 pass) |
| A17 | **B0 receives the same rule information as B5.** One rule-semantics block (criteria; per-variable time semantics; task rule; undated history at the earliest timepoint; in-episode events always timed; **D1: a DVT/PE diagnosed during the episode is not "prior"**; conflicts → every consistent combination; unknown ≠ normal) is generated once and inserted verbatim in both the direct (B0) and executor (B5) prompts. B0 adds only note-specific lines (undated values; unit conversion), B5 only evidence-format lines. The task rule no longer refers to a JSON field. | `anchorcalc/llm_io.py` (`rule_semantics`, `DIRECT_TMPL`, `EXECUTOR_TMPL`, `TASK_RULE`) | `test_b0_and_b5_receive_identical_rule_semantics` (all 184 Pilot-2 cases); D1 line present exactly for PERC and Wells PE |
| A18 | **Complete coverage before gates; raw outputs preserved.** `score_runs.py` stops on duplicate or unknown case ids and writes `coverage.<split>.json` (per configuration × repeat × route: expected, present, missing). `pilot_gate.py --expected-reps 3` computes gates only for configurations with every repeat, route and case (point: 140); otherwise INCOMPLETE, not eligible. `run_vllm.py` never overwrites: `--rerun` archives old outputs to `superseded/<timestamp>/` and logs `RERUNS.log`; re-running extract requires executor in the same run; `--ids/--limit` refused in frozen runs. `pilot2_run.sh` supports `REPS=… RERUN=1`. | `scripts/score_runs.py`, `scripts/pilot_gate.py`, `scripts/run_vllm.py`, `server_tools/pilot2_run.sh` | duplicate, missing-repeat, missing-route, rerun-preservation and complete-mock tests |
| A19 | **VTE extraction independent of D1.** The extraction prompt asks for every documented DVT/PE before *or during* the current episode with its timing; the scoring code applies D1 (primary) or the ever reading (sensitivity) to the same evidence. The point route (B1) still asks for the criterion itself (diagnosed before the episode). | `anchorcalc/llm_io.py` (`VAR_DOC`, `SCOPE_DOC`, `POINT_DOC`) | `test_extraction_asks_for_all_vte…`; `test_sensitivity_analysis_is_valid_end_to_end` (27 dev D1 cases: ANCHOR and ANCHOR@ever both exact 1.000 with oracle evidence; Pilot 2 contains no such case) |
| A20 | **Rare-event intervals reviewed.** The family bootstrap gives a degenerate [0, 0] when no false-determinate event occurs. T1 and M3 now use Clopper–Pearson with n_eff = number of families (ρ = 1, design-effect ceiling): valid for any within-family correlation and monotone in events (0 events: 18 families → 0.185, 360 → 0.0102). A Kish interval with the ANOVA ICC was considered and is reported as secondary only, because it is non-monotone (360 × 8 cases: 0 events → 0.0102, 1 event → ρ̂ ≈ 0 → 0.0019). Paired false-determinate comparisons (H1a, H1b, H5-falsedet, M2) use the bootstrap/permutation only with ≥ 5 discordant cases; otherwise "not testable", no p-value enters Holm, and the bound upper(ANCHOR) − estimate(comparator) is reported. | `anchorcalc/stats.py` (`rare_rate_ci`, `paired_rare`), `scripts/analysis.py`, `scripts/pilot_gate.py` | zero-event, monotonicity and fallback tests |
| A21 | **B1 Pilot-2 count corrected** to 140 applicable cases (184 − 44 task-*all*); the brief said 138. | `CLAUDE_CODE_PILOT2.md`, protocol §7 | `test_b1_applicable_count` |

Consequences to report, not hide: at pilot scale M3 cannot reach the 0.03 target even with zero events
(18 families → upper 0.185); this is by design, M3 is never used for selection. The full test set (360
families) can meet T1 only if ANCHOR's false-determinate rate is roughly ≤ 1%. Tests: **81 pass**
(`results/TEST_RESULTS_v2.2.1.txt`).

---

# v2.2 — change log (post-pilot protocol amendments)

Baseline: the v2.1 Pilot-1 review package exactly as received
(sha256 `8469cd44…937e`, `archive/v2.1/PILOT_PACKAGE_SHA256.txt`; git commit `2569522` in this package).
All amendments below were made **after Pilot 1** (2026-12-21), approved by the investigators with ten
safeguards (PROTOCOL_v2.2.md §13), and **before Pilot 2**. Nothing here used any test, stress,
hard-test or external benchmark output: none has been run.

## Preserved (safeguard 2)
| item | location |
|---|---|
| v2.1 Pilot-1 results, raw model outputs, logs, gate report, error analyses | `archive/v2.1/pilot1_results/` |
| v2.1 smoke tests | `archive/v2.1/smoke/` |
| v2.1 dataset manifest and hashes | `archive/v2.1/MANIFEST_v2.1.json` |
| v2.1 Pilot-1 case file and family list | `archive/v2.1/pilot.jsonl`, `archive/v2.1/pilot1_families.txt` |
| v2.1 rule audit | `archive/v2.1/RULE_AUDIT_v2.1.md` |
| v2.1 oracle studies | `archive/v2.1/oracle_natural_v2.1/`, `archive/v2.1/oracle_stress_v2.1/` |

## Amendments
| id | decision | change | reason (finding) | files | tests |
|---|---|---|---|---|---|
| A1 | D1 | New scope PRIOR_TO_EPISODE for `prior_vte` in PERC and Wells; v2.1 EVER reading kept as sensitivity registry `RULES_EVER` and `gold_sens_ever`. Closed-episode axiom made inclusive at the episode start (`[cur0, cur_end]`). | Pilot 1 PERC#0006: gold counted a DVT diagnosed on day 2 as "prior VTE"; both models did not. Sources word the item as previous/prior history; none addresses in-episode diagnosis → operational assumption (RULE_AUDIT.md §A1). | rules.py, temporal.py, executor.py, gold.py, generator.py, llm_io.py | test_temporal (6,000 event cases incl. the new scope + 3,000 status cases), test_v22 A1 |
| A1b | — | Gold oracle: infinite look-back spans now use true −∞ instead of −10⁷. | Bug found by the fuzz test when the new window was added. Verified to change **no** v2.1 answer: all 4,598 stored v2.1 golds reproduce exactly under `RULES_EVER`. | gold.py | test_temporal |
| A2 | D2 | Extraction prompt: (i) value formats for composite variables and "never split them"; (ii) never create a timepoint for an undated value, every timepoint needs numeric hours; (iii) requested_timepoint mandatory when the question names a timepoint or the standard timepoint; plus "copy numbers and units as written". Point prompt: units and composite formats. | Pilot 1 failures B–D (invalid null-hours timepoints; requested timepoint not set; flattened SOFA variables). Counting invalid outputs as failures, strict attribution was 0.846 / 0.848 < 0.85, so the plan's single dev-only revision applies. **Protocol deviation, disclosed:** made after inspecting Pilot-1 outputs; Pilot 2 uses fresh families. | llm_io.py | test_llm_io, test_v22 |
| A3 | D3 | Gate G4 = semantic strict attribution (accepts only declared assumption A-undated; age/sex timepoint-irrelevant); all gates count every expected case (invalid = failure). Strict attribution still reported. | The strict metric contradicted the protocol's own assumption A-undated (127 / 114 Pilot-1 facts); 3 / 6 facts attached to a prior encounter remain errors under the semantic metric. | pilot_gate.py (metric added at Stage 0, metrics.py) | test_metrics_semantic (now incl. F4) |
| A4 | D4 | Hypotheses restructured: H1a/H1b ANCHOR vs B0 (set-capable); H2 vs B2; new H2b vs B0; H3 non-inferiority on identical B1-applicable subset; H5 B5 ablation; T1 0.03 benchmark target (not a safety claim). B1 vs ANCHOR on timepoint-dependent cases descriptive only. | H1 against point extraction was near-true by construction. | analysis.py, PROTOCOL §8 | test_v22 (pipeline) |
| A5 | D2/D4 | B1 not applicable to task *all*: no point call, rows `applicable=0`, excluded; all B1 comparisons on identical applicable subsets. | 6 gpt-oss point outputs were list answers to *all* questions — a format limit, not a method failure. | run_vllm.py, score_runs.py | test_v22 |
| A6 | D4 | New baseline B5 (LLM executor): same model receives exactly the parsed, verified Evidence ANCHOR executes on (serialized), the same criteria text, the time semantics and declared assumptions in words; no note text. Runs after extraction, same repeat. If the extraction is invalid, B5 is invalid too (as ANCHOR). | Reviewer question "why a deterministic executor?" | llm_io.py, run_vllm.py, score_runs.py | test_v22 (prompt built from evidence only; end-to-end) |
| A7 | D5 | Model configurations: Qwen4 low + none, gpt-oss medium, Glimmer 1.5 low, Gemma 4 at TP=2 / 32k. Mistral dropped. | Gemma's 9,216-token single-GPU setting left cache for ~1 request and would truncate long notes. | configs/models.yaml | — |
| A8 | E1/E3 | Unit normalization: urea mmol/L (×2.8), °F, creatinine and bilirubin µmol/L; the claimed unit must agree with the quote; unknown units rejected. | Real notes (external set) use these units; v2.1 rejected them. | units.py, llm_io.py | test_llm_io, test_v22 |
| A9 | E2, E5, E6 | Missing-value profile `medcalc` (unstated cough = absent) and SOFA MedCalc-boundary registry — external sensitivity only; boundary flags reported. | Stage 0 comparison with MedCalc-Bench Verified. | executor.py, rules.py, medcalc_external.py | test_v22 |
| A10 | new | F4 hard renderer (alternative units, abbreviations, relative clock-time phrases, reversed chronology, grouped negations, family-history and lab distractors, filler) and sets `dev_hard` (460) / `test_hard` (2,760). Separate RNG: F1–F3 notes byte-identical to v2.1. Designed from the specification only (safeguard 9). | Pilot-1 extraction was near ceiling (recall ≈ 0.98) on templated notes. | generator.py, make_dataset.py | test_v22 F4 (exactness, truth, mock round-trip with units, pronoun consistency), adversarial metric tests on F4 |
| A11 | — | Pilot 2: 18 dev families never used in Pilot 1 (3 per score) + 6 dev_hard families = 24 families, 184 cases; 3 repeats. | Avoid tuning to Pilot-1 cases. | make_dataset.py, data/pilot2.jsonl | test_v22 (no overlap) |
| A12 | safeguard 6 | Repeats are repeated measurements: per-case means before any gate or CI; run-to-run agreement reported. Confirmatory analysis uses repeat 0. | — | stats.py, pilot_gate.py, analysis.py | test_v22 |
| A13 | safeguard 7 | MedCalc-Bench train and test cases live in separate files; the scorer refuses mixed files; train is prevalence-only unless label provenance is confirmed. | — | medcalc_external.py | — |
| A14 | safeguard 3 | Freeze: `scripts/freeze.py` hashes code, prompts, gates, analysis, model registry, protocol and data; `run_vllm.py` refuses to run on any mismatch. | — | freeze.py, run_vllm.py | test_v22 Freeze |
| A15 | — | Deviation ids renamed DV1–DV4 (collided with decisions D1–D5); oracle B1 described as a first-mention heuristic (real LLM point extraction does better). | Pilot-1 review. | RULE_AUDIT.md, PROTOCOL | — |

## Effects on data (verified)
| set | cases | notes changed vs v2.1 | gold changed (A1) | v2.1 gold == `gold_sens_ever` |
|---|---|---|---|---|
| dev | 920 | 0 | 27 (PERC 15, Wells 12) | 920/920 |
| test | 2,760 | 0 | 57 (PERC 33, Wells 24) | 2,760/2,760 |
| test_stress | 780 | 16 (2 families re-selected: selection uses gold) | 49 | 766/780 (the 14 differ only because their families were re-selected) |
| Pilot-1 cases | 138 | 0 | 3 (PERC#0006) | 138/138 |
New sets: dev_hard 460, test_hard 2,760, pilot2 184.

## Verification (CPU, this package)
- Tests: **65 pass** (`results/TEST_RESULTS_v2.2.txt`): 9,000 randomized temporal cases (both oracles
  agree), adversarial attribution corruptions on F1–F4, F4 exactness and unit round-trips, B1
  applicability, B5 evidence-only prompts, repeats, freeze detection, MIMIC fixture.
- Oracle studies (`results/oracle_*`): natural set ANCHOR exact 1.000 vs B2 0.853 (+0.147 [0.137, 0.156]);
  F4 identical by construction (the oracle reads gold evidence, so rendering cannot matter there).
- Re-scoring archived Pilot-1 outputs under v2.2 (`results/pilot1_rescored_v2.2/`): ANCHOR exact
  0.978 (Qwen4) / 0.949 (gpt-oss), false-determinate 0.000; under the EVER reading the v2.1 numbers are
  reproduced exactly (0.957 / 0.928, 0.007). **Not independent evidence**: A1 was decided after seeing
  these cases. Pilot 2 is the first test on unseen families.

## Negative findings and limitations carried forward (safeguard 10)
- Closed-episode axiom: if gold drops it, ANCHOR's sets match 0.824 with 0.073 false-determinate
  (natural set); the axiom is a stated modelling choice and both configurations are reported.
- One misassigned timepoint → ANCHOR sound 0.958, false-determinate 0.015 (oracle injection).
- Pilot 1: B0 direct was competitive on timepoint-dependent cases for Qwen4 (+0.231, n = 26, not significant).
- Pilot 1: H3 non-inferiority not shown for gpt-oss (CI lower bound −0.049).
- Derivation papers verified at abstract level only; full-text row-by-row check still open (PDFs needed).
- A1 is an operational assumption, not an established clinical definition.
- Templated notes; the F4 renderer is harder but still synthetic. External relevance rests on
  MedCalc-Bench Verified (single-score labels) and optional MIMIC.
- Qwen4 needs a nightly vLLM; Glimmer 1.5 runs text-only on partial architecture support.
