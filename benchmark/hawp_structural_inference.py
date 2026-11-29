"""Run the pinned official HAWPv3 Wireframe detector on a frozen RGB manifest."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time
import types

import cv2
import numpy as np
import torch


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def detector(source, checkpoint):
    revision = subprocess.check_output(["git", "-C", str(source), "rev-parse", "HEAD"], text=True).strip()
    if revision != "92ae446875ef9296fc95de7313519aabd638ebb5":
        raise ValueError(revision)
    if hashlib.md5(checkpoint.read_bytes()).hexdigest() != "fdc5487a43e3d42f6b2addf79d8b930d":
        raise ValueError(checkpoint)
    # Skip training, display and dataset package initializers. The optional CUDA
    # extension encodes ground truth during training and upstream permits None.
    for name in ["hawp", "hawp.base", "hawp.base.utils", "hawp.fsl", "hawp.ssl", "hawp.ssl.models"]:
        package = types.ModuleType(name)
        package.__path__ = [str(source.joinpath(*name.split(".")))]
        sys.modules[name] = package
    extension = types.ModuleType("hawp.base.csrc")
    extension._C = None
    sys.modules[extension.__name__] = extension
    from hawp.fsl.config import cfg
    from hawp.ssl.models.detector import HAWP
    cfg.merge_from_file(str(source / "hawp/ssl/config/hawpv3.yaml"))
    model = HAWP(cfg, gray_scale=True)
    model.load_state_dict(torch.load(checkpoint, map_location="cpu", weights_only=True), strict=True)
    return model.eval().cuda(), revision


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("source", "checkpoint", "inputs", "out"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--size", type=int, default=512)
    args = parser.parse_args()
    model, revision = detector(args.source.resolve(), args.checkpoint)
    args.out.mkdir(parents=True, exist_ok=True)
    rows = []
    for case in json.loads(args.inputs.read_text())["cases"]:
        image = Path(case["image"])
        if digest(image) != case["source_sha256"]:
            raise ValueError(image)
        gray = cv2.imread(str(image), cv2.IMREAD_GRAYSCALE)
        height, width = gray.shape
        tensor = torch.from_numpy(cv2.resize(gray, (args.size, args.size))).float().div(255)[None, None].cuda()
        torch.cuda.synchronize()
        start = time.perf_counter()
        with torch.inference_mode():
            result = model(tensor, [{"width": width, "height": height, "filename": ""}])
        prediction = result[0] if isinstance(result, tuple) else result
        if prediction["lines_pred"] is None:
            lines, scores = np.empty((0, 2, 2), np.float32), np.empty(0, np.float32)
        else:
            lines = prediction["lines_pred"].cpu().numpy().reshape(-1, 2, 2)
            scores = prediction["lines_score"].cpu().numpy()
        output = args.out / (case["id"] + ".npz")
        seconds = time.perf_counter() - start
        np.savez_compressed(output, xy=lines, score=scores)
        rows.append(dict(id=case["id"], rgb=digest(image), sha256=digest(output),
                         seconds=seconds, segments=int((scores > .05).sum())))
        print(case["id"], rows[-1]["segments"], flush=True)
    (args.out / "manifest.json").write_text(json.dumps(dict(cases=rows, source=revision,
        size=args.size, threshold=.05, checkpoint_sha256=digest(args.checkpoint),
        torch=torch.__version__, gpu=torch.cuda.get_device_name()), indent=2))


if __name__ == "__main__":
    main()
