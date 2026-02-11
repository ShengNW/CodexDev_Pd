# 进展总结 + 下一步计划（可直接作为 1 页 PPT）

## 进展总结
- 旧 baseline（PointNet++ / S3DIS Area5）指标已整理：Best ckpt @E64，OA 87.72 / mAcc 70.11 / mIoU 62.58（2026-01-06）。
- 旧 baseline 的训练曲线与验证 mIoU 曲线已整理，可直接展示收敛过程。
- GT vs Pred 可视化已按 block0/1/2 三组整理，三视角并排对比，便于讲“效果”。
- 当前 base 全量训练在跑，最新日志显示 Train Epoch [39/100] Loss 1.032 Acc 0.96（日志更新时间 2026-01-22 21:47 本地）。

## 下一步计划
- 等待当前 baseline 训练完成后自动 test，补齐最新的 OA/mAcc/mIoU 与 best ckpt。
- 按 A/B/C/AB/ABC 配置启动对比实验，形成横向指标表。
- 用同一组 block（0/1/2）生成 GT/Pred 对比图，保证对比公平、易讲清“改进点”。

