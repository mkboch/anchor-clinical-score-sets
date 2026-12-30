# REVISION R1 — new runs under revision freeze 69f4ff953a58c25963879fb436a76563bf612b02d947e219a34b32bc18908993 (Phase C)
# Pre-launch checks required by the author approval of 2026-12-28 (conditions 1a-1c). No GPU job was started.

| Check | Result | Evidence |
|---|---|---|
| 1a. Few-shot examples only from dev families outside Pilot 1 and Pilot 2, rendered F1/F2 | PASS | 18/18 examples (6 rules x 3) come from data/dev.jsonl; none is in archive/v2.1/pilot1_families.txt, data/pilot2.jsonl, test, test_hard, test_stress or dev_hard; render_family F1 (10) or F2 (8) |
| 1b. Checkpoint revision, context length, output cap (max_tokens), chat-template keywords, tensor parallelism, engine seed, sampling for B0-FS | PASS | run_vllm_rev.py builds LLM() and SamplingParams from the same configs/models.yaml entry, with the same code, as frozen scripts/run_vllm.py (B0-SC sampling T 0.7 / top-p 0.95 / seeds 0-4 is the prespecified design difference) |
| 1b. Software pins | PASS | pip freeze of env and env_nightly is identical to results/ENV/pip_freeze_env.txt and pip_freeze_env_nightly.txt (0 differing lines); vLLM 0.35.0 and 0.36.0rc1.dev479+g25da15496, as in the frozen meta.json files |
| 1b. Engine memory setting gpu_memory_utilization | **FAIL** | All 95 frozen run meta.json files record 0.93, passed by server_tools/full_run.sh as --gpu-mem-util 0.93. run_vllm_rev.py has no such option and would use cfg.get("gpu_memory_utilization", 0.90) = 0.90 for all five configurations (models.yaml sets no value) |
| 1c. GPU device IDs logged per job | PASS (by design) | run_vllm_rev.py writes CUDA_VISIBLE_DEVICES into every output meta.json |

Outcome: STOP (author condition 1: "If any check fails, stop"). The fix changes a file covered by the approved
revision freeze, and therefore its hash, so it needs a new author approval.
