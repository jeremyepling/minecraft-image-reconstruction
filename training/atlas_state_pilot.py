"""Stage or verify a small state-sensitive material capture on vanilla Java 26.3."""
import argparse
from collections import Counter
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

DATASET = "floating-state-atlas-pilot-v1"
LAYOUTS = (("display-rack", "train"), ("offset-steps", "test"))
LIGHTS = (("noon", 6000), ("dusk", 12600))


def scene(family):
    """A row contains four spaced groups. Disconnected shapes cannot auto-connect."""
    stairs = ("stone_brick_stairs", "deepslate_tile_stairs", "oxidized_cut_copper_stairs", "spruce_stairs")
    slabs = ("smooth_stone_slab", "deepslate_tile_slab", "waxed_oxidized_cut_copper_slab", "oak_slab")
    masonry = ("sandstone", "chiseled_sandstone", "chiseled_deepslate", "polished_tuff")
    colors = ("oxidized_copper", "waxed_oxidized_copper", "red_terracotta", "cyan_concrete")
    cells = {}
    for group in range(4):
        species = ("oak", "spruce", "birch", "dark_oak")[group]
        facing = ("south", "west", "east", "north")[group]
        half = ("bottom", "top")[group % 2]
        rows = (tuple(f"{species}_log[axis={axis}]" for axis in "xyz"),
                (stairs[group] + f"[facing={facing},half={half},shape=straight,waterlogged=false]",
                 slabs[group] + f"[type={half},waterlogged=false]", masonry[group]),
                (colors[group], ("stone", "smooth_stone", "tuff", "deepslate[axis=y]")[group],
                 species + "_planks"))
        for level, row in enumerate(rows):
            for col, state in enumerate(row):
                if family == "display-rack":
                    pos = (group * 4 + col, 2 * level, 0)
                else:
                    pos = (group * 3 + col, group + 2 * level, (group % 2) * 2 + level)
                cells[pos] = state
    return cells


def stage(root, jar):
    with ZipFile(jar) as archive:
        version = json.loads(archive.read("version.json"))
    if version["id"] != VERSION:
        raise ValueError(f"Expected {VERSION}")
    root.mkdir(parents=True, exist_ok=False)
    world = root / "fixture/saves/Palette Lab"
    create_world(world, version, {"minecraft:random_tick_speed": 0}, DATASET, floor=None)
    (world / "datapacks").mkdir()
    blocks, views = [], []
    with ZipFile(world / "datapacks" / PACK, "w", ZIP_DEFLATED) as pack:
        fmt = [version["pack_version"][k] for k in ("data_major", "data_minor")]
        member(pack, "pack.mcmeta", json.dumps(dict(pack=dict(description=DATASET, min_format=fmt, max_format=fmt))))
        for page, (family, split) in enumerate(LAYOUTS, 1):
            cells = {(384 * page + x, 145 + y, 16 + z): s for (x, y, z), s in scene(family).items()}
            commands = []
            for (x, y, z), state in sorted(cells.items()):
                commands.append(f"setblock {x} {y} {z} minecraft:{state} strict")
                blocks.append(dict(page=page, x=x, y=y, z=z, block_id=state.partition("[")[0], expected=state))
            member(pack, f"data/palette_lab/function/page_{page}.mcfunction", "\n".join(commands) + "\n")
            az, el = ((-28, 14), (35, 22))[page - 1]
            pose = camera(cells, az, el)
            coords = np.array(list(cells))
            for light, ticks in LIGHTS:
                views.append(dict(**pose, id=f"{family}-{light}", parent_id=f"{family}-noon",
                                  layout=family, family=family, split=split, page=page, number=page,
                                  dimensions=(np.ptp(coords, axis=0) + 1).tolist(), origin_world=coords.min(0).tolist(),
                                  size="pilot", palette="mixed-four", angle="oblique", angle_deg=az, elevation_deg=el,
                                  lighting=light, clock_ticks=ticks, condition="decorative", cloudless=True,
                                  capture_lighting_mode="resync"))
    write(root / "views.json", views)
    write(root / "layout.json", dict(version=VERSION, client_sha256=digest(jar), blocks=blocks))


def verify(root, jar):
    finalize(root, jar, dataset=DATASET, decorative_kinds=("stairs", "slab"))
    frames = []
    for view in read(root / "views.json"):
        path = root / "frames" / view["id"]
        info, pose, labels = [read(path / name) for name in ("frame.json", "camera.json", "labels.json")]
        raw_names = {"rgb.png": view["id"] + ".png", "camera.json": view["id"] + ".json",
                     "world-readback.json": view["id"] + "-blocks.json"}
        if (info["dataset"] != DATASET or any(digest(root / "captures" / raw) != info["files"][final]
                                             for final, raw in raw_names.items())):
            raise ValueError(f"Finalized frame differs from its native capture: {view['id']}")
        azimuth_error = (pose["yaw_pitch_deg"][0] - (180 - view["angle_deg"]) + 180) % 360 - 180
        if (pose.get("client_skylight_checked_cells") != info["framing"]["occupied_cells"]
                or not np.allclose(pose["eye_world"], [view["x"], view["feetY"] + 1.62, view["z"]], rtol=0, atol=.03)
                or abs(azimuth_error) > .05 or abs(pose["yaw_pitch_deg"][1] - view["elevation_deg"]) > .05
                or abs(pose["vertical_fov_deg"] - 55) > .1 or info["capture_lighting_mode"] != "resync"):
            raise ValueError(f"Camera or client skylight drift in {view['id']}")
        if view["lighting"] != "noon":
            parent = root / "frames" / view["parent_id"]
            with np.load(path / "labels.npz", allow_pickle=False) as raster, np.load(parent / "labels.npz", allow_pickle=False) as noon_raster:
                if (not np.array_equal(raster["face_id"], noon_raster["face_id"])
                        or not np.array_equal(raster["depth_z"], noon_raster["depth_z"], equal_nan=True)):
                    raise ValueError(f"Changed geometry or camera across lighting pair: {view['id']}")
                foreground = raster["face_id"] > 0
            with Image.open(path / "rgb.png") as native, Image.open(root / "frames" / view["parent_id"] / "rgb.png") as noon:
                delta = np.abs(np.asarray(native.convert("RGB"), dtype=float)[foreground]
                               - np.asarray(noon.convert("RGB"), dtype=float)[foreground]).mean()
            if delta < 1.0:
                raise ValueError(f"Insufficient visible illumination change in {view['id']}: {delta}")
        else:
            delta = 0.
        frames.append(dict(mean_abs_rgb_change_from_noon=float(delta), id=view["id"], split=view["split"], frame_sha256=digest(path / "frame.json"),
                           visible_states=Counter(b["state"] for b in labels["blocks"])))
    write(root / "state-pilot.json", dict(dataset=DATASET, version=VERSION, client_sha256=digest(jar),
                                          layout_sha256=digest(root / "layout.json"), views_sha256=digest(root / "views.json"),
                                          pack_sha256=digest(root / "fixture/saves/Palette Lab/datapacks" / PACK), frames=frames))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("stage", "labels"))
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--jar", type=Path)
    args = parser.parse_args()
    (stage if args.action == "stage" else verify)(args.out, args.jar or discover(VERSION))


if __name__ == "__main__":
    main()

