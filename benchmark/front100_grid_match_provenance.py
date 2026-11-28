"""Audit which photographed blocks produced the correct positions in paired exports."""

import argparse
from collections import Counter, defaultdict
from pathlib import Path

import cv2
import numpy as np

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_score_validation import _native_owners
from benchmark.mask_blocks import decoded_pack
from benchmark.mobile_surface_evidence import export_support, parent
from benchmark.relative_face_scoring import _yaw


def audited_export(folder, entry):
    case = read(folder / 'case.json')
    assembly = read(folder / 'assembly.json')
    for name in ('charts', 'oriented-charts', 'assembly'):
        if digest(folder / (name + '.json')) != case[name.replace('-', '_') + '_sha256']:
            raise ValueError(f'Unverified {name} in {folder}')
    score = case['score']
    pack = folder / 'reconstruction.zip'
    if (case['source_sha256'] != entry['rgb_sha256'] or score['reference_sha256'] != entry['reference_sha256']
            or digest(pack) != score['pack_sha256']):
        raise ValueError(f'Unverified export in {folder}')
    packet = read(folder / 'oriented-charts.json')['charts']
    surfaces = {parent(c['id']): dict(exports={}, decisions=[]) for c in packet}
    export_support(surfaces, packet, 'audit', dict(assembly, folder=folder))
    cells = [cell for surface in surfaces.values() for cell in surface['exports']['audit']['cells']]
    aligned = {tuple(row[:3]): row[3] for row in read(folder / 'aligned-placements.json.gz')}
    if score['registration_status'] != 'resolved':
        if aligned:
            raise ValueError(f'Unregistered package contains aligned positions in {folder}')
        return score, cells, {}
    def world(p):
        return tuple(a + b for a, b in zip(_yaw(p, score['yaw_quarters']), score['translation'], strict=True))
    reconstructed = {world(p): material for p, material in decoded_pack(pack).items()}
    registered = {world(cell['xyz']): cell for cell in cells}
    if aligned != reconstructed or aligned != {p: c['block'] for p, c in registered.items()}:
        raise ValueError(f'Alignment or source position provenance differs in {folder}')
    return score, cells, registered


def owner_counts(quad, ids):
    """Count recorded first-hit owners of native pixel centers inside the projected quad."""
    lo = (np.floor(quad.min(axis=0)).astype(int) - 1).clip(0, ids.shape[::-1])
    hi = (np.ceil(quad.max(axis=0)).astype(int) + 1).clip(0, ids.shape[::-1])
    x, y = np.meshgrid(np.arange(lo[0], hi[0]) + .5, np.arange(lo[1], hi[1]) + .5)
    across = np.roll(quad, -1, axis=0) - quad
    cross = np.asarray([dx * (y - v) - dy * (x - u) for (dx, dy), (u, v) in zip(across, quad, strict=True)])
    visible = np.all(cross >= -1e-7, axis=0) | np.all(cross <= 1e-7, axis=0)
    values, counts = np.unique(ids[lo[1]:hi[1], lo[0]:hi[0]][visible], return_counts=True)
    return dict(zip(values.tolist(), counts.tolist(), strict=True))


def face_overlap(quad, face):
    src = np.asarray(quad, dtype='float32')
    ref = np.asarray(face['corners_px'], dtype='float32')
    source_area, face_area = cv2.contourArea(src), cv2.contourArea(ref)
    if min(source_area, face_area) <= 0:
        return 0., None
    intersection, _ = cv2.intersectConvexConvex(src, ref)
    return max(0., intersection) / (source_area + face_area - intersection), source_area / face_area


def audit_cells(cells, ids, faces, blocks):
    by_local = {}
    per_chart = defaultdict(list)
    for cell in cells:
        quad = np.asarray(cell['quad'])
        counts = owner_counts(quad, ids)
        pixels = sum(counts.values())
        dominant_face = max(counts, key=counts.get, default=0)
        face = faces.get(dominant_face)
        dominant_block = tuple(blocks[face['block']]['xyz_world']) if face else None
        dominant_plane = None
        iou, area = 0., None
        if face:
            axis = int(np.flatnonzero(face['normal_world']).item())
            dominant_plane = face['direction'], face['corners_world'][0][axis]
            iou, area = face_overlap(quad, face)
        proof = dict(cell, area=area, face_iou=iou, pixels=pixels, background=counts.get(0, 0),
                     dominant_face=dominant_face, dominant_plane=dominant_plane, dominant_block=dominant_block,
                     dominant_pixels=counts.get(dominant_face, 0) if dominant_face else 0, observed_faces=counts)
        by_local[cell['xyz']] = proof
        per_chart[cell['chart']].append(proof)
    return by_local, per_chart


def percentiles(values):
    return np.quantile(values, [.1, .5, .9]).tolist() if len(values) else None


def chart_stats(rows):
    planes = Counter()
    for item in rows:
        if item['dominant_plane']:
            planes[item['dominant_plane']] += item['dominant_pixels']
    pixels = sum(q['pixels'] for q in rows)
    area = [q['area'] for q in rows if q['area'] is not None]
    top = planes.most_common(1)
    return dict(cells=len(rows), sampled_pixels=pixels, background_fraction=sum(q['background'] for q in rows) / max(1, pixels),
                dominant_plane=top[0][0] if top else None,
                dominant_plane_fraction=top[0][1] / max(1, pixels) if top else 0.,
                area_ratio_p10_median_p90=percentiles(area), near_face_unit_count=sum(.5 <= a <= 2 for a in area),
                area_over_face_by_25_percent_count=sum(a > 1.25 for a in area),
                area_over_two_faces_count=sum(a > 2 for a in area), undersized_count=sum(a < .5 for a in area),
                background_over_10_percent_count=sum(q['background'] > .10 * q['pixels'] for q in rows),
                multi_face_overlap_among_near_unit_count=sum(
                    .5 <= q['area'] <= 2 and q['dominant_pixels'] < .8 * q['pixels']
                    for q in rows if q['area'] is not None),
                highest_owner_iou_p10_median_p90=percentiles([q['face_iou'] for q in rows]),
                multiple_owner_cells=sum(len(q['observed_faces']) - (0 in q['observed_faces']) > 1 for q in rows))


def attribution(positions, registered, audit, faces, blocks):
    counts, samples = Counter(), defaultdict(list)
    for position in sorted(positions):
        origin = registered[position]['xyz']
        cell = audit[origin]
        target_faces = [k for k in cell['observed_faces'] if k and tuple(blocks[faces[k]['block']]['xyz_world']) == position]
        share = sum(cell['observed_faces'][k] for k in target_faces) / max(1, cell['pixels'])
        visible_target_iou = max((face_overlap(cell['quad'], faces[k])[0] for k in target_faces), default=0.)
        if not target_faces:
            category = 'no_native_pixels_from_the_scored_block'
        elif share < .5:
            category = 'minority_native_pixels_from_the_scored_block'
        elif visible_target_iou < .5:
            category = 'same_block_but_poor_full_face_overlap'
        else:
            category = 'same_block_majority_and_full_face_overlap'
        counts[category] += 1
        if len(samples[category]) < 4:
            samples[category].append(dict(position=position, chart=cell['chart'], uv=cell['uv'],
                                          dominant_world_block=cell['dominant_block'], target_pixel_fraction=share,
                                          target_face_iou=visible_target_iou, source_quad=cell['quad']))
    return dict(count=len(positions), categories=dict(counts), samples=dict(samples))


def supported_faces(audit, faces, blocks):
    """Measure photographed face support without using the world alignment of an export."""
    geometry, typed = set(), set()
    for cell in audit.values():
        face = cell['dominant_face']
        if not face or 2 * cell['dominant_pixels'] < cell['pixels'] or cell['face_iou'] < .50:
            continue
        geometry.add(face)
        if cell['block'] == blocks[faces[face]['block']]['block_id']:
            typed.add(face)
    return geometry, typed


def audit(entry, base, candidate):
    source = Path(entry['variants']['original']['image'])
    if digest(source) != entry['rgb_sha256']:
        raise ValueError(f'Frozen source differs for {entry["id"]}')
    frame = Path(entry['frame'])
    for filename, expected in entry['reference_sha256'].items():
        if digest(frame / filename) != expected:
            raise ValueError(f'Frozen reference differs for {entry["id"]}')
    labels = read(frame / 'labels.json')
    with np.load(frame / 'labels.npz', allow_pickle=False) as stored:
        ids = stored['face_id']
        _native_owners(labels, ids, stored['depth_z'], read(frame / 'camera.json'))
    faces = {face['id']: face for face in labels['faces']}
    blocks = {block['id']: block for block in labels['blocks']}
    truth = {tuple(block['xyz_world']): block['block_id'] for block in labels['blocks']}
    before_score, before_cells, before_world = audited_export(base, entry)
    after_score, after_cells, after_world = audited_export(candidate, entry)
    before, old_charts = audit_cells(before_cells, ids, faces, blocks)
    after, new_charts = audit_cells(after_cells, ids, faces, blocks)
    old_correct = before_world.keys() & truth.keys()
    new_correct = after_world.keys() & truth.keys()
    assert len(old_correct) == before_score['geometry']['strict']['correct']
    assert len(new_correct) == after_score['geometry']['strict']['correct']
    before_faces, before_material = supported_faces(before, faces, blocks)
    after_faces, after_material = supported_faces(after, faces, blocks)
    face_changes = {}
    for tag, prior, current in (('geometry', before_faces, after_faces), ('material', before_material, after_material)):
        face_changes[tag] = dict(before=len(prior), after=len(current), gained=len(current - prior), lost=len(prior - current))
    source_h = {c['id']: c.get('H') for c in read(base / 'charts.json')['charts']}
    refitted = [c['id'] for c in read(candidate / 'charts.json')['charts'] if c.get('H') != source_h.get(c['id'])]
    return dict(id=entry['id'], source_sha256=entry['rgb_sha256'], reference_sha256=entry['reference_sha256'],
                baseline_pack=before_score['pack_sha256'], candidate_pack=after_score['pack_sha256'],
                before_registration=before_score['registration_status'], after_registration=after_score['registration_status'],
                refitted_charts=refitted, source_face_changes=face_changes,
                charts=dict(before={cid: chart_stats(rows) for cid, rows in old_charts.items()},
                            after={cid: chart_stats(rows) for cid, rows in new_charts.items()}),
                lost=attribution(old_correct - new_correct, before_world, before, faces, blocks),
                retained=attribution(old_correct & new_correct, before_world, before, faces, blocks),
                gained=attribution(new_correct - old_correct, after_world, after, faces, blocks))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ('fixtures', 'baseline', 'candidate', 'out'):
        parser.add_argument('--' + arg, required=True, type=Path)
    parser.add_argument('--cases', nargs='+', required=True)
    args = parser.parse_args()
    entries = {entry['id']: entry for entry in read(args.fixtures)['cases']}
    rows = []
    for name in args.cases:
        row = audit(entries[name], args.baseline / 'original' / name, args.candidate / 'original' / name)
        rows.append(row)
        print(name, row['lost']['categories'], flush=True)
    totals = {}
    for kind in ('lost', 'retained', 'gained'):
        pooled = Counter()
        for row in rows:
            pooled.update(row[kind]['categories'])
        totals[kind] = dict(pooled)
    save(args.out, dict(fixtures_sha256=digest(args.fixtures), totals=totals, cases=rows))


if __name__ == '__main__':
    main()
