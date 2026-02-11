#!/usr/bin/env python3
"""
Export PointNet++ S3DIS Area-5 blocks (GT/Pred) to colored PLY point clouds.
Generates 6 PLY files (3 blocks × GT/Pred) matching the visualization blocks.
"""
import os
import sys
import pickle
import argparse
import numpy as np
import torch

# Paths provided by the user
ROOT = "/root/autodl-tmp/pcseg/code/PointNeXt"
CKPT = "/root/autodl-tmp/pcseg/deliver_pointnetpp_area5/checkpoint/ckpt_best.pth"
CFG_PATH = "/root/autodl-tmp/pcseg/deliver_pointnetpp_area5/cfg/pointnet++.yaml"
PKL_PATH = os.path.join(ROOT, "data/S3DIS/s3disfull/processed/s3dis_test_area5_0.040_None.pkl")
OUTPUT_DIR = "/root/autodl-tmp/pcseg/code/PointNeXt/CodexDev/Report/assets/exports/pointnetpp_area5_ply"

MAX_POINTS = 30000
NUM_SAMPLES = 3

sys.path.append(ROOT)

from openpoints.utils.config import EasyConfig
from openpoints.transforms import build_transforms_from_cfg
from openpoints.dataset import get_features_by_keys, S3DIS
from openpoints.models import build_model_from_cfg


def build_cfg():
    cfg = EasyConfig()
    cfg.load(os.path.join(ROOT, "cfgs/s3dis/default.yaml"))
    cfg.load(CFG_PATH)
    cfg.feature_keys = cfg.get("feature_keys", "x,heights")
    cfg.num_classes = cfg.get("num_classes", 13)
    return cfg


def build_transform(cfg):
    return build_transforms_from_cfg("val", cfg.datatransforms)


def build_model(cfg, device):
    model = build_model_from_cfg(cfg.model).to(device)
    checkpoint = torch.load(CKPT, map_location=device)
    missing, unexpected = model.load_state_dict(checkpoint["model"], strict=False)
    if missing:
        print(f"[warn] missing keys in state_dict: {missing}")
    if unexpected:
        print(f"[warn] unexpected keys in state_dict: {unexpected}")
    model.eval()
    return model


def prepare_block(block, transform, rng):
    coord = block[:, :3].copy()
    feat = block[:, 3:6].copy()
    label = block[:, 6].astype(np.int64).copy()
    heights_src = coord[:, 2:3].copy()

    if MAX_POINTS and coord.shape[0] > MAX_POINTS:
        idx = rng.choice(coord.shape[0], MAX_POINTS, replace=False)
        coord, feat, label, heights_src = (
            coord[idx],
            feat[idx],
            label[idx],
            heights_src[idx],
        )

    data = {"pos": coord, "x": feat, "y": label}
    data = transform(data) if transform is not None else data

    if "heights" not in data:
        data["heights"] = torch.from_numpy(heights_src.astype(np.float32))

    for key in ["pos", "x", "y", "heights"]:
        if key in data and not torch.is_tensor(data[key]):
            data[key] = torch.from_numpy(data[key])

    coords_vis = (
        data["pos"].detach().cpu().numpy()
        if torch.is_tensor(data["pos"])
        else np.array(data["pos"])
    )
    gt_labels = (
        data["y"].detach().cpu().numpy()
        if torch.is_tensor(data["y"])
        else np.array(data["y"])
    )
    return data, coords_vis, gt_labels


def to_batch(data, device, cfg):
    batch = {}
    for key in ["pos", "x", "heights"]:
        if key not in data:
            continue
        tensor = data[key].float()
        if tensor.ndim == 2:
            tensor = tensor.unsqueeze(0)
        batch[key] = tensor.to(device, non_blocking=True)
    batch["x"] = get_features_by_keys(batch, cfg.feature_keys)
    return batch


def labels_to_colors(labels, palette_rgb):
    labels = np.clip(labels, 0, palette_rgb.shape[0] - 1).astype(int)
    return palette_rgb[labels]


def write_ply(path, xyz, colors_rgb, labels=None):
    xyz = np.asarray(xyz, dtype=np.float32)
    colors_rgb = np.asarray(colors_rgb, dtype=np.int32)
    if labels is not None:
        labels = np.asarray(labels, dtype=np.int32)
    n = xyz.shape[0]
    with open(path, "w", encoding="utf-8") as f:
        f.write("ply\n")
        f.write("format ascii 1.0\n")
        f.write(f"element vertex {n}\n")
        f.write("property float x\n")
        f.write("property float y\n")
        f.write("property float z\n")
        f.write("property uchar red\n")
        f.write("property uchar green\n")
        f.write("property uchar blue\n")
        if labels is not None:
            f.write("property uchar label\n")
        f.write("end_header\n")
        if labels is None:
            for i in range(n):
                x, y, z = xyz[i]
                r, g, b = colors_rgb[i]
                f.write(f"{x:.6f} {y:.6f} {z:.6f} {r} {g} {b}\n")
        else:
            for i in range(n):
                x, y, z = xyz[i]
                r, g, b = colors_rgb[i]
                l = int(labels[i])
                f.write(f"{x:.6f} {y:.6f} {z:.6f} {r} {g} {b} {l}\n")


def main():
    parser = argparse.ArgumentParser(
        description="Export PointNet++ S3DIS Area-5 blocks to colored PLY."
    )
    parser.add_argument(
        "--gt-only",
        action="store_true",
        help="Only export GT PLY (skip model prediction).",
    )
    args = parser.parse_args()

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    has_cuda = torch.cuda.is_available()
    device = torch.device("cuda" if has_cuda else "cpu")
    print(f"[info] device = {device}")

    if not has_cuda and not args.gt_only:
        print("[warn] CUDA not available; exporting GT only.")
        args.gt_only = True

    cfg = build_cfg()
    transform = build_transform(cfg)
    model = None
    if not args.gt_only:
        model = build_model(cfg, device)

    with open(PKL_PATH, "rb") as f:
        blocks = pickle.load(f)

    rng = np.random.default_rng(0)
    palette = np.array(S3DIS.cmap, dtype=np.int32)

    for i in range(min(NUM_SAMPLES, len(blocks))):
        block = blocks[i]
        sample, coords_vis, gt_labels = prepare_block(block, transform, rng)
        gt_colors = labels_to_colors(gt_labels, palette)
        gt_path = os.path.join(OUTPUT_DIR, f"gt_block{i}.ply")
        write_ply(gt_path, coords_vis, gt_colors, labels=gt_labels)

        if args.gt_only:
            print(f"[ok] block {i}: points={coords_vis.shape[0]} -> {gt_path}")
            continue

        batch = to_batch(sample, device, cfg)
        with torch.no_grad():
            logits = model(batch)
            pred = logits.argmax(dim=1).squeeze(0).cpu().numpy()

        pred_colors = labels_to_colors(pred, palette)
        pred_path = os.path.join(OUTPUT_DIR, f"pred_block{i}.ply")
        write_ply(pred_path, coords_vis, pred_colors, labels=pred)
        print(
            f"[ok] block {i}: points={coords_vis.shape[0]} -> {gt_path}, {pred_path}"
        )


if __name__ == "__main__":
    main()
