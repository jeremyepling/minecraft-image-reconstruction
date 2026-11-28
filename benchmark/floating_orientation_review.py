"""Measure paired orientation replays, keeping projected faces separate from registered XYZ."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import pooled_typed
from benchmark.floating_wall_grid_headroom import chart_cells, native_matches, reference
from benchmark.front100_grid_match_provenance import audited_export, audit_cells, attribution
from benchmark.mask_blocks import decoded_pack
from benchmark.typed_structures import pooled_scores


def positions(path):
    return {tuple(row[:3]): row[3] for row in read(path / 'aligned-placements.json.gz')}


def measure(job):
    entry, prior, directory, arms = job
    cv2.setNumThreads(1)
    marker = Path('original') / entry['id']
    ordinary = directory / 'ordinary' / marker
    base = read(ordinary / 'case.json')
    if digest(Path(entry['variants']['original']['image'])) != entry['rgb_sha256']:
        raise ValueError('Source screenshot changed')
    if (base['score']['geometry'] != prior['score']['geometry'] or base['score']['scores'] != prior['score']['scores']
            or base['score']['source_sha256'] != prior['score']['source_sha256']
            or base['score']['reference_sha256'] != prior['score']['reference_sha256']):
        raise ValueError(f'Mismatched stage receipt for {entry["id"]}')
    previous = positions(ordinary)
    old_local = decoded_pack(ordinary / 'reconstruction.zip')
    before = read(ordinary / 'assembly.json')
    before_counts = prior['counts']
    labels = data = old_audit = old_world = None
    output = {}
    native_cache = {}
    for arm in arms:
        path = directory / arm / marker
        ev = read(path / 'orientation.json')
        row = read(path / 'case.json')
        if row['charts_sha256'] != base['charts_sha256']:
            raise ValueError('Source grids changed')
        key = row['oriented_charts_sha256'], row['assembly_sha256']
        counts = dict(eligible_walls=ev['input_walls'], original_admitted=ev['ordinary_admitted'],
                      original_rejected=len(ev['ordinary_rejected']), admitted=ev['ordinary_admitted']+len(ev['rescued']),
                      rejected=len(ev['remaining_rejected']), rescued=len(ev['rescued']),
                      rescued_joined=len(ev['rescued_joined']), rescued_selected=len(ev['rescued_selected']))
        same = (key == (base['oriented_charts_sha256'], base['assembly_sha256']))
        previous_status = base['score']['registration_status']
        status = row['score']['registration_status']
        counts.update(resolved=int(status == 'resolved'), empty=int(status == 'empty'),
                      unresolved=int(status == 'unresolved'), registered_old_unresolved=int(
                          status == 'resolved' and previous_status == 'unresolved'),
                      delta_unresolved_extra_charge=(row['score']['exported'] * (status == 'unresolved')
                          - base['score']['exported'] * (previous_status == 'unresolved')),
                      local_pack_changed=int(not same and decoded_pack(path / 'reconstruction.zip') != old_local))
        if same:
            metrics = dict(oriented_faces=before_counts['oriented_faces'], native_exported=before_counts['selected_wall_faces'],
                           native_typed=before_counts['selected_wall_face_ids'], recovered=0, lost=0,
                           added_extras=0, removed_extras=0, gained_ids=0, lost_ids=0, rescued_owners=0,
                           rescued_writer_charts=0, retained_component=1)
            traces = {}
        elif key in native_cache:
            metrics, traces = native_cache[key]
        else:
            if data is None:
                data = reference(entry)
                owners, faces, blocks, wall, _ = data
                labels = {tuple(b['xyz_world']): b['block_id'] for b in blocks.values()}
            oriented = read(path / 'oriented-charts.json')['charts']
            oriented_faces, _, _ = native_matches(chart_cells(oriented), owners, faces, blocks, wall)
            score, cells, registered = audited_export(path, entry)
            selected, typed, _ = native_matches(cells, owners, faces, blocks, wall)
            actual = positions(path)
            rescued_cells = [c for c in cells if c['chart'] in ev['rescued']]
            old_correct = previous.keys() & labels.keys()
            correct = actual.keys() & labels.keys()
            if len(correct) != score['geometry']['strict']['correct']:
                raise ValueError('Registered placements disagree with scored targets')
            old_ids = {k for k in old_correct if previous[k] == labels[k]}
            ids = {k for k in correct if actual[k] == labels[k]}
            old_extras = previous.keys()-labels.keys()
            extras = actual.keys()-labels.keys()
            gained, lost = correct-old_correct, old_correct-correct
            after = read(path / 'assembly.json')
            metrics = dict(oriented_faces=len(oriented_faces), native_exported=len(selected), native_typed=len(typed),
                           recovered=len(gained), lost=len(lost), added_extras=len(extras-old_extras),
                           removed_extras=len(old_extras-extras), gained_ids=len(ids-old_ids), lost_ids=len(old_ids-ids),
                           rescued_owners=len(rescued_cells), rescued_writer_charts=len({c['chart'] for c in rescued_cells}),
                           retained_component=int(set(before['selected']) <= set(after['selected'])))
            if len(extras)-len(old_extras)+counts['delta_unresolved_extra_charge'] != (
                    score['geometry']['strict']['extras']-base['score']['geometry']['strict']['extras']):
                raise ValueError('Registered extras plus unresolved charges disagree with the benchmark')
            traces = dict(before=before['selected'], after=after['selected'], rescued=ev['rescued'],
                          writer_owners=dict(Counter(c['chart'] for c in rescued_cells)), votes=ev['seam_votes'])
            for kind, sites in [('gained', gained), ('lost', lost)]:
                if sites:
                    if kind == 'lost':
                        if old_audit is None:
                            _, old_cells, old_world = audited_export(ordinary, entry)
                            old_audit, _ = audit_cells(old_cells, owners, faces, blocks)
                        mapped, measured = old_world, old_audit
                    else:
                        mapped = registered
                        measured, _ = audit_cells([mapped[p] for p in sites], owners, faces, blocks)
                    traces[kind] = attribution(sites, mapped, measured, faces, blocks)
            native_cache[key] = (metrics, traces)
        output[arm] = dict(score=row['score'], counts={**counts, **metrics}, trace=traces)
    return dict(id=entry['id'], family=entry['family'], split=entry['split'], arms=output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('grid', 'prior'):
        parser.add_argument('--'+name, type=Path, required=True)
    parser.add_argument('--prior-arm', choices=('baseline', 'appearance'), required=True)
    parser.add_argument('--arms', nargs='+', required=True)
    parser.add_argument('--workers', type=int, default=3)
    args = parser.parse_args()
    previous = read(args.prior)
    fixtures = args.grid / 'ordinary/fixtures.json'
    if digest(fixtures) != previous['fixture_sha256']:
        raise ValueError('Different fixture manifest')
    existing = {r['id']: r for r in previous['cases']}
    entries = read(fixtures)['cases']
    jobs = [(entry, existing[entry['id']]['arms'][args.prior_arm], args.grid, args.arms) for entry in entries]
    with ProcessPoolExecutor(args.workers) as pool:
        results = list(pool.map(measure, jobs))
    summary = {}
    for arm in args.arms:
        rows = [r['arms'][arm] for r in results]
        counts = Counter()
        for row in rows:
            counts.update(row['counts'])
        summary[arm] = dict(counts=dict(counts), geometry=pooled_scores([r['score']['geometry'] for r in rows]),
                            scores=pooled_typed([r['score']['scores'] for r in rows]))
        print(arm, counts['rescued'], counts['rescued_owners'], summary[arm]['geometry']['strict'], flush=True)
    save(args.grid / 'orientation-review.json.gz', dict(fixture_sha256=digest(fixtures), frames=len(entries),
         wall_faces=sum(existing[e['id']]['wall_faces'] for e in entries), summary=summary, cases=results))


if __name__ == '__main__':
    main()
