"""First-hit pilot supervision and count ranking contracts."""
import unittest

import numpy as np

try:
    import torch
    from training.visible_block_reader_pilot import pair_rank, dimension_candidates
    from training.visible_block_reader_pilot_data import visibility_target, competing_planes, cell_targets
except ModuleNotFoundError as error:
    if error.name not in ("cv2","torch"):
        raise
    raise unittest.SkipTest(str(error)) from error

from engine.geometry import UNIT


class PilotTests(unittest.TestCase):
    def test_openings_and_occluders_inside_wall_quad(self):
        owner=np.ones((64,64),dtype=np.int32)
        depth=np.full(owner.shape,4.,dtype=np.float32)
        mask=np.ones(owner.shape,bool)
        mask[:,16:48]=False
        owner[:,:8]=2
        depth[:,:8]=2  # Same photograph, nearer opaque decoration.
        owner[:,16:32]=0
        depth[:,16:32]=np.nan  # Confirmed clear sky through a face-sized opening.
        owner[:,32:48]=3
        depth[:,32:48]=7  # A farther photographed surface behind the plane.
        face=dict(corners_world=np.column_stack((UNIT,np.full(4,4))),corners_px=UNIT*64)
        truth=owner,{1:face},{1:(2,"south",4)}
        camera=dict(eye_world=[0,0,0],world_to_camera_rotation=np.eye(3).tolist())
        support,c=visibility_target(mask,np.array([0,0]),np.array([64,64]),np.array([4,4]),UNIT,truth,depth,camera)
        np.testing.assert_equal(support[:,:8],-1)
        np.testing.assert_equal(support[:,16:48],0)
        np.testing.assert_equal(support[:,48:],1)
        self.assertEqual(c["nearer_or_ambiguous"],8*64)

    def test_rank_handles_half_block_tie(self):
        midpoint=np.log(2.5)
        pred=torch.tensor([[midpoint,np.log(4)]],dtype=torch.float32)
        rank,ties=pair_rank(pred,torch.tensor([[3.,4.]]))
        self.assertEqual(int(rank),1)
        self.assertEqual(int(ties),2)
        self.assertEqual({tuple(v["dimensions"]) for v in dimension_candidates(pred[0].numpy(),1)},
                         {(2,4),(3,4)})

    def test_tied_visible_extents_remain_alternatives(self):
        owner=np.array([[1,1,2,3],[1,1,2,3]],dtype=int)
        faces={1:dict(xyz_world=[0,0,0]),2:dict(xyz_world=[1,0,1]),3:dict(xyz_world=[1,1,1])}
        groups={1:(2,"south",0),2:(2,"south",1),3:(2,"south",1)}
        rivals=competing_planes(np.ones_like(owner,bool),(owner,faces,groups))
        self.assertEqual({tuple(r["dimensions"]) for r in rivals},{(1,1),(1,2)})

    def test_projected_cells_exclude_unknown_hole(self):
        owner=np.zeros((32,96),np.int32)
        owner[:,:32]=1
        owner[:,64:]=2
        faces={fid:dict(corners_px=(UNIT+[offset,0])*32,visible_pixels=32*32)
               for fid,offset in ((1,0),(2,2))}
        truth=owner,faces,{1:(2,"south",0),2:(2,"south",0)}
        support=np.ones((64,64),np.float32)
        for middle,expected in ((0,[(0,1),(1,0),(2,1)]),(-1,[(0,1),(2,1)])):
            support[:,21:43]=middle
            labels=cell_targets(owner>0,np.array([0,0]),np.array([96,32]),np.array([3,1]),UNIT,truth,support)
            self.assertEqual([(u,visible) for u,v,visible,*_ in labels],expected)
