import unittest

import numpy as np

from benchmark.floating_relaxed_orientation import orient
from benchmark.relative_face_assembly import _walls, axis_vector


def chart(name, count, normal, matrix):
    return dict(id=name, cells=[dict(u=u, v=0, block_id='stone') for u in range(count)],
                normal_camera=normal, H=matrix)


class FloatingOrientationTest(unittest.TestCase):
    def test_compass_normal_survives_ambiguous_uv_on_the_anchor(self):
        normal = [.6, 0., -.8]
        anchor = chart('anchor', 3, normal, [[8, 7, 0], [18, 19, 0], [0, 0, 1]])
        wall = chart('wall', 2, normal, [[18, 0, 0], [0, -17, 0], [0, 0, 1]])
        inputs = [anchor, wall]
        original, hint = _walls(inputs)
        assert [c['id'] for c in original] == ['wall'] and hint is None
        kept, restored, audit = orient(inputs, original, [], 'hint-only')
        assert kept == original and not audit['rescued']
        assert restored == dict(normal_camera=normal, local_normal_axis=3)
        assert orient([anchor], [], [], 'hint-only')[:2] == ([], None)


    def test_near_axis_rescue_tracks_front_face_winding_on_mirrored_grids(self):
        normal = [.99875, 0., -.04998]
        for u in (-18, 18):
            wall = chart('rim', 3, normal, [[u, 0, 0], [0, 18, 0], [0, 0, 1]])
            assert _walls([wall]) == ([], None)
            result, hint, audit = orient([wall], [], [], 'winding-fallback')
            assert hint == dict(normal_camera=normal, local_normal_axis=3)
            assert audit['rescued'] == ['rim']
            a, b = (axis_vector(v) for v in result[0]['axes'])
            parity = np.dot(np.cross(a, b), axis_vector(result[0]['normal_axis']))
            assert np.sign(u) * parity == -1
