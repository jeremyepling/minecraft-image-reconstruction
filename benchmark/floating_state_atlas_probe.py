"""Grade a state-aware material atlas on first-hit quads at frozen reference positions."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.floating_atlas_face_exposure import WALLS, source_gain
from benchmark.state_face_atlas import StateAtlas, physical_states, plane_key, state_name
from engine.atlas import discover
from engine.atlas_count import prepared_atlas_paths, rank_tile
from engine.floating_atlas_material import _agreement, _catalog, _crop
from engine.geometry import project, transform
from training.decorative_labels import properties_for

ARMS = ("ordinary", "ordinary_first_exposure", "geometry_only", "free_uv_states", "unrestricted_states", "guarded_states")


@lru_cache(maxsize=1)
def catalog():
    vanilla = _catalog()[0]
    jar = discover("26.3")
    if digest(jar) != vanilla.provenance["client_sha256"]:
        raise ValueError("Canonical sprite sheet and model JAR do not match")
    with ZipFile(jar) as archive:
        states = StateAtlas(archive)
        for block, props in physical_states():
            states.add(block, props)
    tiles = dict(zip(vanilla.labels, vanilla.tiles))
    art = next(iter(prepared_atlas_paths("26.3")))
    meta = read(art / "atlas.json")
    rects = {t["id"]: t["rect"] for t in meta["textures"]}
    with Image.open(art / meta["atlas"]) as sheet:
        for sprite in {f.sprite for faces in states.by_plane.values() for f in faces}:
            key = sprite.split("/")[-1]
            if key not in tiles:
                x, y, w, h = rects[sprite]
                tile = sheet.crop((x, y, x+w, y+h)).convert("RGB")
                tiles[key] = np.asarray(tile.resize((16, 16), Image.Resampling.NEAREST))
    return states, tiles


def default_state(block):
    if block.endswith("_log") or block == "minecraft:deepslate":
        return state_name(block, dict(axis="y"))
    if block.endswith("_slab"):
        return state_name(block, dict(type="bottom", waterlogged="false"))
    if block.endswith("_stairs"):
        return state_name(block, dict(facing="north", half="bottom", shape="straight", waterlogged="false"))
    return block


def select_positions(blocks, frame, cohort):
    # Sampling uses reference strata strictly for a balanced diagnostic denominator.
    groups = defaultdict(list)
    for b in blocks:
        kind = b.get("geometry_kind", "full_cube")
        if kind in {"full_cube", "stairs", "slab"}:
            groups[b["block_id"]].append(b)
    cap = {"pilot": 99, "curriculum": 3, "front": 2}[cohort]
    return [b for rows in groups.values() for b in sorted(rows, key=lambda r:
            sha256(repr((frame["layout"], r["xyz_local"])).encode()).digest())[:cap]]


def sample_face(face, block, rgb, owners):
    corners = np.asarray(face["corners_px"])
    if np.any(np.linalg.norm(corners - np.roll(corners, 1, axis=0), axis=1) < 8):
        return None
    h = transform(corners)
    sample = _crop(h, rgb, owners == face["id"])
    if sample is None:
        return None
    x0, y0 = np.maximum(0, np.floor(corners.min(0)).astype(int))
    x1, y1 = np.minimum(owners.shape[::-1], np.ceil(corners.max(0)).astype(int))
    y, x = np.where(owners[y0:y1, x0:x1] == face["id"])
    x, y = x + x0, y + y0
    # Exact RGB at native pixel centers; reject the outer 4% of a quad where
    # silhouette/adjacent-face interpolation is disproportionate.
    q = project(np.linalg.inv(h), np.column_stack([x+.5, y+.5]))
    idx = np.flatnonzero(((q > .04) & (q < .96)).all(1))
    if len(idx) < 16:
        return None
    idx = idx[np.linspace(0, len(idx)-1, min(384, len(idx)), dtype=int)]
    local = np.asarray(face["corners_world"]) - block["xyz_world"]
    return dict(h=h, crop=sample, corners=local, q=q[idx], rgb=rgb[y[idx], x[idx]], side=face["direction"])


def face_scores(sample, *, free_uv=False):
    states, tiles = catalog()
    local, q, rgb = sample["corners"], sample["q"], sample["rgb"].astype(np.float32)
    candidates = states.by_plane.get(plane_key(sample["side"], local), {})
    plans = defaultdict(set)
    for face, variant_keys in candidates.items():
        # Label quad winding can differ from model winding, particularly for rotated elements.
        uv = tuple(face.uv[face.corners.index(tuple(p))] for p in local)
        plans[face.sprite, uv].update(variant_keys)
    if not plans:
        return {}
    keys = list(plans)
    uv = np.array([key[1] for key in keys], dtype=np.float32)
    uv = uv[:, :1] + (uv[:, 1:2]-uv[:, :1])*q[None, :, :1] + (uv[:, 3:4]-uv[:, :1])*q[None, :, 1:]
    bank = np.stack([tiles[key[0].split("/")[-1]] for key in keys])
    orientations = [uv]
    if free_uv:
        for mirrored in (False, True):
            current = uv.copy()
            if mirrored:
                current[..., 0] = 1 - current[..., 0]
            for i in range(4):
                if mirrored or i:
                    orientations.append(current)
                current = np.stack((current[..., 1], 1-current[..., 0]), axis=-1)
    scores = np.maximum.reduce([appearance(bank, coord, rgb) for coord in orientations])
    result = {}
    for key, score in zip(keys, scores):
        for variant in plans[key]:
            result[variant] = max(result.get(variant, -np.inf), float(score))
    return result


def appearance(bank, uv, rgb):
    tx = np.clip(np.floor(uv*16).astype(int), 0, 15)

    templates = bank[np.arange(len(bank))[:, None], tx[:, :, 1], tx[:, :, 0], :].astype(np.float32)
    gain = np.clip(np.einsum("nij,ij->n", templates, rgb)
                   / np.maximum(1., np.einsum("nij,nij->n", templates, templates)), .18, 1.3)
    residual = np.mean(np.abs(templates * gain[:, None, None] - rgb), axis=(1, 2))
    t = templates.mean(-1)
    t -= t.mean(-1, keepdims=True)
    query = rgb.mean(-1)
    query -= query.mean()
    corr = (t @ query) / np.maximum(1., np.linalg.norm(t, axis=1) * np.linalg.norm(query))
    # Per-face scalar brightness absorbs directional lighting. The weak prior on
    # gain distinguishes near-uniform colors with very different native luminance.
    return corr - residual / 45. - .08*np.abs(np.log(gain/.78))


def rank_states(samples, *, free_uv=False):
    combined = None
    for sample in samples:
        on_face = face_scores(sample, free_uv=free_uv)
        if combined is None:
            combined = on_face
        else:
            combined = {v: s + on_face[v] for v, s in combined.items() if v in on_face}
    result = {}
    for (state, variant), score in (combined or {}).items():
        result[state] = max(result.get(state, -np.inf), score / len(samples))
    return result


def pick(scores, incumbent):
    if not scores:
        return incumbent, []
    best = max(scores.values())
    tied = sorted(s for s, v in scores.items() if v >= best - 1e-6)
    if incumbent in tied:
        return incumbent, tied
    # An equivalence class can include waxed states or multiple unobserved
    # facings. Keep the baseline ID within a tie, then prefer the vanilla default.
    def key(s):
        block = s.partition("[")[0]
        return block != incumbent.partition("[")[0], s != default_state(block), s
    return min(tied, key=key), tied


def majority(labels):
    return Counter(labels).most_common(1)[0][0]


def frame_job(job):
    directory, cohort = job
    info = read(directory / "frame.json")
    used = {name: info["files"][name] for name in ("rgb.png", "labels.json", "labels.npz")}
    for name, checksum in used.items():
        if digest(directory / name) != checksum:
            raise ValueError(f"Changed input {directory / name}")
    if info["client_sha256"] != _catalog()[0].provenance["client_sha256"]:
        raise ValueError("Frame client and atlas differ")
    labels = read(directory / "labels.json")
    by_block = defaultdict(list)
    for f in labels["faces"]:
        by_block[f["block"]].append(f)
    with np.load(directory / "labels.npz", allow_pickle=False) as raster:
        owners = raster["face_id"]
    with Image.open(directory / "rgb.png") as native:
        rgb = np.asarray(native.convert("RGB"))
    selected = select_positions(labels["blocks"], info, cohort)
    observed = []
    for block in selected:
        samples = [s for f in by_block[block["id"]] if (s := sample_face(f, block, rgb, owners)) is not None]
        if samples:
            observed.append((block, samples))
    anchors = [s["crop"] for _, samples in observed for s in samples]
    indices = np.linspace(0, len(anchors)-1, min(64, len(anchors)), dtype=int)
    gain = source_gain(anchors[i] for i in indices)
    rows = []
    for block, samples in observed:
        base_ids, ordinary_ids, fallback_ids = [], [], []
        for s in samples:
            crop, mask = s["crop"]
            base = rank_tile(dict(rgb=crop, mask=mask), _catalog()[0])["block_id"]
            choice = base
            fallback = base
            if s["side"] in WALLS:
                choice = _agreement(crop, mask, s["h"], base, _catalog())
                fallback = (choice if choice != base else
                            _agreement(np.clip(crop * gain, 0, 255), mask, s["h"], base, _catalog()))
            base_ids.append(base)
            ordinary_ids.append(choice)
            fallback_ids.append(fallback)
        ordinary = default_state(majority(ordinary_ids))
        fallback = default_state(majority(fallback_ids))
        scores = rank_states(samples)
        raw, tied = pick(scores, fallback)
        free, _ = pick(rank_states(samples, free_uv=True), fallback)
        shape_prior, _ = pick(dict.fromkeys(scores, 0.), fallback)
        # Only a known non-unit face can positively reject the full-cube catalog.
        # Otherwise an accepted ordinary ID substitution retains its ID.
        has_unit = any("_stairs[" not in key and "_slab[" not in key for key in scores)
        protected = has_unit and any(a != b for a, b in zip(base_ids, ordinary_ids))
        if protected:
            keep = ordinary.partition("[")[0]
            guarded, _ = pick({s: v for s, v in scores.items() if s.partition("[")[0] == keep}, ordinary)
        else:
            guarded = raw
        truth = state_name(block["block_id"], properties_for(block))
        rows.append(dict(xyz=block["xyz_local"], truth=truth, kind=block.get("geometry_kind", "full_cube"),
                         sides=[s["side"] for s in samples], ordinary=ordinary, ordinary_first_exposure=fallback,
                         geometry_only=shape_prior, free_uv_states=free, unrestricted_states=raw, guarded_states=guarded, tied=tied, pool=len(scores),
                         truth_eligible=truth in scores, protected=protected))
    return dict(id=info["id"], cohort=cohort, family=info["family"], split=info["split"], lighting=info["lighting"],
                frame_sha256=digest(directory / "frame.json"), image_sha256=info["files"]["rgb.png"],
                input_sha256=used, source_gain=gain.tolist(), sampled=len(selected), rows=rows)


def summarize(rows):
    out = dict(positions=len(rows), pool_contains_truth=sum(r["truth_eligible"] for r in rows),
               best_includes_truth=sum(r["truth"] in r["tied"] for r in rows),
               ties=sum(len(r["tied"]) > 1 for r in rows), protected=sum(r["protected"] for r in rows))
    for arm in ARMS:
        out[arm] = dict(exact_state=sum(r[arm] == r["truth"] for r in rows),
                        exact_id=sum(r[arm].partition("[")[0] == r["truth"].partition("[")[0] for r in rows))
    return out


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("frames", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("--cohort", choices=("front", "curriculum", "pilot"), required=True)
    parser.add_argument("--workers", type=int, default=2)
    args = parser.parse_args()
    jobs = []
    for file in sorted(args.frames.glob("*/frame.json")):
        row = read(file)
        if args.cohort == "front" and (row["condition"] != "decorative" or row["split"] == "train"):
            continue
        if args.cohort == "curriculum" and row["split"] == "train":
            continue
        jobs.append((file.parent, args.cohort))
    if not jobs:
        raise ValueError("No frames selected")
    with ProcessPoolExecutor(args.workers) as pool:
        rows = list(pool.map(frame_job, jobs))
    save(args.out / "cases.json.gz", rows)
    groups = defaultdict(list)
    for case in rows:
        for r in case["rows"]:
            for key in ("all", case["split"], "kind/"+r["kind"], "light/"+case["lighting"],
                        case["split"]+"/"+r["kind"], "id/"+r["truth"].partition("[")[0]):
                groups[key].append(r)
    summary = {key: summarize(r) for key, r in groups.items()}
    save(args.out / "summary.json", dict(frames=len(rows), sampled=sum(c["sampled"] for c in rows),
                                         groups=summary, atlas=_catalog()[0].provenance,
                                         vocabulary_states=len(catalog()[0].variants)))
    print(args.cohort, len(rows), summary["all"], flush=True)


if __name__ == "__main__":
    main()

