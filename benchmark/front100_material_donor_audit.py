"""Verify photographed donor ownership for exact-ID gains on frozen source-only exports."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_score_validation import _native_owners
from benchmark.front100_grid_match_provenance import audited_export, face_overlap, owner_counts
from benchmark.front100_material_reread import SourceRereader
from benchmark.front100_material_transfer import world
from benchmark.mask_blocks import decoded_pack


def audit(job):
    args, entry = job
    cv2.setNumThreads(1)
    marker = entry['id']
    records = read(args.reread/'cases'/(marker+'.json'))
    source_path = Path(entry['variants']['original']['image'])
    assert digest(source_path) == entry['rgb_sha256'] == records['source_sha256']
    proposals = args.proposals/(marker+'.json')
    assert digest(proposals) == records['proposals_sha256']
    base = args.base/'original'/marker
    masks = base/'source-handoff/surfaces.json'
    assert digest(masks) == records['source_masks_sha256']
    reader = None
    frame = Path(entry['frame'])
    for filename, sha in entry['reference_sha256'].items():
        assert digest(frame/filename) == sha
    labels = read(frame/'labels.json')
    blocks = {tuple(b['xyz_world']): b['block_id'] for b in labels['blocks']}
    with np.load(frame/'labels.npz') as raster:
        ids = raster['face_id']
        _native_owners(labels, ids, raster['depth_z'], read(frame/'camera.json'))

    @lru_cache(maxsize=None)
    def attribution(quad_bytes):
        quad = np.frombuffer(quad_bytes, dtype='float32').reshape(4,2)
        counts = owner_counts(quad, ids)
        total = sum(counts.values())
        dominant = max(counts, key=counts.get, default=0)
        quality = {}
        for k in counts:
            if k:
                face = labels['faces'][k-1]
                pos = tuple(face['xyz_world'])
                quality.setdefault(pos,[0.,0.])
                quality[pos][0] += counts[k]/total
                quality[pos][1] = max(quality[pos][1], face_overlap(quad, face)[0])
        material = blocks[tuple(labels['faces'][dominant-1]['xyz_world'])] if dominant else None
        return quality, material

    summary = dict(id=marker, split=entry['split'], arms={})
    for arm, root in [('base', args.base), ('harmonic', args.harmonic)]:
        folder = root/'original'/marker
        result = records['results'][arm+'-source-rulers']
        counters = {name: Counter() for name in ('gained','lost','changed')}
        if result['ids_changed']:
            receipt, cells, _ = audited_export(folder, entry)
            pack = args.reread/(arm+'-source-rulers')/marker/'reconstruction.zip'
            assert digest(pack) == result['pack_sha256']
            target = decoded_pack(pack)
            changed = [c for c in cells if target[c['xyz']] != c['block']]
            assert len(changed) == result['ids_changed']
            if reader is None:
                reader = SourceRereader(np.asarray(Image.open(source_path).convert('RGB')), read(masks), read(proposals))
            traces = {}
            _, decisions = reader.reread(changed, read(folder/'oriented-charts.json'), evidence=traces)
            assert decisions['source-rulers'] == {c['xyz']: target[c['xyz']] for c in changed}
            for c in changed:
                xyz = c['xyz']
                registered = receipt['registration_status'] == 'resolved'
                position = world(xyz, receipt) if registered else None
                new, old = target[xyz], c['block']
                truth = blocks.get(position)
                tags = ['changed']
                if truth == new:
                    tags.append('gained')
                if truth == old:
                    tags.append('lost')
                donor_quality, native_material = attribution(traces[xyz].astype('float32').tobytes())
                recipient_quality, _ = attribution(np.asarray(c['quad'], dtype='float32').tobytes())
                for key in tags:
                    counts = counters[key]
                    counts['all'] += 1
                    counts['dominant_donor_native_id_correct'] += native_material == new
                    counts['old_id_correct_for_donor'] += native_material == old
                    counts['registered_at_true_occupied_position'] += truth is not None
                    for name, quality in [('donor',donor_quality),('recipient',recipient_quality)]:
                        share, iou = quality.get(position, (0.,0.))
                        if share == 0:
                            category = 'zero_credited_pixels'
                        elif share < .5:
                            category = 'minority_credited_pixels'
                        elif iou < .5:
                            category = 'majority_credited_pixels_partial_quad'
                        else:
                            category = 'majority_credited_pixels_full_face_iou'
                        counts[name+'_'+category] += 1
            for name in ('gained','lost'):
                assert counters[name]['all'] == result[name]
        summary['arms'][arm] = counters
    save(args.out/'cases'/(marker+'.json'), summary)
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('base','harmonic','proposals','reread','out'):
        parser.add_argument('--'+name, required=True, type=Path)
    parser.add_argument('--case', action='append')
    parser.add_argument('--workers', type=int, default=1)
    args = parser.parse_args()
    entries = read(args.base/'fixtures.json')['cases']
    if args.case:
        requested = set(args.case)
        entries = [e for e in entries if e['id'] in requested]
        assert len(requested) == len(entries)
    with ProcessPoolExecutor(max_workers=args.workers) as executor:
        rows = list(executor.map(audit, [(args,e) for e in entries]))
    groups = {'all': rows}
    groups.update({s:[r for r in rows if r['split']==s] for s in sorted({r['split'] for r in rows})})
    totals = {}
    for name, subset in groups.items():
        totals[name] = {}
        for arm in ('base','harmonic'):
            totals[name][arm] = {}
            for key in ('gained','lost','changed'):
                counter = Counter()
                for row in subset:
                    counter.update(row['arms'][arm][key])
                totals[name][arm][key] = dict(counter)
    save(args.out/'summary.json', totals)
    print('Verified',len(rows),'frames')


if __name__ == '__main__':
    main()

