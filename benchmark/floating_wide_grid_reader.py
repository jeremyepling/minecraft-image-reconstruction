"""Learn physical wall rulers from native RGB at two spatial scales.

The targets are the local inverse-projective Jacobian and the two circular
coordinates of the central pixel. Physical wall labels are training-only.
"""
import argparse
import json
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cv2
import numpy as np
import torch
from torch import nn
from torch.nn import functional as F

from benchmark.floating_dense_grid_data import fixtures, read, sha, write, SEED

SIZE = 40
VIEW = np.array([40, 200])
GRID = (np.indices((SIZE, SIZE))[::-1].transpose(1, 2, 0) + .5) / SIZE - .5
REVIEW = Path(__file__).parent / "reviews/floating-wide-grid-reader"


def chips(rgb, sites, scale):
    """Return a native-detail view and wider area-averaged context of each center."""
    result = []
    for width in VIEW:
        # Mip filter the wide window before interpolating; preserve native detail.
        level = 4 if width > SIZE else 1
        image = cv2.resize(rgb, None, fx=1/level, fy=1/level, interpolation=cv2.INTER_AREA) if level > 1 else rgb
        xy = (sites[:, None, None, :] + GRID * width / scale[:, None, None, None]) / level - .5
        xy = xy.astype(np.float32).reshape(-1, SIZE, 2)
        data = cv2.remap(image, xy, None, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        result.append(data.reshape(-1, SIZE, SIZE, 3))
    return np.concatenate(result, axis=3)


def geometry(H, sites, *, world_order=False):
    """At pixel centers return log2 perpendicular pitches, normal angles and phase."""
    inverse = np.linalg.inv(H)
    local = np.column_stack([sites, np.ones(len(sites))]) @ inverse.T
    uv = local[:, :2] / local[:, 2:]
    gradient = (inverse[None, :2, :2] - uv[:, :, None] * inverse[None, 2:3, :2]) / local[:, 2:, None]
    norm = np.maximum(np.linalg.norm(gradient, axis=2), 1e-6)
    # The U family has the more vertical boundary lines. The world-derived
    # labels provide the true horizontal and height axes in that order.
    if not world_order:
        swap = abs(gradient[:, 0, 0]) / norm[:, 0] < abs(gradient[:, 1, 0]) / norm[:, 1]
        gradient[swap], uv[swap], norm[swap] = gradient[swap, ::-1], uv[swap, ::-1], norm[swap, ::-1]
    sign = np.where(np.stack((gradient[:, 0, 0], gradient[:, 1, 1]), 1) >= 0, 1, -1)
    normal = gradient * sign[:, :, None]
    angles = np.column_stack([np.arctan2(normal[:, 0, 1], normal[:, 0, 0]),
                              np.arctan2(-normal[:, 1, 0], normal[:, 1, 1])])
    phase = 2*np.pi * uv * sign
    return np.column_stack([-np.log2(32*norm), angles, np.cos(phase), np.sin(phase)]).astype(np.float32)


def face_homography(face):
    xyz = np.float32(face["corners_world"])
    flat = xyz[:, [0 if face["direction"] in ("north", "south") else 2, 1]]
    return cv2.getPerspectiveTransform(flat - flat.min(axis=0), np.float32(face["corners_px"]))


def frame_data(job):
    row, count = job
    folder = Path(row["frame"])
    files = {"rgb.png": row["rgb_sha256"], **row["reference_sha256"]}
    for name, fingerprint in files.items():
        if sha(folder/name) != fingerprint:
            raise ValueError(f"Invalid digest for {folder/name}")
    faces = [f for f in read(folder/"labels.json")["faces"]
             if f["direction"] not in ("up", "down") and f["visible_pixels"] >= 24]
    rgb = cv2.cvtColor(cv2.imread(str(folder/"rgb.png")), cv2.COLOR_BGR2RGB)
    with np.load(folder/"labels.npz") as arrays:
        owner = arrays["face_id"]
    # Choose photographed pixels of eligible faces; the surrounding window may
    # contain other surfaces as normal visual context, never as target geometry.
    y, x = np.nonzero(np.isin(owner[::2, ::2], [f["id"] for f in faces]))
    if not len(x):
        raise ValueError(row["id"])
    rng = np.random.default_rng(SEED + int(row["rgb_sha256"][:8], 16))
    pick = rng.choice(len(x), count, replace=len(x) < count)
    y, x = 2*y[pick], 2*x[pick]
    sites = np.column_stack([x+.5, y+.5])
    labels = np.zeros((count, 8), np.float32)
    ids = owner[y, x]
    face_map = {f["id"]:f for f in faces}
    for idx in np.unique(ids):
        matched = ids == idx
        labels[matched] = geometry(face_homography(face_map[idx]), sites[matched], world_order=True)
    scale = 2**rng.uniform(-.7, .7, count) if row["split"] == "train" else np.ones(count)
    labels[:, :2] += np.log2(scale[:, None])
    return chips(rgb, sites, scale), labels


def examples(capture, bank):
    entries = []
    for row in read(capture/"grid-manifest.json")["frames"]:
        folder = capture/"frames"/row["id"]
        assert sha(folder/"frame.json") == row["frame_sha256"]
        frame = read(folder/"frame.json")
        entries.append(dict(id=row["id"], family=row["family"], split=row["split"], group="curriculum",
                            frame=str(folder), rgb_sha256=frame["files"]["rgb.png"],
                            reference_sha256={k:frame["files"][k] for k in ("labels.npz", "labels.json")}))
    for cohort, split, case, _ in fixtures(bank):
        entries.append(dict(case, split=split, group="archive", cohort=cohort))
    assignment = {}
    for row in entries:
        assert assignment.setdefault((row["group"], row["family"]),row["split"]) == row["split"]
    return entries


class RulerReader(nn.Module):
    def __init__(self):
        super().__init__()
        # Independent first layers preserve the two stated spatial resolutions.
        def stream():
            return nn.Sequential(nn.Conv2d(3, 16, 5, stride=2, padding=2), nn.GroupNorm(4,16), nn.SiLU(),
                                 nn.Conv2d(16, 24, 3, stride=2, padding=1), nn.GroupNorm(4,24), nn.SiLU())
        self.detail, self.context = stream(), stream()
        self.decode = nn.Sequential(nn.Conv2d(48, 48, 3, padding=1), nn.GroupNorm(8,48), nn.SiLU(),
                                    nn.Conv2d(48, 64, 3, stride=2, padding=1), nn.GroupNorm(8,64), nn.SiLU(),
                                    nn.Flatten(), nn.Linear(64*5*5, 128), nn.SiLU(), nn.Linear(128,8))

    def forward(self, x):
        rgb = x.permute(0,3,1,2).float()/127.5 - 1
        return self.decode(torch.cat([self.detail(rgb[:,:3]), self.context(rgb[:,3:])], dim=1))


def native_metrics(predicted, target):
    error = abs(predicted[:,:4] - target[:,:4])
    phase = np.arctan2(predicted[:,6:],predicted[:,4:6]) - np.arctan2(target[:,6:],target[:,4:6])
    cycle = abs((phase/(2*np.pi)+.5) % 1 - .5)
    return dict(sites=len(target), pitch_median_abs_octaves=np.median(error[:,:2],axis=0).tolist(),
                pitch_within_quarter_octave=np.mean(error[:,:2] < .25, axis=0).tolist(),
                pitch_half_double_error=np.mean(error[:,:2] >= 1,axis=0).tolist(),
                angle_median_abs_degrees=np.rad2deg(np.median(error[:,2:4],axis=0)).tolist(),
                phase_within_eighth=np.mean(cycle <= .125,axis=0).tolist())


def train(capture, bank, out):
    torch.manual_seed(SEED)
    np.random.seed(SEED)
    cv2.setNumThreads(1)
    out.mkdir(parents=True, exist_ok=True)
    entries = examples(capture, bank)
    lengths = [160 if r["split"] == "train" else 64 for r in entries]
    images = np.empty((sum(lengths), SIZE, SIZE, 6), dtype=np.uint8)
    targets = np.empty((sum(lengths), 8), dtype=np.float32)
    bounds = np.r_[0, np.cumsum(lengths)]
    start = time.perf_counter()
    with ThreadPoolExecutor(4) as pool:
        for i,(x,y) in enumerate(pool.map(frame_data, zip(entries,lengths))):
            images[bounds[i]:bounds[i+1]] = x
            targets[bounds[i]:bounds[i+1]] = y
    print("prepared", len(entries), "frames", len(images), round(time.perf_counter()-start,1), flush=True)
    device = "cuda"
    images, targets = torch.from_numpy(images).to(device), torch.from_numpy(targets).to(device)
    folds = np.repeat([r["split"] for r in entries],lengths)
    ids = torch.as_tensor(np.flatnonzero(folds=="train"), device=device)
    model = RulerReader().to(device, memory_format=torch.channels_last)
    opt = torch.optim.AdamW(model.parameters(), lr=.001, weight_decay=.001)
    start = time.perf_counter()
    # Physical half/double and fractional-pitch impostors are explicit margin negatives.
    for epoch in range(12):
        for ix in ids[torch.randperm(len(ids),device=device)].split(128):
            with torch.autocast(device_type="cuda", dtype=torch.bfloat16):
                p = model(images[ix]).float()
                t = targets[ix]
                error = p[:,:2] - t[:,:2]
                distance = abs(error)
                margin = (distance - torch.minimum(abs(error-1), abs(error+1)) + .4).clamp_min(0)
                loss = F.smooth_l1_loss(p[:,:2],t[:,:2],beta=.2) + .2*margin.mean()
                loss += F.smooth_l1_loss(p[:,2:4],t[:,2:4],beta=.08) + .3*F.mse_loss(p[:,4:],t[:,4:])
            opt.zero_grad(set_to_none=True)
            loss.backward()
            opt.step()
        if epoch==7:
            opt.param_groups[0]["lr"] *= .35
    torch.cuda.synchronize()
    seconds = time.perf_counter()-start
    torch.save(model.state_dict(),out/"ruler.pt")
    result = {}
    with torch.inference_mode():
        pred = torch.cat([model(x) for x in images.split(128)]).cpu().numpy()
    truth = targets.cpu().numpy()
    median = np.broadcast_to(np.median(truth[folds=="train"],axis=0),truth.shape)
    for group in ("archive","curriculum"):
        for split in ("validation","test","transfer"):
            use = np.repeat([r["group"]==group and r["split"]==split for r in entries],lengths)
            if use.any():
                result[f"{group}/{split}"] = dict(model=native_metrics(pred[use],truth[use]),
                                                  training_median=native_metrics(median[use],truth[use]))
    write(out/"native.json",dict(metrics=result, training_seconds=seconds, seed=SEED,
                                 checkpoint=sha(out/"ruler.pt"), capture_manifest=sha(capture/"grid-manifest.json"),
                                 frames=[dict(id=r["id"],family=r["family"],split=r["split"],group=r["group"],
                                              rgb=r["rgb_sha256"],labels=r["reference_sha256"],sites=n)
                                         for r,n in zip(entries,lengths)]))
    print(json.dumps(result,indent=1))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("capture",type=Path)
    p.add_argument("bank",type=Path)
    p.add_argument("out",type=Path)
    a=p.parse_args()
    train(a.capture,a.bank,a.out)
