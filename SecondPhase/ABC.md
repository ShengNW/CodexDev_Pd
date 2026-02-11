# A/B/C 消融结果交接（最新）

> 用途：给新开 Codex 做结果分析的唯一可信入口。
> 结果来源：`/root/autodl-tmp/pcseg/exp/ptpp_{A,B,C,base}_test.log`

## 1) 基线（新基线，GLA 全关）
- **Best ckpt**：`log/s3dis/s3dis-train-pointnet++_base-ngpus1-20260122-131140-LzaBwKh7rD2k73WTmGAffR/checkpoint/s3dis-train-pointnet++_base-ngpus1-20260122-131140-LzaBwKh7rD2k73WTmGAffR_ckpt_best.pth`
- **测试指标（Best ckpt）**：OA 86.78 / mAcc 67.53 / mIoU 60.95
- **日志位置**：`/root/autodl-tmp/pcseg/exp/ptpp_base_test.log`

## 2) A / B / C 消融结果（最新）

### A（GLA-A）
- **Best ckpt**：`log/s3dis/s3dis-train-pointnet++_A-ngpus1-20260124-192508-R5iBwLcrhAaCxPAW89pecm/checkpoint/s3dis-train-pointnet++_A-ngpus1-20260124-192508-R5iBwLcrhAaCxPAW89pecm_ckpt_best.pth`
- **测试指标（Best ckpt）**：OA 87.47 / mAcc 69.57 / mIoU 62.36
- **日志位置**：`/root/autodl-tmp/pcseg/exp/ptpp_A_test.log`
- **关键行**：`Best ckpt @E72, test_oa 87.47, test_macc 69.57, test_miou 62.36`

### B（GLA-B）
- **Best ckpt**：`log/s3dis/s3dis-train-pointnet++_B-ngpus1-20260124-192508-KpPFGfCAYw9yFJxvhJPtTj/checkpoint/s3dis-train-pointnet++_B-ngpus1-20260124-192508-KpPFGfCAYw9yFJxvhJPtTj_ckpt_best.pth`
- **测试指标（Best ckpt）**：OA 87.23 / mAcc 69.01 / mIoU 62.10
- **日志位置**：`/root/autodl-tmp/pcseg/exp/ptpp_B_test.log`
- **关键行**：`Best ckpt @E71, test_oa 87.23, test_macc 69.01, test_miou 62.10`

### C（GLA-C）
- **Best ckpt**：`log/s3dis/s3dis-train-pointnet++_C-ngpus1-20260124-192508-cirFrrJQxKDvJg89Yehphq/checkpoint/s3dis-train-pointnet++_C-ngpus1-20260124-192508-cirFrrJQxKDvJg89Yehphq_ckpt_best.pth`
- **测试指标（Best ckpt）**：OA 86.68 / mAcc 71.14 / mIoU 63.05
- **日志位置**：`/root/autodl-tmp/pcseg/exp/ptpp_C_test.log`
- **关键行**：`Best ckpt @E49, test_oa 86.68, test_macc 71.14, test_miou 63.05`

## 3) 相对新基线的提升（mIoU）
- 新基线 mIoU：**60.95**
- A：**+1.41**（62.36）
- B：**+1.15**（62.10）
- C：**+2.10**（63.05）

> 初步结论：**C 的提升幅度最大**；A、B 有稳定提升但幅度略低。

## 4) 相关日志与产物位置
- 训练日志：`/root/autodl-tmp/pcseg/exp/ptpp_{A,B,C}_train.log`
- 测试日志：`/root/autodl-tmp/pcseg/exp/ptpp_{A,B,C}_test.log`
- runner 日志（并行）：`/root/autodl-tmp/pcseg/exp/ptpp_ABC_parallel.runner.log`
- best ckpt 汇总：`/root/autodl-tmp/pcseg/code/PointNeXt/CodexDev/SecondPhase/change_log.md`

## 5) 下一步建议（给新 Codex）
1. 先抽取 test log 中 per-class IoU，生成一张 A/B/C/BASE 对比表。
2. 跑 AB / ABC（并行 2 卡）后再补齐完整消融矩阵。
3. 更新报告 PPT（对比表 + 定性图可视化）。
