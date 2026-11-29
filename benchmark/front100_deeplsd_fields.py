"""Compute the official single-scale DeepLSD distance and direction on RGB only."""

import argparse
import collections
import hashlib
import importlib.util
import json
import math
import subprocess
import typing
from pathlib import Path

import cv2
import numpy as np
import torch
from torch import nn


SHA256 = "56e9bae263977caa289ae49802987a67d4f00f376ae7e542176c8ae0a6cc2083"
REVISION = "f7d9d6258c0cd25d4f6eea882853565403d289be"
BACKBONE_SHA = "b1bc17a3aaa998052a16924346ed988795faf84bd90695b840ff82002c9781b6"


def head(activation):
    # Matches deeplsd/models/deeplsd_inference.py at REVISION.
    return nn.Sequential(nn.Conv2d(64, 64, 3, padding=1), nn.ReLU(), nn.BatchNorm2d(64),
                         nn.Conv2d(64, 64, 3, padding=1), nn.ReLU(), nn.BatchNorm2d(64),
                         nn.Conv2d(64, 1, 1), activation)


def load_model(repo, checkpoint):
    if (repo / ".git").exists():
        if subprocess.check_output(["git", "-C", repo, "rev-parse", "HEAD"], text=True).strip() != REVISION:
            raise ValueError("Wrong DeepLSD source revision")
    backbone_file = repo / "deeplsd/models/backbones/vgg_unet.py"
    if hashlib.sha256(backbone_file.read_bytes()).hexdigest() != BACKBONE_SHA:
        raise ValueError("Wrong DeepLSD backbone source")
    if hashlib.sha256(checkpoint.read_bytes()).hexdigest() != SHA256:
        raise ValueError("Wrong DeepLSD model")
    spec = importlib.util.spec_from_file_location("vgg_unet", backbone_file)
    backbone = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(backbone)
    model = nn.Module()
    model.backbone = backbone.VGGUNet(tiny=False)
    model.df_head = head(nn.ReLU())
    model.angle_head = head(nn.Sigmoid())
    # Legacy training metadata is unnecessary. Decode OmegaConf objects as inert records.
    safe = [collections.defaultdict, int, list, dict, typing.Any]
    for name in torch.serialization.get_unsafe_globals_in_checkpoint(checkpoint):
        if name.startswith("omegaconf."):
            safe.append((type(name.split(".")[-1], (), {}), name))
    with torch.serialization.safe_globals(safe):
        state = torch.load(checkpoint, map_location="cpu", weights_only=True)
    model.load_state_dict(state["model"], strict=True)
    return model.eval()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ["source", "weights", "rgb-manifest", "out"]:
        parser.add_argument("--" + arg, type=Path, required=True)
    parser.add_argument('--device', choices=['cpu', 'cuda'], default='cpu')
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    torch.set_num_threads(6)
    model = load_model(args.source, args.weights).to(args.device)
    records = {}
    for case in json.loads(args.rgb_manifest.read_text())["cases"]:
        source = Path(case["image"])
        if hashlib.sha256(source.read_bytes()).hexdigest() != case["source_sha256"]:
            raise ValueError(source)
        gray = cv2.imread(str(source), cv2.IMREAD_GRAYSCALE)
        with torch.inference_mode():
            features = model.backbone(torch.from_numpy(gray).to(args.device).float()[None, None] / 255.)
            distance = (5. * (-model.df_head(features)).exp()).squeeze().cpu().numpy()
            angle = (math.pi * model.angle_head(features)).squeeze().cpu().numpy()
        output = args.out / (case["id"] + ".npz")
        np.savez_compressed(output,
                            distance=distance.astype(np.float16), angle=angle.astype(np.float16))
        records[case["id"]] = dict(source_sha256=case["source_sha256"],
                                   file=output.name, sha256=hashlib.sha256(output.read_bytes()).hexdigest())
        print(case["id"], gray.shape, float(distance.min()), float(distance.max()), flush=True)
    (args.out / "manifest.json").write_text(json.dumps(dict(checkpoint_sha256=SHA256, source_revision=REVISION,
                                                            fields=records), indent=2))


if __name__ == "__main__":
    main()
