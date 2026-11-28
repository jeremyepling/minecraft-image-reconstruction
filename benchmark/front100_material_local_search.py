"""Re-read a source-visible face with a bounded local crop search at frozen harmonic positions."""
import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference
from benchmark.expanded_wall_rulers import SAMPLES
from benchmark.front100_grid_match_provenance import audited_export
from benchmark.front100_material_reread import SourceRereader, pool
from benchmark.front100_material_transfer import grade
from benchmark.full_block_lattice import verify_sprite
from benchmark.mobile_surface_evidence import parent
from benchmark.shared_corner_rows import sample
from benchmark.typed_structures import typed_pack
from engine.geometry import project, UNIT


def local_label(matrix, uv, rgb, mask):
    # Adjacent and centered scale probes must agree. Each samples a full source quadrilateral.
    center = uv + .5
    grid = UNIT - .5
    points = SAMPLES - .5
    probes = [(1., (x, y)) for x in (-.125, 0., .125) for y in (-.125, 0., .125) if x or y]
    probes += [(scale, (0., 0.)) for scale in (.90, 1.10)]
    votes = defaultdict(list)
    for scale, shift in probes:
        quad = project(matrix, center + shift + scale * grid)
        support = sample(mask, project(matrix, center + shift + scale * points), 1)
        if not support[3, 3] or support.mean() < .78:
            continue
        hit = verify_sprite(rgb, quad[[3,2,1,0]])
        if hit and hit[2] >= .75:
            votes[hit[0]].append((hit[2], quad.astype('float32')))
    # Require a repeat observation and separation from the strongest competing ID.
    supported = sorted((max(c for c,_ in rows), label) for label,rows in votes.items() if len(rows)>=2)
    if supported:
        corr, label = supported[-1]
        rival = max((c for name,rows in votes.items() if name!=label for c,_ in rows), default=0.)
        if corr>=.82 and corr-rival>=.08:
            return 'minecraft:'+label, max(votes[label], key=lambda item:item[0])[1]
    return None


def run(job):
    args, entry = job
    cv2.setNumThreads(1)
    marker = entry['id']
    source_path = Path(entry['variants']['original']['image'])
    assert digest(source_path) == entry['rgb_sha256']
    base = args.base/'original'/marker
    folder = args.harmonic/'original'/marker
    proposals = read(args.proposals/(marker+'.json'))
    masks = base/'source-handoff/surfaces.json'
    assert proposals['source_sha256'] == entry['rgb_sha256'] and digest(masks) == proposals['v2_surfaces_sha256']
    rgb = np.asarray(Image.open(source_path).convert('RGB'))
    reader = SourceRereader(rgb, read(masks), proposals)
    source = audited_export(folder, entry)
    receipt, cells, _ = source
    packet = read(folder/'oriented-charts.json')
    original, decisions = reader.reread(cells, packet)
    verified = decisions['source-rulers']
    charts = {c['id']: np.asarray(c['H']) for c in packet['charts'] if c.get('method')=='local-atlas-window'}
    changed = dict(verified)
    local = {}
    attempted = 0
    for cell in cells:
        cid, xyz, uv = cell['chart'], cell['xyz'], np.asarray(cell['uv'])
        surface = parent(cid)
        if xyz in verified or cid not in charts or surface not in reader.masks:
            continue
        quad, _ = reader.hit(surface, charts[cid], uv)
        if np.linalg.norm(quad - np.roll(quad,1,axis=0), axis=-1).min() < 8.:
            continue
        attempted += 1
        result = local_label(charts[cid], uv, rgb, reader.masks[surface])
        if result:
            changed[xyz], best_quad = result
            local[xyz] = best_quad.round(3).tolist()
    proposed = original | changed
    payload, decoded = typed_pack({p:b.removeprefix('minecraft:') for p,b in proposed.items()})
    assert decoded == proposed and decoded.keys() == original.keys()
    output = args.out/'pack'/marker
    output.mkdir(parents=True, exist_ok=True)
    dest = output/'reconstruction.zip'
    dest.write_bytes(payload)
    save(output/'local-donors.json.gz', [[*xyz,changed[xyz],quad] for xyz,quad in sorted(local.items())])
    reference = load_reference(entry)
    assert reference.hashes == entry['reference_sha256']
    assigned = set(map(tuple, read(folder/'assembly.json')['assigned']))
    def evaluate(active, assigned_ids):
        result = dict(original_pack_sha256=receipt['pack_sha256'], geometry=receipt['geometry'],
                      registration_status=receipt['registration_status'], translation=receipt['translation'],
                      yaw_quarters=receipt['yaw_quarters'], ids_changed=sum(original[k]!=v for k,v in active.items()),
                      donors_accepted=len(active))
        grade(entry, source, result, active, assigned_ids, assigned, reference)
        return result
    original_result = dict(geometry=receipt['geometry'], scores=receipt['scores'], pack_sha256=receipt['pack_sha256'])
    original_transfer = evaluate(verified, original | verified)
    candidate = evaluate(changed, decoded)
    candidate['pack_sha256'] = digest(dest)
    row = dict(id=marker, split=entry['split'], source_sha256=entry['rgb_sha256'], reference_sha256=reference.hashes,
               local_searched=attempted, local_donors=len(local), results={'harmonic':original_result,
               'harmonic-source-rulers':original_transfer, 'harmonic-with-local-search':candidate})
    save(args.out/'cases'/(marker+'.json'),row)
    print(marker,attempted,len(local),candidate['gained']-original_transfer['gained'],
          candidate['lost']-original_transfer['lost'], flush=True)
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('base','harmonic','proposals','out'):
        parser.add_argument('--'+name, required=True, type=Path)
    parser.add_argument('--case', action='append')
    parser.add_argument('--workers', type=int, default=1)
    parser.add_argument('--reuse', action='store_true')
    args = parser.parse_args()
    entries = read(args.base/'fixtures.json')['cases']
    if args.case:
        entries = [e for e in entries if e['id'] in args.case]
        assert len(entries)==len(set(args.case))
    previous = []
    if args.reuse:
        for e in entries.copy():
            path = args.out/'cases'/(e['id']+'.json')
            if path.exists():
                row = read(path)
                assert row['source_sha256'] == e['rgb_sha256'] and row['reference_sha256']==e['reference_sha256']
                assert digest(args.harmonic/'original'/e['id']/'reconstruction.zip') == row['results']['harmonic']['pack_sha256']
                assert digest(args.out/'pack'/e['id']/'reconstruction.zip') == row['results']['harmonic-with-local-search']['pack_sha256']
                previous.append(row)
                entries.remove(e)
    with ProcessPoolExecutor(max_workers=args.workers) as executor:
        rows = previous+list(executor.map(run,[(args,e) for e in entries]))
    groups = {'all':rows}
    groups.update({s:[r for r in rows if r['split']==s] for s in sorted({r['split'] for r in rows})})
    save(args.out/'summary.json',{k:pool(v) for k,v in groups.items()})
    print('Completed',len(rows))


if __name__ == '__main__':
    main()
