"""Reference-only rigid attachment of detached, already-oriented chart components."""

import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from shutil import copy2

import cv2
import numpy as np

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference
from benchmark.floating_expanded_run import score_export
from benchmark.floating_v1_export_filter import with_visible_export
from benchmark.floating_wall_grid_headroom import aligned_summary, reference
from benchmark.front100_grid_match_provenance import owner_counts, face_overlap
from benchmark.mask_blocks import decoded_pack
from benchmark.relative_face_assembly import assemble, axis_vector
from benchmark.relative_face_scoring import _yaw
from engine.export import JAVA_26_3_FORMAT, write_pack
from engine.geometry import UNIT, project


ARCHIVE = ('charts.json', 'oriented-charts.json', 'assembly.json', 'reconstruction.zip',
           'case.json', 'aligned-placements.json.gz')
ARMS = ('rigid-reference-offset', 'rigid-reference-filter')


def typed(material):
    return 'minecraft:' + material.removeprefix('minecraft:')


def component_cells(origins, charts):
    cells = {}
    for key in sorted(origins, key=lambda name: -charts[name].get('confidence', 0.)):
        chart = charts[key]
        a, b = map(axis_vector, chart['axes'])
        n = axis_vector(chart['normal_axis'])
        origin = np.asarray(origins[key]) + np.minimum(0, a) + np.minimum(0, b) - np.maximum(0, n)
        allowed = set(map(tuple, chart['export_uv'])) if 'export_uv' in chart else None
        for cell in chart['cells']:
            uv = cell['u'], cell['v']
            if allowed is not None and uv not in allowed:
                continue
            xyz = tuple((origin + uv[0] * a + uv[1] * b).tolist())
            cells.setdefault(xyz, (key, uv, typed(cell['block_id']), bool(cell.get('fallback'))))
    return cells


def estimate_shift(cells, charts, native, yaw, translation):
    owners, faces, blocks, wall, _ = native
    votes = Counter()
    independent = set()
    for xyz, (key, uv, _, _) in cells.items():
        chart = charts[key]
        normal = _yaw(axis_vector(chart['normal_axis']).tolist(), yaw)
        if normal[1]:
            continue
        quad = project(np.asarray(chart['H']), UNIT + uv)
        if not np.isfinite(quad).all():
            continue
        population = owner_counts(quad, owners)
        face_id = max(population, key=population.get, default=0)
        if face_id not in wall or 2 * population[face_id] < sum(population.values()):
            continue
        face = faces[face_id]
        if tuple(face['normal_world']) != normal or face_overlap(quad, face)[0] < .50:
            continue
        world = tuple(blocks[face['block']]['xyz_world'])
        if world in independent:
            continue
        independent.add(world)
        local = _yaw(tuple(a - b for a, b in zip(world, translation, strict=True)), (-yaw) % 4)
        votes[tuple(a - b for a, b in zip(local, xyz, strict=True))] += 1
    if not votes:
        return None, dict(native_witnesses=0, agreeing=0)
    shift, agreeing = votes.most_common(1)[0]
    evidence = dict(native_witnesses=len(independent), agreeing=agreeing, shift=list(shift),
                    competing=len(votes))
    return (shift if agreeing >= 3 and agreeing * 3 >= len(independent) * 2 else None), evidence


def add(position, shift):
    return tuple(a + b for a, b in zip(position, shift, strict=True))


def estimate_opportunities(result, charts, native, score, visible):
    if score['registration_status'] != 'resolved':
        return [], []
    yaw, translation = score['yaw_quarters'], score['translation']
    records, proposals = [], []
    for group in result['groups'][1:]:
        if not group['blocks']:
            continue
        cells = component_cells(group['origins'], charts)
        if {p: item[2] for p, item in cells.items()} != {p: typed(m) for p, m in group['blocks'].items()}:
            raise ValueError('Detached assembly cells do not match the ordinary writer inputs')
        shift, evidence = estimate_shift(cells, charts, native, yaw, translation)
        row = dict(charts=list(group['origins']), blocks=len(cells), **evidence)
        if shift is not None:
            shifted = {add(_yaw(add(p, shift), yaw), translation) for p in cells}
            row.update(correct_at_offset=len(shifted & visible), extra_at_offset=len(shifted - visible))
            proposals.append((group, shift, row))
        records.append(row)
    return proposals, records


def merge(origins, charts, proposals, original, visible, score, *, selective):
    merged = dict(origins)
    cells = component_cells(merged, charts)
    accepted = []
    for group, shift, evidence in sorted(proposals, key=lambda p: -p[2]['agreeing']):
        proposal = merged | {key: list(add(offset, shift)) for key, offset in group['origins'].items()}
        candidate = component_cells(proposal, charts)
        if any(candidate[position][2] != material for position, material in original.items()):
            continue
        added = candidate.keys() - cells.keys()
        if not added:
            continue
        if selective:
            world = {add(_yaw(p, score['yaw_quarters']), score['translation']) for p in added}
            if len(world & visible) <= len(world - visible):
                continue
        merged, cells = proposal, candidate
        accepted.append(evidence['charts'])
    return merged, cells, accepted


def save_pack(entry, out, origins, cells, original, orient, assembly, native, visible):
    out.mkdir(parents=True)
    if origins == assembly['selected_origins']:
        for name in ARCHIVE:
            copy2(original / name, out / name)
    else:
        copy2(original / 'charts.json', out / 'charts.json')
        save(out / 'oriented-charts.json', orient)
        placed = {p: cell[2] for p, cell in cells.items()}
        export = dict(assembly, selected=sorted(origins), selected_origins=origins, size=len(placed),
                      assigned=sorted(p for p, cell in cells.items() if not cell[3]))
        pack = out / 'reconstruction.zip'
        write_pack(pack, {p: m.removeprefix('minecraft:') for p, m in placed.items()}, JAVA_26_3_FORMAT)
        if decoded_pack(pack) != placed:
            raise ValueError('Oracle pack failed Java placement readback')
        save(out / 'assembly.json', export)
        score, aligned = score_export(entry, pack, export, reference=visible)
        save(out / 'case.json', dict(id=entry['id'], source_sha256=entry['rgb_sha256'], score=score,
             charts_sha256=digest(out / 'charts.json'), oriented_charts_sha256=digest(out / 'oriented-charts.json'),
             assembly_sha256=digest(out / 'assembly.json')))
        save(out / 'aligned-placements.json.gz', [[*p, m] for p, m in sorted(aligned.items())])
    return aligned_summary(out, entry, native)[0]


def job(args):
    entry, root, out = args
    cv2.setNumThreads(1)
    name = entry['id']
    original = root / 'original' / name
    native = reference(entry)
    visible = load_reference(entry)
    baseline, _ = aligned_summary(original, entry, native)
    orient = read(original / 'oriented-charts.json')
    archive = read(original / 'assembly.json')
    charts = {chart['id']: chart for chart in orient['charts']}
    groups = with_visible_export(assemble)(orient['charts'], min_edges=1, edge_pixels=2.5, coplanar_pixels=.5)
    group = groups['groups'][0] if groups['groups'] else dict(origins={}, blocks={})
    ordinary = decoded_pack(original / 'reconstruction.zip')
    if group['origins'] != archive['selected_origins'] or {p: typed(m) for p, m in group['blocks'].items()} != ordinary:
        raise ValueError(f'Rigid offset diagnostic did not reproduce the ordinary local build: {name}')
    proposals, records = estimate_opportunities(groups, charts, native, baseline['score'], visible.truth.keys())
    arms = {'baseline': baseline}
    for arm, selective in zip(ARMS, (False, True), strict=True):
        origins, cells, accepted = merge(group['origins'], charts, proposals, ordinary, visible.truth.keys(),
                                         baseline['score'], selective=selective)
        output = out / arm / 'original' / name
        output.parent.mkdir(parents=True, exist_ok=True)
        arms[arm] = dict(save_pack(entry, output, origins, cells, original, orient, archive, native, visible),
                         attached=accepted)
    receipt = dict(id=name, arms=arms, detached=records, possible=len(proposals))
    save(out / 'cases' / f'{name}.json', receipt)
    print(name, len(records), len(proposals), [len(arms[arm]['attached']) for arm in ARMS], flush=True)
    return receipt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--baseline', type=Path, required=True)
    parser.add_argument('--fixtures', type=Path, required=True)
    parser.add_argument('--out', type=Path, required=True)
    parser.add_argument('--case', nargs='+')
    parser.add_argument('--workers', type=int, default=5)
    args = parser.parse_args()
    entries = [entry for entry in read(args.fixtures)['cases'] if not args.case or entry['id'] in args.case]
    if not entries or (args.case and len(entries) != len(set(args.case))):
        parser.error('Fixture is missing one or more requested views')
    with ProcessPoolExecutor(args.workers) as pool:
        rows = list(pool.map(job, [(entry, args.baseline, args.out) for entry in entries]))
    save(args.out / 'report.json', dict(fixture_sha256=digest(args.fixtures), cases=rows))


if __name__ == '__main__':
    main()
