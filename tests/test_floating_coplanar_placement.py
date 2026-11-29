import unittest

import numpy as np

from engine.floating_coplanar_placement import attach
from engine.surface_model import intrinsic


class MetricCoplanarPlacementTest(unittest.TestCase):
    size = (800, 600)

    def chart(self, label, offset, depth=24.):
        camera = intrinsic(self.size, self.size[1] / (2 * np.tan(np.deg2rad(35))))
        h = camera @ np.array([[1., 0., offset], [0., -1., 0.], [0., 0., depth]])
        cells = [dict(u=u, v=v, block_id='stone', mask_coverage=1., confidence=.80)
                 for u in range(4) for v in range(4)]
        return dict(id=label, H=h.tolist(), axes=[1, 2], normal_axis=3,
                    method='independent-texture-fold', cells=cells)

    def component(self):
        blocks = {(u, v, -1): 'bricks' for u in range(4) for v in range(4)}
        return dict(origins={'anchor': [0, 0, 0]}, blocks=blocks, assigned=set(blocks))

    def test_places_a_disjoint_observed_grid_on_the_incumbent_plane(self):
        anchor, donor = self.chart('anchor', 0), self.chart('donor', 5)
        main = self.component()
        earlier = dict(main['blocks'])
        checks = attach([anchor, donor], main, [], self.size)
        self.assertTrue(checks[0]['accepted'])
        self.assertEqual(main['origins'], {'anchor': [0, 0, 0], 'donor': [5, 0, 0]})
        self.assertEqual(len(main['blocks']), 32)
        self.assertTrue(all(main['blocks'][pos] == block for pos, block in earlier.items()))
        self.assertTrue(all(pos[0] != 4 for pos in main['blocks']))

    def test_same_facing_different_depth_abstains(self):
        main = self.component()
        checks = attach([self.chart('anchor', 0), self.chart('donor', 5, depth=25.)],
                        main, [], self.size)
        self.assertEqual(checks[0]['reason'], 'nonzero normal offset')
        self.assertEqual(main, self.component())

    def test_multiple_donors_cannot_outweigh_the_existing_component(self):
        main = self.component()
        charts = [self.chart(name, offset) for name, offset in
                  [('anchor', 0), ('donor-a', 5), ('donor-b', 10)]]
        checks = attach(charts, main, [], self.size)
        self.assertEqual([check['donor_blocks'] for check in checks], [32, 32])
        self.assertEqual(main, self.component())
