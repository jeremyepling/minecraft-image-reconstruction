"""Train and measure a dense RGB-only reader for visible wall seams, corners and support."""
import argparse
import time
from pathlib import Path

import cv2
import numpy as np
import torch
from torch import nn
from torch.nn import functional as F

from benchmark.floating_dense_grid_data import read, sha, write, SEED


HEADS = ("horizontal", "vertical", "corner", "support")
BINS = 100


class GridReader(nn.Module):
    def __init__(self):
        super().__init__()
        self.fine = nn.Sequential(nn.Conv2d(3, 16, 3, padding=1), nn.ReLU(),
                                  nn.Conv2d(16, 16, 3, padding=1), nn.ReLU())
        self.context = nn.Sequential(nn.AvgPool2d(2), nn.Conv2d(16, 24, 3, padding=1), nn.ReLU(),
                                     nn.Conv2d(24, 24, 3, padding=2, dilation=2), nn.ReLU(),
                                     nn.Conv2d(24, 24, 3, padding=4, dilation=4), nn.ReLU())
        self.head = nn.Sequential(nn.Conv2d(40, 16, 3, padding=1), nn.ReLU(), nn.Conv2d(16, 4, 1))

    def forward(self, x):
        fine = self.fine(x)
        context = F.interpolate(self.context(fine), size=fine.shape[-2:], mode="bilinear", align_corners=False)
        return self.head(torch.cat([fine, context], dim=1))


def load_samples(out, entries):
    patches, labels = [], []
    for row in entries:
        file = out / "crops" / (row["id"]+".npz")
        if sha(file) != row["crop_archive_sha256"]:
            raise ValueError(f"Crop digest mismatch for {file}")
        with np.load(file) as z:
            patches.append(z["rgb"])
            labels.append(z["labels"])
    return np.concatenate(patches), np.concatenate(labels)


def feed(x):
    return x.permute(0, 3, 1, 2).to(torch.float32).div_(255)


def train(out, entries, epochs, batch):
    rows = [r for r in entries if r["split"] == "train"]
    image, target = load_samples(out, rows)
    model = GridReader().to(device="cuda", memory_format=torch.channels_last)
    optimizer = torch.optim.AdamW(model.parameters(), lr=.0015, weight_decay=.001)
    x, y = torch.from_numpy(image).cuda(), torch.from_numpy(target).cuda()
    del image, target
    bits = torch.tensor([1, 2, 4, 8], device="cuda")[None,:,None,None]
    weights = torch.tensor([7, 7, 20, 1], device="cuda")[None,:,None,None]
    scaler = torch.amp.GradScaler("cuda")
    # Wall pixels at other depths/orientations are absent from seam and corner losses.
    wall = time.perf_counter()
    begin, end = torch.cuda.Event(enable_timing=True), torch.cuda.Event(enable_timing=True)
    begin.record()
    history = []
    for epoch in range(epochs):
        last = []
        for ix in torch.randperm(len(y), device="cuda").split(batch):
            rgb = feed(x[ix])
            labels = ((y[ix, None] & bits) != 0).float()
            valid = labels[:, 3:4]
            if torch.rand(()).item() < .5:
                rgb, labels, valid = rgb.flip(-1), labels.flip(-1), valid.flip(-1)
            rgb = (rgb * (.75 + .5 * torch.rand(len(ix), 1, 1, 1, device="cuda"))).clamp(0, 1)
            optimizer.zero_grad(set_to_none=True)
            with torch.autocast(device_type="cuda", dtype=torch.float16):
                logits = model(rgb)
                errors = F.binary_cross_entropy_with_logits(logits, labels, reduction="none", pos_weight=weights)
                loss = (errors[:, :3] * valid).sum() / (3 * valid.sum().clamp(min=1)) + .4 * errors[:, 3].mean()
            scaler.scale(loss).backward()
            scaler.step(optimizer)
            scaler.update()
            last.append(loss.detach())
        avg = float(torch.stack(last).mean())
        history.append(avg)
        print("epoch", epoch+1, "loss", avg, flush=True)
        torch.save(model.state_dict(), out / "dense-grid.pt")
    end.record()
    torch.cuda.synchronize()
    write(out / "training.json", dict(crops=len(y), epochs=epochs, batch=batch, device=torch.cuda.get_device_name(),
          torch=torch.__version__, seed=SEED, losses=history, seconds_cuda=begin.elapsed_time(end)/1000,
          seconds_wall=time.perf_counter()-wall, checkpoint=sha(out / "dense-grid.pt"), manifest=sha(out / "manifest.json")))
    return model.eval()


def histogram(scores, truth, mask):
    values = np.minimum(BINS-1, (np.clip(scores[mask], 0, 1)*BINS).astype(int))
    target = truth[mask]
    return np.stack([np.bincount(values[target], minlength=BINS), np.bincount(values[~target], minlength=BINS)])


def measurements(model, out, rows):
    totals = {}
    for row in rows:
        image, labels = load_samples(out, [row])
        with torch.inference_mode(), torch.autocast(device_type="cuda", dtype=torch.float16):
            probability = model(feed(torch.from_numpy(image).cuda())).float().sigmoid().cpu().numpy()
        # RGB central differences in native pixel units, with magnitude normalized to [0,1].
        padded = np.pad(image.astype(np.float32), ((0,0),(1,1),(1,1),(0,0)), mode="edge")
        h = abs(padded[:, 2:, 1:-1] - padded[:, :-2, 1:-1]).mean(-1)/255
        v = abs(padded[:, 1:-1, 2:] - padded[:, 1:-1, :-2]).mean(-1)/255
        gradient = (h, v, np.minimum(h,v), np.maximum(h,v))
        for i, head in enumerate(HEADS):
            truth = (labels & (1<<i)) != 0
            valid = np.ones_like(truth) if i == 3 else (labels & 8) != 0
            for name, score in (("reader",probability[:,i]), ("gradient",gradient[i])):
                hist = histogram(score, truth, valid)
                for key in (row["split"], row["split"]+"/"+row["cohort"], row["split"]+"/family/"+row["family"]):
                    dest = totals.setdefault(key, {}).setdefault(name, {})
                    dest[head] = dest.get(head, 0) + hist
    return totals


def summarize(totals):
    result, thresholds = {}, {}
    for split, methods in totals.items():
        for method, heads in methods.items():
            for head, hist in heads.items():
                reference = totals["validation"][method][head]
                tp, fp = np.flip(np.cumsum(np.flip(reference, axis=1),axis=1),axis=1)
                fn = reference[0].sum()-tp
                threshold = (2*tp/np.maximum(1, 2*tp+fp+fn)).argmax()
                thresholds.setdefault(method, {})[head] = float(threshold/BINS)
                hit, extra = hist[:,threshold:].sum(1)
                miss = hist[0,:threshold].sum()
                outcome = dict(f1=float(2*hit/max(1,2*hit+extra+miss)), hit=int(hit), miss=int(miss), extra=int(extra))
                result.setdefault(split, {}).setdefault(method, {})[head] = outcome
                if method == "reader":
                    positives, negatives = hist.sum(1)
                    result[split].setdefault("constant_on", {})[head] = dict(
                        f1=float(2*positives/max(1, 2*positives+negatives)),hit=int(positives),extra=int(negatives),miss=0)
    return dict(validation_thresholds=thresholds, splits=result)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("out", type=Path)
    p.add_argument("--epochs", type=int, default=6)
    p.add_argument("--batch", type=int, default=64)
    p.add_argument("--reuse", action="store_true")
    a = p.parse_args()
    torch.manual_seed(SEED)
    cv2.setNumThreads(1)
    entries = read(a.out / "manifest.json")
    if a.reuse:
        model = GridReader().cuda()
        model.load_state_dict(torch.load(a.out / "dense-grid.pt", weights_only=True))
        model.eval()
    else:
        model = train(a.out, entries, a.epochs, a.batch)
    measured = measurements(model, a.out, [r for r in entries if r["split"] != "train"])
    result = summarize(measured)
    write(a.out / "native.json", result)
    for split in ("validation", "test", "transfer"):
        print(split, {m:[round(v["f1"], 3) for v in heads.values()] for m,heads in result["splits"][split].items()})


if __name__ == "__main__":
    main()
