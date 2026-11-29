"""Visible-only contract for the optional local CUDA reader."""
import unittest

import numpy as np

try:
    from training.visible_block_reader import decode
    from training.visible_block_reader_data import SIZE, targets, tensor_inputs
except ModuleNotFoundError as error:
    if error.name not in ("cv2", "torch"):
        raise
    raise unittest.SkipTest(f"Optional reader dependency {error.name} unavailable") from error

from engine.geometry import UNIT


class VisibleReaderTest(unittest.TestCase):
    def test_decoder_leaves_hole_unknown_and_can_abstain(self):
        rgb = np.full((96, 144, 3), 240, np.uint8)
        mask = np.zeros(rgb.shape[:2], bool)
        mask[18:78, 21:121] = True
        mask[38:58, 61:81] = False
        image, lo, span = tensor_inputs(rgb, mask)
        self.assertEqual(image.shape, (64, 64, 11))
        args = (mask, lo, span, np.log([5, 3]), UNIT, np.ones((SIZE, SIZE)))
        proposal = decode(*args, .9, .5)
        self.assertEqual((proposal["width"], proposal["height"]), (5, 3))
        self.assertEqual(len(proposal["uv_cells"]), 14)
        self.assertNotIn([2, 1], proposal["uv_cells"])
        self.assertIsNone(decode(*args, .4, .5))

    def test_supervision_counts_only_faces_observed_in_source_mask(self):
        # The third coplanar block is photographed elsewhere, outside this source mask.
        owner = np.zeros((32, 96), np.int32)
        mask = np.zeros_like(owner, bool)
        faces = {}
        for i in range(3):
            owner[:, 32*i:32*i+32] = i+1
            xyz = np.column_stack((UNIT[:, 0]+i, UNIT[:, 1], np.ones(4)))
            faces[i+1] = dict(xyz_world=[i, 0, 0], corners_world=xyz, corners_px=(UNIT+[i, 0])*32)
        owner[8:16, 8:16] = 0
        mask[:, :64] = True
        lo, span = np.array([0, 0]), np.array([64, 32])
        groups = {i+1: (2, "south", 1) for i in range(3)}
        dims, corners, support, valid = targets(mask, lo, span, (owner, faces, groups))
        np.testing.assert_equal(dims, [2, 1])
        np.testing.assert_allclose(corners, UNIT, atol=1e-5)
        self.assertEqual(valid, 1.)
        self.assertLess(support[20, 10], 0)
        self.assertGreater(support[42, 42], .99)


if __name__ == "__main__":
    unittest.main()
