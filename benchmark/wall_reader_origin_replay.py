"""Measure a reference-only wall origin relative to independently supported geometry."""

import argparse
from pathlib import Path
from unittest.mock import patch

import cv2
import numpy as np

from benchmark import relative_face_assembly as solver
from benchmark import visible_block_training_score as score
from benchmark.floating_v1_export_filter import with_visible_export
from benchmark.typed_structures import geometry_score
from engine.export import JAVA_26_3_FORMAT, write_pack
from engine.floating_atlas_material import reassign
from runtime.mode import mark_image_only


def cell_offset(chart, uv):
    u, v = map(solver.axis_vector, chart['axes'])
    n = solver.axis_vector(chart['normal_axis'])
    return np.minimum(0, u) + np.minimum(0, v) - np.maximum(0, n) + uv[0] * u + uv[1] * v


def render(out, inputs, assembly, charts, origins, frozen_wall=None):
    """Use the ordinary UV filter, coordinate conflict order, material pass and writer."""
    # Always use the existing selected-group writer, even for packets without a sky veto.
    first = charts[0]
    if not any('export_uv' in c for c in charts):
        first = dict(first, export_uv=[[c['u'], c['v']] for c in first['cells']])
    group = dict(origins=origins)

    def selected_group(packet, **_):
        solver.oriented(packet)
        return dict(groups=[group])

    with patch.object(solver, 'oriented', return_value=(charts, None)):
        with_visible_export(selected_group)([first, *charts[1:]])
    planes = [p for p in inputs.planes if p['id'] != score.parent(frozen_wall)] if frozen_wall else inputs.planes
    material = reassign(charts, group, inputs.rgb, planes)
    out.mkdir()
    pack = out / 'reconstruction.zip'
    write_pack(pack, {p: b.removeprefix('minecraft:') for p, b in group['blocks'].items()}, JAVA_26_3_FORMAT)
    record = dict(assembly, selected=sorted(origins), selected_origins=origins, assigned=sorted(group['assigned']),
                  size=len(group['blocks']), projected_material=material)
    score.save(out / 'assembly.json', record)
    score.save(out / 'oriented-charts.json', dict(charts=charts))
    return pack, record


def evaluate(entry, reference, path, assembly, fixed):
    result, _ = score.score_export(entry, path / 'reconstruction.zip', assembly, reference=reference)
    cells, registered = score._exported_cells(path, assembly, fixed)
    mapped = {xyz: c['block'] for xyz, c in registered.items()}
    return result, cells, registered, geometry_score(mapped, reference.truth, reference.optional)


def run_case(entry, old, folder, baseline, out):
    reference = score.load_reference(entry)
    alignment = old['oracle']
    assembly = score.read(folder / 'assembly.json')
    if score.digest(folder / 'reconstruction.zip') != alignment['pack_sha256']:
        raise ValueError(f'{entry["id"]}: saved pack no longer matches its score')
    chart_list = score.read(folder / 'oriented-charts.json')['charts']
    charts = {chart['id']: chart for chart in chart_list}
    original, _, before, fixed_original = evaluate(entry, reference, folder, assembly, alignment)
    if original != alignment:
        raise ValueError(f'{entry["id"]}: saved pack score changed')
    if alignment['registration_status'] != 'resolved':
        return dict(skipped='unresolved or empty control')
    owners, faces, _ = score.native_reference(entry, reference)
    target_walls = {row['wall'] for row in old['targets']}
    anchors = {}
    for xyz, cell in before.items():
        if cell['chart'] in target_walls or xyz not in reference.truth:
            continue
        _, matched = score._face_matches([np.asarray(cell['quad'])], owners, faces)
        if any(tuple(faces[f]['xyz_world']) == xyz for f in matched):
            anchors.setdefault(cell['chart'], []).append(xyz)
    if not anchors:
        row = dict(skipped='no independent photographed anchor in selected group',
                   selected=assembly['selected'], control=original)
        if len(assembly['selected']) == 1 and assembly['selected'][0] in target_walls:
            # Move the entire singleton in a positive control for translation invariance.
            blocks = score.decoded_pack(folder / 'reconstruction.zip')
            shift = np.asarray([6, 9, 3])
            shifted = {tuple((np.asarray(p) + shift).tolist()): b.removeprefix('minecraft:')
                       for p, b in blocks.items()}
            record = dict(assembly, assigned=[(np.asarray(p) + shift).tolist() for p in assembly['assigned']])
            out.mkdir()
            pack = out / 'shifted-singleton.zip'
            write_pack(pack, shifted, JAVA_26_3_FORMAT)
            moved, aligned = score.score_export(entry, pack, record, reference=reference)
            if (not blocks or blocks.keys() == shifted.keys()
                    or aligned != {p: c['block'] for p, c in before.items()}):
                raise ValueError(f'{entry["id"]}: singleton shift changed registered positions')
            row['singleton_shift'] = dict(local_xyz=shift.tolist(), original_translation=alignment['translation'],
                                          new_translation=moved['translation'], geometry=moved['geometry'])
        return row
    anchor = max(anchors, key=lambda k: len(anchors[k]))
    inputs = score.SourceWallInputs.load(Path(entry['variants']['original']['image']), baseline)
    out.mkdir()
    origins = assembly['selected_origins']
    no_op, _ = render(out / 'identity', inputs, assembly, chart_list, origins)
    if (score.decoded_pack(no_op) != score.decoded_pack(folder / 'reconstruction.zip')
            or score.read(out / 'identity/assembly.json')['assigned'] != assembly['assigned']):
        raise ValueError(f'{entry["id"]}: writer identity control failed')
    rows = {}
    for wall in sorted(target_walls):
        related = [t for t in old['targets'] if t['wall'] == wall]
        chart = charts.get(wall)
        if chart is None:
            rows[wall] = dict(skipped='chart did not establish signed axes')
            continue
        candidate_origins = set()
        for target in related:
            offset = tuple(x - t for x, t in zip(target['expected'], alignment['translation'], strict=True))
            local = np.asarray(score._yaw(offset, (-alignment['yaw_quarters']) % 4))
            candidate_origins.add(tuple((local - cell_offset(chart, target['uv'])).tolist()))
        if len(candidate_origins) != 1:
            rows[wall] = dict(skipped='matched cells disagree on an exact origin', origins=sorted(candidate_origins))
            continue
        (origin,) = candidate_origins
        changed = dict(origins, **{wall: list(origin)})
        _, record = render(out / wall, inputs, assembly, chart_list, changed, frozen_wall=wall)
        result, _, registered, fixed_geometry = evaluate(entry, reference, out / wall, record, alignment)
        registered_by_source = {(c['chart'], tuple(c['uv'])): (xyz, c) for xyz, c in registered.items()}
        own = 0
        for target in related:
            key = wall, tuple(target['uv'])
            xyz, cell = registered_by_source.get(key, (None, None))
            offered = next(c for c in chart['cells'] if (c['u'], c['v']) == key[1])
            if cell and cell['block'] != 'minecraft:' + offered['block_id'].removeprefix('minecraft:'):
                raise ValueError(f'{entry["id"]}/{wall}: material assignment changed a target')
            target['origin_replay'] = dict(registered=xyz, block_id=cell['block'] if cell else None)
            own += xyz == tuple(target['expected'])
        rows[wall] = dict(old_origin=origins.get(wall), exact_origin=origin, own_positions=own,
                          newly_attached=wall not in origins, targets=related,
                          usual_score=result, fixed_geometry=fixed_geometry,
                          paired_at_fixed_alignment=score._paired(before, registered, reference.truth, {wall}))
    return dict(anchor=anchor, anchor_faces=len(anchors[anchor]), anchor_origin=origins[anchor],
                fixed_control=fixed_original, control=original, wall_trials=rows)


def main():
    mark_image_only()
    cv2.setNumThreads(1)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('data', type=Path)
    parser.add_argument('bypass', type=Path)
    parser.add_argument('out', type=Path)
    args = parser.parse_args()
    fixtures = args.data / 'pilot-source-v2/validation'
    prior = score.read(args.bypass / 'summary.json')
    if score.digest(fixtures / 'fixtures.json') != prior['fixtures_sha256']:
        raise ValueError('Fixture selection differs from atlas bypass')
    cases = {e['id']: e for e in score.read(fixtures / 'fixtures.json')['cases']}
    if len(cases) != 48 or any(e['split'] != 'validation' for e in cases.values()):
        raise ValueError('Expected the previously reviewed development-validation cohort')
    args.out.mkdir(parents=True)
    rows = {}
    for name, old in prior['changed_cases'].items():
        rows[name] = run_case(cases[name], old, args.bypass / name / 'oracle',
                              fixtures / 'original' / name, args.out / name)
    score.save(args.out / 'summary.json', dict(fixtures_sha256=prior['fixtures_sha256'],
                bypass_sha256=score.digest(args.bypass / 'summary.json'), cases=rows))


if __name__ == '__main__':
    main()
