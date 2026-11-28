"""Independently verify the lighting exports and audit photographed matches on changed packs."""

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference, pooled_typed
from benchmark.floating_expanded_run import score_export
from benchmark.front100_grid_match_provenance import audit
from benchmark.typed_structures import pooled_scores


LIGHTING = ('morning', 'afternoon')
METHODS = ('baseline', 'keep-compass', 'compass-area-owner')
FILES = ('charts.json', 'oriented-charts.json', 'assembly.json')


def verify(entry, folder, reference, graded):
    case = read(folder / 'case.json')
    if case['id'] != entry['id'] or case['source_sha256'] != entry['rgb_sha256']:
        raise ValueError(f'Case receipt differs from frozen input for {folder}')
    for file in FILES:
        key = Path(file).stem.replace('-', '_') + '_sha256'
        if digest(folder / file) != case[key]:
            raise ValueError(f'{file} differs from receipt for {folder}')
    pack = folder / 'reconstruction.zip'
    pack_sha = digest(pack)
    if pack_sha != case['score']['pack_sha256']:
        raise ValueError(f'Pack differs from receipt for {folder}')
    identity = pack_sha, case['assembly_sha256']
    if identity not in graded:
        assembly = read(folder / 'assembly.json')
        graded[identity] = score_export(entry, pack, assembly, reference=reference)
    score, aligned = graded[identity]
    expected = {tuple(row[:3]): row[3] for row in read(folder / 'aligned-placements.json.gz')}
    if score != case['score'] or expected != aligned:
        raise ValueError(f'Independent decoding and alignment disagree for {folder}')
    return case, aligned


def coordinate_changes(before, after, truth):
    old, new = before.keys(), after.keys()
    old_correct, new_correct = old & truth.keys(), new & truth.keys()
    old_exact = {p for p in old_correct if before[p] == truth[p]}
    new_exact = {p for p in new_correct if after[p] == truth[p]}
    return dict(correct_gained=len(new_correct - old_correct), correct_lost=len(old_correct - new_correct),
                extra_added=len((new - old) - truth.keys()), extra_removed=len((old - new) - truth.keys()),
                material_gained=len(new_exact - old_exact), material_lost=len(old_exact - new_exact))


def compare(job):
    entry, roots, native = job
    cv2.setNumThreads(1)
    ref = load_reference(entry)
    if digest(Path(entry['variants']['original']['image'])) != entry['rgb_sha256']:
        raise ValueError(f'Frozen source changed for {entry["id"]}')
    archive = {}
    graded = {}
    comparisons = {}
    baseline, before = verify(entry, roots['baseline'], ref, graded)
    comparisons['baseline'] = dict(score=baseline['score'], stages=baseline['stages'])
    for method in METHODS[1:]:
        candidate, after = verify(entry, roots[method], ref, graded)
        if candidate['field_sha256'] != baseline['field_sha256']:
            raise ValueError(f'Candidate fields changed for {entry["id"]}')
        row = dict(score=candidate['score'], stages=candidate['stages'],
                   changes=coordinate_changes(before, after, ref.truth),
                   pack_changed=candidate['score']['pack_sha256'] != baseline['score']['pack_sha256'],
                   charts_changed=candidate['charts_sha256'] != baseline['charts_sha256'])
        if native and row['pack_changed']:
            identity = candidate['score']['pack_sha256'], candidate['oriented_charts_sha256'], candidate['assembly_sha256']
            if identity not in archive:
                archive[identity] = audit(entry, roots['baseline'], roots[method])
            row['native'] = archive[identity]
        comparisons[method] = row
    result = dict(id=entry['id'], split=entry['split'], family=entry['family'], comparison=comparisons)
    simple = comparisons['keep-compass']['score']
    full = comparisons['compass-area-owner']['score']
    if native and simple != full:
        result['full_against_orientation_only'] = audit(entry, roots['keep-compass'], roots['compass-area-owner'])
    return result


def aggregate(rows):
    totals = {}
    for method in METHODS:
        subset = [row['comparison'][method] for row in rows]
        native_rows = [row['native'] for row in subset if 'native' in row]
        categories, changes = {}, Counter()
        for row in subset:
            changes.update(row.get('changes', {}))
        for key in ('gained', 'lost'):
            tally = Counter()
            for arm in native_rows:
                tally.update(arm[key]['categories'])
            categories[key] = dict(tally)
        faces = {}
        for kind in ('geometry', 'material'):
            tally = Counter()
            for arm in native_rows:
                tally.update(arm['source_face_changes'][kind])
            faces[kind] = dict(tally)
        counts = [row['score'] for row in subset]
        totals[method] = dict(n=len(rows), empty=sum(s['registration_status'] == 'empty' for s in counts),
                              unresolved=sum(s['registration_status'] == 'unresolved' for s in counts),
                              geometry=pooled_scores([s['geometry'] for s in counts]),
                              scores=pooled_typed([s['scores'] for s in counts]), changes=dict(changes),
                              charts_changed=sum(row.get('charts_changed', False) for row in subset),
                              packs_changed=sum(row.get('pack_changed', False) for row in subset),
                              native_audited=len(native_rows), coordinate_provenance=categories, source_faces=faces)
    return totals


def condition_changes(by_light):
    by_id = {light: {row['id'].removesuffix('-' + light): row for row in rows} for light, rows in by_light.items()}
    result = {}
    for method in METHODS[1:]:
        bins = Counter()
        for layout in by_id['morning']:
            delta = []
            for light in LIGHTING:
                measures = by_id[light][layout]['comparison']
                left, right = (measures[m]['score']['geometry']['strict'] for m in ('baseline', method))
                delta.append(right['extras'] - left['extras'])
            directions = tuple('reduced' if v < 0 else 'added' if v > 0 else 'tied' for v in delta)
            bins['/'.join(directions)] += 1
        result[method] = dict(bins)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run', required=True, type=Path)
    parser.add_argument('--out', required=True, type=Path)
    parser.add_argument('--workers', type=int, default=2)
    parser.add_argument('--native', action='store_true')
    parser.add_argument('--case', nargs='+', help='Optional layout IDs without a lighting suffix')
    args = parser.parse_args()
    ready, fixtures = {}, {}
    for light in LIGHTING:
        baseline = args.run / (light + '-baseline')
        manifest = baseline / 'fixtures.json'
        fixtures[light] = digest(manifest)
        grid = args.run / 'grid' / light / 'repeated100' / 'assembly'
        ready[light] = {}
        for entry in read(manifest)['cases']:
            name = entry['id']
            layout = name.removesuffix('-' + light)
            if args.case and layout not in args.case:
                continue
            roots = {'baseline': baseline / 'original' / name}
            roots.update({key: grid / key / 'original' / name for key in METHODS[1:]})
            if (roots['baseline'] / 'verified-baseline.json').is_file() and all((r / 'case.json').is_file() for r in roots.values()):
                ready[light][layout] = entry, roots, args.native
    layouts = sorted(ready['morning'].keys() & ready['afternoon'].keys())
    if not layouts:
        parser.error('No layouts have finished in both lighting conditions and all arms')
    by_light = {}
    with ProcessPoolExecutor(args.workers) as pool:
        for light in LIGHTING:
            by_light[light] = list(pool.map(compare, (ready[light][key] for key in layouts)))
    groups = {light: dict(all=aggregate(rows), **{
        split: aggregate([row for row in rows if row['split'] == split])
        for split in sorted({row['split'] for row in rows})}) for light, rows in by_light.items()}
    save(args.out, dict(layouts=layouts, fixture_manifests_sha256=fixtures, available_per_light=100,
                        splits=groups, layout_extra_direction=condition_changes(by_light), cases=by_light))
    print(f'Verified {len(layouts)}/100 common layouts per light', flush=True)


if __name__ == '__main__':
    main()
