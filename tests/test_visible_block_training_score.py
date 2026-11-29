"""Protect the visible-only handoff between the proposal and placement stages."""

from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import numpy as np

from benchmark import visible_block_training_score as scorer
from benchmark.visible_block_source_pilot import choose_views
from benchmark.visible_block_validation_shortlist import _failure_reasons, reconstruction_rank


class VisibleBlockTrainingScoreTests(unittest.TestCase):
    def setUp(self):
        self.mask = np.ones((8, 8), dtype=bool)
        self.inputs = SimpleNamespace(walls={'wall': {}}, masks={'wall': self.mask},
                                      sky=np.zeros_like(self.mask), rgb=np.zeros((8, 8, 3), dtype=np.uint8))
        self.proposal = {'H': np.eye(3).tolist()}

    def test_visible_cell_request_never_extends_native_sampler(self):
        chart = {'cells': [dict(u=0, v=0), dict(u=1, v=1)], 'H': self.proposal['H']}
        # (6, 6) is model-only and (1, 1) is excluded by the model. The atlas
        # verifier must see only the one cell supported by both sources.
        proposal = dict(self.proposal, uv_cells=[[0, 0], [6, 6]], width=2, height=2, confidence=.7)
        with (patch('engine.floating_appearance_grid._fit_chart', return_value=chart),
              patch.object(scorer, 'border_filter', side_effect=lambda rows, sky: (rows, {})),
              patch.object(scorer, 'empirical_cells', return_value={(0, 0), (6, 6)}) as verify):
            result = scorer.sample_proposals(self.inputs, {'wall': proposal}, 'learned')['wall']
        self.assertEqual(result['raw']['cells'], chart['cells'])
        self.assertEqual(verify.call_args.args[0]['cells'], [dict(u=0, v=0)])
        self.assertEqual(result['retained']['cells'], [dict(u=0, v=0)])
        self.assertEqual(result['dimensions'], [2, 2])

    def test_ineligible_source_wall_cannot_be_overwritten(self):
        with self.assertRaisesRegex(ValueError, 'ineligible walls'):
            scorer.sample_proposals(self.inputs, {'already-measured': self.proposal}, 'learned')

    def test_pole_through_source_mask_abstains(self):
        inverse = np.array([[1., 0., 0.], [0., 1., 0.], [1., 0., -4.]])
        h = np.linalg.inv(inverse).tolist()
        result = scorer.sample_proposals(self.inputs, {'wall': {'H': h}}, 'learned')['wall']
        self.assertEqual(result['status'], 'unbounded_or_singular')
        self.assertIsNone(result['retained'])

    def test_paired_loss_keeps_neighbor_provenance(self):
        before = {(0, 0, 0): {'block': 'minecraft:stone', 'chart': 'added-wall'},
                  (1, 0, 0): {'block': 'minecraft:stone', 'chart': 'neighbor~p0'}}
        after = {(0, 0, 0): {'block': 'minecraft:granite', 'chart': 'added-wall'},
                 (2, 0, 0): {'block': 'minecraft:stone', 'chart': 'added-wall'}}
        truth = {(x, 0, 0): 'minecraft:stone' for x in (0, 1, 2)}
        report = scorer._paired(before, after, truth, {'added-wall'})
        self.assertEqual(report['lost_neighbors'], {'neighbor~p0': 1})
        self.assertEqual((report['lost'], report['gained'], report['lost_ids'], report['gained_ids']), (1, 1, 2, 1))

    def test_source_preparation_uses_short_staging_path(self):
        with TemporaryDirectory() as private:
            root = Path(private)
            source = root / 'rgb.png'
            source.write_bytes(b'input')
            output = root / 'original' / 'long-named-family-with-palette-and-camera-and-light'

            def prepare(image, staging):
                self.assertEqual(image, source)
                self.assertEqual(staging.parent, root)
                self.assertNotIn(output.name, staging.name)
                (staging / 'charts.json').write_bytes(b'prepared')

            with patch.object(scorer, 'prepare_case', side_effect=prepare):
                scorer._prepare_source((source, scorer.digest(source), output))
            self.assertEqual((output / 'charts.json').read_bytes(), b'prepared')
            self.assertEqual({file.name for file in root.iterdir()}, {'rgb.png', 'original'})

    def test_wall_measurement_counts_recovered_chart_and_preserves_counter_axes(self):
        missing = {'dimensions': {'blocks': [None, None]}}
        partial = {'dimensions': {'blocks': [None, 6]}}
        complete = {'dimensions': {'blocks': [12, 6]}}
        self.assertEqual(scorer.wall_measurement(missing, [{'id': 'wall~p0', 'cells': []}])['category'], 'neither')
        self.assertEqual(scorer.wall_measurement(partial, [])['axes'], [False, True])
        self.assertEqual(scorer.wall_measurement(partial, [])['category'], 'one')
        self.assertEqual(scorer.wall_measurement(complete, [])['category'], 'both')
        recovered = scorer.wall_measurement(partial, [{'id': 'wall~p1', 'cells': [{'u': 0, 'v': 0}]}])
        self.assertEqual((recovered['category'], recovered['axes'], recovered['counter_axes']),
                         ('both', [True, True], [False, True]))
        self.assertEqual(recovered['chart_ids'], ['wall~p1'])

    def test_source_pilot_is_order_invariant_and_covers_every_archetype(self):
        source = [dict(id=f'{archetype}-{layout}-{member}', archetype=archetype,
                       layout=f'{archetype}-{layout}', pair_kind='cube-decorated', member=member,
                       palette_id='masonry' if layout else 'concrete', angle='left', lighting='noon')
                  for archetype in range(8) for layout in range(2) for member in range(2)]
        chosen = choose_views(source, 24)
        self.assertEqual(chosen, choose_views(list(reversed(source)), 24))
        self.assertEqual(len({view['id'] for view in chosen}), 24)
        self.assertEqual(len({view['archetype'] for view in chosen[:8]}), 8)
        self.assertEqual(len({view['layout'] for view in chosen[:16]}), 16)

    def test_reconstruction_rank_is_distinct_from_promotion_guard(self):
        def arm(f1, faces, lost=0):
            score = {'strict': {'f1': f1, 'correct': round(20 * f1)}, 'facade': {'f1': f1}}
            return {'placement': score, 'position_plus_id': score, 'stage_faces': {'exported': {'full_cube': faces}},
                    'paired': {'lost_neighbor_positions': lost}}

        baseline = arm(.20, 0)
        ruler = arm(.25, 5)
        safe = arm(.35, 6)
        harmful = arm(.40, 8, lost=1)
        self.assertEqual(_failure_reasons(safe, baseline, ruler), [])
        self.assertIn('previously correct neighboring blocks lost', _failure_reasons(harmful, baseline, ruler))
        self.assertGreater(reconstruction_rank({'metrics': harmful, 'threshold': .50}),
                           reconstruction_rank({'metrics': safe, 'threshold': .50}))
