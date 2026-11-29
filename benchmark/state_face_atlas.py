"""Canonical, oriented vanilla model faces for the state-aware atlas experiment.

Each face records the physical quad and its sprite UV at each vertex. Weighted
blockstate alternatives stay separate: one block chooses a single model variant.
"""
from collections import defaultdict
from dataclasses import dataclass
from itertools import product

import numpy as np

from engine.atlas import resource_id
from training.decorative_labels import NORMALS, VanillaModels, matches, model_face, model_rotation


def uv_frame(points, side):
    """Vanilla unrotated texture coordinates, in block units (U right, V down)."""
    x, y, z = np.asarray(points).T
    return np.stack(dict(down=(x, 1-z), up=(x, z), north=(1-x, 1-y),
                         south=(x, 1-y), west=(z, 1-y), east=(1-z, 1-y))[side], axis=-1)


def state_name(block, props):
    values = ",".join(f"{k}={v}" for k, v in sorted(props.items()))
    return resource_id(block) + (f"[{values}]" if values else "")


def sprite_id(face, mapping):
    value, seen = face["texture"], set()
    while isinstance(value, str) and value.startswith("#") and value not in seen:
        seen.add(value)
        value = mapping.get(value[1:])
        if isinstance(value, dict):
            value = value.get("sprite")
    if not isinstance(value, str) or value.startswith("#"):
        raise ValueError(f"Unresolved sprite {face}")
    return resource_id(value)


def face_map(low, high, local, face, variant):
    rotation = model_rotation(variant)
    corners = model_face(low, high, NORMALS[local])
    world = (corners - .5) @ rotation.T + .5
    normal = rotation @ NORMALS[local]
    side = next(k for k, n in NORMALS.items() if np.array_equal(n, normal))
    local_uv = uv_frame(corners, local)
    quad_uv = (local_uv - local_uv.min(0)) / np.ptp(local_uv, axis=0)
    for _ in range(face.get("rotation", 0) // 90):
        quad_uv = np.stack([quad_uv[:, 1], 1 - quad_uv[:, 0]], axis=1)
    rect = np.asarray(face.get("uv", [*local_uv.min(0)*16, *local_uv.max(0)*16]), dtype=float) / 16
    uv = rect[:2] + quad_uv * (rect[2:] - rect[:2])
    if variant.get("uvlock"):
        # The blockstate counter-rotation locks sprite axes and the rectangle's
        # origin to the physical plane, including off-center partial rectangles.
        local_basis = np.vstack([local_uv[1] - local_uv[0], local_uv[3] - local_uv[0]])
        world_uv = uv_frame(world, side)
        world_basis = np.vstack([world_uv[1] - world_uv[0], world_uv[3] - world_uv[0]])
        uv = (uv - .5) @ np.linalg.solve(local_basis, world_basis) + .5
    return side, world, uv


@dataclass(frozen=True)
class Face:
    sprite: str
    corners: tuple
    uv: tuple


def plane_key(side, corners):
    return side, tuple(np.min(corners, axis=0)), tuple(np.max(corners, axis=0))


class StateAtlas:
    def __init__(self, archive):
        self.models = VanillaModels(archive)
        self.variants = {}
        self.by_plane = defaultdict(lambda: defaultdict(set))

    def add(self, block, props):
        name = state_name(block, props)
        if name in self.variants:
            return
        if props.get("waterlogged") == "true":
            raise ValueError("Waterlogged appearance is outside this atlas.")
        variants = self.models.document("blockstates", block)["variants"]
        specs = [spec for key, spec in variants.items()
                 if not key or matches(dict(term.split("=") for term in key.split(",")), props)]
        if len(specs) != 1:
            raise ValueError(f"Expected one matching variant set for {name}")
        variants = specs[0] if isinstance(specs[0], list) else [specs[0]]
        self.variants[name] = len(variants)
        for i, spec in enumerate(variants):
            mapping, elements = self.models.model(spec["model"])
            for element in elements:
                if element.get("rotation", {}).get("angle", 0):
                    raise ValueError("Element rotation needs a separate projected plane")
                low, high = np.array([element["from"], element["to"]]) / 16
                for local, data in element["faces"].items():
                    if data.get("tintindex", -1) != -1:
                        raise ValueError("Tinted material is outside this atlas")
                    self.models.verify_opaque(data["texture"], mapping)
                    side, world, uv = face_map(low, high, local, data, spec)
                    descriptor = Face(sprite_id(data, mapping), tuple(map(tuple, world)), tuple(map(tuple, uv)))
                    self.by_plane[plane_key(side, world)][descriptor].add((name, i))


def physical_states():
    # Public programmatic vocabulary, fixed before scoring. Directional log families,
    # unconstrained slab halves and all four straight stair facings compete in every query.
    from training.front_layouts import PALETTES
    plain = set().union(*PALETTES) | set(("sandstone", "red_sandstone", "chiseled_deepslate",
            "polished_deepslate", "deepslate_bricks", "smooth_stone", "stone", "tuff",
            "copper_block", "weathered_copper", "weathered_cut_copper", "oxidized_copper",
            "waxed_oxidized_copper", "cyan_concrete", "red_terracotta", "bricks"))
    woods = ("oak", "spruce", "birch", "dark_oak", "mangrove", "jungle", "acacia", "cherry", "pale_oak")
    plain.update(w + "_planks" for w in woods)
    for name in sorted(plain):
        yield name, {}
    for name, axis in product(("deepslate", *(w + "_log" for w in woods)), "xyz"):
        yield name, dict(axis=axis)
    prefixes = ("brick", "stone_brick", "deepslate_tile", "oxidized_cut_copper",
                "waxed_oxidized_cut_copper", "sandstone", *woods)
    for prefix, half in product((*prefixes, "smooth_stone"), ("bottom", "top")):
        yield prefix + "_slab", dict(type=half, waterlogged="false")
    for prefix, facing, half in product(prefixes, ("east", "north", "south", "west"), ("bottom", "top")):
        yield prefix + "_stairs", dict(facing=facing, half=half, shape="straight", waterlogged="false")



def main():
    from argparse import ArgumentParser
    from pathlib import Path
    from zipfile import ZipFile
    from benchmark.expanded_baseline import save
    from engine.atlas import digest, discover
    from engine.floating_atlas_material import _catalog

    parser = ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    jar = discover("26.3")
    provenance = _catalog()[0].provenance
    if digest(jar) != provenance["client_sha256"]:
        raise ValueError("Models and canonical texture pixels use different clients")
    with ZipFile(jar) as archive:
        catalog = StateAtlas(archive)
        for block, props in physical_states():
            catalog.add(block, props)
    planes = []
    for (side, low, high), descriptors in sorted(catalog.by_plane.items()):
        faces = [dict(sprite=f.sprite, corners=f.corners, uv=f.uv, state_variants=sorted(v))
                 for f, v in sorted(descriptors.items(), key=lambda item: (item[0].sprite, item[0].corners, item[0].uv))]
        planes.append(dict(direction=side, low=low, high=high, faces=faces))
    save(args.out, dict(schema="canonical-vanilla-state-faces/v1", units="block and UV coordinates in [0,1]",
                        atlas=provenance, states=catalog.variants, planes=planes))


if __name__ == "__main__":
    main()
