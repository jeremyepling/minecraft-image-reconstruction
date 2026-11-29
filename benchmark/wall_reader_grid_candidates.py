"""Replay five fixed epoch-25 wall dimension ranks on the frozen pilot validation images."""
import argparse
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from tempfile import mkdtemp

import cv2
import numpy as np

from benchmark import visible_block_training_score as scorer
from benchmark.expanded_baseline import digest, read, save
from runtime.mode import mark_image_only

RANKS = tuple(f'rank-{n}' for n in range(1, 6))
OPTIONS = ('appearance_grid', 'source_ruler', *RANKS)
FILES = ('oriented-charts.json', 'assembly.json', 'reconstruction.zip')
OBJECTIVES = {
    'position_first': (('geometry', 'strict'), ('geometry', 'facade'), ('scores', 'strict'), ('scores', 'facade')),
    'id_first': (('scores', 'strict'), ('scores', 'facade'), ('geometry', 'strict'), ('geometry', 'facade')),
}


def infer(data, out, rows):
    import torch
    from training.visible_block_reader import WallReader, decode
    from training.visible_block_reader_pilot import dimension_candidates, pilot_sources, tensor_inputs

    torch.set_num_threads(1)
    torch.set_num_interop_threads(1)
    folder = data / 'pilot-v2/fit'
    saved = read(folder / 'proposals/epoch-025/gate-all.json')
    ckpt = folder / 'epoch-025.pt'
    if digest(ckpt) != saved['checkpoint_sha256'] or pilot_sources() != saved['source_sha256']:
        raise ValueError('Pilot checkpoint or inference code changed')
    model = WallReader().eval()
    model.load_state_dict(torch.load(ckpt, weights_only=True, map_location='cpu'))
    with torch.inference_mode():
        for row in rows:
            fid = row['id']
            baseline = data / 'pilot-source-v2/validation/original' / fid
            inputs = scorer.SourceWallInputs.load(Path(row['variants']['original']['image']), baseline)
            if inputs.source_sha256 != row['rgb_sha256']:
                raise ValueError(fid)
            counts = Counter(eligible=len(inputs.walls))
            arms = {arm: {} for arm in RANKS}
            for key in inputs.walls:
                mask = inputs.masks[key]
                raster = tensor_inputs(inputs.rgb, mask)
                if raster is None:
                    continue
                counts['model_inputs'] += 1
                image, lo, span = raster
                d, q, c, s = model(torch.from_numpy(image[None]))
                ranked = dimension_candidates(d[0].numpy())
                counts['cutoff_ties_truncated'] += len(ranked) - len(RANKS)
                for arm, choice in zip(RANKS, ranked):
                    dims = choice['dimensions']
                    candidate = decode(mask, lo, span, np.log(dims), q[0].numpy(),
                                       s[0].sigmoid().numpy(), float(c[0].sigmoid()), 0.)
                    if candidate:
                        arms[arm][key] = candidate
            cuda = saved['cases'][fid]
            common = cuda.keys() & arms[RANKS[0]].keys()
            counts['pilot_gpu_rank1_proposals'] = len(cuda)
            counts['rank1_gpu_cpu_mask_disagreements'] = len(cuda.keys() ^ arms[RANKS[0]].keys())
            counts['rank1_gpu_cpu_cell_or_dimension_disagreements'] = sum(
                any(cuda[k][v] != arms[RANKS[0]][k][v] for v in ('width', 'height', 'uv_cells')) for k in common)
            save(out / 'predictions' / f'{fid}.json.gz', dict(counts=counts, arms=arms))


def source(job):
    data, out, row = job
    cv2.setNumThreads(1)
    fid = row['id']
    baseline = data / 'pilot-source-v2/validation/original' / fid
    inputs = scorer.SourceWallInputs.load(Path(row['variants']['original']['image']), baseline)
    if inputs.source_sha256 != row['rgb_sha256']:
        raise ValueError(fid)
    pred = out / 'predictions' / f'{fid}.json.gz'
    case = out / 'cases' / fid
    case.mkdir(parents=True, exist_ok=True)
    ctrl = data / 'evaluations/pv2ctrl/cases' / fid
    archived = read(ctrl / 'source-receipt.json')
    if (archived['source_sha256'] != inputs.source_sha256 or
            any(digest(ctrl / arm / file) != archived['arms'][arm][file]
                for arm in OPTIONS[:2] for file in FILES)):
        raise ValueError(f'{fid}: archived control changed')
    # The frozen ordinary replay checked its assembler JSONs and decoded pack; independently
    # verify that same no-op on the two source artifacts used here.
    orig = ctrl / 'appearance_grid'
    if (any(read(baseline / f) != read(orig / f) for f in FILES[:2]) or
            scorer.decoded_pack(baseline / FILES[2]) != scorer.decoded_pack(orig / FILES[2])):
        raise ValueError(f'{fid}: ordinary no-op changed')
    receipt = {'source': inputs.source_sha256, 'predictions': digest(pred), 'arms': {}}
    for arm, proposals in read(pred)['arms'].items():
        charts = scorer.sample_proposals(inputs, proposals, 'learned')
        accepted = [r for r in charts.values() if (r.get('retained') or {}).get('cells')]
        folder = Path(mkdtemp(prefix=f'{arm}-', dir=case)) / 'build' if accepted else orig
        if accepted:
            scorer._assemble(inputs, folder, accepted)
        records = case / f'{arm}.json.gz'
        save(records, charts)
        receipt['arms'][arm] = dict(folder=str(folder), chart_record=digest(records),
                                    files={f: digest(folder / f) for f in FILES})
    save(case / 'receipt.json', receipt)


def score_case(job):
    data, out, row = job
    cv2.setNumThreads(1)
    fid = row['id']
    case = out / 'cases' / fid
    original = data / 'pilot-source-v2/validation/original' / fid
    controls = data / 'evaluations/pv2ctrl/cases' / fid
    pilot = data / 'evaluations/pv2v/epoch-025/all/cases' / fid
    inputs = scorer.SourceWallInputs.load(Path(row['variants']['original']['image']), original)
    reference = scorer.load_reference(row)
    owners, faces, blocks = scorer.native_reference(row, reference)
    proof = read(case / 'receipt.json')
    ctl = read(controls / 'score.json')
    if ctl['reference_sha256'] != row['reference_sha256'] or ctl['source_sha256'] != proof['source']:
        raise ValueError(f'{fid}: control inputs differ')
    _, before = scorer._exported_cells(controls / OPTIONS[0], read(original / 'assembly.json'),
                                       ctl['arms'][OPTIONS[0]]['score'])
    arms = {}
    stages = ('sampled', 'offered', 'retained', 'exported')
    target_cache = {}
    for arm in OPTIONS:
        stats, samples = Counter(), Counter()
        matched_retained = {}
        if arm in OPTIONS[:2]:
            record = ctl['arms'][arm]
            scored, paired = record['score'], record.get('paired', {})
            for wall in ctl['walls']:
                if wall['eligible']:
                    wall_arm = wall['arms'][arm]
                    stats['proposals'] += wall_arm['proposed']
                    for stage in stages:
                        samples[f'{stage}_cells'] += wall_arm[stage]['cells']
                        for kind, count in wall_arm[stage]['matched'].items():
                            samples[f'{stage}_{kind}'] += count
        else:
            info = proof['arms'][arm]
            folder = Path(info['folder'])
            charts = case / f'{arm}.json.gz'
            if (digest(charts) != info['chart_record'] or
                    any(digest(folder / f) != h for f, h in info['files'].items())):
                raise ValueError(f'{fid}/{arm}: frozen arm changed')
            charts = read(charts)
            if arm == RANKS[0]:
                stats['pilot_identical_decoded_pack'] = int(
                    scorer.decoded_pack(pilot / 'learned/reconstruction.zip') ==
                    scorer.decoded_pack(folder / 'reconstruction.zip'))
            if folder == controls / OPTIONS[0]:
                scored, paired, cells, registered = ctl['arms'][OPTIONS[0]]['score'], {}, [], before
            else:
                assembly = read(folder / 'assembly.json')
                scored, aligned = scorer.score_export(row, folder / 'reconstruction.zip', assembly, reference=reference)
                cells, registered = scorer._exported_cells(folder, assembly, scored)
                if aligned != {p: cell['block'] for p, cell in registered.items()}:
                    raise ValueError(f'{fid}/{arm}: registration differs')
                affected = {k for k, r in charts.items() if (r.get('retained') or {}).get('cells')}
                paired = scorer._paired(before, registered, reference.truth, affected)
            stats['proposals'] = len(charts)
            by_wall = defaultdict(list)
            for cell in cells:
                by_wall[scorer.parent(cell['chart'])].append(cell)
            for key, candidate in charts.items():
                if key not in target_cache:
                    target_cache[key] = scorer._visible_mask_faces(inputs.masks[key], owners, faces, blocks)
                dims, targets = target_cache[key]
                stats['target_dimension_pairs'] += dims is not None
                stats['exact_dimension_pairs'] += candidate['dimensions'] == dims
                for stage, chart_key in zip(stages, ('raw', 'offered', 'retained', None)):
                    quads = ([np.asarray(cell['quad']) for cell in by_wall[key]] if chart_key is None
                             else scorer._cell_quads(candidate.get(chart_key)))
                    measure = scorer._stage_counts(quads, owners, faces, targets)
                    samples[f'{stage}_cells'] += measure['cells']
                    for kind, count in measure['matched'].items():
                        samples[f'{stage}_{kind}'] += count
                    if stage == 'retained' and sum(measure['matched'].values()):
                        matched_retained[key] = measure
                for xyz, cell in registered.items():
                    if scorer.parent(cell['chart']) == key:
                        _, match = scorer._face_matches([np.asarray(cell['quad'])], owners, faces)
                        if any(tuple(faces[m]['xyz_world']) == xyz for m in match):
                            stats['matched_face_at_own_xyz'] += 1
                            stats['matched_face_at_own_xyz_and_id'] += cell['block'] == reference.truth.get(xyz)
        if scored['reference_sha256'] != row['reference_sha256']:
            raise ValueError(f'{fid}/{arm}: scored different reference')
        pairs = {k: v for k, v in paired.items() if k != 'lost_neighbors'}
        pairs['lost_neighbors'] = sum(paired.get('lost_neighbors', {}).values())
        arms[arm] = dict(geometry=scored['geometry'], scores=scored['scores'], paired=pairs,
                         stage=samples, counts=stats, matched_retained=matched_retained)
    save(case / 'score.json', arms)
    return arms


def summarize(choices):
    records = list(choices.values())
    result = {field: dict(sum((Counter(r[field]) for r in records), Counter()))
              for field in ('stage', 'counts', 'paired')}
    result.update(geometry=scorer.pooled_scores([r['geometry'] for r in records]),
                  scores=scorer.pooled_typed([r['scores'] for r in records]))
    return result


def score_all(args, rows, jobs):
    frozen = read(args.out / 'source-receipts.json')
    for row in rows:
        if frozen[row['id']] != digest(args.out / 'cases' / row['id'] / 'receipt.json'):
            raise ValueError('Source receipt changed')
    with ProcessPoolExecutor(2, initializer=mark_image_only) as pool:
        all_cases = dict(zip([r['id'] for r in rows], pool.map(score_case, jobs), strict=True))
    summary = {arm: summarize({fid: arms[arm] for fid, arms in all_cases.items()}) for arm in OPTIONS}
    winners = {}
    for name, metrics in OBJECTIVES.items():
        for allowed, label in ((OPTIONS, name), (OPTIONS[:2], name + '_control_only')):
            winners[label] = {fid: max(allowed, key=lambda a: tuple(arms[a][k][m]['f1'] for k, m in metrics))
                              for fid, arms in all_cases.items()}
            summary[label] = summarize({fid: all_cases[fid][arm] for fid, arm in winners[label].items()})
    improvements = {}
    for name in OBJECTIVES:
        improved = {}
        for fid, winning in winners[name].items():
            control = winners[name + '_control_only'][fid]
            if winning in RANKS:
                best, previous = all_cases[fid][winning], all_cases[fid][control]
                improved[fid] = dict(rank=winning, control=control,
                    position_correct_delta=best['geometry']['strict']['correct'] - previous['geometry']['strict']['correct'],
                    exact_id_delta=best['scores']['strict']['correct'] - previous['scores']['strict']['correct'],
                    extras_delta=best['geometry']['strict']['extras'] - previous['geometry']['strict']['extras'],
                    paired_with_incumbent=best['paired'], stages=best['stage'])
        improvements[name] = improved
    controls = read(args.data / 'evaluations/pv2ctrl/summary.json')['groups']['all']['arms']
    for arm in OPTIONS[:2]:
        if any(summary[arm][k] != controls[arm][k] for k in ('geometry', 'scores')):
            raise ValueError(f'Control score does not reproduce: {arm}')
    counts = Counter()
    for row in rows:
        counts.update(read(args.out / 'predictions' / (row['id'] + '.json.gz'))['counts'])
    save(args.out / 'summary.json', dict(design=read(args.out / 'design.json'),
         cases=len(rows), inference=counts, arms=summary, oracle_selections=winners,
         rank_wins_over_best_control=improvements,
         eligible_targets=controls[OPTIONS[0]]['eligible_uncharted_walls']['targets'],
         target_dimension_pairs=controls[OPTIONS[0]]['eligible_uncharted_walls']['predicted_dimension_pairs']['targets'],
         frozen_source_receipts=digest(args.out / 'source-receipts.json')))


def isolate(args, rows):
    """Post-score diagnostic: replay one surviving face's wall without other newly retained walls."""
    results = []
    for row in rows:
        fid = row['id']
        case = args.out / 'cases' / fid
        arms = read(case / 'score.json')
        for arm in RANKS:
            for key, matched in arms[arm]['matched_retained'].items():
                inputs = scorer.SourceWallInputs.load(Path(row['variants']['original']['image']),
                    args.data / 'pilot-source-v2/validation/original' / fid)
                charts = read(case / f'{arm}.json.gz')
                reference = scorer.load_reference(row)
                owners, faces, blocks = scorer.native_reference(row, reference)
                _, targets = scorer._visible_mask_faces(inputs.masks[key], owners, faces, blocks)
                path = Path(mkdtemp(prefix=f'{arm}-single-wall-', dir=case)) / 'build'
                assembly = scorer._assemble(inputs, path, [charts[key]])
                score, _ = scorer.score_export(row, path / 'reconstruction.zip', assembly, reference=reference)
                cells, reg = scorer._exported_cells(path, assembly, score)
                local = [cell for cell in cells if scorer.parent(cell['chart']) == key]
                exported = scorer._stage_counts((np.asarray(cell['quad']) for cell in local), owners, faces, targets)
                xyz_matches = 0
                for point, cell in reg.items():
                    if scorer.parent(cell['chart']) == key:
                        _, good = scorer._face_matches([np.asarray(cell['quad'])], owners, faces)
                        xyz_matches += any(tuple(faces[m]['xyz_world']) == point for m in good)
                base = args.data / 'evaluations/pv2ctrl/cases' / fid / 'appearance_grid'
                _, original = scorer._exported_cells(base, read(base / 'assembly.json'),
                                                      read(base.parent / 'score.json')['arms']['appearance_grid']['score'])
                results.append(dict(id=fid, arm=arm, wall=key, offered_wall_alone=True,
                            retained=matched, exported=exported, matched_own_xyz=xyz_matches,
                            selected=assembly['selected'], paired=scorer._paired(original, reg, reference.truth, {key}),
                            score=score['geometry'], position_plus_id=score['scores']))
    save(args.out / 'single-wall.json', results)


def run(args):
    cv2.setNumThreads(1)
    mark_image_only()
    fixtures = args.data / 'pilot-source-v2/validation/fixtures.json'
    rows = read(fixtures)['cases']
    if len(rows) != 48 or any(r['split'] != 'validation' for r in rows):
        raise ValueError('Expected exactly the pilot 48 validation views')
    if digest(fixtures) != read(args.data / 'evaluations/pv2ctrl/inputs.json')['fixtures_sha256']:
        raise ValueError('Wrong fixture manifest')
    jobs = [(args.data, args.out, row) for row in rows]
    if args.phase == 'infer':
        save(args.out / 'design.json', dict(options=OPTIONS, reference_objectives=OBJECTIVES,
             tie_break='Prefer earlier option in options order', dimensions='One fixed rank across all eligible walls per image',
             gate='All confidence; original mask, occupancy, border, empirical atlas and assembler',
             checkpoint=digest(args.data / 'pilot-v2/fit/epoch-025.pt'), fixtures=digest(fixtures)))
        infer(args.data, args.out, rows)
    elif args.phase == 'source':
        with ProcessPoolExecutor(2, initializer=mark_image_only) as pool:
            list(pool.map(source, jobs))
        save(args.out / 'source-receipts.json', {r['id']: digest(args.out / 'cases' / r['id'] / 'receipt.json') for r in rows})
    elif args.phase == 'score':
        score_all(args, rows, jobs)
    else:
        isolate(args, rows)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('phase', choices=('infer', 'source', 'score', 'isolate'))
    parser.add_argument('--data', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    run(parser.parse_args())
