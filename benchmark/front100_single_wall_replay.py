"""Replay one image-only wall proposal through the ordinary Front 100 assembler and evaluator."""
import argparse
from pathlib import Path
from shutil import copyfile, copytree
from tempfile import TemporaryDirectory

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import SOURCE, digest, read, save
from benchmark.expanded_wall_rulers import resample
from benchmark.floating_cloud_replay import check_handoff
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import native_mask, border_filter
from benchmark.floating_selective_replay import assemble_arm
from benchmark.front100_single_plane_fit import judge, refine, template_proposals
from benchmark.mask_blocks import decoded_pack
from engine.floating_sky import sky_support
from runtime.mode import image_only


FRAMES = ('front-014-vault-full-noon', 'front-055-windmill-full-noon')
CONTROLS = ('front-070-vault-full-noon', 'front-013-windmill-full-noon')
ARMS = ('noop', 'da3-seed', 'native', 'selected', 'verified')


def fit_packet(charts, planes, other_charts, other_planes, rgb):
    # The two demonstration images were frozen before fitting. Use the largest incumbent vertical chart.
    old = max((c for c in charts if abs(c['normal_camera'][1]) < .67), key=lambda c:len(c['cells']))
    masks = {p['id']: native_mask(p, rgb.shape[1::-1]) for p in planes if p['id'] == old['id']}
    initial = masks[old['id']]
    other_masks = {p['id']:native_mask(p, rgb.shape[1::-1]) for p in other_planes
                   if p['id'] in {c['id'] for c in other_charts} and abs(p['normal_camera'][1]) < .67}
    matching = [(np.sum(mask & initial)/max(1, np.sum(mask | initial)), key) for key,mask in other_masks.items()]
    iou, best_id = max(matching)
    mask = other_masks[best_id]
    points = np.column_stack(np.where(mask)[::-1])+.5
    seeds = [('v2-grid',np.asarray(old['H']))]
    winner = next(c for c in other_charts if c['id'] == best_id)
    seeds.append(('da3-grid', np.asarray(winner['H'])))
    new, details = template_proposals(rgb, mask)
    seeds.extend(new)
    print(f"  {old['id']} -> {best_id}: {len(new)} native proposals", flush=True)
    scores = {}
    bank = dict(seeds)
    for name, h in seeds:
        metric, checks = judge(h, points[::4], mask, rgb)
        scores[name] = dict(score=metric, H=h.tolist(), **checks)
    order = sorted(bank, key=lambda name: -scores[name]['score'])
    for key in order[:3]:
        updated = refine(bank[key], mask, rgb, points[::4])
        if updated is not None:
            name = key+'-refit'
            metric, checks = judge(updated, points[::4], mask, rgb)
            scores[name] = dict(score=metric, H=updated.tolist(), **checks)
            bank[name] = updated
    native = [name for name in bank if name.startswith('native-')]
    selected = max(bank, key=lambda name:scores[name]['score'])
    native_best = max(native, key=lambda name:scores[name]['score']) if native else None
    choices = {'da3-seed':'da3-grid', 'native':native_best, 'selected':selected, 'verified':selected}
    sky = sky_support(Image.fromarray(rgb))
    output = {'noop':old}
    for arm, key in choices.items():
        if key is None:
            output[arm] = old
            continue
        seed = {k:v for k,v in old.items() if k != 'export_uv'}
        changed = resample(seed, bank[key], mask, rgb, points)
        if arm == 'verified':
            changed['cells'] = [c for c in changed['cells'] if not c['fallback']]
        output[arm] = border_filter([changed], sky)[0][0]
    audit = dict(active=old['id'], partition=best_id, mask_iou=float(iou), pixels=int(mask.sum()),
                 candidates=scores, choices=choices, **details)
    return old['id'], output, audit


def run(entry, fixtures, baseline, da3, out):
    cid = entry['id']
    path = Path(entry['variants']['original']['image'])
    source, other = (root/'original'/cid for root in (baseline, da3))
    if digest(path) != entry['rgb_sha256']:
        raise ValueError('Mismatched source image')
    row = read(source/'case.json')
    with image_only():
        packet = read(source/'charts.json')
        da3_packet = read(other/'charts.json')
        for folder, handoff in ((source,packet), (other,da3_packet)):
            if digest(folder/'charts.json') != read(folder/'case.json')['charts_sha256']:
                raise ValueError('Mismatched chart packet')
            check_handoff(handoff, folder/'source-handoff', entry['rgb_sha256'])
        rgb = np.asarray(Image.open(path).convert('RGB'))
        planes = read(source/'source-handoff/surfaces.json')['planes']
        other_planes = read(other/'source-handoff/surfaces.json')['planes']
        active, fitted, audit = fit_packet(packet['charts'], planes, da3_packet['charts'], other_planes, rgb)
    save(out/'predictions'/f'{cid}.json', dict(audit, source_sha256=entry['rgb_sha256'],
         ordinary_sha256=digest(source/'charts.json'), da3_sha256=digest(other/'charts.json'),
         ordinary_surfaces_sha256=digest(source/'source-handoff/surfaces.json'),
         da3_surfaces_sha256=digest(other/'source-handoff/surfaces.json')))
    print(cid, audit['choices'], flush=True)
    for arm in ARMS:
        target = out/arm/'original'/cid
        target.parent.mkdir(parents=True, exist_ok=True)
        if not (out/arm/'fixtures.json').exists():
            copyfile(fixtures, out/arm/'fixtures.json')
        with image_only(), TemporaryDirectory(dir=target.parent) as scratch:
            changed = dict(packet, charts=[fitted[arm] if c['id']==active else c for c in packet['charts']])
            temp = Path(scratch)/'export'
            assembly = assemble_arm(changed, planes, rgb, {}, 2.5, temp, save_trace=True)
            save(temp/'charts.json', changed)
            copytree(temp, target, dirs_exist_ok=True)
        if arm == 'noop' and (read(target/'assembly.json') != read(source/'assembly.json') or
                              decoded_pack(target/'reconstruction.zip') != decoded_pack(source/'reconstruction.zip')):
            raise ValueError('No-op differs from ordinary assembly')
        score, aligned = score_export(entry, target/'reconstruction.zip', assembly)
        save(target/'aligned-placements.json.gz', [[*k,b] for k,b in sorted(aligned.items())])
        save(target/'case.json', dict(row, score=score, arm=arm, charts_sha256=digest(target/'charts.json'),
            assembly_sha256=digest(target/'assembly.json'), oriented_charts_sha256=digest(target/'oriented-charts.json'),
            stages=dict(row['stages'], selected_charts=len(assembly['selected']),
                        recorded_joins=len(assembly['joins']), oriented_charts=len(read(target/'oriented-charts.json')['charts']))))
        print(arm, cid, score['geometry']['strict'], score['scores']['material'], flush=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--fixtures', type=Path, default=SOURCE/'front100-perfect-handoffs/baseline/fixtures.json')
    p.add_argument('--baseline', type=Path, default=SOURCE/'front100-expanded-split-border-20261128')
    p.add_argument('--da3', type=Path, default=SOURCE/'front100-pretrained-pilot/depth/candidate')
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--frame', choices=FRAMES+CONTROLS, required=True)
    a = p.parse_args()
    cv2.setNumThreads(1)
    entry = next(e for e in read(a.fixtures)['cases'] if e['id']==a.frame)
    run(entry, a.fixtures, a.baseline, a.da3, a.out)
