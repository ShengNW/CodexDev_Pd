# Phase2 S3DIS Area-5 runs

Repo: /root/autodl-tmp/pcseg/code/PointNeXt

## Train
```bash
cd /root/autodl-tmp/pcseg/code/PointNeXt
CUDA_VISIBLE_DEVICES=0 python examples/segmentation/main.py --cfg cfgs/s3dis/pointnet++_base.yaml 2>&1 | tee /root/autodl-tmp/pcseg/exp/ptpp_base_train.log
CUDA_VISIBLE_DEVICES=0 python examples/segmentation/main.py --cfg cfgs/s3dis/pointnet++_A.yaml    2>&1 | tee /root/autodl-tmp/pcseg/exp/ptpp_A_train.log
CUDA_VISIBLE_DEVICES=0 python examples/segmentation/main.py --cfg cfgs/s3dis/pointnet++_B.yaml    2>&1 | tee /root/autodl-tmp/pcseg/exp/ptpp_B_train.log
CUDA_VISIBLE_DEVICES=0 python examples/segmentation/main.py --cfg cfgs/s3dis/pointnet++_C.yaml    2>&1 | tee /root/autodl-tmp/pcseg/exp/ptpp_C_train.log
CUDA_VISIBLE_DEVICES=0 python examples/segmentation/main.py --cfg cfgs/s3dis/pointnet++_AB.yaml   2>&1 | tee /root/autodl-tmp/pcseg/exp/ptpp_AB_train.log
CUDA_VISIBLE_DEVICES=0 python examples/segmentation/main.py --cfg cfgs/s3dis/pointnet++_ABC.yaml  2>&1 | tee /root/autodl-tmp/pcseg/exp/ptpp_ABC_train.log
```

## Test (fill BEST after training)
```bash
cd /root/autodl-tmp/pcseg/code/PointNeXt
BEST=/path/to/pointnet++_base_ckpt_best.pth
CUDA_VISIBLE_DEVICES=0 python examples/segmentation/main.py --cfg cfgs/s3dis/pointnet++_base.yaml mode=test --pretrained_path $BEST 2>&1 | tee /root/autodl-tmp/pcseg/exp/ptpp_base_test.log

BEST=/path/to/pointnet++_A_ckpt_best.pth
CUDA_VISIBLE_DEVICES=0 python examples/segmentation/main.py --cfg cfgs/s3dis/pointnet++_A.yaml mode=test --pretrained_path $BEST 2>&1 | tee /root/autodl-tmp/pcseg/exp/ptpp_A_test.log

BEST=/path/to/pointnet++_B_ckpt_best.pth
CUDA_VISIBLE_DEVICES=0 python examples/segmentation/main.py --cfg cfgs/s3dis/pointnet++_B.yaml mode=test --pretrained_path $BEST 2>&1 | tee /root/autodl-tmp/pcseg/exp/ptpp_B_test.log

BEST=/path/to/pointnet++_C_ckpt_best.pth
CUDA_VISIBLE_DEVICES=0 python examples/segmentation/main.py --cfg cfgs/s3dis/pointnet++_C.yaml mode=test --pretrained_path $BEST 2>&1 | tee /root/autodl-tmp/pcseg/exp/ptpp_C_test.log

BEST=/path/to/pointnet++_AB_ckpt_best.pth
CUDA_VISIBLE_DEVICES=0 python examples/segmentation/main.py --cfg cfgs/s3dis/pointnet++_AB.yaml mode=test --pretrained_path $BEST 2>&1 | tee /root/autodl-tmp/pcseg/exp/ptpp_AB_test.log

BEST=/path/to/pointnet++_ABC_ckpt_best.pth
CUDA_VISIBLE_DEVICES=0 python examples/segmentation/main.py --cfg cfgs/s3dis/pointnet++_ABC.yaml mode=test --pretrained_path $BEST 2>&1 | tee /root/autodl-tmp/pcseg/exp/ptpp_ABC_test.log
```
