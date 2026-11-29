"""Reference-only wall-grid interventions on frozen Appearance Grid source packets."""
import argparse
import os
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from tempfile import TemporaryDirectory

os.environ.update(OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1', OMP_NUM_THREADS='1')
import cv2
import numpy as np
from PIL import Image
from benchmark.expanded_baseline import ROOT, SOURCE, digest, read, save
from benchmark.expanded_scores import load_reference
from benchmark.floating_cloud_replay import check_handoff
from benchmark.floating_expanded_run import score_export
from benchmark.floating_selective_replay import assemble_arm
from benchmark.mask_blocks import decoded_pack
from benchmark.floating_current_grid_transforms import COMBINATIONS

HEAD = SOURCE / 'floating-grid-headroom-round'
OUT = ROOT / 'runs/current-grid-factorial'
BANK = HEAD / 'grid-bank/guard-new-layouts/appearance'
ATLAS_RUN = SOURCE / 'floating-grid-depth-next-round/atlas'
EXACT = HEAD / 'headroom/new-layouts'
FALLBACK = ROOT / 'benchmark/reviews/floating-selected-wall-orientation/verification.json.gz'
ARMS = ('source', 'dimensions', 'directions', 'origin', 'membership', 'chart-bundle',
        'exact-in-observed-masks', 'exact-all-visible-walls', *COMBINATIONS,
        'grouped-source-offers', 'grouped-bundle-offers', 'grouped-native-full', 'prune-membership', 'extend-membership',
        'add-ungridded-masks', 'add-missing-planes', 'add-masks-and-planes')


TRANSFER_ARMS = ('source','dimensions','directions','origin','membership','chart-bundle',
                 'exact-in-observed-masks','exact-all-visible-walls','prune-membership','extend-membership',
                 'add-ungridded-masks','add-missing-planes','add-masks-and-planes')
TRANSFER_IDS = ('front-075-portico-full-afternoon', 'front-080-gabled-hall-full-afternoon',
                'front-081-crane-full-afternoon')


def selection(transfer, fallback=False):
    if fallback:
        bank=HEAD / 'grid-bank/guard-additional-views/appearance'
        wanted={r['id'] for r in read(FALLBACK)['ordinary_replays']}
    elif transfer:
        bank=HEAD / 'grid-bank/guard-afternoon-full/appearance'
        wanted=set(TRANSFER_IDS)
    else:
        bank=BANK
        wanted=None
    cases=read(bank/'fixtures.json')['cases']
    return bank,[e for e in cases if wanted is None or e['id'] in wanted]


def expected(case, source, transfer, fallback):
    name = case['id']
    experiment = ATLAS_RUN / ('fixed-additional-views' if fallback else 'combined-afternoon-full' if transfer else 'fixed-layouts')
    measured = read(experiment / 'results.json.gz')
    bank,_=selection(transfer,fallback)
    assert measured['fixture_sha256'] == digest(bank/'fixtures.json')
    row = next(r for r in measured['cases'] if r['id'] == name)
    assert row['source_sha256'] == case['rgb_sha256']
    score = row['trials']['projected-consensus']['score']
    current = next((r['score'] for r in read(FALLBACK)['ordinary_replays'] if r['id'] == name), score)
    targets = [experiment / 'projected-consensus' / name,
               SOURCE / 'floating-appearance-grid-promotion/anchored-replay-integrity' / ('additional-views' if fallback else 'new-layouts') / name,
               source]
    pack = next(d/'reconstruction.zip' for d in targets if (d/'reconstruction.zip').is_file()
                and digest(d/'reconstruction.zip') == score['pack_sha256'])
    return current, pack


def verify_source(folder,current,target_pack):
    record=read(folder/'result.json')
    if decoded_pack(folder/'reconstruction.zip') != decoded_pack(target_pack):
        raise ValueError(f'Current source replay differs from measured local pack at {folder}')
    for key in ('geometry','scores','translation','registration_status','yaw_quarters'):
        if record['score'][key]!=current[key]:
            raise ValueError(f'Current source score differs for {key} at {folder}')


def cached(folder,entry,arm,source_hash,target_pack,current):
    if not (folder/'result.json').is_file():
        return False
    record=read(folder/'result.json')
    assert (record['id'],record['arm'],record['source_sha256'],record['packet_sha256']) == (
        entry['id'],arm,entry['rgb_sha256'],source_hash)
    assert record['measured_source_pack_sha256']==digest(target_pack)
    assert record['score']['pack_sha256']==digest(folder/'reconstruction.zip')
    assert record['score']['reference_sha256']==entry['reference_sha256']
    for name in ('charts.json','oriented-charts.json','assembly.json','aligned.json.gz'):
        assert (folder/name).is_file(), (folder,name)
    if arm=='source':
        verify_source(folder,current,target_pack)
    return True


def replay(args):
    entry, arms, transfer, fallback = args
    cv2.setNumThreads(1)
    cid = entry['id']
    bank, _ = selection(transfer,fallback)
    src = bank / 'original' / cid
    legacy = SOURCE/'front100-lighting-material-round/afternoon-baseline' if transfer else HEAD/'baseline'/('additional-views' if fallback else 'new-layouts')
    support = legacy / 'original' / cid / 'source-handoff'
    source = Path(entry['variants']['original']['image'])
    assert digest(source) == entry['rgb_sha256']
    with Image.open(source) as image:
        rgb = np.asarray(image.convert('RGB'))
    packet = read(src / 'charts.json')
    source_hash=digest(src/'charts.json')
    assert source_hash == read(src/'case.json')['charts_sha256']
    check_handoff(packet, support, entry['rgb_sha256'])
    planes = read(support/'surfaces.json')['planes']
    reference = load_reference(entry)
    assert reference.hashes == entry['reference_sha256']
    current, pack = expected(entry, src, transfer, fallback)
    options = {}
    supplements = {}
    for arm in arms:
        result = OUT / cid / arm
        if cached(result,entry,arm,source_hash,pack,current):
            continue
        if arm == 'source':
            edited = packet
        elif arm.startswith('add-'):
            if not supplements:
                from benchmark.floating_current_grid_transforms import supplement_packets
                supplements=supplement_packets(entry,read(OUT/cid/'chart-bundle/charts.json'),
                    read(OUT/cid/'exact-in-observed-masks/charts.json'),read(OUT/cid/'transform-receipt.json.gz'),planes)
            edited=supplements[arm]
        elif arm in ('prune-membership','extend-membership'):
            from benchmark.floating_current_grid_transforms import split_membership
            selected = read(OUT/cid/'membership/charts.json')
            edited = split_membership(packet,selected,extend=arm=='extend-membership')
        elif arm.startswith('grouped-'):
            from benchmark.floating_current_grid_transforms import restricted_reference_packet
            recorded = read(OUT/cid/'exact-in-observed-masks/charts.json')
            paths = {'grouped-source-offers':'source','grouped-bundle-offers':'chart-bundle'}
            offers = read(OUT/cid/paths[arm]/'charts.json') if arm in paths else None
            edited = restricted_reference_packet(entry,recorded,offers)
        elif arm.startswith('exact-'):
            path = (EXACT.parent/'portico' if transfer else EXACT) / arm / 'original' / cid
            if (path/'case.json').is_file():
                check = read(path/'case.json')
                assert check['charts_sha256'] == digest(path/'charts.json') and check['source_sha256'] == entry['rgb_sha256']
                edited = read(path/'charts.json')
            else:
                from benchmark.floating_current_grid_transforms import complete_visible_packet
                edited = complete_visible_packet(entry,packet,planes,rgb,arm=='exact-in-observed-masks')
        else:
            if not options:
                from benchmark.floating_current_grid_transforms import make_options
                options, changes = make_options(entry, packet, planes, rgb)
                save(OUT / cid / 'transform-receipt.json.gz', changes)
            edited = options[arm]
        result.parent.mkdir(parents=True, exist_ok=True)
        if result.exists():
            raise ValueError(f'Incomplete output at {result}')
        with TemporaryDirectory(dir=result.parent,prefix='staging-') as staging:
            folder=Path(staging)/'complete'
            assembly = assemble_arm(edited, planes, rgb, {}, 2.5, folder, save_trace=True, appearance_join=True,
                                    coplanar_placement=True, projected_material=True, selected_orientation=True)
            save(folder/'charts.json',edited)
            score,aligned = score_export(entry,folder/'reconstruction.zip',assembly,reference=reference)
            save(folder/'aligned.json.gz',[[*p,material] for p,material in sorted(aligned.items())])
            save(folder/'result.json',dict(id=cid,arm=arm,score=score,source_sha256=entry['rgb_sha256'],
                 packet_sha256=source_hash,measured_source_pack_sha256=digest(pack),
                 selected=assembly['selected'], oriented=[c['id'] for c in read(folder/'oriented-charts.json')['charts']],
                 selected_anchor=assembly.get('orientation_anchor'), joins=len(assembly['joins'])))
            if arm=='source':
                verify_source(folder,current,pack)
            try:
                folder.rename(result)
            except FileExistsError:
                if not cached(result,entry,arm,source_hash,pack,current):
                    raise
        print(cid, arm, score['geometry']['strict'], flush=True)
    return cid


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--workers', type=int, default=5)
    p.add_argument('--arms', nargs='+', choices=ARMS)
    p.add_argument('--case', nargs='+')
    p.add_argument('--transfer',action='store_true',help='Three Front 100 afternoon development controls')
    p.add_argument('--fallback',action='store_true',help='Verify the two additional-angle selected-wall compass controls')
    opt = p.parse_args()
    if opt.arms is None:
        opt.arms = ['source'] if opt.fallback else TRANSFER_ARMS if opt.transfer else ARMS
    if opt.fallback and (opt.transfer or opt.arms!=['source']):
        p.error('--fallback is a source verification pass and requires --arms source')
    requested=set(opt.arms)
    if any(a.startswith('add-') for a in requested):
        requested.update(('chart-bundle','exact-in-observed-masks'))
    if any(a.startswith('grouped-') for a in requested):
        requested.add('exact-in-observed-masks')
        if 'grouped-bundle-offers' in requested:
            requested.add('chart-bundle')
        if 'grouped-source-offers' in requested:
            requested.add('source')
    if requested.intersection({'prune-membership','extend-membership'}):
        requested.add('membership')
    opt.arms=[arm for arm in ARMS if arm in requested]
    _, entries = selection(opt.transfer,opt.fallback)
    with ProcessPoolExecutor(opt.workers) as pool:
        futures = [pool.submit(replay,(e,opt.arms,opt.transfer,opt.fallback)) for e in entries if not opt.case or e['id'] in opt.case]
        for future in as_completed(futures):
            future.result()


if __name__ == '__main__':
    main()
