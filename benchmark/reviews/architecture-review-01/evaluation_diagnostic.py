"""Recompute paired score bounds from saved V1 development/regression receipts."""

from collections import Counter
import gzip
from hashlib import sha256
import json
from pathlib import Path
import subprocess


REVIEWS = Path(__file__).resolve().parent.parent
V1_SPLITS = {'regression': 48, 'train': 72}
MEASURES = ('geometry_strict', 'geometry_facade', 'material_strict', 'material_facade')
FIELDS = ('correct', 'missed', 'extras')
TRAINING_REV = '40630cc569be0ea27eee036af5d3ffd037bea9b5'


def read_receipts(name):
    payload = (REVIEWS / name).read_bytes()
    return json.loads(gzip.decompress(payload)), sha256(payload).hexdigest()


def counts(score):
    return {name: score[name] for name in FIELDS}


def summarize(arms):
    summary = {}
    for arm, rows in arms.items():
        pooled = {measure: Counter() for measure in MEASURES}
        for row in rows:
            for measure in MEASURES:
                pooled[measure].update(counts(row[measure]))
        for result in pooled.values():
            result['f1_percent'] = round(100 * 2 * result['correct'] / (sum(result.values()) + result['correct']), 6)
        geometry = pooled['geometry_strict']
        typed = pooled['material_strict']
        summary[arm] = dict(pooled,
            exact_id_at_correct_position_percent=round(100 * typed['correct'] / geometry['correct'], 6),
            wrong_id_at_correct_position=geometry['correct'] - typed['correct'])
    return summary


def grid_metrics(row, arm):
    metrics = row[arm]['metrics']
    return {name: counts(metrics[name.replace('material', 'scores')]) for name in MEASURES}


def id_ceiling(row):
    return dict(row, material_strict=row['geometry_strict'], material_facade=row['geometry_facade'])


def archived_v1():
    grids_name = 'floating-perfect-stage-inputs-01/wall-grid-conditions.json.gz'
    controls_name = 'floating-perfect-stage-01/controls.json.gz'
    grid_receipts, grids_sha = read_receipts(grids_name)
    controls, controls_sha = read_receipts(controls_name)
    grids = [row for row in grid_receipts if row['split'] in V1_SPLITS]
    late = {row['id']: row for row in controls['cases'] if row['split'] in V1_SPLITS}
    if Counter(row['split'] for row in grids) != V1_SPLITS or len(late) != len(grids):
        raise ValueError('Unexpected archived development/regression selection')
    arms = dict(ordinary=[], exact_ids_at_ordinary_positions=[], relaxed_heading_if_unresolved=[],
                exact_wall_charts=[], exact_ids_at_exact_wall_chart_positions=[])
    paired = Counter()
    for row in grids:
        baseline = grid_metrics(row, 'base')
        walls = grid_metrics(row, 'output')
        control = late[row['id']]
        stages = control['results']
        if (control['split'] != row['split'] or
                control['inputs']['source_sha256'] != row['config']['source_sha256'] or
                control['inputs']['reference_sha256'] != row['config']['references'] or
                stages['baseline']['pack_sha256'] != row['base']['pack_sha256'] or
                stages['baseline']['scores'] != baseline):
            raise ValueError(f'Incompatible intervention receipts for {row["id"]}')
        if stages['exact-material']['scores'] != id_ceiling(baseline):
            raise ValueError(f'Exact-material receipt disagrees with ID ceiling for {row["id"]}')
        for arm, metrics in zip(arms, (baseline, stages['exact-material']['scores'],
                                       stages['heading-chooser']['scores'], walls, id_ceiling(walls)), strict=True):
            arms[arm].append(metrics)
        if row['base']['unresolved'] or row['output']['unresolved']:
            paired['rows_unresolved_on_either_arm'] += 1
        else:
            paired.update(row['paired'])
            paired['rows_resolved_on_both_arms'] += 1
        paired['heading_interventions'] += stages['heading-chooser']['intervention_applied']
    return dict(revision=grids[0]['config']['base_revision'], splits=V1_SPLITS,
                sources={grids_name: grids_sha, controls_name: controls_sha},
                paired_exact_wall_chart_turnover=dict(paired), arms=summarize(arms))


def learned_development():
    name = 'training/visible-block-v1-evidence/development-prefix-comparison.json'
    payload = subprocess.check_output(['git', 'show', f'{TRAINING_REV}:{name}'], cwd=REVIEWS.parent.parent)
    receipt = json.loads(payload)
    comparison = receipt['groups']['all']
    if comparison['frames'] != 16:
        raise ValueError('Unexpected development sample size')
    result = {}
    for arm, data in comparison['arms'].items():
        wall = data['eligible_uncharted_walls']
        candidates = {stage: wall[stage] for stage in ('sampled', 'offered', 'retained', 'exported')}
        result[arm] = dict(eligible_walls=wall['walls'], proposed_walls=wall['proposed'],
                           candidate_stages=candidates, geometry=data['geometry'],
                           material=data['scores']['material'], typed={k: data['scores'][k] for k in ('strict', 'facade')},
                           partial_blocks=data['targets']['partial_blocks'])
    return dict(training_revision=TRAINING_REV, source=name, sha256=sha256(payload).hexdigest(),
                baseline_revision=receipt['baseline_revision'], frames=comparison['frames'],
                face_iou_threshold=receipt['face_iou'], arms=result)


if __name__ == '__main__':
    print(json.dumps(dict(archived_v1=archived_v1(), learned_development=learned_development()), indent=2))
