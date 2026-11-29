import unittest
from unittest.mock import patch

import numpy as np

from engine import floating_atlas_material as materials


class ProjectedAtlasMaterialTest(unittest.TestCase):
    def test_uses_native_sample_weights_for_a_screen_aligned_texture(self):
        h = np.diag([16., 16., 1.])
        points = np.array([[.5/16, .5/16], [1.5/16, 2.5/16]])
        pixels, weights, visible = materials._projected_samples(h, points)
        self.assertEqual(pixels[:, 0].tolist(), [[0, 0], [1, 2]])
        self.assertEqual(weights.tolist(), [[1., 0., 0., 0.], [1., 0., 0., 0.]])
        self.assertTrue(visible.all())

    def test_only_exported_wall_coordinates_with_source_support_are_relabelled(self):
        chart = dict(id='wall', normal_axis=3, axes=[1, 2], export_uv=[[0, 0]],
                     H=[[16., 0., 0.], [0., 16., 0.], [0., 0., 1.]],
                     cells=[dict(u=0, v=0), dict(u=1, v=0)])
        rgb = np.zeros((32, 32, 3), dtype=np.uint8)
        main = dict(origins={'wall': [0, 0, 0]}, assigned=set(), blocks={(0, 0, -1): 'stone'})
        planes = [dict(id='wall', support=True)]
        with patch.object(materials, 'native_mask', return_value=np.ones((32, 32), dtype=bool)), \
             patch.object(materials, '_catalog', return_value=None), \
             patch.object(materials, '_agreement', return_value='minecraft:bricks'):
            result = materials.reassign([chart], main, rgb, planes)
        self.assertEqual(result, dict(eligible=1, changed=1,
                                      assignments=[[0, 0, -1, 'minecraft:stone', 'minecraft:bricks']]))
        self.assertEqual(main['blocks'], {(0, 0, -1): 'minecraft:bricks'})
        self.assertEqual(main['origins'], {'wall': [0, 0, 0]})
        self.assertEqual(main['assigned'], set())
