"""Score the same completed layouts in both lighting conditions and all frozen arms."""
import argparse
from collections import Counter
import os
from pathlib import Path

from benchmark.expanded_baseline import digest, read, save
from benchmark.floating_expanded_run import summarize
from benchmark.front100_lighting_grid_transfer import ARMS, LIGHTS


def paired_positions(baseline, candidate, truth):
    def classify(cells):
        correct = cells.keys() & truth.keys()
        return {'correct': correct, 'extra': cells.keys() - truth.keys(),
                'exact_id': {p for p in correct if cells[p] == truth[p]}}

    old = classify(baseline)
    new = classify(candidate)
    changes = {}
    for key in old:
        changes[key + '_gained'] = len(new[key] - old[key])
        changes[key + '_lost'] = len(old[key] - new[key])
    return changes


def checked_result(folder, entry):
    row = read(folder / 'case.json')
    score = row['score']
    if (row['source_sha256'] != entry['rgb_sha256'] or row['id'] != entry['id'] or
            score['reference_sha256'] != entry['reference_sha256'] or
            score['pack_sha256'] != digest(folder / 'reconstruction.zip')):
        raise ValueError(f'Mismatched score receipt: {folder}')
    return row


def analyze(root, layout_filter=None):
    cases = {}
    paths = {}
    available = {}
    fingerprints = {}
    for light in LIGHTS:
        base = root / f'{light}-baseline'
        manifest = base / 'fixtures.json'
        fingerprints[light] = digest(manifest)
        entries = read(manifest)['cases']
        available[light] = len(entries)
        arm_roots = {'ordinary': base}
        arm_roots.update({arm: root / 'grid' / light / 'repeated100' / 'assembly' / arm for arm in ARMS})
        cases[light] = {}
        paths[light] = {}
        for entry in entries:
            layout = entry['layout']
            if layout_filter and layout not in layout_filter:
                continue
            folders = {arm: path / 'original' / entry['id'] for arm, path in arm_roots.items()}
            if all((p / 'case.json').is_file() for p in folders.values()):
                cases[light][layout] = entry
                paths[light][layout] = folders
    layouts = sorted(set.intersection(*(set(cases[l]) for l in LIGHTS)))
    report = dict(layouts=layouts, verified_fixture_manifest_sha256=fingerprints, available=available,
                  baseline_revision='e5d37d6', candidate_revision='d1f1506', lighting={})
    folder = Path(__file__).parent
    report['frozen_code_sha256'] = {name:digest(folder / name) for name in (
        'front100_harmonic_grids.py', 'front100_single_plane_fit.py', 'front100_harmonic_assembly.py',
        'floating_expanded_run.py', 'relative_face_scoring.py')}
    if os.environ.get('MCIR_PREPARED_ATLAS_26_3'):
        atlas = Path(os.environ['MCIR_PREPARED_ATLAS_26_3'])
        report['prepared_atlas_sha256'] = {name:digest(atlas / name) for name in
                                         ('atlas.png', 'atlas.json', 'placement-index.json')}
    for light in LIGHTS:
        rows = {arm: [] for arm in ('ordinary', *ARMS)}
        evidence = {}
        gross = {arm: Counter() for arm in ARMS}
        selections = Counter()
        for layout in layouts:
            entry = cases[light][layout]
            folders = paths[light][layout]
            fitted = root / 'grid' / light / 'repeated100'
            proposals = read(fitted / 'predictions' / (entry['id'] + '.json'))['charts']
            accepted = {chart:item['selected'] for chart, item in proposals.items() if item['selected']}
            selections.update(eligible_charts=len(proposals), accepted_charts=len(accepted),
                              views_with_eligible_chart=int(bool(proposals)),
                              views_with_accepted_chart=int(bool(accepted)))
            summary = {}
            aligned = {}
            for arm, folder in folders.items():
                row = checked_result(folder, entry)
                rows[arm].append(row)
                score = row['score']
                summary[arm] = dict(geometry=score['geometry'], scores=score['scores'],
                                    status=score['registration_status'], pack_sha256=score['pack_sha256'],
                                    selected=read(folder / 'assembly.json')['selected'])
                aligned[arm] = {tuple(v[:3]):v[3] for v in read(folder / 'aligned-placements.json.gz')}
            truth = {tuple(b['xyz_world']):b['block_id'] for b in read(Path(entry['frame']) / 'labels.json')['blocks']}
            for arm in ARMS:
                diff = paired_positions(aligned['ordinary'], aligned[arm], truth)
                # Unresolved nonempty exports have no registered coordinates. Their charged extras
                # cannot be localized, so keep their count separate from the aligned set difference.
                for name in ('ordinary', arm):
                    status = summary[name]['status']
                    if status == 'unresolved':
                        diff['unregistered_' + ('old' if name == 'ordinary' else 'new') + '_extras'] = summary[name]['geometry']['strict']['extras']
                summary[arm]['aligned_delta'] = diff
                gross[arm].update(diff)
            evidence[layout] = dict(id=entry['id'], split=entry['split'], rgb_sha256=entry['rgb_sha256'],
                                    reference_sha256=entry['reference_sha256'], accepted=accepted, arms=summary)
        scores = {}
        for arm, samples in rows.items():
            scores[arm] = dict(total=summarize(samples), by_split={
                split:summarize([r for r in samples if r['split'] == split])
                for split in sorted({r['split'] for r in samples})})
        report['lighting'][light] = dict(arms=scores, cases=evidence, paired_aligned_delta=gross,
                                         grid_selection=dict(selections))
    return report


def compare_noon(report, noon_base, noon_grid):
    """Check matched layouts and visible cells before comparing the direction of change."""
    manifest = noon_base / 'fixtures.json'
    entries = {e['layout']:e for e in read(manifest)['cases']}
    metrics = ('correct', 'extras', 'exact_id', 'placement_f1', 'position_id_f1')
    comparison = {arm:{light:{metric:Counter() for metric in metrics} for light in LIGHTS} for arm in ARMS}
    noon_rows = {arm:[] for arm in ('ordinary', *ARMS)}
    identical_images = Counter()
    for layout in report['layouts']:
        entry = entries[layout]
        matches = [report['lighting'][light]['cases'][layout] for light in LIGHTS]
        for light, measured in zip(LIGHTS, matches, strict=True):
            identical_images[light] += int(entry['rgb_sha256'] == measured['rgb_sha256'])
            if (entry['split'] != measured['split'] or
                    entry['reference_sha256']['labels.npz'] != measured['reference_sha256']['labels.npz']):
                raise ValueError(f'Unmatched noon comparison for {layout}')
        roots = {'ordinary':noon_base, **{arm:noon_grid / arm for arm in ARMS}}
        noon_scores = {}
        for arm, root in roots.items():
            row = checked_result(root / 'original' / entry['id'], entry)
            noon_rows[arm].append(row)
            noon_scores[arm] = row['score']

        def changes(scores, arm):
            deltas = []
            for metric in metrics:
                key = 'scores' if metric in ('exact_id', 'position_id_f1') else 'geometry'
                field = {'exact_id':'correct', 'placement_f1':'f1', 'position_id_f1':'f1'}.get(metric, metric)
                diff = scores[arm][key]['strict'][field] - scores['ordinary'][key]['strict'][field]
                deltas.append('up' if diff > 0 else 'down' if diff < 0 else 'tie')
            return deltas

        for light, measured in zip(LIGHTS, matches, strict=True):
            for arm in ARMS:
                for metric, old, new in zip(metrics, changes(noon_scores, arm),
                                            changes(measured['arms'], arm), strict=True):
                    comparison[arm][light][metric][f'{old}_to_{new}'] += 1
    report['matched_noon'] = dict(fixture_manifest_sha256=digest(manifest), source='carried forward',
                                  arms={a:summarize(rows) for a, rows in noon_rows.items()},
                                  identical_source_rgb_with_noon=identical_images,
                                  noon_to_lighting_by_layout=comparison)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--layout', nargs='+')
    parser.add_argument('--noon-baseline', type=Path)
    parser.add_argument('--noon-assembly', type=Path)
    args = parser.parse_args()
    report = analyze(args.root, args.layout)
    if bool(args.noon_baseline) != bool(args.noon_assembly):
        parser.error('Both noon paths must be supplied together')
    if args.noon_baseline:
        compare_noon(report, args.noon_baseline, args.noon_assembly)
    save(args.out, report)
    for light, data in report['lighting'].items():
        for name, arm in data['arms'].items():
            t = arm['total']
            print(light, name, t['tested'], t['geometry']['strict'], t['scores']['strict'])
