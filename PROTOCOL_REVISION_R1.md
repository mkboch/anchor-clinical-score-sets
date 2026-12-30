# PROTOCOL_REVISION_R1: stronger direct baselines (Phase C)

**Status.** Candidate, awaiting the author's written approval. No GPU run has been made under this protocol.

**Nature of these analyses.**
- These are **secondary analyses, prespecified in this revision protocol and frozen before the Phase C runs, but after the original study results were known.**
- The original confirmatory results (v2.3 final freeze a65b1054…0850; post-study freeze f381343e…7d32) stand unchanged whatever the outcome.
- Every Phase C result will be reported, whatever its direction.

## 1. Purpose

Reviewer R2.3 argues that the direct baseline B0 is weak. Two stronger direct baselines are added. Both use the frozen B0 prompt and its rule-semantics block, identical to what B0 and B5 already receive (`anchorcalc/llm_io.py`, `prompts(case)["direct"]`, unchanged).

## 2. Configurations, data and settings

- **Configurations.** The five frozen configurations, unchanged: gemma-4-31b, gpt-oss-120b, muse-glimmer-1.5-30b, qwen4-35b-a3b (low) and qwen4-35b-a3b-none. Each uses its frozen `configs/models.yaml` entry (checkpoint revision, context, maximum output tokens, chat-template keywords, tensor parallelism and vLLM environment) and engine seed 0.
- **Data.** Natural `test` (analysis set, 2,760 cases); `test_hard` (2,760) and `test_stress` (780), both descriptive.
- **Repeats.** Repeat 0 only.

## 3. B0-FS: few-shot set listing (route `direct_fs`)

**Prompt.**
- Three worked examples per rule are given as prior chat turns, followed by the frozen B0 prompt for the case, unchanged.
- Each example's user turn is the frozen B0 template rendered for the example case.
- Each example's assistant turn is a worked answer generated deterministically from the gold reference: the timepoints, the scores supported at each timepoint, the never-documented variables, the possible scores and the B0 JSON answer. No model wrote any example.

**Example selection (fixed, never using model output).**
- **Eligible families:** `data/dev.jsonl` families that are neither Pilot 1 (`archive/v2.1/pilot1_families.txt`) nor Pilot 2 (`data/pilot2.jsonl`). Test, hard and stress families are never eligible.
- **Selection per rule, in ascending family-id order:**
  1. the first eligible family whose `full_conv` case is determinate;
  2. the first other eligible family whose `full_all` case is timepoint-dependent;
  3. the first other eligible family whose `missing` case has more than one gold score.
- **Selected ids.** Recorded in `results/revision/C_fewshot_examples.json` (hashed in the freeze), for example CURB-65 #0000 / #0001 / #0002.

**Sampling.** Identical to frozen B0: temperature 0, top-p 1, sampling seed 0.

## 4. B0-SC: self-consistency (route `direct_sc`)

**Sampling.** The frozen B0 prompt, sampled k = 5 times at temperature 0.7 and top-p 0.95, with seeds 0, 1, 2, 3, 4 (one pass per seed). Other settings are as in frozen B0.

**Parsing.** The frozen `parse_direct`. An unparseable or empty sample is invalid.

**Aggregations (both prespecified):**
- **union:** the set union of the valid samples' answer sets.
- **majority:** the most frequent valid answer set. Ties are broken by the smallest set, then by the lexicographically smallest sorted tuple.
- If no sample is valid, the aggregate is invalid (counted as invalid, as in the frozen metrics).

## 5. Hypotheses

The natural test is the analysis set. Hard and stress are descriptive.

| id | metric | contrast (ANCHOR = archived frozen ANCHOR rows, repeat 0) | cases | direction |
|---|---|---|---|---|
| H1a-FS | false determinacy | ANCHOR vs B0-FS | all natural | ANCHOR lower |
| H1a-SC-union | false determinacy | ANCHOR vs B0-SC-union | all natural | ANCHOR lower |
| H1a-SC-majority | false determinacy | ANCHOR vs B0-SC-majority | all natural | ANCHOR lower |
| H2b-FS | exact set | ANCHOR vs B0-FS | timepoint-dependent natural | ANCHOR higher |
| H2b-SC-union | exact set | ANCHOR vs B0-SC-union | timepoint-dependent natural | ANCHOR higher |
| H2b-SC-majority | exact set | ANCHOR vs B0-SC-majority | timepoint-dependent natural | ANCHOR higher |

## 6. Inference

The frozen procedure (`anchorcalc.stats`, seed 0, as in `scripts/analysis.py`) is used:
- **False determinacy:** `paired_rare`. The family-cluster bootstrap CI (2,000 resamples) applies with ≥ 5 discordant families; otherwise Newcombe method 10 on the ρ = 1 effective size.
- **Exactness:** `paired_effect`, a family-cluster bootstrap with 2,000 resamples.
- **p-values:** family-level sign-flip permutation (10,000 flips; exact enumeration when ≤ 16 families differ).
- **Holm.** Holm across the five configurations, separately within each of the six hypotheses.
- **Support criterion.** "Supported" requires the CI wholly in the intended direction and Holm p < 0.05.
- **Multiplicity.** No correction across hypotheses, and none jointly with the original hypotheses. The six Phase C hypotheses form a separate secondary family and are labelled as such.
- **Hard and stress.** The same quantities, descriptive, with no verdict.

## 7. Integrity rules

- **Isolation.** New routes live alongside the frozen ones (`scripts/revision/run_vllm_rev.py`). The frozen `scripts/run_vllm.py`, prompts, data, gold and results are not modified.
- **Coverage.** Coverage is verified before scoring: every case in every file and all five seeds, with no duplicate or unknown ids. Any gap stops scoring.
- **Crashes.** If a run crashes or is incomplete, the whole configuration × split × route is re-run with `--rerun` (the old output is archived under `superseded/`) and logged. Individual cases are never patched.
- **No tuning.** Nothing is tuned after the runs. The aggregation rules, examples and settings are those frozen here.
- **Freeze check.** `REVISION_FREEZE.json` must verify, and its stage must be "approved" (set only by the author), before any GPU run.

## 8. Compute estimate

**Basis.** Archived per-route generation time, from `results/full/compute/run_accounting.csv`. Repeat 0 counts device multiplicity (Gemma tensor parallelism 2) and excludes model loading:

| route | GPU-hours |
|---|---|
| direct (B0) | 2.10 |
| extract | 4.30 |
| point | 1.07 |
| executor | 2.60 |

Including loading, the archived total is 14.21 GPU-hours.

**Estimates.**
- **B0-FS:** about 1.2–2 × B0, since the prompts are roughly four times longer and output dominates. That is about 2.5–4.2 GPU-hours.
- **B0-SC:** about 5 × B0, about 10.5 GPU-hours. Temperature-0.7 outputs may be longer.
- **Model loading:** 15 configuration × split runs, about 1.5–2 GPU-hours.
- **Total:** about **15–17 GPU-hours** on H100 80 GB.

**Calls.** Per configuration: 2,760 × 6 (natural) + 2,760 × 6 (hard) + 780 × 6 (stress) = 37,800. In total, 189,000 calls.
