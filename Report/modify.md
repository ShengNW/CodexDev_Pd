# 相对 baseline 的改动清单（SecondPhase & Report）

> 目的：交接给后续 Codex / 人员时，一眼看清“做了哪些实际工作”。
> 注意：本清单覆盖代码、配置、训练流程脚本、报告素材与打包路径。

## 1) 代码层面的改动（创新点实现）

**核心新增：GLA 聚合器（含 A/B/C 开关）**
- 文件：`/root/autodl-tmp/pcseg/code/PointNeXt/openpoints/models/layers/local_aggregation.py`
- 改动点：
  - 新增 `class GLA(nn.Module)`，内部实现 A/B/C 三个可插拔模块开关。
  - `LocalAggregation.__init__` 新增分支：当 `aggr_args.NAME == 'gla'` 时使用 GLA。
  - GLA 内部逻辑概览：
    - **A（Residual Local Aggregation）**：对局部聚合输出增加残差 MLP（倒瓶颈）
    - **B（Density-aware）**：从邻域距离估计密度，做 gate 权重
    - **C（Graph Attention）**：构造边特征与注意力权重，融合局部上下文（可带全局门控）
- 目的：保证 A/B/C 可以开关式消融，不影响 baseline 其它超参。

**稳定性修复（非功能性）**
- 文件：`/root/autodl-tmp/pcseg/code/PointNeXt/examples/segmentation/main.py`
- 改动点：`np.int` → `np.int64`（避免 numpy deprecation 导致的类型问题）

**子模块 URL 便于克隆（非功能性）**
- 文件：`/root/autodl-tmp/pcseg/code/PointNeXt/.gitmodules`
- 改动点：`git@github.com` → `https://github.com`（方便无 SSH 环境拉取）

## 2) 配置层面的改动（消融矩阵 cfg）

新增/复制 6 份 S3DIS 配置（所有实验只改 run_name 与 aggr_args）：
- `code/PointNeXt/cfgs/s3dis/pointnet++_base.yaml`
- `code/PointNeXt/cfgs/s3dis/pointnet++_A.yaml`
- `code/PointNeXt/cfgs/s3dis/pointnet++_B.yaml`
- `code/PointNeXt/cfgs/s3dis/pointnet++_C.yaml`
- `code/PointNeXt/cfgs/s3dis/pointnet++_AB.yaml`
- `code/PointNeXt/cfgs/s3dis/pointnet++_ABC.yaml`

关键字段：
- `aggr_args.NAME: 'gla'`
- `aggr_args.gla_args: enable_A/B/C true/false`
- `run_name: pointnet++_{base/A/B/C/AB/ABC}`

## 3) 训练流程与运行脚本

**Baseline 全量训练+测试自动化脚本**
- 文件：`/root/autodl-tmp/pcseg/code/PointNeXt/CodexDev/SecondPhase/run_base_train_test.sh`
- 功能：
  - 自动启动 base 训练
  - 从日志提取 best ckpt
  - 立即执行 test 并输出日志
  - 将 best ckpt 写入 `change_log.md`

**训练日志路径（实产物）**
- 训练日志：`/root/autodl-tmp/pcseg/exp/ptpp_base_train.log`
- 测试日志：`/root/autodl-tmp/pcseg/exp/ptpp_base_test.log`

## 4) 报告素材与输出（Report）

**报告草案与素材清单**
- 结构纲要：`/root/autodl-tmp/pcseg/code/PointNeXt/CodexDev/Report/drafts/report_outline.md`
- 素材清单：`/root/autodl-tmp/pcseg/code/PointNeXt/CodexDev/Report/drafts/asset_manifest.md`
- 进展与下一步：`/root/autodl-tmp/pcseg/code/PointNeXt/CodexDev/Report/drafts/summary_next_steps.md`
- 对比表模板：`/root/autodl-tmp/pcseg/code/PointNeXt/CodexDev/Report/drafts/compare_table_template.md`

**PPT 取用素材集（图表+可视化）**
- 目录：`/root/autodl-tmp/pcseg/code/PointNeXt/CodexDev/Report/assets/ppt_ready/`
- 包含：曲线图、指标表、GT/Pred 组合图、进度快照

**HTML 可渲染版 PPT 包**
- 目录：`/root/autodl-tmp/pcseg/code/PointNeXt/CodexDev/Report/ppt_html_package/`
- `deck.html` 使用相对路径 `assets/*.png`
- 用于 VSCode + Live Server / 浏览器预览

## 5) 目录级新增（便于交接）

- `code/PointNeXt/CodexDev/SecondPhase/`：训练与消融执行相关
- `code/PointNeXt/CodexDev/Report/`：汇报材料、素材、HTML PPT
- `code/PointNeXt/CodexDev/Report/ppt_html_package/`：可编辑、可渲染的 PPT HTML 包

---

**备注**
- 旧 baseline 交付物位于：`/root/autodl-tmp/pcseg/deliver_pointnetpp_area5/`
- 当前新 baseline 仍在训练中；A/B/C/AB/ABC 计划迁移多卡跑
