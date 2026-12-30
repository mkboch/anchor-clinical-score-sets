#!/bin/bash
# REVISION R1 — new runs under revision freeze e6d862308e1d97c747a0064328f55086c3ffb27f10140e2e3d2d547018efbfb8 (Phase C)
# Operational wrapper (not analysis code): runs the launch commands logged in REVISION_LOG.md
# (re-freeze entry) for ONE model on its GPUs, splits test -> test_hard -> test_stress, sequentially.
# usage: rev_c_run.sh GPUS MODEL ENV
# Rules (author approval 2026-12-28): idle GPUs only (checked before every split; busy -> stop);
# --gpu-mem-util 0.93 always; any non-zero exit (e.g. 0.93 cannot be allocated) -> stop, never lower it.
# As the frozen launcher (server_tools/full_run.sh): HF_HUB_OFFLINE=1, timeout 43200, nvidia-smi log every 10 s.
set -u
GPUS=$1; M=$2; E=$3
ROOT=$HOME/ANCHOR_v2.2
LOG=$ROOT/revision_c/logs
mkdir -p $LOG
cd $ROOT/rev_code || exit 1
ACC=$LOG/run_accounting.log
echo "=== $M on GPUs $GPUS ($E) wrapper start $(date -Is) commit $(git rev-parse HEAD)" | tee -a $ACC
$ROOT/env_cpu/bin/python -I scripts/freeze.py verify | tee -a $ACC; [ ${PIPESTATUS[0]} -eq 0 ] || { echo "STOP: v2.3 freeze" | tee -a $ACC; exit 2; }
$ROOT/env_cpu/bin/python -I scripts/revision/rev_freeze.py verify | tee -a $ACC; [ ${PIPESTATUS[0]} -eq 0 ] || { echo "STOP: revision freeze" | tee -a $ACC; exit 2; }
nvidia-smi --query-gpu=timestamp,index,utilization.gpu,memory.used,power.draw --format=csv -i $GPUS -l 10 \
   > $LOG/gpu_util_${M}_${GPUS//,/_}.csv 2>&1 &
SMI=$!
for S in test test_hard test_stress; do
  # idle check: no compute process on any of our GPUs
  BUSY=""
  for g in ${GPUS//,/ }; do
    U=$(nvidia-smi --query-gpu=uuid --format=csv,noheader -i $g)
    if nvidia-smi --query-compute-apps=gpu_uuid --format=csv,noheader | grep -q "$U"; then BUSY="$BUSY $g"; fi
  done
  if [ -n "$BUSY" ]; then echo "STOP: GPU(s)$BUSY not idle before $M $S $(date -Is)" | tee -a $ACC; kill $SMI; exit 3; fi
  echo "=== $S $M GPUs $GPUS start $(date -Is); $(sha256sum data/$S.jsonl)" | tee -a $ACC
  HF_HUB_OFFLINE=1 CUDA_VISIBLE_DEVICES=$GPUS timeout 43200 $ROOT/$E/bin/python -I scripts/revision/run_vllm_rev.py \
     --model $M --cases data/$S.jsonl --routes direct_fs direct_sc --out runs_rev --gpu-mem-util 0.93 \
     >> $LOG/$S.$M.log 2>&1 < /dev/null
  RC=$?
  echo "=== $S $M GPUs $GPUS exit $RC end $(date -Is)" | tee -a $ACC
  if [ $RC -ne 0 ]; then echo "STOP: $M $S exit $RC (no retry, gpu-mem-util not lowered)" | tee -a $ACC; kill $SMI; exit $RC; fi
done
kill $SMI
echo "REV_C_DONE $M $(date -Is)" | tee -a $ACC
