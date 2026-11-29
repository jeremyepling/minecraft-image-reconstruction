"""Trace reference-confirmed epoch-20 wall cells through the ordinary assembler."""

import argparse
from collections import Counter, defaultdict
from pathlib import Path

import cv2
import numpy as np

from benchmark import visible_block_training_score as score
from benchmark.expanded_scores import pooled_typed
from benchmark.typed_structures import pooled_scores
from runtime.mode import mark_image_only


def compare_case(entry, baseline, archived, out, trace):
    cached_score = score.read(archived / 'score.json')['arms']
    receipt = score.read(archived / 'source-receipt.json')
    for arm in ('appearance_grid', 'learned'):
        for file, expected in receipt['arms'][arm].items():
            if score.digest(archived / arm / file) != expected:
                raise ValueError(f'Archived arm changed: {entry["id"]}/{arm}/{file}')
    if not trace:
        return dict(control=cached_score['learned']['score'], baseline=cached_score['appearance_grid']['score'],
                    oracle=cached_score['learned']['score'], paired=dict(lost_neighbors={}), targets=[])

    inputs = score.SourceWallInputs.load(Path(entry['variants']['original']['image']), baseline)
    proposal_path = archived / 'source-proposals.json.gz'
    if score.digest(proposal_path) != receipt['source_proposals_sha256']:
        raise ValueError(f'Archived proposals changed: {entry["id"]}')
    proposals = score.read(proposal_path)['learned']
    out.mkdir(parents=True)
    for arm, records in (('appearance_grid', ()), ('learned', proposals.values())):
        folder = out / arm
        score._assemble(inputs, folder, records)
        if (score.read(folder / 'assembly.json') != score.read(archived / arm / 'assembly.json')
                or score.read(folder / 'oriented-charts.json') != score.read(archived / arm / 'oriented-charts.json')
                or score.decoded_pack(folder / 'reconstruction.zip') !=
                score.decoded_pack(archived / arm / 'reconstruction.zip')):
            raise ValueError(f'Identity replay changed the ordinary output for {entry["id"]}/{arm}')
    reference = score.load_reference(entry)
    owners, faces, _ = score.native_reference(entry, reference)
    targets = {}
    for wall in trace:
        key = wall['wall']
        offered = proposals[key]['offered']
        for match in wall['face_matches']:
            uv = tuple(match['uv'])
            cell = next(c for c in offered['cells'] if (c['u'], c['v']) == uv)
            quad = score.project(np.asarray(offered['H']), score.UNIT + uv)
            _, matches = score._face_matches([quad], owners, faces)
            if matches != {match['face']} or not cell.get('fallback') or match['retained']:
                raise ValueError(f'Reference target no longer satisfies bypass criteria: {entry["id"]}/{key}/{uv}')
            targets[key, uv] = faces[match['face']]
    # Change only visibility admission for the identified cells. Preserve measured H,
    # the original fallback ID, and every downstream consumer and export veto.
    edited = []
    for key, record in proposals.items():
        chart = record.get('retained')
        if chart is None:
            continue
        keep = {(c['u'], c['v']) for c in chart['cells']}
        cells = [c for c in record['offered']['cells'] if (c['u'], c['v']) in keep
                 or (key, (c['u'], c['v'])) in targets]
        edited.append(dict(record, retained=dict(chart, cells=cells)))
    folder = out / 'oracle'
    result = score._assemble(inputs, folder, edited)
    graded, _ = score.score_export(entry, folder / 'reconstruction.zip', result, reference=reference)
    cells, registered = score._exported_cells(folder, result, graded)
    control = cached_score['learned']['score']
    _, old = score._exported_cells(out / 'learned', score.read(out / 'learned/assembly.json'), control)
    by_cell = {(c['chart'], tuple(c['uv'])): c for c in cells}
    world_by_cell = {(c['chart'], tuple(c['uv'])): xyz for xyz, c in registered.items()}
    traces = []
    for (wall, uv), face in targets.items():
        key = wall, uv
        point = world_by_cell.get(key)
        traces.append(dict(wall=wall, uv=uv, face=face['id'], expected=face['xyz_world'],
                           selected=wall in result['selected'], written=key in by_cell,
                           registered=point, own_position=point == tuple(face['xyz_world']),
                           block_id=by_cell[key]['block'] if key in by_cell else None))
    return dict(control=control, baseline=cached_score['appearance_grid']['score'], oracle=graded,
                paired=score._paired(old, registered, reference.truth, {key for key, _ in targets}), targets=traces)


def main():
    mark_image_only()
    cv2.setNumThreads(1)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('capture_root', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    root = args.capture_root
    archived = root / 'evaluations/pv2v/epoch-020/all'
    baseline = root / 'pilot-source-v2/validation'
    evidence = Path('training/visible-block-v1-evidence')
    trace_path = evidence / 'pilot-atlas-drop-trace.json'
    trace = score.read(trace_path)['20']
    archive_path = archived / 'summary.json'
    if score.digest(archive_path) != trace['score_sha256']:
        raise ValueError('Archive does not match the epoch-20 trace')
    saved_summary = score.read(archive_path)
    fixture_path = baseline / 'fixtures.json'
    fixtures = score.read(fixture_path)['cases']
    if (score.digest(fixture_path) != saved_summary['fixtures_sha256']
            or len(fixtures) != 48 or any(entry['split'] != 'validation' for entry in fixtures)):
        raise ValueError('Expected the frozen 48-frame development validation selection')
    groups = defaultdict(list)
    for wall in trace['walls']:
        groups[wall['case']].append(wall)
    if groups.keys() - {entry['id'] for entry in fixtures}:
        raise ValueError('Atlas trace includes a frame outside the frozen fixture')
    args.output.mkdir(parents=True)
    rows = {}
    for entry in fixtures:
        name = entry['id']
        rows[name] = compare_case(entry, baseline / 'original' / name, archived / 'cases' / name,
                                  args.output / name, groups.get(name))
    arms = {}
    for arm in ('baseline', 'control', 'oracle'):
        arms[arm] = dict(placement=pooled_scores([r[arm]['geometry'] for r in rows.values()]),
                         typed=pooled_typed([r[arm]['scores'] for r in rows.values()]))
    for arm, original in (('baseline', 'appearance_grid'), ('control', 'learned')):
        saved_arm = saved_summary['groups']['all']['arms'][original]
        if arms[arm] != dict(placement=saved_arm['geometry'], typed=saved_arm['scores']):
            raise ValueError(f'Pooled {arm} differs from the saved pilot summary')
    paired, neighbors = Counter(), Counter()
    for row in rows.values():
        paired.update({k: v for k, v in row['paired'].items() if k != 'lost_neighbors'})
        neighbors.update(row['paired']['lost_neighbors'])
    targets = [target for row in rows.values() for target in row['targets']]
    if len(targets) != trace['matches_have_fallback']:
        raise ValueError('Bypass target count differs from trace')
    before, after = (arms[k]['placement']['strict'] for k in ('control', 'oracle'))
    if (after['correct'] - before['correct'] != paired['gained'] - paired['lost']
            or after['extras'] - before['extras'] != paired['added_extras'] - paired['removed_extras']):
        raise ValueError('Paired turnover does not reconcile with pooled placement scores')
    summary = dict(frames=len(rows), rebuilt_frames=len(groups), fixtures_sha256=score.digest(fixture_path),
                   historical_score_sha256=trace['score_sha256'], trace_sha256=score.digest(trace_path),
                   arms=arms, paired=dict(paired, lost_neighbor_positions=sum(neighbors.values())),
                   targets=dict(admitted=len(targets), **{k: sum(bool(t[k]) for t in targets)
                                for k in ('selected', 'written', 'registered', 'own_position')}),
                   changed_cases={name: row for name, row in rows.items() if row['targets']})
    score.save(args.output / 'summary.json', summary)


if __name__ == '__main__':
    main()
