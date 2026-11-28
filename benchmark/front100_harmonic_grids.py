"""Test independent full-tile hypotheses before a densely sampled chart reaches assembly."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from shutil import copyfile, copytree
from tempfile import TemporaryDirectory

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import SOURCE, digest, read, save
from benchmark.expanded_wall_rulers import jacobian, resample
from benchmark.floating_cloud_replay import check_handoff
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import native_mask, border_filter
from benchmark.floating_selective_replay import assemble_arm
from benchmark.front100_single_plane_fit import judge, refine, template_proposals
from benchmark.mask_blocks import decoded_pack
from engine.floating_sky import sky_support
from engine.geometry import project
from runtime.mode import image_only


ARMS = ('noop', 'harmonic', 'harmonic-verified')


def area_at(h, point):
    uv = project(np.linalg.inv(h), point)
    return abs(np.linalg.det(jacobian(h, uv)))


def child_support(chart, mask):
    """Limit a split component to the photographed parent pixels in its source-supported UV cells."""
    y,x = np.nonzero(mask)
    h = np.asarray(chart['H'])
    uv = np.floor(project(np.linalg.inv(h),np.column_stack((x,y))+.5)).astype(np.int64)
    cells = np.asarray(chart.get('export_uv',[(c['u'],c['v']) for c in chart['cells']]),dtype=np.int64)
    if not len(cells):
        return np.zeros_like(mask)
    row_dtype = np.dtype((np.void, 2*uv.itemsize))
    take = np.isin(np.ascontiguousarray(uv).view(row_dtype).ravel(),
                   np.ascontiguousarray(cells).view(row_dtype).ravel())
    result = np.zeros_like(mask)
    result[y[take],x[take]] = True
    return result


def candidate(chart, all_charts, plane, rgb, sky, *, child=False, repeat=False):
    mask = native_mask(plane, rgb.shape[1::-1])
    if child:
        mask = child_support(chart, mask)
        if mask.sum()<512:
            return chart, chart, dict(old_cells=len(chart['cells']),selected=None,reason='small child footprint',scores={})
    sample = np.column_stack(np.where(mask)[::-1])[::4]+.5
    at = np.median(sample, axis=0)
    old = np.asarray(chart['H'])
    old_area = area_at(old, at)
    bank, meta = {}, {}
    # Use finer rectification for smaller photographed units and coarser rectification
    # for very large individual blocks. Neither uses the incumbent pitch.
    for scale in (.38, .25):
        offers, detail = template_proposals(rgb, mask, scale,repeat=repeat)
        meta[str(scale)] = detail
        bank.update({f'{scale}-{name}':h for name,h in offers})
    for prefix, peer in all_charts:
        if np.dot(peer['normal_camera'], chart['normal_camera']) >= .94:
            bank[f'{prefix}-{peer["id"]}'] = np.asarray(peer['H'])
    scores = {}
    for key,h in list(bank.items()):
        ratio = area_at(h, at)/max(1., old_area)
        if not 2.0 <= ratio <= 800:
            del bank[key]
            continue
        score, details = judge(h, sample, mask, rgb)
        scores[key] = dict(score=score, area_ratio=ratio, H=h.tolist(), **details)
    for key in sorted(bank, key=lambda n:-scores[n]['score'])[:3]:
        if scores[key].get('verified', 0) < 3:
            continue
        h = refine(bank[key], mask, rgb, sample)
        if h is None:
            continue
        name = key+'-refit'
        score, details = judge(h, sample, mask, rgb)
        scores[name] = dict(score=score, area_ratio=area_at(h,at)/max(1.,old_area), H=h.tolist(), **details)
        bank[name] = h
    eligible = [key for key,v in scores.items() if v['score'] >= .12 and v['area_ratio']>=2
                and v.get('verified',0) >= max(4, .30*v.get('tested',0)) and v['verified_span_fraction']>=.35]
    choice = max(eligible,key=lambda key:scores[key]['score'],default=None)
    log = dict(old_cells=len(chart['cells']), old_area=old_area, mask_pixels=int(mask.sum()),
               selected=choice, scores=scores, rectifiers=meta)
    if choice is None:
        return chart, chart, log
    points = np.column_stack(np.where(mask)[::-1])+.5
    seed = {k:v for k,v in chart.items() if k != 'export_uv'}
    new = resample(seed, bank[choice], mask, rgb, points)
    matched = dict(new,cells=[c for c in new['cells'] if not c['fallback']])
    ordinary, verified = border_filter([new, matched], sky)[0]
    log.update(ordinary_cells=len(ordinary['cells']), verified_cells=len(verified['cells']))
    return ordinary, verified, log


def freeze(entry, baseline, alternate, out, split_from=None, repeat=False):
    cid = entry['id']
    folder = baseline/'original'/cid
    da3 = alternate/'original'/cid if alternate else None
    path = Path(entry['variants']['original']['image'])
    if digest(path)!=entry['rgb_sha256']:
        raise ValueError('Source fingerprint differs')
    packet = read(folder/'charts.json')
    second = read(da3/'charts.json') if da3 else {'charts':[]}
    for d,p in ([(folder,packet),(da3,second)] if da3 else [(folder,packet)]):
        check_handoff(p, d/'source-handoff', entry['rgb_sha256'])
        if digest(d/'charts.json')!=read(d/'case.json')['charts_sha256']:
            raise ValueError('Source chart fingerprint differs')
    planes = read(folder/'source-handoff/surfaces.json')['planes']
    by_id = {p['id']:p for p in planes}
    all_charts = [(n,c) for n,p in (('v2',packet),('da3',second)) for c in p['charts']]
    rgb = np.asarray(Image.open(path).convert('RGB'))
    sky = sky_support(Image.fromarray(rgb))
    new, strict, logs = [], [], {}
    prior = {}
    if split_from is not None:
        parent = split_from/'harmonic/original'/cid/'charts.json'
        old_log = read(split_from/'predictions'/f'{cid}.json')
        if old_log['source_sha256']!=entry['rgb_sha256'] or old_log['v2_charts_sha256']!=digest(folder/'charts.json'):
            raise ValueError('Prior source inputs differ')
        prior = {c['id']:c for c in read(parent)['charts']}
        logs.update(old_log['charts'])
    for c in packet['charts']:
        root = c['id'].partition('~p')[0]
        is_child = split_from is not None and root != c['id'] and root in by_id
        if c['id'] in logs and c['id'] in prior and (not repeat or logs[c['id']]['selected'] is not None):
            updated = checked = prior[c['id']]
        elif ((c['id'] in by_id or is_child) and len(c['cells'])>=192 and c['confidence']<.15
                and abs(c['normal_camera'][1])<.67):
            updated, checked, detail = candidate(c, all_charts, by_id[root if is_child else c['id']], rgb, sky, child=is_child,repeat=repeat)
            detail['split_child'] = is_child
            detail['repeat_fit'] = repeat
            logs[c['id']] = detail
            print(cid, c['id'], detail['selected'], detail.get('ordinary_cells'), flush=True)
        else:
            updated = checked = c
        new.append(updated)
        strict.append(checked)
    save(out/'predictions'/f'{cid}.json',dict(source_sha256=entry['rgb_sha256'], charts=logs,
         v2_charts_sha256=digest(folder/'charts.json'), da3_charts_sha256=digest(da3/'charts.json') if da3 else None,
         v2_surfaces_sha256=digest(folder/'source-handoff/surfaces.json')))
    return (packet, dict(packet,charts=new), dict(packet,charts=strict)), planes, rgb


def run(entry, args):
    cid = entry['id']
    cv2.setNumThreads(1)
    with image_only():
        packets, planes, rgb = freeze(entry,args.baseline,args.da3,args.out,args.split_from,args.repeat)
    src = args.baseline/'original'/cid
    row = read(src/'case.json')
    for arm,packet in zip(ARMS, packets,strict=True):
        if args.single and arm != 'harmonic':
            continue
        dst = args.out/arm/'original'/cid
        dst.parent.mkdir(parents=True,exist_ok=True)
        if not (args.out/arm/'fixtures.json').exists():
            copyfile(args.fixtures,args.out/arm/'fixtures.json')
        if args.single and packet == packets[0]:
            dst.mkdir(exist_ok=True)
            for name in ('charts.json','assembly.json','oriented-charts.json','reconstruction.zip','aligned-placements.json.gz'):
                copyfile(src/name, dst/name)
            save(dst/'case.json',dict(row, arm=arm, carried_forward=True))
            continue
        with TemporaryDirectory(dir=dst.parent) as scratch, image_only():
            temp = Path(scratch)/'export'
            assembly = assemble_arm(packet,planes,rgb,{},2.5,temp,save_trace=True)
            save(temp/'charts.json',packet)
            copytree(temp,dst,dirs_exist_ok=True)
        if arm=='noop' and (read(dst/'assembly.json')!=read(src/'assembly.json') or
                            decoded_pack(dst/'reconstruction.zip')!=decoded_pack(src/'reconstruction.zip')):
            raise ValueError('No-op export differs')
        score, aligned = score_export(entry,dst/'reconstruction.zip',assembly)
        save(dst/'aligned-placements.json.gz',[[*k,b] for k,b in sorted(aligned.items())])
        stages = dict(row['stages'],selected_charts=len(assembly['selected']), recorded_joins=len(assembly['joins']),
                      oriented_charts=len(read(dst/'oriented-charts.json')['charts']))
        save(dst/'case.json',dict(row, score=score, stages=stages, arm=arm, charts_sha256=digest(dst/'charts.json'),
             assembly_sha256=digest(dst/'assembly.json'), oriented_charts_sha256=digest(dst/'oriented-charts.json')))
        print(cid, arm,score['geometry']['strict'],score['scores']['material']['correct'],flush=True)


def worker(params):
    run(*params)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--fixtures',type=Path,default=SOURCE/'front100-perfect-handoffs/baseline/fixtures.json')
    p.add_argument('--baseline',type=Path,default=SOURCE/'front100-expanded-split-border-20261128')
    p.add_argument('--da3',type=Path,default=SOURCE/'front100-pretrained-pilot/depth/candidate')
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--frame',nargs='+',required=True,help='Identifiers in evaluation order, or all')
    p.add_argument('--v2-only',action='store_true')
    p.add_argument('--single',action='store_true',help='Emit only the production-shaped candidate and carry identical packets forward')
    p.add_argument('--split-from',type=Path,help='Reuse parent proposals and also fit supported split-child footprints')
    p.add_argument('--repeat',action='store_true',help='Try shared whole-sprite center fits only where the previous bank abstained')
    p.add_argument('--workers',type=int,default=1)
    args=p.parse_args()
    cv2.setNumThreads(1)
    if args.v2_only:
        args.da3=None
    if args.split_from and not (args.v2_only and args.single):
        p.error('--split-from requires --v2-only and --single')
    if args.repeat and not args.split_from:
        p.error('--repeat requires an existing source-only proposal bank')
    entries={e['id']:e for e in read(args.fixtures)['cases']}
    order=list(entries) if args.frame==['all'] else args.frame
    for arm in (('harmonic',) if args.single else ARMS):
        (args.out/arm).mkdir(parents=True,exist_ok=True)
        copyfile(args.fixtures,args.out/arm/'fixtures.json')
    jobs=[(entries[name],args) for name in order]
    if args.workers==1:
        for job in jobs:
            worker(job)
    else:
        with ProcessPoolExecutor(args.workers) as pool:
            list(pool.map(worker,jobs))
