# Instructions for Claude Code: ANCHOR v2.3 full study (confirmatory, replication, descriptive, external)

You run on the investigators' GPU server (axis2, 8 × H100). Read `PROTOCOL_v2.3.md`, `CHANGELOG_v2.3.md`,
`FINDINGS_REGISTER.md` and `RULE_AUDIT.md` first. The study has five parts:
- **A**: validate the frozen package (CPU).
- **B**: run the model outputs (GPU).
- **C**: score and analyse (CPU).
- **D**: external MedCalc-Bench Verified check.
- **E**: optional MIMIC-IV, only with written confirmation.
Then return a review package and **stop**.

## 0. Preconditions and hard boundaries (do not cross, whatever happens)
1. **Do not start until the final freeze is approved.** Precondition: `python -I scripts/freeze.py status` prints
   `final <combined sha> <investigator name> <time>`, and git tag `v2.3-final-freeze` exists. If the stage is
   `final-candidate`, stop and ask. Never run `freeze.py approve` yourself, and never edit `FREEZE_FINAL.json`.
2. **Do not modify any frozen file** (`scripts/freeze.py` FROZEN list plus every data file). `run_vllm.py` refuses
   to run if anything changed or the stage is not final. Never bypass this: `--no-freeze-check` is for the
   mock checks in Part A only.
3. **Never re-prompt, tune or select.** Never change prompts, parsers, the ANCHOR-H lexicon, gates, analysis code,
   thresholds, temperature, max_tokens, reasoning effort, revisions or context length. If a configuration
   performs badly, report it. If you believe you found a defect (a note that contradicts its gold, a scoring or
   analysis bug), write a failing test outside `tests/` (in `server_tools/defect_tests/`) that proves it,
   **stop**, and report. Do not fix it.
4. **Preserve everything.** Keep every raw output, log, partial run, crash and rerun. A rerun reruns a whole
   repeat with all routes: `REPS="<r>" RERUN=1 bash server_tools/full_run.sh …`. The old files move to
   `superseded/<timestamp>/` and are logged in `RERUNS.log`. Never delete, edit or overwrite results. `--ids` and
   `--limit` are refused in frozen runs.
5. **Allowed infrastructure changes:** `--gpu-mem-util`, `max_num_seqs`, which GPUs, and restarting a crashed run.
   Record each in `RUN_LOG.md`. If one changes for a configuration, use it for every remaining run of that
   configuration and report the change.
6. **Do not inspect test, test_hard or test_stress notes** until every run of that split is finished, scored and
   committed. Afterwards, the error analysis (C4) may read the notes of listed error cases. The notes are
   synthetic; still keep excerpts out of anything outside the repository.
7. **No external model APIs. No interference.** Use only the local models. GPUs 0, 1, 6 and 7 usually belong to
   other users' jobs: check `nvidia-smi` and use only GPUs with 0 MiB in use. Never stop a process you did not
   start. Do not touch other directories (`~/ANCHOR_v2.1` is read-only history; `~/HypothesisMed*` and
   `~/MediStruct*` belong to other projects).
8. **MIMIC-IV (Part E) runs only after the investigators confirm in writing** that credentialed PhysioNet
   access and the data-use agreement are in place. MIMIC data, rendered notes and row-level outputs never
   leave the server and never enter git, the review package or any external service.
9. **Report negative and unexpected results with the same prominence as positive ones.** That includes every
   unsupported hypothesis, every T1 miss, ANCHOR-H failures, and B0 or B5 beating ANCHOR anywhere.

## Part A: validate the frozen package (CPU, about 30 min)
Work in `$HOME/ANCHOR_v2.2/code` (git, branch `v2.3-amendment`, tag `v2.3-final-freeze`). Use `../env_cpu` for every
CPU step; the GPU envs `env` and `env_nightly` stay as they are.

| # | check | command | expected |
|---|---|---|---|
| V1 | package integrity | `sha256sum` of the received zip; compare with the hash the investigators send | match |
| V2 | approved freeze | `../env_cpu/bin/python -I scripts/freeze.py verify && ../env_cpu/bin/python -I scripts/freeze.py status` | `ok: <sha>`, the same sha as the approved `FREEZE_FINAL.json`; stage `final` with a name |
| V3 | CPU environment | `../env_cpu/bin/python -I scripts/check_env.py` | `CPU environment OK: numpy==2.3.5, PyYAML==6.0.5, scipy==1.18.1` |
| V4 | test suite | `PYTHONPATH=. ../env_cpu/bin/python -m unittest discover -s tests -v 2>&1 \| tee results/TEST_RESULTS_full_server.txt` | `Ran 108 tests … OK` |
| V5 | primary preserved | included in V4: `PrimaryPreserved.test_pilot2_primary_rows_unchanged` | OK |
| V6 | Pilot 2 rescore reproducible | `score_runs.py --cases data/pilot2.jsonl --runs results/pilot2/raw_runs --out /tmp/p2` then `pilot_gate.py --rows /tmp/p2/llm_rows.pilot2.csv`; `cmp` both outputs with `results/pilot2_v2.3_rescore/` | byte-identical |
| V7 | runner lock | in a scratch copy (`git worktree add /tmp/lockcheck v2.3-final-freeze`), set the stage to `final-candidate` and run one `run_vllm.py --model mock-oracle --cases data/pilot2.jsonl --out /tmp/x` **without** `--no-freeze-check`; remove the worktree afterwards | refused: "stage is 'final-candidate'" |
| V8 | matched-evidence check | `PYTHONPATH=. ../env_cpu/bin/python -m unittest tests.test_v23_amendments.A25MatchedEvidence -v` | 3 OK, including the mismatch hard error |
| V9 | GPU envs unchanged | `pip freeze` of `env` and `env_nightly` into `results/ENV/full/`; `diff` with `results/ENV/pip_freeze_env*.txt` | identical |
| V10 | models cached | for each configuration, the pinned revision is in the HF cache (`HF_HUB_OFFLINE=1`) | present; never download a different revision |

Write `VALIDATION_FULL.md` with each check, the command, the trimmed output and PASS/FAIL. **If any check
fails, stop and report. Do not start Part B.**

## Part B: model runs (GPU)
`server_tools/full_run.sh SPLIT GPUS "model:env" …` runs routes extract, point (not for task *all*), direct,
executor and executor_h. executor_h makes new B5 calls only where the hardened evidence differs, and points to
the executor output otherwise. Outputs go to `$HOME/ANCHOR_v2.2/full/runs`, logs to `$HOME/ANCHOR_v2.2/full/logs`.
Each line is independent; run lines in parallel when GPUs allow, detached (`setsid nohup … &`) so they survive
the SSH session.

| configuration | env | GPUs | role |
|---|---|---|---|
| `qwen4-35b-a3b` (low) | env_nightly | 1 | primary; repeats 0, 1, 2 on test |
| `qwen4-35b-a3b-none` | env_nightly | 1 | ablation; repeat 0 |
| `gpt-oss-120b` (medium) | env | 1 | primary; repeats 0, 1, 2 on test |
| `muse-glimmer-1.5-30b` (low) | env | 1 | repeat 0 |
| `gemma-4-31b` | env | **2** (TP 2, 32k) | repeat 0 |

Order:
1. **B1 confirmatory, `test`, repeat 0, all five configurations**, for example:
   ```bash
   bash server_tools/full_run.sh test 2 qwen4-35b-a3b:env_nightly qwen4-35b-a3b-none:env_nightly
   bash server_tools/full_run.sh test 3 gpt-oss-120b:env muse-glimmer-1.5-30b:env
   bash server_tools/full_run.sh test 4,5 gemma-4-31b:env
   ```
2. **B2 repeat sensitivity, `test`, repeats 1 and 2, only Qwen4 low and gpt-oss** (A29):
   `REPS="1 2" bash server_tools/full_run.sh test 2 qwen4-35b-a3b:env_nightly` and
   `REPS="1 2" bash server_tools/full_run.sh test 3 gpt-oss-120b:env`. The runner refuses other configurations.
3. **B3 replication, `test_hard`, repeat 0, all five.**
4. **B4 descriptive, `test_stress`, repeat 0, all five.**

**Expected calls per configuration and repeat:**
- extract and direct: every case.
- point: every case except task *all*.
- executor: every case with valid evidence. A case without valid evidence gets a `no_valid_evidence` record.
- executor_h: a new call only where E_H ≠ E. Every other case gets a `reused` or `no_valid_evidence` record.

Take the case counts from the files (`wc -l`, task counts with a JSON reader that prints only counts, never notes).

**Estimated compute** (Pilot 2 rates): about 9 GPU-h for test repeat 0, 8 GPU-h for test repeats 1–2,
9 GPU-h for test_hard and 3 GPU-h for test_stress, about 29 GPU-h in total. That is roughly 8–10 h of wall time
on 4 free GPUs.

**After each line finishes:**
- confirm exit 0 in `run_accounting.log`;
- confirm all five route files exist per configuration and repeat;
- record wall time, tokens and truncations.

Rerun only crashed repeats, and always whole.

## Part C: score and analyse (CPU, env_cpu)
1. **Score each split.** For SPLIT in test, test_hard, test_stress:
   ```bash
   ../env_cpu/bin/python -I scripts/score_runs.py --cases data/<SPLIT>.jsonl --runs $HOME/ANCHOR_v2.2/full/runs --out results/full/<SPLIT>
   ```
   - Stop and report on any DUPLICATE, UNKNOWN or EVIDENCE MISMATCH error.
   - Check `coverage.<SPLIT>.json`:
     - every expected configuration × repeat × route is complete, executor_h included;
     - test has repeats 0–2 for Qwen4 low and gpt-oss, and repeat 0 elsewhere.
   - An incomplete configuration is reported as INCOMPLETE. Never fill gaps by hand.
2. **Confirmatory analysis (frozen):**
   ```bash
   ../env_cpu/bin/python -I scripts/analysis.py --rows results/full/test/llm_rows.test.csv results/full/test_hard/llm_rows.test_hard.csv results/full/test_stress/llm_rows.test_stress.csv --out results/full/analysis
   ```
   Commit the raw runs, the rows, the coverage files and `analysis.md` before any further reading of notes.
3. **Report every pre-specified result exactly as printed:**
   - H1a, H2 (co-primary), H1b, H2b, H3 and H5 with the Holm verdicts;
   - T1 (case-weighted, with the family-level estimand);
   - the secondary ANCHOR-H block (S1a–S5, S0, T1-H, matched-evidence table, B5-H new-call counts);
   - the A26 stratum and the analysis that excludes it;
   - the A1 and ANCHOR@normal sensitivities;
   - the repeat sensitivity for Qwen4 low and gpt-oss;
   - the test_hard replication and the test_stress descriptive tables.

   If you compute any additional summary, label it "post hoc, not pre-specified" and keep it out of the
   verdict tables.
4. **Error analysis** (read-only scripts in `server_tools/`; `server_tools/pilot2_analysis.py` is the template):
   - For every false-determinate ANCHOR and ANCHOR-H case on `test`, and for a fixed random sample of 50
     non-exact cases per configuration (seed 0), classify the cause, using the same classes as Pilot 2:
     invalid output, requested timepoint, extraction value, episode, timepoint, event timing, spurious
     observation, executor/gold semantics.
   - Include the gold facts, the parser drops, the hardening counters and the raw output.
   - Any "executor/gold semantics" case is a potential defect: follow boundary 3.
5. **Compute report:** GPU-hours per configuration and split, wall time, tokens and truncations (from the
   meta files and the nvidia-smi logs).

## Part D: external check, MedCalc-Bench Verified (after Part C is committed)
`scripts/medcalc_external.py` (read its header):
1. `build --list`: confirm the six NAME_MAP names by hand (RULE_AUDIT.md §B).
2. `build --split test`, then `run_vllm.py` per configuration on the built file (repeat 0; the same frozen
   settings).
3. `score`. Report the §10 metrics.
4. **Train overlap:** only `--split train` for timepoint prevalence, in a separate file and report, never
   pooled with test. Label accuracy on train only if label provenance is confirmed.

The dataset download needs network access to the Hugging Face dataset. It is public; no model API is involved.
If the build step needs a package that `env_cpu` lacks (e.g. `datasets`), install it in a **separate** env
(`env_ext`), not in `env_cpu`, whose pins are frozen. Record this as a deviation.

## Part E: optional MIMIC-IV (only with written confirmation; boundary 8)
1. Follow the `scripts/mimic_structured.py` header.
2. Check `sql/mimic_sofa_inputs.sql` against the local mimic-code version.
3. Run `validate` (rules versus `first_day_sofa`), then `build` and end-to-end runs with local models.
4. Report only aggregate agreement statistics. Keep row-level files under `$HOME/ANCHOR_v2.2/mimic/`
   (outside git; mode 700).

## Deliverables (one zip: `anchor_v2.3_full_study_review.zip`)
- `VALIDATION_FULL.md`, `results/TEST_RESULTS_full_server.txt`, `RUN_LOG.md` (every event, infrastructure
  change, crash and rerun) and `results/ENV/full/`.
- `results/full/<split>/`: rows CSV, coverage JSON and `score_runs` log.
- `results/full/analysis/analysis.md`, verbatim.
- All raw runs, including `superseded/` and `RERUNS.log`, all meta files and all logs. No MIMIC row-level files.
- `FULL_STUDY_REPORT.md`, with these sections:
  1. summary (positive and negative results side by side);
  2. validation;
  3. environment;
  4. run accounting (expected versus received per configuration, split, repeat and route; B5-H new and reused calls);
  5. confirmatory results (H1a, H2, H1b, H2b, H3, H5, T1);
  6. secondary ANCHOR-H results with the matched-evidence verification;
  7. sensitivity analyses (A1, missing = normal, A26 stratum, repeats);
  8. replication on test_hard;
  9. test_stress;
  10. external results;
  11. MIMIC (or "not run");
  12. error analysis;
  13. compute;
  14. negative findings and limitations;
  15. deviations from this instruction, with reasons;
  16. open questions.
- The git log from `v2.3-final-freeze`, which should show no change to any frozen file.

## Then stop
Do not run anything else. In particular:
- no new configurations;
- no reruns for better numbers;
- no prompt or lexicon changes;
- no fixes;
- no further analyses beyond those listed.

The investigators review the full study.
