"""Re-read frozen exported material IDs on native, independently fitted source quadrilaterals."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference
from benchmark.expanded_wall_rulers import SAMPLES
from benchmark.floating_package_rechecks import native_mask
from benchmark.front100_grid_match_provenance import audited_export
from benchmark.front100_material_transfer import grade
from benchmark.full_block_lattice import atlas, verify_sprite
from benchmark.mobile_surface_evidence import parent
from benchmark.shared_corner_rows import sample
from benchmark.typed_structures import pooled_scores, typed_pack
from engine.geometry import project, UNIT


class SourceRereader:
    def __init__(self, rgb, surfaces, proposals):
        self.rgb = rgb
        self.masks = {p['id']: native_mask(p, (rgb.shape[1], rgb.shape[0])) for p in surfaces['planes']}
        self.grids = {}
        self.cache = {}
        for name, chart in proposals['charts'].items():
            candidates = sorted(chart['scores'].items(), key=lambda pair: (-pair[1]['score'], pair[0]))
            # These source scout scores measure the number, strength and spread of native verified faces.
            keep = [v for _, v in candidates if v['score'] >= .30 and v.get('verified', 0) >= 8
                    and v.get('verified_span_fraction', 0) >= .35 and v.get('H') is not None][:3]
            self.grids[name] = [(np.asarray(c['H']), np.linalg.inv(c['H'])) for c in keep]

    def hit(self, surface, matrix, uv):
        key = surface, matrix.tobytes(), tuple(uv)
        if key in self.cache:
            return self.cache[key]
        quad = project(matrix, UNIT + uv)
        result = None
        if np.isfinite(quad).all() and np.linalg.norm(quad - np.roll(quad, 1, axis=0), axis=-1).min() >= 3.5:
            support = sample(self.masks[surface], project(matrix, SAMPLES + uv), 1)
            if support[3,3] and support.mean() >= .78:
                result = verify_sprite(self.rgb, quad[[3,2,1,0]])
        self.cache[key] = quad.astype('float32'), result
        return self.cache[key]

    def reread(self, cells, packet, *, evidence=None):
        own = {c['id']: np.asarray(c['H']) for c in packet['charts'] if c.get('method') == 'local-atlas-window'}
        original = {c['xyz']: c['block'] for c in cells}
        decisions = {a: {} for a in ('own-ruler', 'source-rulers')}
        for cell in cells:
            cid, uv = cell['chart'], np.asarray(cell['uv'])
            surface = parent(cid)
            if cid not in own or surface not in self.masks:
                continue
            matrix = own[cid]
            quad, direct = self.hit(surface, matrix, uv)
            best = {}
            if direct and direct[2] >= .75:
                label = 'minecraft:' + direct[0]
                decisions['own-ruler'][cell['xyz']] = label
                best[label] = direct[2], quad
            # The projected center and overlap associate a donor with an observed receiver, without world registration.
            center = project(matrix, uv + .5)
            area = cv2.contourArea(quad)
            if area > 0:
                for alt, inverse in self.grids.get(cid, ()):
                    donor_uv = np.floor(project(inverse, center)).astype(int)
                    donor_quad, hit = self.hit(surface, alt, donor_uv)
                    if hit is None or hit[2] < .75:
                        continue
                    overlap, _ = cv2.intersectConvexConvex(quad, donor_quad)
                    if overlap < .7 * area:
                        continue
                    label = 'minecraft:' + hit[0]
                    if label not in best or hit[2] > best[label][0]:
                        best[label] = hit[2], donor_quad
            ranked = sorted(best, key=lambda name: (-best[name][0], name))
            if ranked and (len(ranked) == 1 or best[ranked[0]][0] - best[ranked[1]][0] >= .08):
                decisions['source-rulers'][cell['xyz']] = ranked[0]
                if evidence is not None:
                    evidence[cell['xyz']] = best[ranked[0]][1]
        return original, decisions


def run(job):
    args, entry = job
    marker = entry['id']
    cv2.setNumThreads(1)
    base, harmonic = (root/'original'/marker for root in (args.base, args.harmonic))
    image = Path(entry['variants']['original']['image'])
    assert digest(image) == entry['rgb_sha256']
    proposal_file = args.proposals / (marker + '.json')
    proposals = read(proposal_file)
    handoff = base/'source-handoff/surfaces.json'
    assert proposals['source_sha256'] == entry['rgb_sha256'] and digest(handoff) == proposals['v2_surfaces_sha256']
    assert digest(base/'charts.json') == proposals['v2_charts_sha256']
    reader = SourceRereader(np.asarray(Image.open(image).convert('RGB')), read(handoff), proposals)
    results = {}
    frozen = {}
    summary = dict(id=marker, split=entry['split'], source_sha256=entry['rgb_sha256'], reference_sha256=entry['reference_sha256'],
                   proposals_sha256=digest(proposal_file), source_masks_sha256=digest(handoff), atlas=atlas().provenance)
    for name, path in [('base',base),('harmonic',harmonic)]:
        frozen[name] = source = audited_export(path, entry)
        receipt, cells, _ = source
        original, decisions = reader.reread(cells, read(path/'oriented-charts.json'))
        assigned_local = set(map(tuple, read(path/'assembly.json')['assigned']))
        for option, changed in decisions.items():
            proposed = original | changed
            payload, decoded = typed_pack({p: b.removeprefix('minecraft:') for p,b in proposed.items()})
            assert decoded == proposed and decoded.keys() == original.keys()
            variant = name + '-' + option
            folder = args.out / variant / marker
            folder.mkdir(parents=True, exist_ok=True)
            destination = folder / 'reconstruction.zip'
            destination.write_bytes(payload)
            result = dict(original_pack_sha256=receipt['pack_sha256'], pack_sha256=digest(destination),
                          geometry=receipt['geometry'], registration_status=receipt['registration_status'],
                          translation=receipt['translation'], yaw_quarters=receipt['yaw_quarters'],
                          donors_accepted=len(changed), ids_changed=sum(label!=original[p] for p,label in changed.items()))
            results[variant] = source, result, changed, decoded, assigned_local
    # The asset reader has returned all IDs and the packs are now immutable. Scoring begins here.
    reference = load_reference(entry)
    assert reference.hashes == entry['reference_sha256']
    summary['results'] = {}
    for variant, (source, result, changed, decoded, assigned_local) in results.items():
        grade(entry, source, result, changed, decoded, assigned_local, reference)
        summary['results'][variant] = result
    for name, (receipt, _, _) in frozen.items():
        summary['results'][name] = dict(geometry=receipt['geometry'], scores=receipt['scores'], pack_sha256=receipt['pack_sha256'])
    save(args.out/'cases'/(marker+'.json'), summary)
    print(marker, {k:(v['ids_changed'],v['gained'],v['lost']) for k,v in summary['results'].items() if 'ids_changed' in v},flush=True)
    return summary


def pool(rows):
    pooled = {}
    for name in rows[0]['results']:
        cases = [r['results'][name] for r in rows]
        counts = Counter()
        for r in cases:
            counts.update({key:r[key] for key in ('gained','lost','ids_changed','donors_accepted') if key in r})
        pooled[name] = dict(frames=len(cases), geometry=pooled_scores([r['geometry'] for r in cases]),
                            scores=pooled_scores([r['scores'] for r in cases]), **counts)
    return pooled


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('base','harmonic','proposals','out'):
        parser.add_argument('--'+name, type=Path, required=True)
    parser.add_argument('--case', action='append')
    parser.add_argument('--workers', type=int, default=1)
    parser.add_argument('--reuse', action='store_true', help='Aggregate previously completed receipts for the identical run.')
    args = parser.parse_args()
    entries = read(args.base/'fixtures.json')['cases']
    if args.case:
        requested = set(args.case)
        entries = [e for e in entries if e['id'] in requested]
        assert len(entries) == len(requested)
    previous = []
    if args.reuse:
        for entry in entries.copy():
            path = args.out/'cases'/(entry['id']+'.json')
            if path.exists():
                old = read(path)
                assert old['source_sha256'] == entry['rgb_sha256'] and old['reference_sha256'] == entry['reference_sha256']
                assert digest(args.proposals / (entry['id'] + '.json')) == old['proposals_sha256']
                for name, root in [('base', args.base), ('harmonic', args.harmonic)]:
                    assert digest(root/'original'/entry['id']/'reconstruction.zip') == old['results'][name]['pack_sha256']
                    for option in ('own-ruler', 'source-rulers'):
                        arm = name + '-' + option
                        assert digest(args.out/arm/entry['id']/'reconstruction.zip') == old['results'][arm]['pack_sha256']
                previous.append(old)
                entries.remove(entry)
    with ProcessPoolExecutor(max_workers=args.workers) as executor:
        rows = previous + list(executor.map(run, [(args,entry) for entry in entries]))
    groups = {'all': rows}
    groups.update({s:[r for r in rows if r['split']==s] for s in sorted({r['split'] for r in rows})})
    save(args.out/'summary.json', {k:pool(v) for k,v in groups.items()})
    print('Completed',len(rows),flush=True)


if __name__ == '__main__':
    main()
