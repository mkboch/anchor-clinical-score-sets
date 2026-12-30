# REVISION R1 — post hoc analysis of archived outputs (Phase A/B)

# Operational definitions (frozen before computation)

**Commit and status**
- Committed on branch `revision-r1` before any Phase A/B computation, apart from the Phase 0 reconciliation and inventory.
- Every analysis here is **post hoc**: the study's results were already known when these definitions were written.
- Nothing below is prespecified or confirmatory.
- A definition is never edited after its output has been seen. If one proves unworkable, a dated amendment is added below and both results are kept.

**Common conventions (all analyses)**
- **Data.**
  - Archived row files are read-only: `~/ANCHOR_v2.2/code/results/full/{test,test_hard,test_stress}/llm_rows.*.csv`.
  - Case files are the frozen `data/*.jsonl` (gold sets are in the case `gold` field).
  - Repeat 0 unless stated.
  - "Natural" = `test`, "hard" = `test_hard`, "stress" = `test_stress`.
- **Predicted set P.** `pred` split on `|`. `invalid` and `abstain` are invalid predictions.
- **Gold set G.** The case's `gold` field; Wells PE is in half-point units in both P and G. The archived `exact` flag equals [P = G] for every valid row (Phase 0 check, 41,387/41,387).
- **Methods.**
  - ANCHOR, ANCHOR-H, B0 = `B0-direct`, B1 = `B1-LLM-normal`, B2 = `B2-marginal`, B5 = `B5-llm-executor`.
  - B1 covers only applicable rows (`applicable` = 1; all-scores tasks excluded).
- **Uncertainty.**
  - CIs: family-cluster bootstrap, 2,000 resamples of families, seed 20261228. This reuses the frozen `anchorcalc.stats.cluster_mean_ci` / `paired_effect` with that seed.
  - Paired p-values: two-sided family-level sign-flip permutation on per-family sums of case differences, via the frozen `anchorcalc.stats.signflip_p`. Exact enumeration when ≤ 16 families are discordant; otherwise 10,000 Monte Carlo flips, seed 20261228.
  - All p-values are raw and descriptive. No Holm verdicts are assigned unless stated.
- **Invalid predictions.** Invalid or abstaining predictions count 0 for every "agreement" or "determinacy" indicator, as in the frozen metrics.

## A1. Band-level agreement (R1.1)

- **Bands.** Only the frozen registry bands (`Rule.bands`) are used:
  - CURB-65 {0–1, 2, 3–5};
  - PERC {0, ≥ 1};
  - Wells PE {< 2, 2–6, > 6}, which are points 0–3, 4–12 and 13–25 in half-point units;
  - McIsaac {≤ 1, 2–3, ≥ 4}.
- **Excluded.** CHA2DS2-VASc and SOFA have no registry bands. They are excluded and no bands are invented for them.
- **Band map.** B(S) = {Rule.category(s) : s ∈ S}.
- **Per-case indicators (valid P only; otherwise 0):**
  - band-exact: B(P) = B(G).
  - band-determinate prediction: |B(P)| = 1.
  - false band-determinacy: |B(P)| = 1 and B(P) ≠ B(G).
  - gold band-ambiguity (a case property): |B(G)| > 1.
  - set-ambiguous but band-determinate (a case property): |G| > 1 and |B(G)| = 1.
- **Reported for** ANCHOR, ANCHOR-H, B0, B1, B2 and B5, per configuration × split, overall (four rules pooled, case-weighted) and per rule, with family-bootstrap 95% CIs.
- **Paired contrast.** ANCHOR − B0 for band-exact and false band-determinacy, as a bootstrap CI plus permutation p. Descriptive.
- **Case properties.** The gold properties are reported per split and rule.

## A2. Initial-assessment restriction (R1.2)

- **Initial-assessment case.** The scored timepoint is the earliest current-episode anchor:
  - `task` = convention; or
  - `task` = requested and `requested` equals the id of the current-episode anchor with the smallest `time_h`.
- **Excluded.** All-scores tasks (`task` = all) are excluded. Requested-later cases are "later".
- **Expected count.** 300 initial-assessment cases per rule on the natural test, with PERC and Wells 180 later. A different count is recorded and the analysis stops.
- **Contrasts recomputed on these subsets.** These use the frozen definitions of metric, comparator and stratum:
  - H1a (FD, ANCHOR vs B0);
  - H2 (exact, ANCHOR vs B2, coupling-exposed), where non-empty;
  - H2b (exact, ANCHOR vs B0, timepoint-dependent), where non-empty;
  - H5-exact and H5-falsedet (ANCHOR vs B5).
- **Subsets:**
  - (i) all six rules, initial-assessment cases only;
  - (ii) PERC and Wells pooled, initial versus later, and each rule separately.
- **Reporting.** Estimates, bootstrap CIs, raw permutation p and discordant families. No Holm verdicts.

## A3. Set width (R2.5, part of R2.3)

- **Width measures** for valid predictions:
  - |P|;
  - excess width |P \ G|;
  - missed width |G \ P|.
- **Per method × configuration × split, reported:**
  - mean |P|, mean excess and mean missed width;
  - median and 90th percentile of |P| (nearest-rank);
  - singleton rate P(|P| = 1);
  - collapse rate P(|P| = 1 | |G| > 1);
  - the invalid/abstain rate, which is the denominator caveat.
- **Strata.** Overall and split by gold determinacy (|G| = 1 vs > 1).
- **Methods.** ANCHOR, ANCHOR-H, B0, B1 (applicable), B2, B3, B4 and B5.
- **External (120 MedCalc cases).** For the unknown-aware outputs in the post-study case file, reported for frozen ANCHOR (`anchor_v23_unknown`), ANCHOR-D (`anchor_d_unknown`), original B0 (`b0_v23`) and B0-C (`b0c_normal`, `b0c_medcalc`):
  - mean |P|;
  - singleton rate;
  - label containment.
- **External caveat.** The external reference is a single label, so |G| > 1 is undefined there and no collapse rate is computed.
- **Figure.** Mean excess width (x) versus exactness (y), one point per method × configuration, with natural and hard panels.

## A4. Breakdown by temporal scope (R2.6)

- **Scoring anchors.** These are the frozen gold scoring anchors (`anchorcalc.gold._scoring_anchors`).
- **Admissible points per group.** For each case, each criterion group v and each scoring anchor a, the admissible point set comes from the frozen gold machinery:
  - It is the union over undated-fact assignments of `{v.points(x) : x ∈ _raw_candidates(case, rule, v, a, assigned, "unknown")}`.
  - For a WINDOW candidate `("WORST", values)` it is `{max v.points(x)}`.
- **Timepoint-varying group.** A group whose admissible point set differs between at least two scoring anchors. Cases with one scoring anchor have no varying group.
- **Scope tag.** The sorted set of scopes (INDEX, WINDOW, EVER_BEFORE, PRIOR_TO_EPISODE, LOOKBACK, ACTIVE_AT, AS_OF) of the case's varying groups, for example `EVER_BEFORE` or `INDEX+LOOKBACK`. It is "none" if there is no varying group.
- **Pooling.** Tags with < 30 cases or < 15 families on a split are pooled into "other", and the pooled tags are listed.
- **Also tabulated** by view type (`variant`) and task type (`task`).
- **Within each tag**, for ANCHOR, B0, B2 and B5:
  - exactness and FD;
  - paired H2 (coupling-exposed cases in the tag);
  - H2b (timepoint-dependent cases in the tag);
  - H5-exact and H5-falsedet (all cases in the tag).
- **Reporting.** Descriptive: estimate, bootstrap CI, raw p.

## A5. In-episode-onset subgroup (R1.3)

**Onset cases** are the frozen `in_episode_onset` cases: 215 natural, plus those of hard and stress.

**Onset fact.** The gold fact(s) of the case with a variable in an event scope (EVER_BEFORE, PRIOR_TO_EPISODE, LOOKBACK), positive `raw` and `event_h` ≥ earliest current anchor time. This is exactly the frozen subgroup criterion.

**Extraction.** The ANCHOR evidence is the frozen `anchorcalc.llm_io.parse_extract(case, text)` applied to the archived extraction output `full/runs/<config>/<split>.extract.r0.jsonl`.

**Classification of the onset variable, first matching class:**

| class | rule |
|---|---|
| (e) other | no valid extraction (missing output, skipped, or `parse_extract` returns no evidence) |
| (d) variable missed | no accepted observation of the onset variable with a true (positive) value |
| (a) event time correct | some positive observation of the variable has `event_h` not null with \|event_h − gold event_h\| ≤ max(24 h, 0.15 × \|doc_h − gold event_h\|), the frozen `metrics._event_tol`; doc_h is the onset fact's gold anchor time (or the earliest current anchor if undated) |
| (b) event time wrong | some positive observation has `event_h` not null, none within tolerance |
| (c) status, no event time | positive observation(s) present, all with `event_h` null |

If a case has several onset facts, it takes the class of the first onset fact in text order. Anchor attribution is not part of this classification.

**Reporting.** Counts per configuration × split, cross-tabulated with ANCHOR exact (archived `exact`).

**Oracle check.** The frozen `execute_anchor(rule, generator.to_evidence(case))` on gold evidence for every onset case must give P = G (exactness 1.000). Otherwise stop and report.

**ANCHOR-onset (exploratory, post hoc).** Designed after seeing the subgroup result. It is a new module, `anchorcalc_revision/onset_executor.py`; the frozen executor is not modified. The only semantic change is in event-scope variables (EVER_BEFORE, PRIOR_TO_EPISODE, LOOKBACK):
- **Trigger.** A positive statement documented at a current-episode time d with no event time, where the same variable has a documented **negative** statement at an earlier time d_neg < d (a prior-episode, current-episode or undated statement; undated counts as documented at the earliest current anchor).
- **New semantics.** That pair is no longer a contradiction. An onset interval (d_last_neg, d] is opened, where d_last_neg is the latest such negative before d:
  - events may lie in that interval, notwithstanding the closed-episode axiom;
  - all other statements, axioms and repairs are unchanged.
- **Not covered.** Absent documentation (no negative statement) does not trigger the change. ACTIVE_AT status variables are unchanged.
- **Evaluation.** On the archived extractions for all cases of every split (not only the onset subgroup), the rule uses the primary registry. It is scored against the primary gold (`gold`) and the ever-before gold (`gold_sens_ever`). It is compared with frozen ANCHOR (archived) and with ANCHOR@ever (archived), and changed cases inside and outside the subgroup are counted.

**A5 clinical convention note.** It quotes only sources actually retrieved in this project, with citations, and states what they do and do not settle. It makes no clinical decision.

## A6. Raw p-values, discordance, relative reductions (R3 minor)

- **Raw p-values.** For every prespecified contrast (H1a, H1b, H2, H2b, H3, H5-exact, H5-falsedet, and the S-variants) on natural, hard and stress:
  - The raw (pre-Holm) permutation p and the Holm p are read from the archived `results/full/analysis/analysis.md`. They are not recomputed.
  - Holm is re-applied to the archived raw p and must reproduce the archived Holm values (to the printed 4 decimals). Otherwise stop.
- **Discordant families.** Families with at least one case where the two methods' indicators differ. They are counted from the archived rows (a count only, no rescoring).
- **Floor binding.** The permutation floor is binding when raw p = 1/10,001 (Monte Carlo floor; printed 0.0001), and correspondingly Holm p = 0.0005.
- **Relative reduction**, for FD contrasts: (FD_comp − FD_ANCHOR) / FD_comp.
  - CI: family bootstrap (2,000 resamples, seed 20261228) of the ratio of case-weighted means within each resample. A resample with FD_comp = 0 is dropped and the number dropped is reported.

## A7. External comparison uncertainty (R3.4)

- **Data.** The 120 external cases from the post-study case file. Exact = predicted set equals {official label}. Profiles: registry (`*_normal`) and MedCalc (`*_medcalc`).
- **Intervals.**
  - Clopper–Pearson exact 95% CI for every count in Tables S21–S22 (frozen ANCHOR, B1, ANCHOR-D, B1-D, B0-C, original B0).
  - Per-calculator Wilson 95% CIs (n = 20).
- **Tests.** Exact McNemar, two-sided binomial on the discordant counts b (first method exact, second not) and c (vice versa), with mid-p also reported, for:
  - ANCHOR vs B0-C;
  - ANCHOR-D vs B0-C;
  - ANCHOR vs B1.
- **Figure.** Figure 4 is regenerated with CI error bars.
- **Status.** Exploratory: post-study, on previously inspected data.

## A8. T1 estimand and interval coverage (R3.3)

- **Protocol quotes.** Verbatim quotes from `PROTOCOL_v2.3.md`: the T1 estimand and the classification of the repeat-sensitive "FD in any repeat" endpoint. No reinterpretation.
- **Simulation design.**
  - Family sizes are the natural-test family sizes (360 families; each family's case count in `data/test.jsonl`).
  - Model: beta-binomial. A family rate p_f ~ Beta(α, β) with mean π and ICC ρ = 1/(α + β + 1); each case is Bernoulli(p_f). ρ = 0 means independent Bernoulli(π); ρ = 1 means all cases in a family are equal, with Bernoulli(π) per family.
  - Grid: π ∈ {0.002, 0.005, 0.01, 0.02, 0.03}, ρ ∈ {0, 0.05, 0.2, 0.5, 0.9}.
  - 10,000 replicates per cell, numpy seed 20261228.
- **Intervals evaluated:**
  - the case-weighted Clopper–Pearson-on-n* interval, using the frozen `rare_rate_ci` formula: p̂ = events/n, n* = (Σ m_f)² / Σ m_f², with CP at x = p̂·n*;
  - the family-level any-event exact CP interval. Its true value is the family any-event probability, computed exactly from the beta-binomial model as the size-weighted mean of 1 − E[(1 − p_f)^{m_f}] over families.
- **Coverage reported.**
  - Two-sided 95% coverage (lo ≤ π ≤ hi).
  - One-sided upper-bound coverage (π ≤ hi), the quantity T1 uses.
- **Closed-form check.** For equal family sizes and ρ = 1, coverage is computed exactly by summing binomial probabilities over family counts. A unit test checks that the simulator agrees within Monte Carlo error.

## A9. Multiplicity map (R3.2)

**Support decisions enumerated** from the archived `analysis.md` and the post-study reports:
- the hypothesis × configuration × split decisions;
- the S-variants;
- T1 and T1-H;
- the sensitivity and post-study analyses.

**Classes:**
- **co-primary:** H1a and H2 on natural.
- **prespecified secondary:** H1b, H2b, H3, H5-exact, H5-falsedet, T1, S1a–S5-falsedet, S0-*, T1-H, all on natural.
- **secondary replication:** any of the above on hard.
- **descriptive:** any on stress, plus the sens-* analyses.
- **exploratory:** post-study and revision analyses.

**Sensitivity.**
- One Holm correction is applied over the 30 natural superiority decisions (H1a, H2, H1b, H2b, H5-exact, H5-falsedet × 5 configurations), using the archived raw p.
- The global-Holm verdict is: archived CI wholly in the intended direction, and global-Holm p < 0.05.
- Verdicts that change relative to the archived within-hypothesis Holm are listed. H3 (non-inferiority, no Holm) is excluded.

## B1–B4. Provenance facts

**B1.**
- **Amendments.** Ids A1–A29 (including the v2.2.1 corrections A16–A21) are taken from `CHANGELOG_v2.2.md`, `CHANGELOG_v2.3.md` and `PROTOCOL_v2.3.md`.
- **Commit.** The first commit on the history of `v2.3-final-freeze` whose changes to those files add the amendment id (`git log -G'\bA<n>\b' --reverse`).
- **Freeze manifest entered.** The first of the tags `v2.2-pilot2-freeze`, `v2.2.1-pilot2-freeze`, `v2.3-final-freeze` that contains the commit.
- **First held-out inference.** The earliest `started` field among the `full/runs/*/test*.meta.json` files, cross-checked against the per-job vLLM log first timestamp.
- **Public registry.** "Deposited in a public registry" is stated only if the archive contains evidence of a registry deposit. Otherwise the brief's sentence is used verbatim.

**B2.** Error-review provenance is read only from the archive: scripts, markdown and the error-review CSV. Anything not recorded is "NOT RECORDED IN ARCHIVE — author to supply".

**B3.** Quote the generator code path that selects stress families, and the protocol or log text giving the reason for extra repeats. If there is none, mark it for the author.

**B4.** Report exact duplicate tables between the manuscript and the supplement, comparing extracted PDF text. Propose changes only.

## Amendments (dated; earlier text is kept unchanged)

### 2026-12-28, A8: family-level true value (found before the A8 computation was run)

**Problem.** The A8 text above defines the true value of the family-level any-event rate as the *size-weighted* mean of 1 − E[(1 − p_f)^{m_f}]. The protocol's θ_F (PROTOCOL_v2.3.md §8, A23) is the *unweighted* share of families with at least one event, and the family-level interval is exact Clopper–Pearson on family counts.

**Change.** Both coverages are computed and reported:
- **(i)** as originally defined (size-weighted);
- **(ii)** with the protocol estimand, the unweighted mean over families of 1 − E[(1 − p_f)^{m_f}], computed exactly as 1 − B(α, β + m_f)/B(α, β) (or (1 − π)^{m_f} at ρ = 0, and π at ρ = 1).

**Primary for interpretation.** Version (ii) is the estimand the study reports.

### 2026-12-28, C-R: Phase C coverage, truncation and invalid-output reporting (written before any Phase C output was scored or inspected)

**Why.** Author condition in the Phase C approval (2026-12-28): "report truncation and invalid-output rates per route and configuration; do not change caps", and "verify complete coverage before scoring". The frozen scorer `c_score.py` (hashed in REVISION_FREEZE.json, not modified) checks coverage and stores per-row truncation counts, but does not summarise these rates. A separate reporting script, `scripts/revision/c_rates.py`, does; it changes no prespecified analysis.

**Coverage (run before scoring).** For every configuration × split, the files `<split>.direct_fs.r0.jsonl` and `<split>.direct_sc.s<seed>.r0.jsonl` (seeds 0–4) must exist and contain every case id of `data/<split>.jsonl` exactly once and no other id (the frozen `c_score.read_checked`). Any gap stops; nothing is scored.

**Rates, per split × configuration (descriptive, no inference; denominators reported):**
- Raw routes: `direct_fs` (one output per case) and `direct_sc` (five outputs per case, reported per seed and pooled over seeds).
  - truncation rate = share of raw outputs with `finish_reason == "length"` (the frozen output cap was reached);
  - invalid-output rate = share of raw outputs for which the frozen `anchorcalc.llm_io.parse_direct` yields no valid score set (unparseable, empty or missing text), truncated or not.
- Aggregated methods: B0-FS invalid = its single output invalid; B0-SC-union and B0-SC-majority invalid = no valid sample among the five (the aggregate is then invalid, as prespecified in PROTOCOL_REVISION_R1.md §4).
- Caps, prompts and parsing are the frozen ones; nothing is re-run or re-parsed differently because of these rates.

### 2026-12-28, C-W and C-F: width of the Phase C baselines and the Phase C figure (written after the Phase C verdicts and level metrics were seen, before any width statistic of a Phase C method was computed; post hoc, descriptive)

**Why.** Author instruction (2026-12-28) for the Phase C write-up: a figure of false-determinate rate against exactness, and a Discussion statement about set widening by SC-union. The Phase C protocol prespecifies neither, so both are post hoc descriptive analyses of the Phase C outputs and are labelled as such. No verdict is attached.

**C-W (width).** The A3 width statistics, unchanged (|P|, excess |P \ G|, missed |G \ P|, singleton rate, collapse rate P(|P| = 1 | |G| > 1); valid predictions only; invalid rate reported as the denominator caveat), applied to B0-FS, B0-SC-union and B0-SC-majority from `results/revision/C_stronger_b0/C_rows.csv`, per split × configuration, overall and by gold determinacy. ANCHOR and B0 values are taken unchanged from `A3_width.csv`. Gold sets come from `data/<split>.jsonl`.

**C-F (figure).** Test split only. x = false-determinate rate, y = exact-set rate, one point per method × configuration for ANCHOR, B0, B0-FS, B0-SC-union and B0-SC-majority, values taken unchanged from `C_levels.csv` (repeat 0). Caption states that B0-SC uses five calls per case against one for B0 and B0-FS (ANCHOR's call count is stated from the frozen pipeline description, not re-measured).

### 2026-12-28, C-K: Phase C compute (written before any Phase C compute figure was computed; descriptive)

**Why.** Author instruction (2026-12-28): "Section 4.10: add the Phase C compute as a separate figure (GPU-hours and calls), from the run logs."

**GPU-hours.** The convention of the archived full-study accounting (`results/full/compute/compute.md` §3 on the v2.3 branch): for each configuration × split job, the wall time from its `start` line to its `exit … end` line in `revision_c/logs/run_accounting.log` (one vLLM process per job, so model loading is included), multiplied by the number of GPUs listed for that job (Gemma: 2). Wrapper checks before the first split (freeze verification, idle check) are excluded. Reported per configuration × split, and summed.

**Calls.** The number of raw output records in `runs_rev/<configuration>/<split>.direct_fs.r0.jsonl` and `<split>.direct_sc.s<seed>.r0.jsonl` (seeds 0–4), i.e. model calls actually made; compared with the protocol count (37,800 per configuration).

**Caveat stated with the figure.** The jobs shared the server with other users' jobs on other GPUs; the figure characterises this run, not optimised throughput, and is not a like-for-like comparison with the archived 14.21 GPU-hours, which covers different routes.

# Round 2 (2026-12-29): post hoc analyses for the internal three-reviewer report

**Status.** Written and committed before any Round 2 computation. Source: the authors' brief `CLAUDE_CODE_REVISION_R2.md`
(internal pre-submission review; comment ids 1.1–3.4, N1–N3, C1–C5). Every analysis is **post hoc and descriptive**,
computed from archived outputs and frozen data with the common conventions above (repeat 0; family bootstrap 2,000,
seed 20261228; frozen `paired_effect` / `signflip_p`; raw p only; no Holm verdicts). CPU only; no model calls.
Already known when writing (not computed here): the oracle-study source code (`scripts/oracle_study.py`, default seed
20261220, 100 families per rule), the split seeds in `scripts/make_dataset.py`, and that every generated onset fact is
"diagnosed" at the later assessment with an earlier negative statement (generator code).

## R2-A1. Oracle-study provenance (3.1)
- Regenerate the oracle case sets with the frozen generator and the command documented in `README.md`
  (`oracle_study.py --families 100`, seed 20261220, renderers F1–F3; hard: `--hard`; stress: `--stress`, with the
  family counts found in the archived oracle outputs) without writing to the archive. Pass criterion: the regenerated
  (family, variant, rule) list equals the archived `results/oracle_natural/oracle_rows.csv` gold-evidence rows
  exactly; otherwise stop and report.
- Report: split name, seed, families, cases per rule and per view, commits and timestamps of the archived oracle
  outputs (git log), and the first held-out inference time for comparison.
- Overlap with dev, dev_hard, Pilot 1, Pilot 2, test, test_hard and test_stress: (i) shared family ids (ids are
  reused across generations, so this is expected and uninformative); (ii) **content overlap**: identical latent truth
  (`truth` + rule) or identical note text for the same (rule, variant). Content overlap is the leakage-relevant count.
- 2,900 denominator: count cases eligible for the `misassign_one` perturbation as coded (at least one INDEX/WINDOW
  observation with an anchor and more than one anchor), and check it equals 2,900.

## R2-A2. Coupling exposure × timepoint dependence (1.2, N1)
- Natural test, all five configurations. Cells from the case `strata` flags: exposed (E) × timepoint-dependent (T).
- Per cell: cases, families; exactness and FD for ANCHOR, B0, B2, B5 (case-weighted); paired differences
  ANCHOR−B0, ANCHOR−B2, ANCHOR−B5 for exactness and FD with family-bootstrap CIs (frozen `paired_effect`).
- Complements from paired records: exactness ANCHOR−B2 on the 2,364 non-exposed cases; FD ANCHOR−B0 on the 2,227
  non-timepoint-dependent cases; each with CI.
- FD event decomposition (ANCHOR vs B0, all cases): counts of cases with ANCHOR FD and B0 not (a), B0 FD and ANCHOR
  not (b); net reduction = b − a; share of the net reduction inside vs outside the 533 timepoint-dependent cases
  (share = (b−a) in subset / (b−a) overall).
- The B1 statement in the text (whether "most" of the FD advantage lies outside timepoint-dependent cases) uses
  "most" = share outside > 0.5 in every configuration.

## R2-A3. Subset property versus B2 (1.1)
- Same evidence by construction (B2 and ANCHOR rows share `ev_sha` and the extraction route). Per configuration ×
  split, over rows where both ANCHOR and B2 are valid and nonempty: (a) violations of P_ANCHOR ⊆ P_B2 (expected 0;
  any violation stops the analysis and is reported); (b) cases with |P_B2| = 1 (then P_ANCHOR = P_B2 by (a));
  (c) cases with |P_B2| > 1 and |P_ANCHOR| = 1, split into ANCHOR exact vs ANCHOR FD.
- FD difference ANCHOR−B2 (all cases) reported beside it.

## R2-A4. Per-rule metrics (2.1)
- Natural and hard (descriptive), per configuration × rule, for ANCHOR, ANCHOR-H, B0, B2, B5: n, exactness,
  gold-set containment (the archived `sound` flag, G ⊆ P), singleton rate (valid P with |P| = 1, over all cases),
  FD count, invalid/abstain count.
- Check: primary FD outcomes (ANCHOR, natural, repeat 0) summed over configurations = 85; SOFA + CHA₂DS₂-VASc
  count reported (expected 79 = 60 + 19). A different count is reported as found.

## R2-A5. Singletons and FD denominators (3.2)
- Per method (ANCHOR, ANCHOR-H, B0, B1 applicable, B2, B5) × configuration × split: singleton % of all cases;
  % of singletons that are FD; FD split into (i) wrong singleton on determinate gold and (ii) singleton on ambiguous
  gold, (ii) split into singleton ∈ G vs ∉ G; invalid and abstained counts.
- S35 collapse denominator: per S35 row, ambiguous-gold cases total, excluded as invalid/abstain, and used.
- Rare counts: wherever a printed rate rounds to 0.000 but the count is nonzero, report "k/n (x.xxx%)".

## R2-A6. Bounds gaps versus interval scoring (1.3)
- Gold sets G (stored units; Wells half-points as integers), natural, hard, stress, per rule.
- Non-contiguous (primary, as in the brief): some integer v (stored units) with min G < v < max G is not in G.
- Rule-attainable variant: the same, restricted to v in the rule's globally attainable totals (Minkowski sum of
  every variable's `options`); reported beside the primary count.
- Interval replacement I(G) = all integers (primary) or rule-attainable totals (variant) in [min G, max G].
  Counts: I(G) ≠ G; and, for the four banded rules, B(I(G)) ≠ B(G) (registry bands only).
- Singleton gold sets are contiguous by definition.

## R2-A7. Worked audit example (1.4)
- Fixed rule: the first natural-test case by (family, variant) string order that is coupling-exposed, whose gold set
  is non-contiguous (R2-A6 primary) **or** for which Glimmer's B2 set contains a total not in Glimmer's ANCHOR set,
  and where Glimmer's ANCHOR is exact (repeat 0). If none, relax to the first exposed case with Glimmer ANCHOR exact
  and say so.
- Printed: note excerpt, question, Glimmer's accepted facts (quote, value, assigned anchor and hours), rejected facts
  with the frozen rejection reason, per-anchor point sets, ANCHOR set with one witness per score (frozen executor
  output), B2 set, and for one B2-only total the facts (from different anchors) that produce it; variables left free
  (undocumented). Synthetic case only.

## R2-A8. Onset subgroup classes (2.2)
- Classes from the gold facts of each onset case (fact with `onset` = true): (a) explicit event time: `event_h`
  differs from the time of the anchor that documents the diagnosis; (b) diagnosis first documented at an assessment
  without separate onset time: `event_h` equals that anchor's time and the onset text is a diagnosis statement;
  (c) status change only inferable: no diagnosis statement, only differing status documentation between anchors;
  (d) not separable automatically: anything else. Counts per split; per class and configuration: ANCHOR,
  ANCHOR-onset and B0 exactness and FD (ANCHOR-onset values from `A5_case_level.csv`).
- Stated beside it: gpt-oss subgroup FD 0.009 → 0.033 under ANCHOR-onset; the 210 S37 observations are
  configuration–case observations (count distinct cases among them).

## R2-A9. External output partition (2.3)
- Post-study case file (aggregate output only): per configuration × profile (registry = `anchor_v23_normal`,
  MedCalc = `anchor_v23_medcalc`), 120 cases: exact singleton (P = {label}); wrong singleton; multi-score with label;
  multi-score without label; invalid/abstained. Cross-tabulated against B0-C (`b0c_normal` / `b0c_medcalc`) correct
  (= {label}) vs incorrect. Counts only; no case ids or note text are written.

## R2-A10. Later-timepoint PERC and Wells cases (C4)
- Natural cases of PERC and Wells that are not initial-assessment cases under A2 (expected 180 per rule), split by
  `task` (requested vs all). Counts; H1a (FD ANCHOR−B0) and H5 (exact and FD, ANCHOR−B5) differences with CIs.

## R2-A11. Wells version wording (2.4)
- Counts, from gold facts and note text of every Wells PE case (natural, hard, stress), of statements of tied
  diagnostic likelihood ("equally likely", "as likely") and of immobilisation of exactly three days
  ("3 days", "three days", "72 h"). The source wording of NICE NG158 is quoted only if retrieved; otherwise stated as
  not retrieved. Registry unchanged.

## R2-A12. Reproduction of Tables 1–3 and S7 from the deposit (3.4)
- Add the archived per-case scored rows `llm_rows.{test,test_hard,test_stress}.csv` (synthetic only) and a
  reproduction script that runs the frozen `scripts/analysis.py` (deposit copy) on them.
- Pass criterion: in a fresh virtual environment with the pinned CPU dependencies (A28: numpy 2.3.5, PyYAML 6.0.5,
  scipy 1.18.1, Python 3.12), from the unzipped deposit only, the regenerated `analysis.md` and `analysis_reps.csv`
  are byte-identical to the archived copies. Table 3 counts are read from the packaged aggregate external tables and
  compared with the printed values. Any difference is reported, not patched.
