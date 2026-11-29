"""Produce DA3MONO-LARGE inverse-depth fields from the frozen source-only manifest."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("source", type=Path)
    parser.add_argument("weights", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    revision = subprocess.check_output(["git", "-C", str(args.source), "rev-parse", "HEAD"], text=True).strip()
    if revision != "3d835ec1a5802d64a8b8b15f817a1ab54809bfe4":
        raise ValueError("Wrong upstream DA3 revision")
    weights_sha = digest(args.weights)
    if weights_sha != "7a799a7f95eb8d4c404c2ca8be3dc3276b350a417ddc4420db72ba850cc0e960":
        raise ValueError("Wrong DA3MONO-LARGE weights")
    sys.path.insert(0, str(args.source.resolve() / "src"))
    import numpy as np
    import torch
    from omegaconf import OmegaConf
    from safetensors.torch import load_file
    from depth_anything_3.cfg import create_object
    from depth_anything_3.utils.io.input_processor import InputProcessor
    cfg = args.source / "src/depth_anything_3/configs/da3mono-large.yaml"
    start = time.perf_counter()
    net = create_object(OmegaConf.load(cfg))
    weights = load_file(str(args.weights))
    net.load_state_dict({key.removeprefix("model."): value for key, value in weights.items()}, strict=True)
    net = net.eval().to("cuda")
    del weights
    torch.cuda.synchronize()
    load_seconds = time.perf_counter() - start
    processor = InputProcessor()
    args.output.mkdir(exist_ok=True, parents=True)
    rows = []
    for case in json.loads(args.manifest.read_text())["cases"]:
        image = Path(case["image"])
        assert digest(image) == case["source_sha256"]
        torch.manual_seed(0)
        torch.cuda.reset_peak_memory_stats()
        start = time.perf_counter()
        tensor, _, _ = processor([str(image)], process_res=504, process_res_method="upper_bound_resize", num_workers=1)
        with torch.inference_mode(), torch.autocast("cuda", dtype=torch.bfloat16):
            prediction = net(tensor.unsqueeze(0).cuda())
        depth = prediction.depth.squeeze().float().cpu().numpy()
        assert depth.ndim == 2 and np.isfinite(depth).all() and (depth > 0).all()
        elapsed = time.perf_counter() - start
        path = args.output / (case["id"] + ".npz")
        np.savez_compressed(path, value=np.reciprocal(depth), direct_depth=depth)
        rows.append(dict(id=case["id"], source_sha256=case["source_sha256"], shape=list(depth.shape),
                         sha256=digest(path), seconds=elapsed, peak_cuda_bytes=torch.cuda.max_memory_allocated()))
        print(case["id"], depth.shape, elapsed, flush=True)
    receipt = dict(source_commit=revision,
                   weights_revision="f465978e618db8cc79c83b8bbf24964857db1875",
                   weights_sha256=weights_sha, license="Apache-2.0",
                   torch=torch.__version__, device=torch.cuda.get_device_name(),
                   load_seconds=load_seconds, preprocessing="official InputProcessor upper_bound_resize 504",
                   handoff="reciprocal of positive DA3 relative depth, float32", seed=0, cases=rows)
    (args.output / "manifest.json").write_text(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
