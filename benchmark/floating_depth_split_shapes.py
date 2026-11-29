"""Stage the two independent new-shapes controls and their official visible-only labels."""
import argparse
from pathlib import Path
from zipfile import ZipFile

import cv2
import numpy as np

from benchmark.expanded_baseline import digest, read, save
from benchmark.floating_depth_split_transfer import OUT
from engine.floating import build
from training.framing import measure_framing

ARCHIVE = Path('C:/code/minecraft/workspace/artifacts/reconstruction-fixtures/releases/visible-geometry-new-shapes-v1/visible-geometry-new-shapes-v1.zip')
ARCHIVE_SHA = 'f1d53989e6d87f085491e0c3bff6e6bf373eaccf8eed855d0dcf9cc6baad7320'


def stage():
    assert digest(ARCHIVE) == ARCHIVE_SHA
    root = OUT/'shapes'
    cases = []
    import json
    with ZipFile(ARCHIVE) as z:
        ground = json.loads(z.read('native/layout.json'))['ground_y']
        for name in sorted(n for n in z.namelist() if n.startswith('native/captures/') and n.endswith('.png')):
            key = Path(name).stem
            frame = root/key
            frame.mkdir(exist_ok=True, parents=True)
            names = {'rgb.png': name, 'camera.json':name[:-4]+'.json',
                     **{f:'truth/'+key+'/'+f for f in ('labels.npz','labels.json')}}
            for dst, src in names.items():
                (frame/dst).write_bytes(z.read(src))
            fingerprints = {file:digest(frame/file) for file in names}
            labels = read(frame/'labels.json')
            with np.load(frame/'labels.npz') as maps:
                visible = maps['face_id']
            height,width = visible.shape
            y,x = np.where(visible > 0)
            assert x.min() >= .02*width and x.max() < .98*width
            assert y.min() >= .02*height and y.max() < .98*height
            raw = json.loads(z.read(name[:-4]+'-blocks.json'))
            framing = measure_framing(read(frame/'camera.json'),raw,ground,visible)
            assert framing['accepted'], (key,framing)
            assert labels['frame_id'] == key
            assert set(np.unique(visible))-{0} == {f['id'] for f in labels['faces']}
            assert {f['block'] for f in labels['faces']} == {b['id'] for b in labels['blocks']}
            save(frame/'frame.json',dict(id=key,files=fingerprints,framing=framing,ground_y=ground,
                                         counts=dict(visible_blocks=len(labels['blocks']))))
            sha = fingerprints['rgb.png']
            family = key.split('-')[1]
            cases.append(dict(id=key,layout=family,family=family,split='test',rgb_sha256=sha,frame=str(frame),
                              dataset_manifest_sha256=ARCHIVE_SHA,reference_sha256={k:v for k,v in fingerprints.items()
                              if k!='rgb.png'},variants=dict(original=dict(image=str(frame/'rgb.png'),source_sha256=sha))))
    save(root/'fixtures.json',dict(cases=cases))
    save(root/'inputs.json',dict(cases=[dict(id=e['id'],image=e['variants']['original']['image'],
                                             source_sha256=e['rgb_sha256']) for e in cases]))


def predictor_dir(entry):
    root=Path(entry['frame'])/'predict'
    if entry['id'].startswith('native-extra-') and not (root/'assembly.json').is_file():
        return OUT/'p'/entry['rgb_sha256'][:12]
    return root


def inputs(group,entry):
    root = predictor_dir(entry)
    chart = root/'charts.json'
    surface = root/'source-handoff/surfaces.json'
    packet = read(chart)
    image = Path(entry['variants']['original']['image'])
    assert packet['source_sha256'] == digest(image) == entry['rgb_sha256']
    assert packet['surfaces_sha256'] == digest(surface)
    return image, chart, surface, packet, read(surface)['planes']


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--build',action='store_true')
    cfg=ap.parse_args()
    stage()
    if cfg.build:
        cv2.setNumThreads(1)
        for row in read(OUT/'shapes/fixtures.json')['cases']:
            dest=OUT/'shapes'/row['id']/'predict'
            if not (dest/'assembly.json').is_file():
                build(Path(row['variants']['original']['image']),dest)
            print(row['id'],flush=True)
