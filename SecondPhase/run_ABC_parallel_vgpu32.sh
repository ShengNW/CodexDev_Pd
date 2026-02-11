#!/usr/bin/env bash
set -euo pipefail
cd /root/autodl-tmp/pcseg/code/PointNeXt

LOGDIR=/root/autodl-tmp/pcseg/exp
CHANGE_LOG=/root/autodl-tmp/pcseg/code/PointNeXt/CodexDev/SecondPhase/change_log.md

run_one () {
  NAME=$1
  GPU=$2
  CFG=cfgs/s3dis/pointnet++_${NAME}.yaml
  TRAIN_LOG=$LOGDIR/ptpp_${NAME}_train.log
  TEST_LOG=$LOGDIR/ptpp_${NAME}_test.log

  CUDA_VISIBLE_DEVICES=$GPU python examples/segmentation/main.py --cfg $CFG 2>&1 | tee $TRAIN_LOG

  CKPT=$(rg -n "BEST_CKPT=|Found the best model and saved in" $TRAIN_LOG | tail -n 1 | sed -E 's/.*(BEST_CKPT=|saved in )//')
  if [ -z "$CKPT" ]; then
    CKPT=$(find log/s3dis -name "*pointnet++_${NAME}*ckpt_best*.pth" | sort | tail -n 1)
  fi

  echo "ptpp_${NAME} best ckpt: ${CKPT}" >> $CHANGE_LOG

  CUDA_VISIBLE_DEVICES=$GPU python examples/segmentation/main.py --cfg $CFG mode=test --pretrained_path "${CKPT}" \
    2>&1 | tee $TEST_LOG
}

run_one A 0 &
run_one B 1 &
run_one C 2 &
wait

/usr/bin/shutdown -h now
