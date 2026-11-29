import unittest

import numpy as np

from benchmark.floating_appearance_join import attach, fit
from engine.surface_model import intrinsic


class AnchoredJoinTest(unittest.TestCase):
    size = (800, 600)

    def chart(self, name, x, depth=24.):
        k = intrinsic(self.size, self.size[1] / (2 * np.tan(np.deg2rad(35))))
        h = k @ np.array([[1., 0., x], [0., -1., 0.], [0., 0., depth]])
        return dict(id=name, H=h.tolist(), axes=[1, 2], normal_axis=3, method='independent-texture-fold',
                    cells=[dict(u=u, v=v, confidence=.8, fallback=False, mask_coverage=1., block_id='stone')
                           for u in range(4) for v in range(4)])

    def test_origin_translation_keeps_anchor_and_only_adds_measured_cells(self):
        anchor, donor = self.chart('a', 0), self.chart('b', 5)
        blocks = {(u+10,v-2,2):'bricks' for u in range(4) for v in range(4)}
        main = dict(origins={'a':[10,-2,3]}, blocks=dict(blocks), assigned=set(blocks))
        joins = []
        result = attach([anchor, donor], main, joins, self.size, {})
        self.assertTrue(result[0]['accepted'])
        self.assertEqual(main['origins']['b'], [15,-2,3])
        self.assertEqual(len(main['blocks']), 32)
        self.assertTrue(all(main['blocks'][p] == value for p,value in blocks.items()))
        self.assertEqual(joins[0]['shift'], [5,0,0])

    def test_one_block_depth_difference_is_not_flattened(self):
        anchor, donor = self.chart('a', 0), self.chart('b', 4, depth=25)
        self.assertNotEqual(fit(anchor,donor,self.size)['reason'], 'verified')

    def test_explicit_split_collision_and_ambiguous_choices_preserve_component(self):
        anchor, donor = self.chart('a-wall-0', 0), self.chart('a-wall-1', 5)
        main = dict(origins={anchor['id']:[0,0,0]}, blocks={(5,0,-1):'bricks'}, assigned=set())
        self.assertEqual(attach([anchor,donor],main,[],self.size,{})[0]['reason'],'explicit surface split')
        donor['id'] = 'b'
        self.assertEqual(attach([anchor,donor],main,[],self.size,{})[0]['reason'],'empty or occupied target')
        main['blocks'] = {}
        attach([anchor,donor,self.chart('c',10)],main,[],self.size,{})
        self.assertEqual(list(main['origins']),[anchor['id']])
