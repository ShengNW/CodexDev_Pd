# Change Log (SecondPhase)

## 2026-01-22
- Added `GLA` local aggregation module with A/B/C switches in `openpoints/models/layers/local_aggregation.py`.
- Wired `LocalAggregation` to accept `aggr_args.NAME == 'gla'` and pass `gla_args`.
- GLA implements:
  - A: residual MLP on local output.
  - B: density-aware gate from grouped xyz distances.
  - C: lightweight attention over neighbors with optional global gate.
ptpp_base best ckpt: log/s3dis/s3dis-train-pointnet++_base-ngpus1-20260122-131140-LzaBwKh7rD2k73WTmGAffR/checkpoint/s3dis-train-pointnet++_base-ngpus1-20260122-131140-LzaBwKh7rD2k73WTmGAffR_ckpt_best.pth
ptpp_B best ckpt: log/s3dis/s3dis-train-pointnet++_B-ngpus1-20260124-192508-KpPFGfCAYw9yFJxvhJPtTj/checkpoint/s3dis-train-pointnet++_B-ngpus1-20260124-192508-KpPFGfCAYw9yFJxvhJPtTj_ckpt_best.pth
ptpp_A best ckpt: log/s3dis/s3dis-train-pointnet++_A-ngpus1-20260124-192508-R5iBwLcrhAaCxPAW89pecm/checkpoint/s3dis-train-pointnet++_A-ngpus1-20260124-192508-R5iBwLcrhAaCxPAW89pecm_ckpt_best.pth
ptpp_C best ckpt: log/s3dis/s3dis-train-pointnet++_C-ngpus1-20260124-192508-cirFrrJQxKDvJg89Yehphq/checkpoint/s3dis-train-pointnet++_C-ngpus1-20260124-192508-cirFrrJQxKDvJg89Yehphq_ckpt_best.pth
ptpp_AB best ckpt: log/s3dis/s3dis-train-pointnet++_AB-ngpus1-20260126-035834-jdW5xcVmgxNwMkqhCqUPtP/checkpoint/s3dis-train-pointnet++_AB-ngpus1-20260126-035834-jdW5xcVmgxNwMkqhCqUPtP_ckpt_best.pth
ptpp_ABC best ckpt: log/s3dis/s3dis-train-pointnet++_ABC-ngpus1-20260126-035834-8vpYQ6LL2xZMDp5Wsg5DA2/checkpoint/s3dis-train-pointnet++_ABC-ngpus1-20260126-035834-8vpYQ6LL2xZMDp5Wsg5DA2_ckpt_best.pth
