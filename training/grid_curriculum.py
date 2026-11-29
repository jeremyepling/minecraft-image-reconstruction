"""Stage native 26.3 captures for learning unit grid corners on full block faces."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

import numpy as np
from PIL import Image

from benchmark.camera_fixture import VERSION, write
from calibration.world import PACK, create_world
from engine.atlas import digest, discover
from training.front_labels import finalize, read
from training.front_layouts import camera
from training.front_structures import member


DATASET = "floating-grid-curriculum-v1"
# Continuous patches expose both the texture's internal repeats and true shared seams.
PALETTES = {
    "stone": ("smooth_stone", "stone", "stone_bricks"),
    "tuff": ("tuff", "polished_deepslate", "tuff_bricks"),
    "copper": ("copper_block", "weathered_copper", "weathered_cut_copper"),
    "wood": ("oak_planks", "spruce_planks", "birch_log[axis=x]"),
    "sandstone": ("sandstone", "cut_sandstone", "chiseled_sandstone"),
    "mortar": ("bricks", "deepslate_bricks", "dark_oak_log[axis=z]"),
}
FAMILIES = {
    "standing-wall": "train", "paved-deck": "train", "folded-wall": "train",
    "inset-panel": "train", "offset-balcony": "validation", "split-portal": "test",
}
ANGLES = (("low-left", -24, 13), ("high-right", 34, 32))
LIGHTS = (("noon", 6000), ("dusk", 12600))


def geometry(family):
    def box(x0, x1, y0, y1, z0, z1):
        return {(x, y, z) for x in range(x0, x1) for y in range(y0, y1) for z in range(z0, z1)}

    if family == "standing-wall":
        return box(0, 15, 0, 7, 0, 1)
    if family == "paved-deck":
        return box(0, 13, 0, 1, 0, 11)
    if family == "folded-wall":
        return box(0, 13, 0, 7, 0, 1) | box(0, 1, 0, 7, 1, 7)
    if family == "inset-panel":
        front = box(0, 15, 0, 9, 0, 3)
        return front - box(4, 11, 2, 7, 1, 3)
    if family == "offset-balcony":
        return box(0, 11, 0, 5, 0, 4) | box(3, 16, 5, 6, 0, 8) | box(10, 16, 6, 9, 0, 3)
    if family == "split-portal":
        portal = box(0, 17, 0, 9, 0, 3) - box(3, 13, 0, 6, 0, 3)
        return portal | box(0, 4, 0, 4, 3, 7) | box(9, 16, 3, 4, -4, 0)
    raise ValueError(f"Unknown family {family}")


def scenes(suite):
    # Every palette, light and camera of a given construction remains in its family split.
    for number, family in enumerate(FAMILIES):
        for palette_index, palette in enumerate(PALETTES):
            if suite != "full" and palette_index != number:
                continue
            if suite == "smoke" and family not in ("standing-wall", "split-portal"):
                continue
            yield number * len(PALETTES) + palette_index + 1, family, palette


def patch_pattern(family, palette):
    if palette == "mortar" and family in ("inset-panel", "paved-deck"):
        return "two-by-two"
    return "three-bands"


def stage(root, jar, suite):
    with ZipFile(jar) as archive:
        version = json.loads(archive.read("version.json"))
    if version["id"] != VERSION:
        raise ValueError(f"Expected Java {VERSION}")
    root.mkdir(parents=True, exist_ok=False)
    world = root / "fixture/saves/Palette Lab"
    create_world(world, version, {"minecraft:random_tick_speed": 0}, DATASET, floor=None)
    (world / "datapacks").mkdir()
    blocks, views = [], []
    with ZipFile(world / "datapacks" / PACK, "w", ZIP_DEFLATED) as pack:
        fmt = [version["pack_version"][key] for key in ("data_major", "data_minor")]
        member(pack, "pack.mcmeta", json.dumps(dict(pack=dict(description=DATASET, min_format=fmt, max_format=fmt))))
        for page, family, palette in scenes(suite):
            local = geometry(family)
            bounds = np.asarray(sorted(local))
            dimensions = (np.ptp(bounds, axis=0) + 1).tolist()
            min_x = int(bounds[:, 0].min())
            origin = [384 * page, 145, 16]
            states = {}
            commands = []
            pattern = patch_pattern(family, palette)
            for point in sorted(local):
                material = (point[0] - min_x) * 3 // dimensions[0]
                if pattern == "two-by-two":
                    transverse = point[2] if family == "paved-deck" else point[1]
                    material = (point[0] // 2 + transverse // 2) % 3
                state = PALETTES[palette][material]
                x, y, z = pos = tuple(a + b for a, b in zip(point, origin))
                states[pos] = state
                commands.append(f"setblock {x} {y} {z} minecraft:{state} strict")
                blocks.append(dict(page=page, x=x, y=y, z=z, block_id=state.split("[")[0], expected=state))
            member(pack, f"data/palette_lab/function/page_{page}.mcfunction", "\n".join(commands) + "\n")
            layout = f"grid-{family}-{palette}"
            for angle, azimuth, elevation in ANGLES:
                pose = camera(states, azimuth, elevation)
                for light, ticks in LIGHTS:
                    views.append(dict(**pose, id=f"{layout}-{angle}-{light}", layout=layout, family=family,
                                      size="calibration", split=FAMILIES[family], palette=palette, angle=angle,
                                      material_pattern=pattern,
                                      angle_deg=azimuth, elevation_deg=elevation, lighting=light, clock_ticks=ticks,
                                      condition="full", dimensions=dimensions, origin_world=(bounds.min(0) + origin).tolist(),
                                      parent_id=f"{layout}-{angle}-noon", number=page, page=page, cloudless=True,
                                      capture_lighting_mode="resync"))
    write(root / "layout.json", dict(version=VERSION, client_sha256=digest(jar), blocks=blocks))
    write(root / "views.json", views)
    print(f"Staged {len(views)} views in {root}", flush=True)


def four_face_junctions(labels, owners):
    """A vertex on one plane must have visible pixels from each of its four incident faces."""
    incident = defaultdict(list)
    for face in labels["faces"]:
        for xyz, xy, clear in zip(face["corners_world"], face["corners_px"], face["corner_visible"]):
            if clear:
                incident[tuple(xyz), face["direction"]].append((face["id"], xy))
    result = []
    for (xyz, direction), faces in sorted(incident.items()):
        if len(faces) != 4:
            continue
        face_ids = sorted(fid for fid, _ in faces)
        xy = faces[0][1]
        x, y = np.floor(xy).astype(int)
        neighborhood = owners[max(0, y-2):y+3, max(0, x-2):x+3]
        if set(face_ids) <= set(neighborhood.ravel()):
            result.append(dict(xyz_world=xyz, pixel_xy=xy, direction=direction, face_ids=face_ids))
    return result


def label(root, jar):
    views = read(root / "views.json")
    finalize(root, jar, dataset=DATASET)
    frames = []
    for view in views:
        directory = root / "frames" / view["id"]
        frame = read(directory / "frame.json")
        pose = read(directory / "camera.json")
        eye = [view["x"], view["feetY"] + 1.62, view["z"]]
        yaw, pitch = pose["yaw_pitch_deg"]
        yaw_error = (yaw - (180 - view["angle_deg"]) + 180) % 360 - 180
        if (not np.allclose(pose["eye_world"], eye, rtol=0, atol=.03)
                or abs(yaw_error) > .05 or abs(pitch - view["elevation_deg"]) > .05
                or abs(pose["vertical_fov_deg"] - 55) > .1 or frame["capture_lighting_mode"] != "resync"
                or pose.get("client_skylight_checked_cells") != frame["framing"]["occupied_cells"]):
            raise ValueError(f"Native camera or light readback disagrees for {view['id']}")
        targets = read(directory / "labels.json")
        appearance = {}
        with np.load(directory / "labels.npz", allow_pickle=False) as raster:
            owners = raster["face_id"]
            junctions = four_face_junctions(targets, owners)
            with Image.open(directory / "rgb.png") as native:
                source = np.asarray(native.convert("RGB"))[owners > 0].astype(np.float32)
            appearance["mean_visible_rgb"] = source.mean(axis=0).tolist()
            if view["lighting"] != "noon":
                with Image.open(root / "frames" / view["parent_id"] / "rgb.png") as native:
                    noon = np.asarray(native.convert("RGB"))[owners > 0].astype(np.float32)
                delta = float(np.abs(noon - source).mean())
                if delta < 1.:
                    raise ValueError(f"Lighting pair has less than one RGB level of change on visible faces: {view['id']}")
                appearance["mean_abs_rgb_change_from_noon"] = delta
        if not junctions:
            raise ValueError(f"No first-hit four-face junctions in {view['id']}")
        junction_file = directory / "grid-junctions.json"
        write(junction_file, dict(schema="visible-four-face-junctions/v1", frame_id=view["id"],
                                  source_labels_sha256=frame["files"]["labels.json"], junctions=junctions))
        frames.append(dict(id=view["id"], family=view["family"], split=view["split"],
                           material_pattern=view.get("material_pattern", "three-bands"),
                           directory=frame["directory"], frame_sha256=digest(directory / "frame.json"),
                           grid_junctions_sha256=digest(junction_file), junction_count=len(junctions),
                           lighting_measurement=appearance))
    write(root / "grid-manifest.json", dict(dataset=DATASET, version=VERSION, client_sha256=digest(jar),
                                            datapack_sha256=digest(root / "fixture/saves/Palette Lab/datapacks" / PACK),
                                            views_sha256=digest(root / "views.json"),
                                            layout_sha256=digest(root / "layout.json"), frames=frames))
    print(f"Verified {len(frames)} native frames", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("stage", "labels"))
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--suite", choices=("smoke", "pilot", "full"), default="pilot", help="Stage 8, 24 or 144 frames")
    parser.add_argument("--jar", type=Path)
    args = parser.parse_args()
    jar = (args.jar or discover(VERSION)).resolve()
    if args.action == "stage":
        stage(args.out.resolve(), jar, args.suite)
    else:
        label(args.out.resolve(), jar)


if __name__ == "__main__":
    main()
