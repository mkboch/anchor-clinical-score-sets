#!/bin/bash
# Full study runs (PROTOCOL_v2.3.md §8-§9; CLAUDE_CODE_FULL.md). AUTHORIZED ONLY after the investigators
# approve the final freeze (freeze.py approve); run_vllm.py refuses otherwise.
# usage: full_run.sh SPLIT GPUS "model:env" ...
#   SPLIT  test | test_hard | test_stress   (data/<SPLIT>.jsonl)
#   GPUS   CUDA_VISIBLE_DEVICES list; gemma-4-31b needs two GPUs (tp 2), e.g. "4,5"
#   REPS   repeats to run (default "0"); repeats 1 2 only for qwen4-35b-a3b and gpt-oss-120b on test (A29)
# Routes: extract point direct executor executor_h (B5-H; new calls only where the hardened evidence differs).
# Re-run a crashed repeat (whole repeat, all routes; old files archived under superseded/, never overwritten):
#   REPS="1" RERUN=1 full_run.sh test 2 qwen4-35b-a3b:env_nightly
# Layout (as on axis2): $ROOT/code = this package (git), $ROOT/<env> = Python environments.
set -u
ROOT=${ANCHOR_ROOT:-$HOME/ANCHOR_v2.2}
SPLIT=$1; shift
GPUS=$1; shift
case $SPLIT in test|test_hard|test_stress) ;; *) echo "unknown split $SPLIT"; exit 2;; esac
cd $ROOT/code || exit 1
OUT=$ROOT/full/runs; LOG=$ROOT/full/logs
mkdir -p $OUT $LOG
echo "code commit: $(git rev-parse HEAD)  tag: $(git describe --tags --always)" | tee -a $LOG/run_accounting.log
$ROOT/env_cpu/bin/python -I scripts/freeze.py verify | tee -a $LOG/run_accounting.log
[ ${PIPESTATUS[0]} -eq 0 ] || exit 2
$ROOT/env_cpu/bin/python -I scripts/freeze.py status | tee -a $LOG/run_accounting.log
sha256sum data/$SPLIT.jsonl | tee -a $LOG/run_accounting.log
nvidia-smi --query-gpu=timestamp,index,utilization.gpu,memory.used,power.draw --format=csv -i $GPUS -l 10 \
   > $LOG/gpu_util_${SPLIT}_${GPUS//,/_}.csv 2>&1 &
SMI=$!
for spec in "$@"; do
  M=${spec%%:*}; E=${spec#*:}
  for REP in ${REPS:-0}; do
    if [ "$REP" != "0" ] && { [ "$SPLIT" != "test" ] || { [ "$M" != "qwen4-35b-a3b" ] && [ "$M" != "gpt-oss-120b" ]; }; }; then
      echo "=== $M rep $REP on $SPLIT is not in the protocol (A29); skipped" | tee -a $LOG/run_accounting.log
      continue
    fi
    echo "=== $SPLIT $M ($E) rep $REP start $(date -Is)" | tee -a $LOG/run_accounting.log
    HF_HUB_OFFLINE=1 CUDA_VISIBLE_DEVICES=$GPUS timeout 43200 $ROOT/$E/bin/python scripts/run_vllm.py --model $M \
       --cases data/$SPLIT.jsonl --routes extract point direct executor executor_h --rep $REP --out $OUT \
       --gpu-mem-util 0.93 ${RERUN:+--rerun} >> $LOG/$SPLIT.$M.rep$REP.log 2>&1 < /dev/null
    RC=$?
    echo "=== $SPLIT $M rep $REP exit $RC end $(date -Is)" | tee -a $LOG/run_accounting.log
  done
done
kill $SMI
echo "FULL_RUN_DONE $SPLIT" | tee -a $LOG/run_accounting.log
