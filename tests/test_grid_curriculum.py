import unittest
from collections import Counter
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

import numpy as np

from calibration.world import PACK
from training.grid_curriculum import FAMILIES, PALETTES, VERSION, four_face_junctions, geometry, scenes, stage


class GridCurriculumTest(unittest.TestCase):
    def test_full_matrix_and_isolated_smaller_selectors(self):
        full = list(scenes("full"))
        self.assertEqual(len(full), 36)
        self.assertEqual(len({page for page, _, _ in full}), 36)
        self.assertEqual(Counter(family for _, family, _ in full), {key: 6 for key in FAMILIES})
        self.assertEqual(Counter(palette for _, _, palette in full), {key: 6 for key in PALETTES})
        self.assertLess(set(scenes("smoke")), set(scenes("pilot")))
        self.assertLess(set(scenes("pilot")), set(full))
        self.assertEqual(len(list(scenes("pilot"))), 6)
        self.assertEqual(len(list(scenes("smoke"))), 2)
        self.assertEqual(len(geometry("standing-wall")), 15 * 7)
        self.assertNotIn((5, 4, 2), geometry("inset-panel"))
        self.assertIn((5, 4, 0), geometry("inset-panel"))
        self.assertNotIn((5, 4, 0), geometry("split-portal"))

    def test_corner_requires_same_plane_clear_sightlines_and_four_first_hits(self):
        # Only four visible face IDs meet at (3, 3). Each change removes one witness.
        faces = [dict(id=i, direction="up", corners_world=[[0, 1, 0]], corners_px=[[3., 3.]],
                      corner_visible=[True]) for i in range(1, 5)]
        owners = np.repeat(np.repeat([[1, 2], [3, 4]], 3, axis=0), 3, axis=1)
        result = four_face_junctions(dict(faces=faces), owners)
        self.assertEqual([j["face_ids"] for j in result], [[1, 2, 3, 4]])
        self.assertFalse(four_face_junctions(dict(faces=faces), np.where(owners == 4, 99, owners)))
        faces[-1]["direction"] = "east"
        self.assertFalse(four_face_junctions(dict(faces=faces), owners))
        faces[-1].update(direction="up", corner_visible=[False])
        self.assertFalse(four_face_junctions(dict(faces=faces), owners))

    def test_staging_has_deterministic_commands_and_two_block_material_patches(self):
        with TemporaryDirectory() as temp:
            path = Path(temp)
            jar = path / "test.jar"
            with ZipFile(jar, "w") as archive:
                archive.writestr("version.json", json.dumps(dict(id=VERSION, world_version=1,
                                 pack_version=dict(data_major=1, data_minor=0))))
            first, second = path / "first", path / "second"
            stage(first, jar, "full")
            stage(second, jar, "full")
            pack_path = Path("fixture/saves/Palette Lab/datapacks") / PACK
            for item in ("layout.json", "views.json", pack_path):
                self.assertEqual((first / item).read_bytes(), (second / item).read_bytes())
            views = json.loads((first / "views.json").read_bytes())
            self.assertEqual(len({v["id"] for v in views}), 144)
            view = next(v for v in views if v["family"] == "paved-deck" and v["palette"] == "mortar")
            self.assertEqual(view["material_pattern"], "two-by-two")
            ox, oy, oz = view["origin_world"]
            with ZipFile(first / pack_path) as archive:
                commands = archive.read(f'data/palette_lab/function/page_{view["page"]}.mcfunction').decode().splitlines()
            for x, z, state in [(0, 0, "bricks"), (1, 1, "bricks"), (2, 0, "deepslate_bricks"),
                                (0, 2, "deepslate_bricks"), (2, 2, "dark_oak_log[axis=z]")]:
                self.assertIn(f"setblock {ox+x} {oy} {oz+z} minecraft:{state} strict", commands)
