"""Test whether a dedicated native capture pilot improves a frozen wall-grid reader."""

import argparse
from collections import Counter
from pathlib import Path
import time

import cv2
import numpy as np
import torch
from torch.nn import functional as F

from benchmark.floating_dense_grid_data import build_labels, read, sample, sha, write, SEED
from benchmark.floating_dense_grid_reader import BINS, GridReader, feed, measurements


def prepare(capture, output):
    manifest = read(capture / "grid-manifest.json")
    views = {view["id"]: view for view in read(capture / "views.json")}
    splits = {}
    rows = []
    for item in manifest["frames"]:
        marker = item["id"]
        folder = capture / "frames" / marker
        frame_path = folder / "frame.json"
        assert sha(frame_path) == item["frame_sha256"], marker
        assert sha(folder / "grid-junctions.json") == item["grid_junctions_sha256"], marker
        frame = read(frame_path)
        split, family = item["split"], item["family"]
        assert views[marker]["split"] == split and views[marker]["family"] == family, marker
        assert splits.setdefault(family, split) == split, family
        names = ("camera.json", "labels.json", "labels.npz")
        rgb, labels = build_labels(dict(frame=folder, rgb_sha256=frame["files"]["rgb.png"],
                                       reference_sha256={name: frame["files"][name] for name in names}))
        if not np.any(labels & 8):
            continue
        count = 192 if split == "train" else 96
        _, patches, targets = sample(rgb, labels, count, SEED + int(item["frame_sha256"][:8], 16))
        file = output / "crops" / (marker + ".npz")
        np.savez_compressed(file, rgb=patches, labels=targets)
        rows.append(dict(id=marker, split=split, family=family, cohort=views[marker]["lighting"],
                         crops=count, crop_archive_sha256=sha(file), frame_sha256=item["frame_sha256"],
                         independent_wall_corners=int(item["junction_count"])))
    return rows, manifest


def arrays(root, rows, count, rng, *, offset=0):
    """Sample exactly the same number of windows from each scene."""
    images, targets = [], []
    for row in rows:
        file = root / "crops" / (row["id"] + ".npz")
        assert sha(file) == row["crop_archive_sha256"], file
        with np.load(file) as bank:
            assert count + offset <= row["crops"], row["id"]
            idx = rng.permutation(row["crops"])[offset:offset + count]
            images.append(bank["rgb"][idx])
            targets.append(bank["labels"][idx])
    return np.concatenate(images), np.concatenate(targets)


def initial(checkpoint):
    model = GridReader().cuda().to(memory_format=torch.channels_last)
    model.load_state_dict(torch.load(checkpoint, map_location="cpu", weights_only=True))
    return model


def fit(model, rgb, target, steps):
    torch.manual_seed(SEED)
    model.train()
    optimizer = torch.optim.AdamW(model.parameters(), lr=0.00035, weight_decay=0.001)
    image, target = torch.from_numpy(rgb).cuda(), torch.from_numpy(target).cuda()
    bits = torch.tensor([1, 2, 4, 8], device="cuda")[None, :, None, None]
    weights = torch.tensor([7, 7, 20, 1], device="cuda")[None, :, None, None]
    torch.cuda.synchronize()
    start = time.perf_counter()
    for _ in range(steps):
        for indices in torch.randperm(len(image), device="cuda").split(64):
            x = feed(image[indices])
            truth = ((target[indices, None] & bits) != 0).float()
            support = truth[:, 3:4]
            optimizer.zero_grad(set_to_none=True)
            with torch.autocast(device_type="cuda", dtype=torch.bfloat16):
                errors = F.binary_cross_entropy_with_logits(model(x), truth,
                                                           pos_weight=weights, reduction="none")
                loss = (errors[:, :3] * support).sum() / (3 * support.sum().clamp(min=1))
                loss = loss + 0.4 * errors[:, 3].mean()
            loss.backward()
            optimizer.step()
    torch.cuda.synchronize()
    return time.perf_counter() - start


def score(model, root, rows, thresholds):
    result = {}
    all_histograms = measurements(model.eval(), root, rows)
    for cohort, methods in all_histograms.items():
        result[cohort] = {}
        for method, heads in methods.items():
            result[cohort][method] = {}
            for name, histogram in heads.items():
                cutoff = round(thresholds[method][name] * BINS)
                hit, extra = histogram[:, cutoff:].sum(1)
                miss = histogram[0, :cutoff].sum()
                f1 = float(2 * hit / max(1, 2 * hit + miss + extra))
                result[cohort][method][name] = dict(f1=f1, hit=int(hit), missed=int(miss), extra=int(extra))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture", type=Path)
    parser.add_argument("prior", type=Path, help="Original dense reader crop bank and training run")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    cv2.setNumThreads(1)
    (args.output / "crops").mkdir(parents=True)
    rows, manifest = prepare(args.capture, args.output)
    previous = read(args.prior / "manifest.json")
    prior_train = [row for row in previous if row["split"] == "train"]
    pilot_train = [row for row in rows if row["split"] == "train"]
    pilot_test = [row for row in rows if row["split"] != "train"]
    transfer = [row for row in previous if row["split"] == "transfer"]
    assert pilot_train and {row["split"] for row in pilot_test} == {"validation", "test"}
    assert transfer and sha(args.prior / "dense-grid.pt") == read(args.prior / "training.json")["checkpoint"]
    prior_training = args.prior / "dense-grid.pt"
    thresholds = read(args.prior / "native.json")["validation_thresholds"]

    common = arrays(args.prior, prior_train, 64, np.random.default_rng(SEED))
    target = arrays(args.output, pilot_train, 192, np.random.default_rng(SEED))
    old_only = arrays(args.prior, prior_train, 192, np.random.default_rng(SEED), offset=64)
    experiments = {"incumbent": None, "continue_original": old_only, "add_pilot": target}
    output = dict(capture_manifest_sha256=sha(args.capture / "grid-manifest.json"),
                  capture_frames=len(manifest["frames"]), targeted_crops=Counter(),
                  scored_frame_counts=Counter(row["split"] for row in rows),
                  original_transfer_frames=len(transfer), thresholds=thresholds,
                  checkpoint_sha256=sha(prior_training), stages={})
    for row in rows:
        output["targeted_crops"][row["split"]] += row["crops"]
    for name, extra in experiments.items():
        model = initial(prior_training)
        seconds, examples, model_digest = 0, 0, sha(prior_training)
        if extra is not None:
            # Keep the total crop count and optimizer steps identical between training arms.
            update_count = min(len(target[0]), len(old_only[0]))
            rng = np.random.default_rng(SEED + 2)
            select = rng.choice(len(extra[0]), update_count, replace=False)
            batch = [np.concatenate((old, new[select])) for old, new in zip(common, extra)]
            examples = len(batch[0])
            seconds = fit(model, *batch, 4)
            checkpoint = args.output / (name + ".pt")
            torch.save(model.state_dict(), checkpoint)
            model_digest = sha(checkpoint)
        output["stages"][name] = dict(gpu_seconds=seconds, update_crops=examples, checkpoint_sha256=model_digest,
                                      pilot=score(model, args.output, pilot_test, thresholds),
                                      original_transfer=score(model, args.prior, transfer, thresholds))
        print(name, examples, round(seconds, 2), flush=True)
    write(args.output / "comparison.json", output)


if __name__ == "__main__":
    main()
