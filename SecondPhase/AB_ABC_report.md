# AB / ABC results vs base (best ckpt)

## Overall metrics

| run | OA | mAcc | mIoU |
|---|---:|---:|---:|
| base | 86.78 | 67.53 | 60.95 |
| A | 87.47 | 69.57 | 62.36 |
| B | 87.23 | 69.01 | 62.10 |
| C | 86.68 | 71.14 | 63.05 |
| AB | 87.01 | 68.66 | 61.76 |
| ABC | 87.00 | 68.77 | 62.30 |

## Per-class IoU (combined)

See `AB_ABC_per_class_iou.md` and `AB_ABC_per_class_iou.csv`.

## Delta vs base (per-class IoU)

| class | A | B | C | AB | ABC |
|---|---:|---:|---:|---:|---:|
| ceiling | +0.51 | -0.32 | +0.08 | -0.66 | -0.85 |
| floor | -0.97 | -0.25 | -0.37 | -0.26 | -0.01 |
| wall | +1.08 | +0.24 | -0.12 | +0.15 | -0.36 |
| beam | +0.00 | +0.01 | +0.00 | +0.00 | +0.02 |
| column | +0.61 | +0.80 | +3.15 | -2.82 | +0.44 |
| window | +9.88 | +5.08 | +3.20 | +6.86 | +7.59 |
| door | +3.25 | +3.41 | +4.87 | +12.83 | +14.70 |
| chair | +1.54 | -0.36 | -1.09 | -0.54 | -0.43 |
| table | -3.41 | -0.28 | +0.39 | +0.37 | -0.35 |
| bookcase | -1.49 | -0.84 | +12.63 | -1.55 | -2.97 |
| sofa | +1.25 | +2.18 | -1.78 | +0.95 | -0.90 |
| board | +3.48 | +3.31 | +3.85 | -3.51 | +0.49 |
| clutter | +2.57 | +1.96 | +2.45 | -1.42 | +0.17 |

## Quick stats (vs base)

| run | classes improved | avg delta |
|---|---:|---:|
| A | 9 | +1.41 |
| B | 8 | +1.15 |
| C | 8 | +2.10 |
| AB | 5 | +0.80 |
| ABC | 6 | +1.35 |

## Best by mIoU

- C has the highest mIoU (63.05).

## Raw extraction source

- base: /root/autodl-tmp/pcseg/exp/ptpp_base_test.log
- A: /root/autodl-tmp/pcseg/exp/ptpp_A_test.log
- B: /root/autodl-tmp/pcseg/exp/ptpp_B_test.log
- C: /root/autodl-tmp/pcseg/exp/ptpp_C_test.log
- AB: /root/autodl-tmp/pcseg/exp/ptpp_AB_test.log
- ABC: /root/autodl-tmp/pcseg/exp/ptpp_ABC_test.log
