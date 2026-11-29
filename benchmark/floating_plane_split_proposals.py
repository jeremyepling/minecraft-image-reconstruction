"""Freeze DA3 wall partitions from the screenshot fields before reading first-hit labels."""
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import SOURCE, WORKTREES, digest, read, save

BANK = SOURCE / 'floating-grid-headroom-round/grid-bank'
RUNTIME = Path('C:/code/minecraft/workspace/artifacts/reconstruction-fixtures/runtime')
MODELS = RUNTIME / 'pretrained-models/depth-anything-3-mono-large'
CACHE = WORKTREES / 'floating-local-line-depth-cues/runs/local-cues'
DA3_REVISION = '3d835ec1a5802d64a8b8b15f817a1ab54809bfe4'
DA3_WEIGHTS = '7a799a7f95eb8d4c404c2ca8be3dc3276b350a417ddc4420db72ba850cc0e960'
OUT = Path(__file__).resolve().parents[1] / 'runs/plane-proposals'
NOON = {8,34,49,66,100,40,54,81,13,14,55,70}
LAYOUTS = {'validation-cloister1-earth-high-right','validation-cloister2-cool-low-left',
           'test-twinspire1-earth-high-right','train-arcbridge3-earth-low-left'}
DEBUG = {'front-060-terrace-full-afternoon','front-080-gabled-hall-full-afternoon',
         'validation-cloister3-cool-high-right'}

def cases():
    out = []
    for group in ('afternoon-full','additional-views','noon','new-layouts'):
        entries = read(BANK / ('guard-'+group) / 'appearance/fixtures.json')['cases']
        for entry in entries:
            name = entry['id']
            selected = (group == 'noon' and int(name.split('-')[1]) in NOON) or name in DEBUG | LAYOUTS
            if selected:
                out.append((group, entry))
    assert len(out) == 19
    return out

def source_inputs(group, entry):
    name = entry['id']
    directory = BANK / ('guard-'+group) / 'appearance/original' / name
    archive = SOURCE / 'floating-grid-headroom-round/baseline' / group
    if group == 'noon':
        archive = SOURCE / 'front100-expanded-split-border-20261128'
    if group == 'afternoon-full':
        archive = SOURCE / 'front100-lighting-material-round/afternoon-baseline'
    surface = archive / 'original' / name / 'source-handoff/surfaces.json'
    path = Path(entry['variants']['original']['image'])
    chartfile = directory / 'charts.json'
    packet = read(chartfile)
    assert digest(path) == packet['source_sha256'] == entry['rgb_sha256']
    assert digest(surface) == packet['surfaces_sha256']
    return path, chartfile, surface, packet, read(surface)['planes']

def da3(entry):
    name = entry['id']
    for directory in (CACHE/'da3',MODELS/'front100-pilot-noon',MODELS/'front100-contraction-transfer-noon'):
        manifest = read(directory/'manifest.json')
        if manifest['source_commit'] != DA3_REVISION or manifest['weights_sha256'] != DA3_WEIGHTS:
            raise ValueError('Unexpected DA3 model manifest in '+str(directory))
        rows = manifest['cases']
        match = next((r for r in rows if r['id'] == name),None)
        if match is not None:
            path = directory/(name+'.npz')
            assert digest(path) == match['sha256'] and match['source_sha256'] == entry['rgb_sha256']
            with np.load(path) as field:
                return field['value'].copy(), match['sha256']
    raise ValueError('Missing verified DA3 '+name)

def segment(mask, depth):
    # Sample local gradients instead of a global plane fit crossing stepped walls.
    small = cv2.resize(mask.astype('B'),depth.shape[::-1],interpolation=cv2.INTER_AREA)>0
    interior = cv2.erode(small.astype('B'),np.ones((5,5),'B')).astype(bool)
    if interior.sum()<48:
        return mask.astype('B'),dict(reason='small field interior')
    smooth = cv2.GaussianBlur(depth,(0,0),.9)
    dy,dx = np.gradient(smooth)
    slopes = np.median(dx[interior]), np.median(dy[interior])
    y,x = np.indices(depth.shape)
    residual = smooth-x*slopes[0]-y*slopes[1]
    noise = np.median(np.hypot(dx[interior]-slopes[0],dy[interior]-slopes[1]))*2
    values = residual[interior]
    scale = np.percentile(depth,98)-np.percentile(depth,2)
    floor = max(.012*scale, noise*2, 1e-6)
    chosen = np.array([np.median(values)])
    loss = np.mean(abs(values-chosen[0]))
    tested = []
    for count in (2,3,4):
        centers=np.quantile(values,(np.arange(count)+.5)/count)
        for _ in range(16):
            assignment=np.argmin(abs(values[:,None]-centers),axis=1)
            if len(np.unique(assignment))<count:
                break
            new=np.array([np.median(values[assignment==i]) for i in range(count)])
            if np.max(abs(new-centers))<floor*.02:
                break
            centers=new
        assignment=np.argmin(abs(values[:,None]-centers),axis=1)
        weights=np.bincount(assignment,minlength=count)/len(values)
        error=np.mean(abs(values-centers[assignment]))
        ratios=[]
        for a,b in zip(centers,centers[1:]):
            mid=(a+b)*.5
            w=(b-a)*.16
            if w<=0:
                ratios.append(1.)
                continue
            valley=np.count_nonzero(abs(values-mid)<w)
            peak=min(np.count_nonzero(abs(values-a)<w), np.count_nonzero(abs(values-b)<w))
            ratios.append(valley/max(1,peak))
        accepted=bool(weights.min()>=.045 and np.min(np.diff(centers))>=floor*2 and
                      error<.72*loss and max(ratios)<.8)
        tested.append(dict(count=count,levels=centers.tolist(),mass=weights.tolist(),
                           absolute_error=float(error),valley_ratios=ratios,accepted=accepted))
        if not accepted:
            break
        chosen,loss=centers,error
    full=cv2.resize(residual.astype('f'),mask.shape[::-1],interpolation=cv2.INTER_LINEAR)
    labels=(np.searchsorted((chosen[:-1]+chosen[1:])*.5,full)+1).astype('B')
    labels[~mask]=0
    return labels, dict(slopes=list(map(float,slopes)),minimum_step=float(2*floor),
                        selected=len(chosen),tested=tested)

def predict(group, entry):
    from benchmark.floating_package_rechecks import native_mask
    from engine.floating_sky import sky_support
    image, charts, surface, packet, planes = source_inputs(group,entry)
    name=entry['id']
    out=OUT/name
    out.mkdir(exist_ok=True,parents=True)
    proposals = {p['id']:p for p in planes if p.get('support') and
                 p.get('normal_camera') is not None and abs(p['normal_camera'][1]) < .67}
    wall=max((c for c in packet['charts'] if c['id'] in proposals and len(c['cells'])>=12),
             key=lambda c:len(c['cells']),default=None)
    depth, depth_sha = da3(entry)
    record = dict(id=name,group=group,source_sha256=entry['rgb_sha256'],charts_sha256=digest(charts),
                  surfaces_sha256=digest(surface),da3_sha256=depth_sha,chart_id=None)
    if wall:
        with Image.open(image) as rgb:
            mask=native_mask(proposals[wall['id']],rgb.size)&~sky_support(rgb.convert('RGB'))
        if mask.sum()>=1000:
            labels, evidence = segment(mask,depth)
            path=out/'da3.npz'
            np.savez_compressed(path,labels=labels)
            record.update(chart_id=wall['id'],mask_sha256=digest(path),evidence=evidence,
                          members=[int(n) for n in np.bincount(labels.ravel())[1:]])
    save(out/'source.json',record)
    print(name,record.get('members'),flush=True)

if __name__=='__main__':
    for group, entry in cases():
        predict(group,entry)
