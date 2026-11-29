"""Independently verify the saved exact visible-grid experiment without rebuilding an arm."""
import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np

from benchmark.camera_labels import screen_matrix
from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference
from benchmark.expanded_wall_rulers import SAMPLES
from benchmark.floating_expanded_run import score_export
from benchmark.full_block_lattice import verify_sprite
from benchmark.shared_corner_rows import sample
from benchmark.texture_grid_support import empirical_cells
from benchmark.visible_block_training_score import SourceWallInputs, _exported_cells
from engine.geometry import UNIT, project
from runtime.mode import mark_image_only


def plane_key(face):
    axis = int(np.argmax(np.abs(face['normal_world'])))
    return axis, face['direction'], face['corners_world'][0][axis]


def unordered_corner_error(first, second):
    distances = np.linalg.norm(first[:, None, :] - second[None, :, :], axis=2)
    return float(max(distances.min(0).max(), distances.min(1).max()))


def metrics(positions, reference):
    at = positions.keys() & reference.truth.keys()
    exact = {p for p in at if positions[p] == reference.truth[p]}
    extra = len(positions.keys() - reference.truth.keys())
    counts = {}
    for mode, target in [('strict', reference.truth.keys()), ('facade', reference.truth.keys() - reference.optional)]:
        inside = at & target
        typed = exact & target
        counts[mode] = ((len(inside), len(target - inside), extra),
                        (len(typed), len(target - typed), extra + len(inside - typed)))
    return counts


def stage_material(inputs, proposal, record):
    if record.get('raw') is None:
        return {}, {}, {}
    by_stage = [{(cell['u'], cell['v']): cell for cell in record[stage]['cells']}
                for stage in ('raw', 'offered', 'retained')]
    raw, offered, retained = by_stage
    for stage, cells in zip(('raw', 'offered', 'retained'), by_stage):
        assert len(cells) == len(record[stage]['cells'])
    h = np.asarray(record['raw']['H'])
    expected = np.asarray(proposal['H'])
    np.testing.assert_allclose(h, expected/np.max(np.abs(expected)), rtol=1e-12, atol=1e-12)
    uv = [tuple(row) for row in proposal['uv_cells']]
    assert offered == {key: raw[key] for key in raw.keys() & set(uv)}
    assert retained == {key: offered[key] for key in empirical_cells(record['offered'], inputs.rgb)}
    for cell_uv, cell in raw.items():
        patch = project(h, np.asarray(cell_uv) + UNIT)[[3, 2, 1, 0]]
        found = verify_sprite(inputs.rgb, patch)
        assert cell['fallback'] == (found is None)
        assert cell['block_id'] == (found[0] if found else 'smooth_stone')
        assert abs(cell['confidence'] - (found[2] if found else 0.)) < 1e-7
    return raw, offered, retained


def verify_case(job):
    entry, paths, proposals, truth, trace, baseline_proof, replay_proof = job
    baseline_root, control_root, oracle_root = paths
    cv2.setNumThreads(1)
    fid = entry['id']
    source = baseline_root / 'original' / fid
    out = oracle_root / 'replay' / 'cases' / fid
    baseline_case = control_root / 'cases' / fid
    assert digest(out/'source-receipt.json') == replay_proof
    case_proof = read(out/'source-receipt.json')
    assert case_proof['source_sha256'] == entry['rgb_sha256'] == baseline_proof['rgb_sha256']
    assert case_proof['source_proposals_sha256'] == digest(out/'source-proposals.json.gz')
    for arm, files in case_proof['arms'].items():
        assert all(digest(out/arm/file) == sha for file, sha in files.items())
    original = read(source/'charts.json')['charts']
    passed = read(out/'learned/charts.json')['charts']
    assert read(out/'appearance_grid/charts.json')['charts'] == original
    assert passed[:len(original)] == original
    assert read(out/'appearance_grid/assembly.json') == read(source/'assembly.json')
    frame = Path(entry['frame'])
    inputs = SourceWallInputs.load(frame/'rgb.png', source)
    label = read(frame/'labels.json')
    labels = dict((row['id'], row) for row in label['faces'])
    blocks = dict((row['id'], row) for row in label['blocks'])
    with np.load(frame/'labels.npz', allow_pickle=False) as stored:
        owner = stored['face_id']
    reference = load_reference(entry)
    eye = np.asarray(reference.pose['eye_world'])
    camera = screen_matrix(reference.pose)
    chart_trace = read(out/'source-proposals.json.gz')['learned']
    saved_scores = read(out/'score.json')['arms']
    expected_charts = [rec['retained'] for rec in chart_trace.values() if rec.get('retained') and rec['retained']['cells']]
    assert passed[len(original):] == expected_charts
    assert set(proposals) == set(chart_trace) <= set(baseline_proof['eligible_neither']) == truth.keys()
    stats = Counter()
    reprojection_max = 0.
    saved_packs, packs, all_cells = {}, {}, {}
    for arm in ('appearance_grid', 'learned'):
        dest = out/arm
        assembly = read(dest/'assembly.json')
        assert all(key in assembly for key in ('appearance_checks', 'coplanar_placement_checks', 'projected_material'))
        score, aligned = score_export(entry, dest/'reconstruction.zip', assembly, reference=reference)
        assert score == saved_scores[arm]['score']
        assert {tuple(row[:3]): row[3] for row in read(dest/'aligned-placements.json.gz')} == aligned
        if score['registration_status'] != 'unresolved':
            for mode, values in metrics(aligned, reference).items():
                for field, counts in zip(('geometry', 'scores'), values):
                    assert tuple(score[field][mode][name] for name in ('correct','missed','extras')) == counts
        written, registered = _exported_cells(dest, assembly, score)
        assert {key: cell['block'] for key, cell in registered.items()} == aligned
        packs[arm], saved_packs[arm], all_cells[arm] = aligned, score, written
        if arm == 'appearance_grid':
            prior = read(baseline_case/'score.json')['arms'][arm]['score']
            assert score == dict(prior, pack_sha256=score['pack_sha256'])
    before, after = packs['appearance_grid'], packs['learned']
    exported = {(cell['chart'], tuple(cell['uv'])): cell for cell in all_cells['learned']}
    locations = {(cell['chart'], tuple(cell['uv'])): xyz for xyz, cell in
                 _exported_cells(out/'learned', read(out/'learned/assembly.json'), saved_packs['learned'])[1].items()}
    events = defaultdict(set)
    for wall, handoff in truth.items():
        mask = inputs.masks[wall]
        pixels=Counter(owner[mask].tolist())
        del pixels[0]
        plane_faces=defaultdict(dict)
        for fid_face, n in pixels.items():
            face = labels[fid_face]
            if not face['normal_world'][1] and blocks[face['block']].get('geometry_kind','full_cube') == 'full_cube':
                plane_faces[plane_key(face)][fid_face]=n
        top = max(plane_faces.values(), key=lambda rows: sum(rows.values()), default={})
        hits = sum(top.values())
        status = ('no_visible_ordinary_wall' if not hits else
                  'mixed_or_insufficient_plane_purity' if hits/int(mask.sum()) < .6 else
                  'insufficient_first_hit_pixels' if hits < 128 else 'supplied')
        assert status == handoff['status']
        stats[status] += 1
        if status != 'supplied':
            assert wall not in proposals
            continue
        proposal = proposals[wall]
        assert set(proposal) == {'H','uv_cells','width','height','option'}
        assert proposal['option'] == 'reference-only-exact-visible-grid'
        rows = handoff['faces']
        assert {r['face_id']:r['mask_pixels'] for r in rows} == top
        assert list(proposal['uv_cells']) == [r['uv'] for r in rows]
        assert (np.ptp(proposal['uv_cells'], axis=0)+1).tolist() == [proposal[k] for k in ('width','height')]
        projected = np.asarray(proposal['H'])
        raw, offered, retained = stage_material(inputs, proposal, chart_trace[wall])
        stats['source_atlas_patches_recomputed'] += len(raw)
        mask_px = np.column_stack(np.nonzero(mask)[::-1])+.5
        native_bins = set(map(tuple,np.floor(project(np.linalg.inv(projected),mask_px)).astype('i8')))
        for row in rows:
            n, uv = row['face_id'], tuple(row['uv'])
            native = labels[n]
            corners = np.asarray(native['corners_world'])
            projected_camera = (corners-eye)@camera[:,:3].T+camera[:,3]
            expected = projected_camera[:,:2]/projected_camera[:,2,None]
            assert np.max(np.abs(expected-native['corners_px'])) < 1e-5
            actual = project(projected, np.asarray(uv) + UNIT)
            error = unordered_corner_error(actual, expected)
            reprojection_max = max(reprojection_max, error)
            assert error <= .002001
            key = tuple(native['xyz_world'])
            assert key == tuple(row['xyz']) and reference.truth[key] == row['block']
            events['supplied'].add(n)
            if uv not in raw:
                center = project(projected, np.asarray(uv)+.5)
                coverage = sample(mask, project(projected,np.asarray(uv)+SAMPLES),1)
                short = np.linalg.norm(actual-np.roll(actual,1,axis=0),axis=-1).min()
                reason = ('no_source_pixel_bin' if uv not in native_bins else
                          'masked_cell_center' if not sample(mask,center,1) else
                          'shortest_edge_under_3_5_pixels' if short < 3.5 else
                          'mask_coverage_under_0_78' if coverage.mean() < .78 else 'other_sampler_rejection')
                stats[reason] += 1
                continue
            events['sampled'].add(n)
            assert uv in offered
            events['offered'].add(n)
            if not offered[uv]['fallback']:
                events['atlas_anchor'].add(n)
            if uv in retained:
                events['retained'].add(n)
            lookup = wall, uv
            if lookup not in exported:
                continue
            cell = exported[lookup]
            assert uv in retained and unordered_corner_error(np.asarray(cell['quad']),expected) < .003
            events['written_same_face'].add(n)
            xyz = locations.get(lookup)
            if xyz == key:
                events['registered_own_position'].add(n)
                if key not in before:
                    events['new_own_position'].add(n)
                if cell['block'] == row['block']:
                    events['registered_own_position_id'].add(n)
                    if before.get(key) != row['block']:
                        events['new_own_position_id'].add(n)
            elif xyz is not None:
                events['written_at_other_truth' if xyz in reference.truth else 'written_at_extra'].add(n)
    stage_counts={key:len(value) for key,value in events.items() if value}
    assert stage_counts == trace['counts']
    prior = before.keys() & reference.truth.keys()
    current = after.keys() & reference.truth.keys()
    prior_ids = {p for p in prior if before[p] == reference.truth[p]}
    current_ids = {p for p in current if after[p] == reference.truth[p]}
    prior_extra, current_extra = before.keys()-reference.truth.keys(), after.keys()-reference.truth.keys()
    paired=dict(gained=len(current-prior),lost=len(prior-current),gained_ids=len(current_ids-prior_ids),
                lost_ids=len(prior_ids-current_ids),added_extras=len(current_extra-prior_extra),
                removed_extras=len(prior_extra-current_extra))
    assert all(saved_scores['learned']['paired'][key] == value for key, value in paired.items())
    return fid, dict(stages=stage_counts, image_checks=dict(stats), paired=paired,
                     maximum_corner_error_px=reprojection_max, condition=entry['condition'],
                     replay_source_receipt_sha256=replay_proof)


def main():
    mark_image_only()
    parser=argparse.ArgumentParser(description=__doc__)
    for name in ('baseline','control','oracle','out'):
        parser.add_argument('--'+name,required=True,type=Path)
    parser.add_argument('--workers',default=4,type=int)
    args=parser.parse_args()
    base, control, oracle = args.baseline, args.control, args.oracle
    inputs=read(args.out/'input-verification.json')
    admission=read(oracle/'admission.json')
    score=read(oracle/'replay/summary.json')
    final=read(oracle/'result.json')
    trace_file=oracle/'trace.json.gz'
    prop_file=oracle/'proposals.json'
    truth_file=oracle/'truth.json.gz'
    checked={file.name:digest(file) for file in (prop_file,truth_file,trace_file)}
    assert checked[prop_file.name] == admission['proposals_sha256'] == score['predictions_sha256']
    assert checked[truth_file.name] == admission['truth_sha256']
    assert checked[trace_file.name] == final['trace_sha256']
    assert digest(oracle/'replay/summary.json') == final['replay_sha256']
    assert digest(base/'fixtures.json') == admission['fixtures_sha256'] == inputs['fixtures_sha256']
    assert score['scorer_sha256'] == inputs['source_code_sha256']['benchmark/visible_block_training_score.py']
    source_docs, truth, trace=(read(file)['cases'] for file in (prop_file,truth_file,trace_file))
    receipts=read(oracle/'replay/source-receipts.json')
    assert score['source_receipts'] == receipts
    fixtures=read(base/'fixtures.json')['cases']
    assert set(receipts) == source_docs.keys() == truth.keys() == trace.keys() == {c['id'] for c in fixtures}
    tasks=[(row,(base,control,oracle),source_docs[row['id']],truth[row['id']],trace[row['id']],
            inputs['frames'][row['id']],receipts[row['id']]) for row in fixtures]
    with ProcessPoolExecutor(args.workers,initializer=mark_image_only) as workers:
        result=dict(workers.map(verify_case,tasks))
    stages, image, pairs=Counter(),Counter(),Counter()
    for case in result.values():
        stages.update(case['stages'])
        image.update(case['image_checks'])
        pairs.update(case['paired'])
    assert stages == final['stages']
    assert all(pairs[key] == number for key,number in final['paired'].items() if key in pairs)
    assert all(image[key] == number for key,number in admission['statuses'].items())
    output=dict(verified_frames=len(result), replay_sha256=final['replay_sha256'],
                result_sha256=digest(oracle/'result.json'), inputs_sha256=digest(args.out/'input-verification.json'),
                saved_artifact_sha256=checked, stages=dict(stages), pairs=dict(pairs), image_checks=dict(image),
                maximum_corner_error_px=max(row['maximum_corner_error_px'] for row in result.values()), cases=result)
    save(args.out/'replay-verification.json',output)
    print({key:value for key,value in output.items() if key!='cases'},flush=True)


if __name__ == '__main__':
    main()
