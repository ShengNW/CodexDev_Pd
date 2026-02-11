#!/usr/bin/env bash
set -euo pipefail
cd /root/autodl-tmp/pcseg/code/PointNeXt

# train
CUDA_VISIBLE_DEVICES=0 python examples/segmentation/main.py --cfg cfgs/s3dis/pointnet++_base.yaml \
  2>&1 | tee /root/autodl-tmp/pcseg/exp/ptpp_base_train.log

# extract best ckpt path from train log
ckpt=$(rg -n "Found the best model and saved in" /root/autodl-tmp/pcseg/exp/ptpp_base_train.log | tail -n 1 | sed -E 's/.*saved in //')
if [ -z "${ckpt}" ]; then
  echo "[ERROR] Best ckpt path not found in train log." >&2
  exit 1
fi

echo "ptpp_base best ckpt: ${ckpt}" >> /root/autodl-tmp/pcseg/code/PointNeXt/CodexDev/SecondPhase/change_log.md

# test
CUDA_VISIBLE_DEVICES=0 python examples/segmentation/main.py --cfg cfgs/s3dis/pointnet++_base.yaml mode=test \
  --pretrained_path "${ckpt}" \
  2>&1 | tee /root/autodl-tmp/pcseg/exp/ptpp_base_test.log
