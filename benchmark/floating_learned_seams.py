"""Train and evaluate oriented RGB strips crossing a proposed block seam."""
import argparse
import hashlib
import json
import time
from collections import defaultdict
from pathlib import Path

import cv2
import numpy as np
import torch
from torch import nn


SEED = 7351
SIZE = 24
UNIT = np.float32([[0, 0], [0, 1], [1, 1], [1, 0]])
NORMAL = (np.arange(SIZE, dtype=np.float32) + .5) / SIZE * .88 - .44
TANGENT = .1 + (np.arange(SIZE, dtype=np.float32) + .5) / SIZE * .8
XX, YY = np.meshgrid(NORMAL, TANGENT)
STRIP = np.stack([XX, YY], axis=-1)
TRANSFER_FAMILIES = {"twinspire", "cloister", "arcbridge", "steppedhall", "watchpost"}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def project(H, points):
    return cv2.perspectiveTransform(np.ascontiguousarray(points, dtype=np.float32), H)


def read_strip(image, points):
    # Native projection uses pixel-edge coordinates. OpenCV samples pixel centers at integers.
    return cv2.remap(image, points[..., 0] - .5, points[..., 1] - .5, cv2.INTER_LINEAR)


def frame_pairs(case, limit, *, phases=(0., .5), scan=False, native_lines=None):
    frame = Path(case["frame"])
    label_file, face_file, rgb_file = frame/"labels.json", frame/"labels.npz", frame/"rgb.png"
    for path, expected in [(label_file, case["reference_sha256"]["labels.json"]),
                           (face_file, case["reference_sha256"]["labels.npz"]),
                           (rgb_file, case["rgb_sha256"])]:
        if digest(path) != expected:
            raise ValueError(f"Fixture mismatch at {path}")
    labels = json.loads(label_file.read_bytes())
    with np.load(face_file) as z:
        owners = z["face_id"]
    image = cv2.cvtColor(cv2.imread(str(rgb_file)), cv2.COLOR_BGR2RGB)
    blocks = {b["id"]: b["block_id"] for b in labels["blocks"]}
    edges = defaultdict(list)
    for f in labels["faces"]:
        if f["direction"] in ("up", "down"):
            continue
        for start in range(4):
            end = (start+1) % 4
            endpoints = sorted([tuple(f["corners_world"][start]), tuple(f["corners_world"][end])])
            edges[(f["direction"], *endpoints)].append((f, start))
    candidates = [pair for pair in edges.values() if len(pair) == 2]
    rng = np.random.default_rng(SEED + int(hashlib.sha256(case["layout"].encode()).hexdigest()[:8], 16))
    rng.shuffle(candidates)
    patches, groups = [], []
    for pair in candidates:
        if rng.integers(2):
            pair = pair[::-1]
        (a, start), (b, _) = pair
        quad = np.roll(np.float32(a["corners_px"]), -start, axis=0)
        if min(np.linalg.norm(quad[0] - quad[1]), np.linalg.norm(quad[0] - quad[3])) < 8:
            continue
        H = cv2.getPerspectiveTransform(UNIT, quad)
        positions = [project(H, STRIP + np.float32([shift, 0])) for shift in phases]
        good = True
        for j, xy in enumerate(positions):
            px, py = np.floor(xy).astype(np.int32).transpose(2, 0, 1)
            if px.min() < 0 or py.min() < 0 or px.max() >= image.shape[1] or py.max() >= image.shape[0]:
                good = False
                break
            hit = owners[py, px]
            half = SIZE // 2
            if scan:
                coordinate = XX + phases[j]
                interior = np.abs(coordinate) > .05
                expected = np.where(coordinate > 0, a["id"], b["id"])
                if np.mean(hit[interior] == expected[interior]) < .97:
                    good = False
                    break
            elif (np.mean(hit[:, :half-1] == (b if j == 0 else a)["id"]) < .97
                    or np.mean(hit[:, half+1:] == a["id"]) < .97):
                good = False
                break
        if not good:
            continue
        patches.append(np.stack([read_strip(image, p) for p in positions]))
        if native_lines is not None:
            line = np.float32([[[0., .1]], [[0., .9]]])
            native_lines.append([project(H, line + np.float32([shift,0])).reshape(-1,2)
                                 for shift in phases])
        mat_a, mat_b = blocks[a["block"]], blocks[b["block"]]
        groups.append("different" if mat_a != mat_b else "brick" if "brick" in mat_a else "same_other")
        if len(patches) >= limit:
            break
    return np.asarray(patches, dtype=np.uint8).reshape(-1, len(phases), SIZE, SIZE, 3), np.asarray(groups)


class SeamNet(nn.Sequential):
    def __init__(self):
        super().__init__(
            nn.Conv2d(3, 12, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(12, 24, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(24, 24, 3, padding=1), nn.ReLU(),
            nn.AvgPool2d((3, 2)), nn.Flatten(), nn.Linear(144, 1), nn.Flatten(0))


def as_tensor(patches, device):
    return torch.as_tensor(patches, device=device).permute(0, 3, 1, 2).float().div_(255)


def gradient(patches):
    p = patches.astype(np.float32)
    # Allow a one-strip-pixel displacement and average across the central seam.
    return np.max(np.abs(p[:, :, 11:14] - p[:, :, 10:13]).mean(axis=(1, 3)), axis=1)


def predicted(model, flat, device):
    with torch.inference_mode():
        chunks = [model(as_tensor(flat[i:i+512], device)).cpu().numpy() for i in range(0, len(flat), 512)]
    return np.concatenate(chunks)


def cases(bank):
    noon = json.loads((bank/"noon/fixtures.json").read_bytes())["cases"]
    splits = {c["family"]: c["split"] for c in noon}
    assert all(splits[c["family"]] == c["split"] for c in noon)
    assert not (TRANSFER_FAMILIES & set(splits))
    manifests = {}
    for cohort in ["noon", "morning-full", "afternoon-full", "new-layouts", "additional-views"]:
        path = bank/cohort/"fixtures.json"
        manifests[cohort] = digest(path)
        for c in json.loads(path.read_bytes())["cases"]:
            family = c["family"]
            if cohort in ("new-layouts", "additional-views"):
                if family not in TRANSFER_FAMILIES:
                    continue
                split = "transfer"
            else:
                split = splits[family]
                if cohort != "noon" and split != "test":
                    continue
            yield cohort, split, c, manifests[cohort]


def load_pairs(bank, out):
    data = defaultdict(list)
    manifest = []
    cache = out/"strips"
    cache.mkdir(exist_ok=True, parents=True)
    for cohort, split, case, manifest_hash in cases(bank):
        key = case["id"]
        target = cache/f"{key}.npz"
        p, g = None, None
        if target.exists():
            with np.load(target) as z:
                if ("rgb" in z and str(z["rgb"]) == case["rgb_sha256"] and
                        str(z["faces"]) == case["reference_sha256"]["labels.json"] and
                        str(z["owners"]) == case["reference_sha256"]["labels.npz"]):
                    p, g = z["patches"], z["groups"]
        if p is None:
            p, g = frame_pairs(case, 128)
            np.savez_compressed(target, patches=p, groups=g, rgb=case["rgb_sha256"],
                                faces=case["reference_sha256"]["labels.json"], owners=case["reference_sha256"]["labels.npz"])
        manifest.append(dict(id=key, family=case["family"], cohort=cohort, split=split,
                             pairs=len(p), rgb=case["rgb_sha256"], labels=case["reference_sha256"],
                             fixture_manifest=manifest_hash))
        data[split].append((key, cohort, case["family"], p, g))
    return data, manifest


def fit(train, device, epochs):
    pairs = np.concatenate([r[3] for r in train])
    patches = as_tensor(pairs.reshape(-1, SIZE, SIZE, 3), device)
    labels = torch.tensor([1, 0], device=device).float().repeat(len(pairs))
    model = SeamNet().to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=.002, weight_decay=.001)
    model.train()
    for _ in range(epochs):
        for ix in torch.randperm(len(labels), device=device).split(256):
            x = patches[ix]
            if torch.rand(()).item() < .5:
                x = x.flip(-1)
            if torch.rand(()).item() < .5:
                x = x.flip(-2)
            x = (x * (.8 + .4 * torch.rand(len(x), 1, 1, 1, device=device))).clamp_(0, 1)
            loss = nn.functional.binary_cross_entropy_with_logits(model(x), labels[ix])
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
    return model.eval()


def pair_metrics(rows):
    scores = np.concatenate(rows)
    return dict(pairs=len(scores), correct=int(np.sum(scores[:, 0] > scores[:, 1])),
                ties=int(np.sum(scores[:, 0] == scores[:, 1])),
                accuracy=float(np.mean((scores[:, 0] > scores[:, 1]).astype(float)
                                       + .5 * (scores[:, 0] == scores[:, 1]))))


def evaluate(model, rows, device):
    values = defaultdict(lambda: defaultdict(list))
    elapsed = 0
    frames = []
    for key, cohort, family, pairs, groups in rows:
        flat = pairs.reshape(-1, SIZE, SIZE, 3)
        if not len(flat):
            continue
        tick = time.perf_counter()
        net = predicted(model, flat, device).reshape(-1, 2)
        elapsed += time.perf_counter() - tick
        for method, scores in [("gradient", gradient(flat).reshape(-1, 2)), ("network", net)]:
            frames.append(dict(id=key, cohort=cohort, family=family, method=method, **pair_metrics([scores])))
            for group, mask in [("all", np.ones(len(groups), bool)), (cohort, np.ones(len(groups), bool)),
                                (family, np.ones(len(groups), bool))] + [(g, groups == g) for g in np.unique(groups)]:
                values[group][method].append(scores[mask])
    return ({g: {m: pair_metrics(v) for m, v in entry.items()} for g, entry in values.items()},
            frames, elapsed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bank", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--epochs", type=int, default=20)
    args = parser.parse_args()
    device = "cuda" if torch.cuda.is_available() else "cpu"
    torch.manual_seed(SEED)
    np.random.seed(SEED)
    torch.set_num_threads(3)
    torch.use_deterministic_algorithms(True)
    data, manifest = load_pairs(args.bank, args.out)
    write_json(args.out/"manifest.json", manifest)
    print("Pairs by split:", {s: sum(len(r[3]) for r in rows) for s, rows in data.items()}, flush=True)
    start = time.perf_counter()
    model = fit(data["train"], device, args.epochs)
    weights = args.out/"seam-net.pt"
    torch.save(model.state_dict(), weights)
    result = dict(seed=SEED, epochs=args.epochs, torch_version=torch.__version__, device=device,
                  parameters=sum(p.numel() for p in model.parameters()), train_seconds=time.perf_counter()-start,
                  model_sha256=digest(weights), frame_manifest_sha256=digest(args.out/"manifest.json"))
    frames = []
    for split in ["validation", "test", "transfer"]:
        result[split], per_frame, elapsed = evaluate(model, data[split], device)
        result[split+"_seconds"] = elapsed
        frames.extend(per_frame)
        print(split, result[split]["all"], flush=True)
    write_json(args.out/"metrics.json", result)
    write_json(args.out/"frames.json", frames)


if __name__ == "__main__":
    main()
