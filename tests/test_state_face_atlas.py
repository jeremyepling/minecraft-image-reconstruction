import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

import numpy as np

from benchmark.state_atlas_source import read_states, state_pack
from benchmark.state_face_atlas import StateAtlas, face_map, uv_frame
from engine.atlas import discover


class StateFaceAtlasTest(unittest.TestCase):
    def test_uv_lock_translates_rotated_partial_rectangle(self):
        bottom = np.array((0, 0, 0))
        top = np.array((.5, .5, 1))
        side, world, uv = face_map(bottom, top, "south", {"uv": [0, 8, 8, 16]},
                                   {"y": 90, "x": 180, "uvlock": True})
        np.testing.assert_allclose(uv_frame(world, side), uv)

    def test_reversed_uv_rectangle_and_explicit_quarter_turn(self):
        side, world, uv = face_map(np.zeros(3), np.ones(3), "south",
                                   {"uv": [16, 0, 0, 16], "rotation": 90}, {})
        original = uv_frame(world, side)
        np.testing.assert_allclose(uv, np.column_stack((1-original[:, 1], 1-original[:, 0])))

    def test_oriented_ends_and_partial_bounds(self):
        with ZipFile(discover("26.3")) as jar:
            atlas = StateAtlas(jar)
            for axis in "xyz":
                atlas.add("oak_log", {"axis": axis})
            atlas.add("sandstone", {})
            for block in ("oxidized_copper", "waxed_oxidized_copper"):
                atlas.add(block, {})
            atlas.add("stone_brick_stairs", dict(facing="east", half="bottom", shape="straight", waterlogged="false"))
        end_states = {}
        alias = []
        for (side, low, high), faces in atlas.by_plane.items():
            for face, models in faces.items():
                states = {k for k, _ in models}
                if face.sprite.endswith("/oak_log_top"):
                    end_states[side] = states
                if face.sprite.endswith("/oxidized_copper"):
                    alias.append(states)
        for axis, pair in zip("xyz", (("west", "east"), ("down", "up"), ("north", "south"))):
            for side in pair:
                self.assertEqual({f"minecraft:oak_log[axis={axis}]"}, end_states[side])
        self.assertEqual(6, len(alias))
        self.assertTrue(all(s == {"minecraft:oxidized_copper", "minecraft:waxed_oxidized_copper"} for s in alias))
        self.assertTrue(any(np.any(np.asarray(high)-low == .5) for _, low, high in atlas.by_plane))

    def test_sparse_state_roundtrip_preserves_same_id_multiple_axes_and_tile_offsets(self):
        states = {(-45, 7, -2): "minecraft:oak_log[axis=x]", (-44, 7, -2): "minecraft:oak_log[axis=z]",
                  (17, 9, 1): "minecraft:brick_slab[type=top,waterlogged=false]",
                  (17, 11, 1): "minecraft:sandstone"}
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "state.zip"
            state_pack(path, states)
            self.assertEqual(states, read_states(path))


if __name__ == "__main__":
    unittest.main()

