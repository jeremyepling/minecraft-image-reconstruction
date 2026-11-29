"""Extract official ScaleLSD v2 native endpoints and SuperPoint interest points from source RGB."""
import argparse
import ast
import hashlib
import json
import sys
import time
import types
from pathlib import Path

import cv2
import numpy as np
import torch
from torch import nn


def sha(path):
    with path.open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def scale_model(root, weights):
    # Bypass package initializers which register training datasets and plotting.
    for name in ("scalelsd", "scalelsd.ssl", "scalelsd.base", "scalelsd.ssl.models"):
        module = types.ModuleType(name)
        module.__path__ = [str(root.joinpath(*name.split(".")))]
        sys.modules[name] = module
    for name in ("scalelsd.base.csrc", "matplotlib", "matplotlib.pyplot"):
        sys.modules[name] = types.ModuleType(name)
    # This native ground-truth encoder is unreachable in learned-only test mode.
    sys.modules["scalelsd.base.csrc"]._C = None
    from scalelsd.ssl.models.detector import ScaleLSD
    model = ScaleLSD(gray_scale=True, use_layer_scale=True)
    model.num_junctions_inference = 512
    model.junction_threshold_hm = .008
    state = torch.load(weights, map_location="cpu", weights_only=True)
    model.load_state_dict(state.get("model_state", state), strict=True)
    return model.eval().cuda()


def point_model(source, folder):
    # Run the pinned upstream detection modules directly, omitting transformers'
    # unused text/tokenizer/descriptor runtime. All checkpoint modules load strictly.
    from safetensors.torch import load_file
    if sha(source) != "8aa37a8386b662df08fad6a7b4e77ae9a8d1ba4882ce5d4f70b15420c0efef52":
        raise ValueError("SuperPoint source hash differs")
    names = {"remove_keypoints_from_borders", "top_k_keypoints", "simple_nms",
             "SuperPointConvBlock", "SuperPointEncoder", "SuperPointInterestPointDecoder",
             "SuperPointDescriptorDecoder"}
    tree = ast.parse(source.read_text(encoding="utf-8"))
    tree.body = [ast.ImportFrom(module="__future__", names=[ast.alias("annotations")], level=0),
                 *(node for node in tree.body if getattr(node, "name", None) in names)]
    scope = dict(nn=nn, torch=torch)
    exec(compile(ast.fix_missing_locations(tree), str(source), "exec"), scope)
    config = types.SimpleNamespace(**json.loads((folder / "config.json").read_bytes()))
    model = nn.Module()
    for name, cls in [("encoder", "SuperPointEncoder"), ("keypoint_decoder", "SuperPointInterestPointDecoder"),
                      ("descriptor_decoder", "SuperPointDescriptorDecoder")]:
        setattr(model, name, scope[cls](config))
    model.load_state_dict(load_file(folder / "model.safetensors"), strict=True)
    return model.eval().cuda()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("fixture", type=Path)
    p.add_argument("models", type=Path)
    p.add_argument("runtime", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--limit", type=int)
    args = p.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(args.runtime / "timm"))
    weights = next((args.models / "scalelsd-v2").glob("*.pt"))
    scale = scale_model(args.runtime / "scalelsd", weights)
    point = point_model(args.runtime / "modeling_superpoint.py", args.models / "superpoint")
    manifest = dict(scale_sha256=sha(weights), point_sha256=sha(args.models / "superpoint/model.safetensors"),
                    device=torch.cuda.get_device_name(), cases=[])
    for case in json.loads(args.fixture.read_bytes())["cases"][:args.limit]:
        path = Path(case["variants"]["original"]["image"])
        if sha(path) != case["rgb_sha256"]:
            raise ValueError(path)
        gray = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)
        h, w = gray.shape
        with torch.inference_mode():
            start = time.perf_counter()
            x = torch.from_numpy(cv2.resize(gray, (512, 512))).cuda().float()[None,None] / 255
            result = scale(x, dict(height=h, width=w, use_lsd=False, use_nms=False))[0][0]
            lines = result["lines_pred"].cpu().numpy().reshape(-1, 2, 2)
            votes = result["lines_score"].cpu().numpy()
            mid = time.perf_counter()
            native = torch.from_numpy(gray).cuda().float()[None,None] / 255
            encoded, = point.encoder(native, return_dict=False)
            coords, scores = point.keypoint_decoder(encoded)
            coords, scores = coords.cpu().numpy(), scores.cpu().numpy()
        end = time.perf_counter()
        dest = args.out / (case["id"] + ".npz")
        np.savez_compressed(dest, xy=lines, votes=votes, points=coords, scores=scores)
        manifest["cases"].append(dict(id=case["id"], source_sha256=case["rgb_sha256"], sha256=sha(dest),
                                      lines=int(sum(votes > 10)), points=len(coords), scale_seconds=mid-start,
                                      point_seconds=end-mid))
        print(case["id"], len(coords), int(sum(votes > 10)), flush=True)
    (args.out / "manifest.json").write_text(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
