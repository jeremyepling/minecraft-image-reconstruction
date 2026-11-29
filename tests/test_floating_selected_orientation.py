import unittest

from benchmark.relative_face_assembly import selected_wall_orientation


class SelectedWallOrientationTest(unittest.TestCase):
    def test_prefers_a_supported_selected_wall_over_a_larger_unselected_chart(self):
        basis = dict(normal_camera=[.5, 0., -.5], normal_axis=3)
        charts = [dict(basis, id='unselected', cells=[{}]*120),
                  dict(basis, id='larger', cells=[{'fallback': True}]*60),
                  dict(basis, id='verified', cells=[{}]*20),
                  dict(basis, id='roof', normal_axis=2, cells=[{}]*90)]
        hint, anchor = selected_wall_orientation(charts, {'larger','verified','roof'})
        self.assertEqual(anchor,'verified')
        self.assertEqual(hint,dict(normal_camera=[.5,0.,-.5],local_normal_axis=3))

    def test_no_selected_wall_leaves_the_hint_unknown(self):
        self.assertEqual(selected_wall_orientation([],{}),(None,None))
