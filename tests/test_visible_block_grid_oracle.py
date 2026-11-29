"""Exact grids use witnessed faces and the atlas's upright rectangle convention."""
import unittest

import numpy as np

try:
    from training.visible_block_grid_oracle import exact_mapping
except ModuleNotFoundError as error:
    if error.name not in ("cv2","onnxruntime"):
        raise
    raise unittest.SkipTest(str(error)) from error

from engine.geometry import UNIT, project


class OracleTest(unittest.TestCase):
    def test_mirrored_plane_has_u_right_v_up_and_excludes_unseen_gap(self):
        owners=np.zeros((40,80),np.int32)
        faces={}
        blocks={}
        for index,x in enumerate([0,2],1):
            xyz=np.column_stack((UNIT[:,0]+x,UNIT[:,1],np.ones(4)))
            px=np.column_stack((70-20*xyz[:,0],30-20*xyz[:,1]))
            x0=int(px[:,0].min())
            owners[10:30,x0:x0+20]=index
            faces[index]=dict(id=index,block=index,normal_world=[0,0,1],direction="south",
                xyz_world=[x,0,0],corners_world=xyz.tolist(),corners_px=px.tolist())
            blocks[index]=dict(block_id="minecraft:bricks")
        proposal,proof=exact_mapping(owners>0,owners,faces,blocks)
        self.assertEqual([proposal["width"],proposal["height"]],[3,1])
        self.assertEqual(proposal["uv_cells"],[[0,0],[2,0]])
        self.assertEqual(proof["faces"][0]["face_id"],2)
        # The common sampler passes cell vertices [3,2,1,0] to verify_sprite.
        texture_order=project(np.asarray(proposal["H"]),UNIT)[[3,2,1,0]]
        np.testing.assert_allclose(texture_order,[[10,10],[30,10],[30,30],[10,30]],atol=1e-7)
        self.assertNotIn("block",proposal)
