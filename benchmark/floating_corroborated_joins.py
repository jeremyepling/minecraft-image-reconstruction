"""Compare source-edge join proposals on the identical frozen oriented charts and camera anchor."""

import argparse
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from contextlib import nullcontext
from copy import deepcopy
from pathlib import Path
from shutil import copyfile
from unittest.mock import patch

import cv2
import numpy as np
from PIL import Image

from benchmark import relative_face_assembly as solver
from benchmark.expanded_baseline import digest, read, save
from benchmark.floating_expanded_run import score_export
from benchmark.floating_v1_export_filter import with_visible_export
from benchmark.floating_wall_grid_headroom import aggregate, aligned_summary, reference
from benchmark.mask_blocks import decoded_pack
from engine.export import JAVA_26_3_FORMAT, write_pack
from engine.floating_fields import verify_fields
from runtime.mode import image_only


FILES = ('assembly.json', 'charts.json', 'oriented-charts.json', 'reconstruction.zip',
         'aligned-placements.json.gz', 'case.json')
ARMS = ('strict', 'wide', 'two-edge', 'photo-edge')


def check_input(folder, entry):
    record = read(folder / 'case.json')
    for name in ('assembly', 'charts', 'oriented-charts'):
        assert digest(folder / (name + '.json')) == record[name.replace('-', '_') + '_sha256']
    assert digest(folder / 'reconstruction.zip') == record['score']['pack_sha256']
    assert record['source_sha256'] == entry['rgb_sha256']
    return record


def copy_receipt(src, dst):
    dst.mkdir(parents=True, exist_ok=True)
    for filename in FILES:
        copyfile(src / filename, dst / filename)


def photo_evidence(rgb, edge):
    """Look for a sustained, locally distinctive RGB boundary across the measured segment."""
    a, b = np.asarray(edge['image_edges'][0], dtype=float)
    line = b - a
    length = np.linalg.norm(line)
    if length < 10:
        return False
    normal = np.array([-line[1], line[0]]) / length
    xy = a + np.linspace(.18, .82, 9)[:, None] * line
    # Search only inside the possible gap between the two measured chart boundaries.
    for shift in (-2, 0, 2):
        samples = xy[:, None, :] + (np.array([-4, -2, 2, 4]) + shift)[None, :, None] * normal
        x, y = np.rint(samples - .5).astype(int).transpose(2, 0, 1)
        if np.min(x) < 0 or np.min(y) < 0 or np.max(x) >= rgb.shape[1] or np.max(y) >= rgb.shape[0]:
            continue
        left, inner_left, inner_right, right = rgb[y, x].astype(float).transpose(1, 0, 2)
        across = np.linalg.norm(inner_right - inner_left, axis=1)
        within = np.maximum(np.linalg.norm(left - inner_left, axis=1), np.linalg.norm(right - inner_right, axis=1))
        if np.count_nonzero(across >= np.maximum(25., within * 1.5)) >= 7:
            return True
    return False


def select_proposals(strict, wide, rgb, mode):
    if mode == 'wide':
        return wide
    if mode == 'strict':
        return strict
    # Preserve every ordinary proposal and its priority if a wide fit lacks independent support.
    fixed_pairs = {(e['i'], e['j']) for e in strict}
    added = [e for e in wide if (e['i'], e['j']) not in fixed_pairs and
             (e['edges'] >= 2 or (mode == 'photo-edge' and photo_evidence(rgb, e)))]
    return [*strict, *added]


def interior_votes(edge, charts):
    """Classify the two adjacent export-eligible cell centers by their measured image sides."""
    votes = []
    for segment in edge['image_edges']:
        pixels = np.asarray(segment)
        line = pixels[1] - pixels[0]
        normal = np.array([-line[1], line[0]]) / np.linalg.norm(line)
        midpoint = pixels.mean(axis=0)
        sides = []
        for position in ('i', 'j'):
            chart = charts[edge[position]]
            h = np.array(chart['H'])
            inv = np.linalg.inv(h)
            uv = np.stack([solver.project(inv, pt) for pt in pixels])
            rounded = np.rint(uv).astype(int)
            diff = rounded[1] - rounded[0]
            if np.abs(uv - rounded).max() > .30 or np.abs(diff).sum() != 1:
                break
            low = rounded.min(axis=0)
            other = low.copy()
            other[1 - int(np.argmax(np.abs(diff)))] -= 1
            present = (set(map(tuple, chart['export_uv'])) if 'export_uv' in chart
                       else {(c['u'], c['v']) for c in chart['cells']})
            adjacent = [cell for cell in (low, other) if tuple(cell) in present]
            if len(adjacent) != 1:
                break
            side = (solver.project(h, adjacent[0] + .5) - midpoint) @ normal
            if abs(side) < 2.5:
                break
            sides.append(side)
        votes.append('unknown' if len(sides) != 2 else 'opposed' if sides[0] * sides[1] < 0 else 'same')
    return votes


def predict(packet, charts, anchor, proposals, planes, *, fixed_component=None):
    solve = solver.solve_origins

    def keep_component(count, constraints):
        components, used, rejected = solve(count, constraints)
        fixed = [origins for origins in components if {charts[i]['id'] for i in origins} == fixed_component]
        if fixed_component and len(fixed) != 1:
            raise ValueError('Measured component membership changed in the offset-only diagnostic')
        return fixed, used, rejected

    freeze = patch.object(solver, 'solve_origins', keep_component) if fixed_component is not None else nullcontext()
    with (patch.object(solver, 'oriented', return_value=(charts, anchor)),
          patch.object(solver, 'propose_joins', return_value=(deepcopy(proposals), 0)),
          patch.object(solver, 'coplanar_joins', return_value=deepcopy(planes)), freeze):
        result = with_visible_export(solver.assemble)(packet, min_edges=1, edge_pixels=2.5, coplanar_pixels=.5)
    main = result['groups'][0] if result['groups'] else dict(blocks={}, origins={}, assigned=set())
    record = dict(selected=sorted(main['origins']), assigned=sorted(main['assigned']), joins=result['joins'],
                  orientation=anchor, size=len(main['blocks']), selected_origins=main['origins'],
                  conflicts=result['conflicts'])
    return record, {tuple(p): 'minecraft:' + b.removeprefix('minecraft:') for p, b in main['blocks'].items()}


def materialize(entry, src, dst, base, assembly, blocks):
    dst.mkdir(parents=True, exist_ok=True)
    for filename in ('charts.json', 'oriented-charts.json'):
        copyfile(src / filename, dst / filename)
    save(dst / 'assembly.json', assembly)
    write_pack(dst / 'reconstruction.zip', {p: b.removeprefix('minecraft:') for p, b in blocks.items()}, JAVA_26_3_FORMAT)
    assert decoded_pack(dst / 'reconstruction.zip') == blocks
    score, aligned = score_export(entry, dst / 'reconstruction.zip', assembly)
    save(dst / 'aligned-placements.json.gz', [[*xyz, block] for xyz, block in sorted(aligned.items())])
    save(dst / 'case.json', dict(base, score=score, assembly_sha256=digest(dst / 'assembly.json')))


def signature(join):
    return (tuple(join['chart_ids']), tuple(join['shift']), join['kind'])


def run_case(job):
    entry, src, out, stage, historical, preserved, depth_root, side_check = job
    cv2.setNumThreads(1)
    name = entry['id']
    base = check_input(src, entry)
    source = Path(entry['variants']['original']['image'])
    assert digest(source) == entry['rgb_sha256']
    cached = read(src / 'assembly.json')
    packet = read(src / 'charts.json')['charts']
    charts = read(src / 'oriented-charts.json')['charts']
    packed = decoded_pack(src / 'reconstruction.zip')
    if stage:
        assert stage['score']['pack_sha256'] == base['score']['pack_sha256']
    data = None
    if not stage:
        data = reference(entry)
        stage = aligned_summary(src, entry, data)[0]
    with Image.open(source) as opened:
        rgb = np.array(opened.convert('RGB'))
    with image_only():
        strict, _ = solver.propose_joins(charts, 1, edge_pixels=2.5)
        wide, _ = solver.propose_joins(charts, 1, edge_pixels=5.)
        planes = solver.coplanar_joins(charts, .5)
        if side_check:
            photo = select_proposals(strict, wide, rgb, 'photo-edge')
            votes = [(e, interior_votes(e, charts)) for e in photo[len(strict):]]
            extra = [e for e, sides in votes if sides.count('opposed') >= max(1, .75 * len(sides))]
            possible = [e for e, sides in votes if sides.count('same') <= .25 * len(sides)]
            hypotheses = {'strict': strict, 'photo-edge': photo, 'opposing-interiors': [*strict, *extra],
                          'same-side-veto': [*strict, *possible]}
            if preserved:
                seams = read(preserved / 'cases' / (name + '.json'))['transported']
                known = {(e['i'], e['j']) for e in seams}
                hypotheses['transport'] = [*strict, *seams]
                for label, additions in (('opposing-with-transport', extra), ('veto-with-transport', possible)):
                    hypotheses[label] = [*strict, *seams, *(e for e in additions if (e['i'], e['j']) not in known)]
        elif depth_root:
            donor = next(p for p in (depth_root / name, depth_root / 'original' / name / 'fields')
                         if (p / 'receipt.json').is_file())
            verify_fields(donor, entry['rgb_sha256'])
            with np.load(donor / 'depth.npz', allow_pickle=False) as archive:
                depth = cv2.resize(archive['value'].astype('f'), (rgb.shape[1], rgb.shape[0]))
            surviving, _ = solver.propose_joins(charts, 1, relative_depth=depth, edge_pixels=5.)
            hypotheses = {'strict': strict, 'photo-edge': select_proposals(strict, wide, rgb, 'photo-edge'),
                          'photo-depth': select_proposals(strict, surviving, rgb, 'photo-edge')}
        elif preserved:
            seams = read(preserved / 'cases' / (name + '.json'))['transported']
            photo = select_proposals(strict, wide, rgb, 'photo-edge')
            # Competing loose edges yield to the pre-existing, multiply supported seam.
            preserved_pairs = {(e['i'], e['j']) for e in seams}
            remaining = [e for e in photo[len(strict):] if (e['i'], e['j']) not in preserved_pairs]
            hypotheses = {'strict': strict, 'photo-edge': photo, 'transport': [*strict, *seams],
                          'combined': [*strict, *seams, *remaining]}
        else:
            hypotheses = {mode: select_proposals(strict, wide, rgb, mode) for mode in ARMS}
        predictions = {mode: predict(packet, charts, cached['orientation'], proposal, planes)
                       for mode, proposal in hypotheses.items()}
    results = {}
    row = dict(id=name, family=entry['family'], split=entry['split'], arms={}, graphs={},
               wall_faces=len(data[3]) if data else 0, native_grid_set=stage['face_sets']['offers'])
    for mode, (assembly, blocks) in predictions.items():
        dst = out / mode / 'original' / name
        # Wire formats normalize tuples on save. No-op must reproduce every constraint and local coordinate.
        same_graph = json.loads(json.dumps(assembly)) == cached
        if mode == 'strict' and (not same_graph or blocks != packed):
            raise ValueError(f'Frozen no-op diverges on {name}: graph={same_graph}, pack={blocks == packed}')
        if mode == 'wide' and historical:
            old = historical / 'original' / name
            old_record = check_input(old, entry)
            assert old_record['charts_sha256'] == base['charts_sha256']
            assert old_record['oriented_charts_sha256'] == base['oriented_charts_sha256']
            assert read(old / 'assembly.json') == json.loads(json.dumps(assembly))
            assert decoded_pack(old / 'reconstruction.zip') == blocks
        if mode == 'transport':
            old = preserved / 'transport' / 'original' / name
            assert read(old / 'assembly.json') == json.loads(json.dumps(assembly))
            assert decoded_pack(old / 'reconstruction.zip') == blocks
        if same_graph and packed == blocks:
            copy_receipt(src, dst)
            stats = stage
        else:
            match = next((other for other in results if predictions[other] == (assembly, blocks)), None)
            if match:
                copy_receipt(out / match / 'original' / name, dst)
                stats = results[match]
            else:
                materialize(entry, src, dst, base, assembly, blocks)
                if data is None:
                    data = reference(entry)
                stats = aligned_summary(dst, entry, data)[0]
                assert stats['face_sets']['offers'] == stage['face_sets']['offers']
        results[mode] = stats
        row['arms'][mode] = stats
        row['graphs'][mode] = dict(joins=len(assembly['joins']), selected=assembly['selected'],
            new_joins=[j for j in assembly['joins'] if signature(j) not in {signature(s) for s in cached['joins']}],
            lost_joins=[j for j in cached['joins'] if signature(j) not in {signature(s) for s in assembly['joins']}])
    save(out / 'cases' / (name + '.json'), row)
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('input', 'out', 'stages'):
        parser.add_argument('--' + name, required=True, type=Path)
    parser.add_argument('--stage-arm', default='baseline')
    parser.add_argument('--historical-wide', type=Path)
    parser.add_argument('--preservation', type=Path, help='Verified seam-transfer receipt for these same charts')
    parser.add_argument('--depth-root', type=Path, help='Frozen ordinary model fields, for the depth continuity experiment')
    parser.add_argument('--side-check', action='store_true', help='Require opposing observed cell interiors on a loose seam')
    parser.add_argument('--case', nargs='+')
    parser.add_argument('--workers', type=int, default=4)
    args = parser.parse_args()
    fixture = args.input / 'fixtures.json'
    stages = read(args.stages / 'report.json')
    assert digest(fixture) == stages['fixture_sha256']
    look = {r['id']: r for r in stages['cases']}
    jobs = [(entry, args.input / 'original' / entry['id'], args.out, look[entry['id']]['arms'][args.stage_arm],
             args.historical_wide, args.preservation, args.depth_root, args.side_check)
            for entry in read(fixture)['cases'] if not args.case or entry['id'] in args.case]
    rows = []
    with ProcessPoolExecutor(args.workers) as pool:
        futures = [pool.submit(run_case, job) for job in jobs]
        for done in as_completed(futures):
            row = done.result()
            row['wall_faces'] = look[row['id']]['wall_faces']
            rows.append(row)
            print(row['id'], len(rows), flush=True)
    rows.sort(key=lambda r: r['id'])
    save(args.out / 'report.json', dict(fixture_sha256=digest(fixture), cases=rows, aggregate=aggregate(rows)))


if __name__ == '__main__':
    main()
