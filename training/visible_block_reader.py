"""Train a bounded visible-wall reader or export frozen screenshot-only proposals."""
import argparse
import json
from collections import Counter
from pathlib import Path
import time

import cv2
import numpy as np
import torch
from torch import nn
from torch.nn import functional as F
from torch.utils.data import Dataset, DataLoader

from engine.geometry import UNIT, project
from training.visible_block_reader_data import (
    MAX_DIM, SEED, SIZE, capture_rows, load_supervision, read, rgb_regions, sha, targets, tensor_inputs, write,
)


def configuration():
    return dict(reader_sha256=sha(Path(__file__)), preprocessing_sha256=sha(
        Path(__file__).with_name("visible_block_reader_data.py")), game_version="26.3", seed=SEED,
        image_inputs="whole RGB and mask 64px, wall RGB and mask 64px, four spatially distributed 32px native RGB crops",
        native_mask_coverage=.78, supported_cell_probability=.55, max_dimension=MAX_DIM)


def encoder(channels):
    layers = []
    for width in (16, 24, 32):
        layers.extend([nn.Conv2d(channels, width, 3, stride=2, padding=1), nn.GroupNorm(4, width), nn.SiLU()])
        channels = width
    return nn.Sequential(*layers)


class WallReader(nn.Module):
    def __init__(self):
        super().__init__()
        self.context = encoder(4)
        self.wall = encoder(4)
        self.detail = encoder(3)
        self.shared = nn.Sequential(nn.Flatten(), nn.Linear(96*3*3, 96), nn.SiLU(), nn.Dropout(.12))
        self.geometry = nn.Linear(96, 11)
        self.support = nn.Sequential(nn.Conv2d(32, 16, 3, padding=1), nn.SiLU(), nn.Conv2d(16, 1, 1))
        self.register_buffer("unit", torch.tensor(UNIT, dtype=torch.float32))

    def forward(self, image):
        image = image.permute(0, 3, 1, 2).float() / 127.5 - 1
        wall = self.wall(image[:, 4:8])
        combined = torch.cat([self.context(image[:, :4]), wall, self.detail(image[:, 8:])], dim=1)
        geometry = self.geometry(self.shared(F.adaptive_avg_pool2d(combined, (3, 3))))
        corners = self.unit + 1.5 * geometry[:, 2:10].reshape(-1, 4, 2).tanh()
        # Log block count is bounded at decoding. Confidence learns source-plane purity.
        support = F.interpolate(self.support(wall), size=(SIZE, SIZE), mode="bilinear", align_corners=False)
        return geometry[:, :2], corners, geometry[:, 10], support[:, 0]


class NativeWalls(Dataset):
    def __init__(self, index):
        self.index = index

    def __len__(self):
        return len(self.index)

    def __getitem__(self, i):
        with np.load(self.index[i], allow_pickle=False) as sample:
            return tuple(torch.from_numpy(sample[k]) for k in ("image", "dims", "quad", "support", "valid"))


def baseline_masks(folder, source):
    from benchmark.visible_block_training_score import SourceWallInputs
    inputs = SourceWallInputs.load(source, folder)
    return (inputs.masks[key] for key in sorted(inputs.walls))


def make_examples(args):
    baselines = {}
    for base in args.baseline:
        for case in read(base / "fixtures.json")["cases"]:
            baselines[case["id"]] = base / "original" / case["id"]
    indexes = {"train": [], "validation": []}
    used, captures, families = {}, [], {}
    for root in args.capture_root:
        rows, proof = capture_rows(root, args.allow_partial)
        captures.append(proof)
        for family, split in proof["families"].items():
            if families.setdefault(family, split) != split:
                raise ValueError(f"{family} crosses capture partitions")
        for row in rows:
            fid, split = row["id"], row["split"]
            folder = root / "frames" / fid
            rgb, truth, files = load_supervision(folder, row)
            if fid in used:
                if files != used[fid]["files"] or used[fid]["split"] != split:
                    raise ValueError(f"Conflicting duplicate frame {fid}")
                continue
            from_baseline = fid in baselines
            masks = baseline_masks(baselines[fid], folder/"rgb.png") if from_baseline else rgb_regions(rgb)
            count, valid_count = 0, 0
            for mask in masks:
                raster = tensor_inputs(rgb, mask)
                if raster is None:
                    continue
                image, lo, span = raster
                dims, quad, support, valid = targets(mask, lo, span, truth)
                target = args.out / "examples" / fid / f"{count:02d}.npz"
                target.parent.mkdir(parents=True, exist_ok=True)
                np.savez(target, image=image, dims=dims, quad=quad, support=support, valid=np.float32(valid))
                indexes[split].append(target)
                count += 1
                valid_count += int(valid)
            used[fid] = dict(files=files, split=split, family=row["family"], masks=count, valid=valid_count,
                             mask_source="appearance_grid" if from_baseline else "rgb_components")
            if len(used) % 25 == 0:
                print(f"Prepared {len(used)} frames", flush=True)
    for split, index in indexes.items():
        if not index or not any(r["valid"] for r in used.values() if r["split"] == split):
            raise ValueError(f"No usable {split} examples")
    write(args.out / "training-inputs.json", dict(captures=captures, frames=used))
    return indexes


def losses(model, batch, device):
    image, dims, quad, support, valid = (v.to(device) for v in batch)
    pred_dims, pred_quad, logit, segmentation = model(image)
    geometry = F.smooth_l1_loss(pred_dims, dims.log(), reduction="none", beta=.15).mean(1)
    corners = F.smooth_l1_loss(pred_quad, quad, reduction="none", beta=.05).mean((1, 2))
    known = support >= 0
    segment_loss = F.binary_cross_entropy_with_logits(segmentation, support.clamp(0, 1), reduction="none")
    total = ((geometry + 2*corners)*valid).sum() / valid.sum().clamp_min(1)
    total += .4*F.binary_cross_entropy_with_logits(logit, valid)
    return total + .4*(segment_loss*known).sum() / known.sum().clamp_min(1)


@torch.inference_mode()
def measurements(model, loader, device):
    rows = []
    for image, dims, quad, support, valid in loader:
        logdims, corners, logit, seg = model(image.to(device))
        d = logdims.cpu().clamp(0, np.log(MAX_DIM)).exp().round()
        delta = (d-dims).abs()
        corner_error = (corners.cpu() - quad).square().sum(2).sqrt().mean(1)
        truth_support = support >= .5
        pred_support = seg.cpu().sigmoid() >= .55
        correct = ((truth_support == pred_support) & (support >= 0)).sum((1, 2))
        known = (support >= 0).sum((1, 2))
        for prob, err, align, accepted, hits, count in zip(logit.sigmoid().cpu(), delta, corner_error, valid, correct, known):
            rows.append(dict(confidence=float(prob), valid=bool(accepted), errors=err.tolist(),
                             mean_relative_corner_error=float(align), correct_known_pixels=int(hits),
                             known_pixels=int(count)))
    return rows


def summarize(rows, threshold):
    valid = [r for r in rows if r["valid"]]
    offered = [r for r in rows if r["confidence"] >= threshold]
    good = sum(r["valid"] and max(r["errors"]) <= 1 and r["mean_relative_corner_error"] <= .15 for r in offered)
    return dict(masks=len(rows), target_walls=len(valid), offered=len(offered), within_one_and_aligned=int(good),
                exact_axes=[sum(r["errors"][i] == 0 for r in valid) for i in (0,1)],
                exact_dimensions=sum(max(r["errors"]) == 0 for r in valid),
                mean_axis_abs_error=np.mean([r["errors"] for r in valid], axis=0).tolist(),
                median_relative_corner_error=float(np.median([r["mean_relative_corner_error"] for r in valid])),
                known_support_accuracy=sum(r["correct_known_pixels"] for r in valid) /
                max(1, sum(r["known_pixels"] for r in valid)))


def train(args):
    if (args.out / "frozen.json").exists():
        raise ValueError(f"Choose a fresh output directory to preserve the freeze at {args.out}")
    args.out.mkdir(parents=True, exist_ok=True)
    cv2.setNumThreads(1)
    torch.manual_seed(SEED)
    np.random.seed(SEED)
    if args.device == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA PyTorch required for the requested run")
    start = time.perf_counter()
    indexes = make_examples(args)
    loader = DataLoader(NativeWalls(indexes["train"]), batch_size=48, shuffle=True)
    val = DataLoader(NativeWalls(indexes["validation"]), batch_size=48)
    model = WallReader().to(args.device)
    opt = torch.optim.AdamW(model.parameters(), lr=.001, weight_decay=.002)
    best, history = float("inf"), []
    for epoch in range(args.epochs):
        model.train()
        for batch in loader:
            loss = losses(model, batch, args.device)
            opt.zero_grad(set_to_none=True)
            loss.backward()
            opt.step()
        model.eval()
        with torch.inference_mode():
            score = sum(len(b[0])*float(losses(model, b, args.device)) for b in val) / len(val.dataset)
        history.append(score)
        if score < best:
            best = score
            torch.save(model.state_dict(), args.out / "reader.pt")
        if epoch+1 == max(1, 2*args.epochs//3):
            opt.param_groups[0]["lr"] *= .35
        print(f"Epoch {epoch+1}/{args.epochs} validation loss {score:.4f}", flush=True)
    model.load_state_dict(torch.load(args.out / "reader.pt", weights_only=True, map_location=args.device))
    rows = measurements(model.eval(), val, args.device)
    thresholds = [.5, .65, .8, .9, .97]
    scores = [summarize(rows, t) for t in thresholds]
    # Compare to explicit keep-incumbent (zero utility). Provisional stage proxy, not placement score.
    utility = [2*s["within_one_and_aligned"] - s["offered"] for s in scores]
    threshold = thresholds[int(np.argmax(utility))] if max(utility) > 0 else 1.01
    metrics = dict(validation=summarize(rows, threshold), candidates=dict(zip(thresholds, scores)),
                   validation_loss=history, training_masks=len(loader.dataset),
                   device=torch.cuda.get_device_name() if args.device=="cuda" else args.device,
                   seconds=time.perf_counter()-start)
    write(args.out / "validation.json", metrics)
    write(args.out / "frozen.json", dict(configuration=configuration(), threshold=threshold,
          threshold_selection="maximize validation count within one block both axes and mean corner error <= 0.15 bbox minus other offers; ties keep incumbent",
          checkpoint_sha256=sha(args.out/"reader.pt"), inputs_sha256=sha(args.out/"training-inputs.json"),
          validation_sha256=sha(args.out/"validation.json"), torch=str(torch.__version__), epochs=args.epochs))
    print(json.dumps(metrics["validation"]), flush=True)


def decode(mask, lo, span, logdims, corners, support, confidence, threshold):
    if confidence < threshold:
        return None
    dims = np.rint(np.exp(np.clip(logdims, 0, np.log(MAX_DIM)))).astype(int)
    quad = (corners*span+lo).astype(np.float32)
    if not cv2.isContourConvex(quad) or cv2.contourArea(quad, oriented=True) < 16:
        return None
    h = cv2.getPerspectiveTransform(np.float32(UNIT*dims), quad)
    if not np.isfinite(h).all() or abs(np.linalg.det(h)) < 1e-8:
        return None
    width, height = dims.tolist()
    samples = (np.indices((5,5))[::-1].transpose(1,2,0).reshape(-1,2) + .5)/5
    cells = np.indices((height,width))[::-1].transpose(1,2,0).reshape(-1,2)
    projected = project(h, cells[:, None, :] + samples)
    if not np.isfinite(projected).all():
        return None
    xy = np.floor(projected).astype(int)
    in_frame = ((xy >= 0) & (xy < np.array(mask.shape[::-1]))).all(axis=2)
    x, y = np.clip(xy, [0,0], np.array(mask.shape[::-1])-1).transpose(2,0,1)
    observed = in_frame & mask[y,x]
    sx, sy = np.clip((projected-lo)/span*SIZE, 0, SIZE-1).astype(int).transpose(2,0,1)
    accepted = (observed.mean(1) >= .78) & (observed[:,12]) & ((support[sy,sx]*observed).mean(1) >= .55)
    if not np.any(accepted):
        return None
    return dict(H=h.tolist(), uv_cells=cells[accepted].tolist(), width=width, height=height,
                confidence=confidence, option="whole-wall-reader-v1")


@torch.inference_mode()
def evaluate(args):
    from benchmark.visible_block_training_score import SourceWallInputs
    receipt = read(args.model/"frozen.json")
    checkpoint = args.model/"reader.pt"
    if sha(checkpoint) != receipt["checkpoint_sha256"] or configuration() != receipt["configuration"]:
        raise ValueError("The checkpoint or reader configuration has changed since freezing")
    frozen_sha = sha(args.model/"frozen.json")
    fixtures = read(args.baseline/"fixtures.json")
    if fixtures.get("frozen_receipt_sha256") not in (None, frozen_sha):
        raise ValueError("Source selection refers to a different freeze")
    model = WallReader().to(args.device)
    model.load_state_dict(torch.load(checkpoint, map_location=args.device, weights_only=True))
    model.eval()
    start = time.perf_counter()
    result, diagnostic, wall_counts = {}, {}, Counter()
    for row in fixtures["cases"]:
        key = row["id"]
        # Only the source ID, RGB file and source handoff enter this branch.
        source = Path(row["variants"]["original"]["image"])
        inputs = SourceWallInputs.load(source, args.baseline/"original"/key)
        if inputs.source_sha256 != row["rgb_sha256"]:
            raise ValueError(f"Fixture RGB changed: {key}")
        proposals, ungated = {}, {}
        for wall in inputs.walls:
            wall_counts["eligible"] += 1
            mask = inputs.masks[wall]
            example = tensor_inputs(inputs.rgb, mask)
            if example is None:
                continue
            image, lo, span = example
            d, q, c, s = model(torch.from_numpy(image[None]).to(args.device))
            proposal = decode(mask, lo, span, d[0].cpu().numpy(), q[0].cpu().numpy(),
                              s[0].sigmoid().cpu().numpy(), float(c[0].sigmoid()), 0.)
            if proposal:
                ungated[wall] = proposal
                wall_counts["before_confidence_gate"] += 1
                if proposal["confidence"] >= receipt["threshold"]:
                    proposals[wall] = proposal
                    wall_counts["offered"] += 1
        result[key] = proposals
        diagnostic[key] = ungated
    write(args.out, dict(frozen_receipt_sha256=frozen_sha, cases=result, ungated_diagnostic_cases=diagnostic,
                         walls=dict(wall_counts),
                         elapsed_seconds=time.perf_counter()-start))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    fit = modes.add_parser("train")
    fit.add_argument("--capture-root", required=True, action="append", type=Path)
    fit.add_argument("--baseline", action="append", default=[], type=Path)
    fit.add_argument("--epochs", default=18, type=int)
    fit.add_argument("--allow-partial", action="store_true",
                     help="Accept an independently audited subset of the frozen capture plan")
    export = modes.add_parser("evaluate")
    export.add_argument("--model", required=True, type=Path)
    export.add_argument("--baseline", required=True, type=Path)
    for command in (fit, export):
        command.add_argument("--out", required=True, type=Path)
        command.add_argument("--device", choices=("cuda", "cpu"), default="cuda")
    args = parser.parse_args(argv)
    if args.mode == "train":
        if args.epochs < 1:
            parser.error("--epochs must be positive")
        train(args)
    else:
        evaluate(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

