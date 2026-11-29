"""Keep measured wall layers and retain the incumbent on an empty appearance fit."""

import unittest
from unittest.mock import patch

import numpy as np

from engine import floating_appearance_grid as appearance


class AppearanceGridTests(unittest.TestCase):
    def test_explicit_depth_children_keep_their_separate_grids(self):
        packet = {'charts': [{'id': 'wall~p0'}, {'id': 'wall~p1'}]}
        planes = [{'id': 'wall', 'normal_camera': [0, 0, 1], 'support_area': 5000, 'support': {'size': [80, 80]}}]
        with patch.object(appearance, 'select_grid') as select:
            proposals, evidence = appearance.propose_grids(packet, planes, np.zeros((80, 80, 3)),
                                                            np.zeros((80, 80), dtype=bool))
        self.assertEqual((proposals, evidence), ({}, {}))
        select.assert_not_called()

    def test_replacement_requires_observed_appearance_support(self):
        incumbent = {'id': 'wall', 'cells': [{'u': 0, 'v': 0}]}
        proposed = {'id': 'wall', 'cells': [{'u': 1, 'v': 1}, {'u': 1, 'v': 2}]}
        packet = {'source_sha256': 'source', 'charts': [incumbent]}
        evidence = {'wall': {'method': 'independent-texture-fold'}}
        with patch.object(appearance, 'empirical_cells', return_value=set()):
            fitted, trace = appearance.apply_appearance(packet, {'wall': proposed}, evidence, None)
        self.assertEqual(fitted, packet)
        self.assertEqual(trace['wall']['retained'], 0)
        with patch.object(appearance, 'empirical_cells', return_value={(1, 1)}):
            fitted, trace = appearance.apply_appearance(packet, {'wall': proposed}, evidence, None)
        self.assertEqual(fitted['charts'][0]['cells'], [{'u': 1, 'v': 1}])
        self.assertEqual(trace['wall']['offered'], 2)
        self.assertEqual(trace['wall']['retained'], 1)
