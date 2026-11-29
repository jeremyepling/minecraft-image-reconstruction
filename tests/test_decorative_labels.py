import unittest
from zipfile import ZipFile

import numpy as np

from calibration.world import GROUND
from engine.atlas import discover
from training.decorative_labels import VanillaModels, externally_facing, face_uv, visible_labels


def row(block_id, properties=""):
    return {"block_id": block_id, "state": f"Block{{minecraft:{block_id}}}{properties}"}


class DecorativeLabelsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        try:
            cls.jar = discover("26.3")
        except FileNotFoundError as error:
            raise unittest.SkipTest(str(error)) from error

    def test_foreground_fence_can_partially_occlude_a_visible_full_cube(self):
        y = GROUND + 1
        pose = {
            "id": "foreground-fence",
            "eye_world": [0.5, y + 0.5, 5.0],
            "image_size": [128, 128],
            "view_rotation_projection": [
                2, 0, 0, 0,  0, 2, 0, 0,  0, 0, -1, -1,  0, 0, 0, 0,
            ],
        }
        states = {
            (0, y, 1): row("spruce_fence", "[east=false,north=false,south=false,waterlogged=false,west=false]"),
            (0, y, 0): row("stone_bricks"),
            (0, y, -1): row("polished_andesite"),
        }
        metadata, ids, depth = visible_labels(pose, states, (0, y, -1), jar=self.jar)
        face_to_state = [""] + [metadata["blocks"][face["block"] - 1]["geometry_kind"]
                                for face in metadata["faces"]]
        self.assertEqual("fence", face_to_state[ids[64, 64]])
        self.assertEqual("full_cube", face_to_state[ids[64, 52]])
        self.assertLess(depth[64, 64], depth[64, 52])
        self.assertTrue(np.array_equal(np.isnan(depth), ids == 0))
        self.assertEqual({"full_cube": 1, "fence": 1}, metadata["block_kinds"])
        self.assertEqual(1, metadata["overlapping_visible_full_blocks"])
        self.assertGreater(metadata["occluded_overlap_pixels"], 0)

    def test_coplanar_camera_roundoff_omits_zero_area_face(self):
        with ZipFile(self.jar) as archive:
            model = VanillaModels(archive).resolve(row("bricks"))
        geometry = {(0, GROUND + 1, 0): model}
        eye = np.array([0.5, GROUND + 2 + 1e-12, 4.0])
        facing = [quad.direction for _, quad, _ in externally_facing(geometry, eye)]
        self.assertEqual(["south"], facing)

    def test_rotation_and_opacity_follow_vanilla_assets(self):
        with ZipFile(self.jar) as archive:
            models = VanillaModels(archive)
            north = models.resolve(row("spruce_trapdoor", "[facing=north,half=bottom,open=true]"))
            south = models.resolve(row("spruce_trapdoor", "[facing=south,half=top,open=true]"))
            south_bottom = models.resolve(row("spruce_trapdoor", "[facing=south,half=bottom,open=true]"))
            wall = models.resolve(row("stone_brick_wall", "[east=low,north=none,south=none,up=false,west=none]"))
            with self.assertRaisesRegex(ValueError, "non-opaque texture"):
                models.resolve(row("oak_trapdoor", "[facing=north,half=bottom,open=true]"))

        self.assertEqual((13 / 16, 1), self.extents(north, 2))
        self.assertEqual((0, 3 / 16), self.extents(south, 2))
        self.assertEqual((0, 3 / 16), self.extents(south_bottom, 2))
        self.assertEqual((0.5, 1), self.extents(wall, 0))

    def test_cutout_texture_holes_show_the_far_surface(self):
        y = GROUND + 1
        pose = dict(id="windowed-hatch", eye_world=[0.5, y + .5, 5.0], image_size=[128, 128],
                    view_rotation_projection=[2, 0, 0, 0, 0, 2, 0, 0, 0, 0, -1, -1, 0, 0, 0, 0])
        foreground = row("oak_trapdoor", "[facing=north,half=bottom,open=true]")
        backing = {(0, y, 0): row("stone_bricks")}
        metadata, ids, depth = visible_labels(pose, {**backing, (0, y, 1): foreground},
                                              (0, y, 0), jar=self.jar, cutouts=True)
        self.assertEqual({"full_cube": 1, "trapdoor": 1}, metadata["block_kinds"])
        self.assertIn("cutout_sampling", metadata)
        kinds = np.asarray(["background"] + [metadata["blocks"][face["block"] - 1]["geometry_kind"]
                                            for face in metadata["faces"]])[ids]
        self.assertTrue(np.any(kinds[50:78, 50:78] == "trapdoor"))
        holes = kinds[50:78, 50:78] == "full_cube"
        self.assertTrue(np.any(holes))
        self.assertTrue(np.allclose(depth[50:78, 50:78][holes], 4))

    def test_vanilla_face_uv_rotation_and_mirroring(self):
        low, high = np.zeros(3), np.ones(3)
        # The SOUTH face vertex order in Minecraft, independent of the label polygon's winding.
        corners = np.array([[0, 1, 1], [0, 0, 1], [1, 0, 1], [1, 1, 1]])
        np.testing.assert_array_equal(face_uv(corners, low, high, "south", {"uv": [16, 0, 0, 16]}),
                                      [[1, 0], [1, 1], [0, 1], [0, 0]])
        np.testing.assert_array_equal(face_uv(corners, low, high, "south", {"rotation": 90}),
                                      [[0, 1], [1, 1], [1, 0], [0, 0]])

    def test_lightning_rod_labels_the_model_footprint(self):
        with ZipFile(self.jar) as archive:
            models = VanillaModels(archive, cutouts=True)
            upward = models.resolve(row("lightning_rod", "[facing=up,powered=false,waterlogged=false]"))
            sideways = models.resolve(row("lightning_rod", "[facing=east,powered=false,waterlogged=false]"))
        self.assertEqual("lightning_rod", upward.kind)
        self.assertEqual((6 / 16, 10 / 16), self.extents(upward, 0))
        self.assertEqual((0, 1), self.extents(upward, 1))
        self.assertEqual((0, 1), self.extents(sideways, 0))
        self.assertEqual((6 / 16, 10 / 16), self.extents(sideways, 1))

    @staticmethod
    def extents(model, axis):
        values = np.vstack([quad.corners for quad in model.quads])[:, axis]
        return values.min(), values.max()


if __name__ == "__main__":
    unittest.main()
