# 汇报素材清单（Report 本地）

## 图表（训练曲线/指标）
- `assets/figures/train_curve.png` 训练曲线（旧 baseline Area5）
- `assets/figures/val_miou_curve.png` 验证 mIoU 曲线（旧 baseline Area5）
- `assets/figures/final_metrics_bar.png` OA/mAcc/mIoU 汇总条形图（旧 baseline Area5）

## 指标表格
- `assets/tables/metrics_summary.md` 旧 baseline Area5 指标摘要（可直接贴 PPT）
- `assets/tables/metrics_summary.csv` 同上（可直接导入表格）

## 可视化（GT vs Pred）
- 组合图（推荐上 PPT）：
  - `assets/viz/combined/block0_gt_pred_grid.png`（block0：GT/Pred × top/side/iso）
  - `assets/viz/combined/block1_gt_pred_grid.png`（block1：GT/Pred × top/side/iso）
  - `assets/viz/combined/block2_gt_pred_grid.png`（block2：GT/Pred × top/side/iso）
- 原始单图（备选/补充）：`assets/viz/raw/*.png`

## 进度快照
- `notes/progress_snapshot.md`（基于当前 base 训练日志的最新进度）

## 来源（原始位置，未修改）
- `/root/autodl-tmp/pcseg/deliver_pointnetpp_area5/figures/`
- `/root/autodl-tmp/pcseg/deliver_pointnetpp_area5/viz/`
- `/root/autodl-tmp/pcseg/deliver_pointnetpp_area5/pointnetpp_area5_metrics.txt`
- `/root/autodl-tmp/pcseg/exp/ptpp_base_train.log`

## PPT 快速取用
- `assets/ppt_ready/`（精选：曲线图 + 指标表 + GT/Pred 组合图 + 进度快照）
