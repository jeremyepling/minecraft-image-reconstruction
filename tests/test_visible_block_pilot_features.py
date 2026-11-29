import unittest

import numpy as np

from training.visible_block_pilot_features import CHIP, prepare_wall


class NativePilotFeaturesTest(unittest.TestCase):
    def setUp(self):
        y, x = np.indices((80, 128))
        # A one-pixel alternating mortar line would be blurred by half-pixel sampling.
        self.rgb = np.dstack((255 * (x % 2), 255 * (y % 2), x)).astype(np.uint8)

    def test_native_chips_copy_exact_pixels_and_preserve_grid_transform(self):
        mask = np.zeros((80, 128), bool)
        mask[19:65, 37:105] = True
        wall = prepare_wall(self.rgb, mask)
        np.testing.assert_array_equal(wall.lo, (37, 19))
        np.testing.assert_array_equal(wall.span, (68, 46))
        self.assertEqual(wall.image.shape, (64, 64, 11))
        for i, (x, y) in enumerate(wall.native_origins):
            col, row = (i % 2) * CHIP, (i // 2) * CHIP
            expected = self.rgb[y:y + CHIP, x:x + CHIP]
            np.testing.assert_array_equal(wall.image[row:row + CHIP, col:col + CHIP, 8:], expected)
        native_grid = np.array([[37.5, 19.5], [68.25, 55.5], [104.5, 64.5]])
        normalized = (native_grid - wall.lo) / wall.span
        np.testing.assert_allclose(wall.lo + normalized * wall.span, native_grid)

    def test_padding_repeats_only_edge_texels(self):
        mask = np.zeros((80, 128), bool)
        mask[:30, :18] = True
        wall = prepare_wall(self.rgb, mask)
        x, y = wall.native_origins[0]
        self.assertLess(min(x, y), 0)
        xs = np.maximum(0, x + np.arange(CHIP))
        ys = np.maximum(0, y + np.arange(CHIP))
        np.testing.assert_array_equal(wall.image[:CHIP, :CHIP, 8:], self.rgb[ys[:, None], xs[None, :]])
