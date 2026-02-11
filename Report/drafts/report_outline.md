# 汇报材料草案（结构 + 要点）

## 1. 项目现状与阶段目标
- 第二阶段基于 PointNeXt/OpenPoints 的 PointNet++ 在推进；GLA 已实现，A/B/C 可开关，6 组 cfg（base/A/B/C/AB/ABC）已建好。
- 当前在跑：PointNet++ baseline 全量训练（完成后自动 test 并产出 best ckpt 与指标）。

## 2. 既有 baseline 量化结果（S3DIS Area5，已完成）
- 关键指标（来自旧交付物）：Best ckpt @E64，OA 87.72 / mAcc 70.11 / mIoU 62.58（日志时间 2026-01-06 17:01:44）。
- 证据素材：
  - `assets/tables/metrics_summary.md`
  - `assets/figures/final_metrics_bar.png`

## 3. 训练过程与收敛（旧 baseline Area5）
- 训练曲线 + 验证 mIoU 曲线用于说明收敛与稳定性。
- 素材：
  - `assets/figures/train_curve.png`
  - `assets/figures/val_miou_curve.png`

## 4. 定性效果图（GT vs Pred，多视角）
- block0 / block1 / block2，各含 top/side/iso 三视角，GT 与 Pred 并排对比。
- 素材（单页一图）：
  - `assets/viz/combined/block0_gt_pred_grid.png`
  - `assets/viz/combined/block1_gt_pred_grid.png`
  - `assets/viz/combined/block2_gt_pred_grid.png`
- 备选扩展：`assets/viz/raw/*.png`（可拆分成更多页）

## 5. 当前 base 训练进度快照（在跑）
- 最新训练条目（来自日志）：Train Epoch [39/100] Loss 1.032 Acc 0.96
- 日志最后更新时间(本地)：2026-01-22 21:47:56
- 素材：`notes/progress_snapshot.md`

## 6. 对比性/针对性内容（GLA A/B/C/AB/ABC）
- 目标对比：base vs A/B/C/AB/ABC 的 mIoU/OA/mAcc + 相同 block 的 GT/Pred 对比图。
- 汇报呈现建议：
  - 表格：各 cfg 指标横向对比（留出“待填”列，等待当前 baseline 完成后补齐）
  - 图：统一采样 block0/1/2，保证可视化对比一致性

## 7. 进展总结 + 下一步计划（一页）
- 已完成：旧 baseline Area5 指标与可视化整理完毕（可直接放 PPT）。
- 进行中：PointNet++ baseline 全量训练，完成后自动 test 与 best ckpt 产出。
- 下一步：
  - baseline test 完成后输出新指标表
  - 启动/跟踪 GLA A/B/C/AB/ABC 对比训练与 test
  - 同一批 block 的 GT/Pred 可视化用于“公平对比”

