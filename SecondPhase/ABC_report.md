# A/B/C vs base — per-class IoU report

## Overall metrics (best ckpt)

| run | OA | mAcc | mIoU |
|---|---:|---:|---:|
| base | 86.78 | 67.53 | 60.95 |
| A | 87.47 | 69.57 | 62.36 |
| B | 87.23 | 69.01 | 62.10 |
| C | 86.68 | 71.14 | 63.05 |

## Per-class IoU (from test logs)

See `ABC_per_class_iou.md` and `ABC_per_class_iou.csv`.

## Delta vs base (per-class IoU)

| class | A-base | B-base | C-base |
|---|---:|---:|---:|
| ceiling | +0.51 | -0.32 | +0.08 |
| floor | -0.97 | -0.25 | -0.37 |
| wall | +1.08 | +0.24 | -0.12 |
| beam | +0.00 | +0.01 | +0.00 |
| column | +0.61 | +0.80 | +3.15 |
| window | +9.88 | +5.08 | +3.20 |
| door | +3.25 | +3.41 | +4.87 |
| chair | +1.54 | -0.36 | -1.09 |
| table | -3.41 | -0.28 | +0.39 |
| bookcase | -1.49 | -0.84 | +12.63 |
| sofa | +1.25 | +2.18 | -1.78 |
| board | +3.48 | +3.31 | +3.85 |
| clutter | +2.57 | +1.96 | +2.45 |

## Quick stats

| module | classes improved (count) | avg delta |
|---|---:|---:|
| A | 9 | +1.41 |
| B | 8 | +1.15 |
| C | 8 | +2.10 |

## Raw extraction source

- base: /root/autodl-tmp/pcseg/exp/ptpp_base_test.log
- A: /root/autodl-tmp/pcseg/exp/ptpp_A_test.log
- B: /root/autodl-tmp/pcseg/exp/ptpp_B_test.log
- C: /root/autodl-tmp/pcseg/exp/ptpp_C_test.log
