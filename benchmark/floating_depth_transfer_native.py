"""Adapt the native depth-transfer capture bank to the current first-hit scoring contract."""
from concurrent.futures import ProcessPoolExecutor
import argparse
import json
from pathlib import Path
from zipfile import ZipFile

import cv2
import numpy as np

from benchmark.expanded_baseline import digest, read, save
from benchmark.floating_depth_split_transfer import OUT
from training.framing import measure_framing
from training.visible_labels import visible_labels
from engine.floating import build

ARCHIVE = Path('C:/code/minecraft/workspace/artifacts/reconstruction-fixtures/releases/visible-depth-native-transfer-v1/native-transfer-v1.zip')
ARCHIVE_SHA='8c8de8a6b0f29d07cd01d76f0df86dcca0772f97f2639b0092bc93566fd40209'


def stage(extra=False):
    assert digest(ARCHIVE)==ARCHIVE_SHA
    tag='native-extra' if extra else 'native'
    root=OUT/tag
    cases=[]
    excluded=[]
    with ZipFile(ARCHIVE) as z:
        selected=json.loads(z.read('transfer/screen.json'))['selected']
        assert len({e['shape'] for e in selected})==len(selected)==12
        if extra:
            old={e['shape'] for e in selected}
            available=json.loads(z.read('transfer/eligible.json'))['frames']
            ordered=sorted(available,key=lambda e:e['files']['rgb.png'])
            selected=[]
            for candidate in ordered:
                if candidate['shape'] not in old:
                    old.add(candidate['shape'])
                    selected.append(candidate)
            assert len(selected)==26
        for e in selected:
            key=tag+'-'+e['source_id']+('-'+e['shape'][:8] if extra else '')
            frame=root/key
            frame.mkdir(exist_ok=True,parents=True)
            prefix='fixtures/'+e['directory']+'/captures/'+e['source_id']
            for file,suffix in [('rgb.png','.png'),('camera.json','.json'),('world-readback.json','-blocks.json')]:
                if extra:
                    host=Path('C:/code/minecraft/workspace/builds')/e['directory']/'captures'/(e['source_id']+suffix)
                    payload=host.read_bytes()
                else:
                    payload=z.read(prefix+suffix)
                (frame/file).write_bytes(payload)
                assert digest(frame/file)==e['files'][file]
            pose=read(frame/'camera.json')
            raw=read(frame/'world-readback.json')
            states={tuple(b[k] for k in 'xyz'):b for b in raw if b['y']>64}
            labels,faces,depth=visible_labels(pose,states,(0,0,0))
            framing=measure_framing(pose,raw,64,faces)
            if not framing['accepted']:
                excluded.append(dict(id=key,framing=framing))
                continue
            save(frame/'labels.json',labels)
            np.savez_compressed(frame/'labels.npz',face_id=faces,depth_z=depth)
            fps={f:digest(frame/f) for f in ('rgb.png','camera.json','labels.json','labels.npz')}
            save(frame/'frame.json',dict(id=key,files=fps,ground_y=64,framing=framing,counts=dict(visible_blocks=len(labels['blocks']))))
            family=e['source_id'].split('-')[1].replace('_','-')
            sha=fps['rgb.png']
            cases.append(dict(id=key,layout=e['shape'],family=family,split='test',rgb_sha256=sha,frame=str(frame),
                              dataset_manifest_sha256=ARCHIVE_SHA,raw_sha256=e['files']['world-readback.json'],
                              reference_sha256={k:v for k,v in fps.items() if k!='rgb.png'},
                              variants=dict(original=dict(image=str(frame/'rgb.png'),source_sha256=sha))))
    save(root/'fixtures.json',dict(cases=cases,excluded=excluded))
    save(root/'inputs.json',dict(cases=[dict(id=e['id'],image=e['variants']['original']['image'],
                                             source_sha256=e['rgb_sha256']) for e in cases]))
    return cases


def baseline(e):
    cv2.setNumThreads(1)
    from benchmark.floating_depth_split_shapes import predictor_dir
    dest=predictor_dir(e)
    if not (dest/'assembly.json').is_file():
        build(Path(e['variants']['original']['image']),dest)
    return e['id']


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--build',action='store_true')
    p.add_argument('--additional',action='store_true')
    args=p.parse_args()
    rows=stage(args.additional)
    if args.build:
        with ProcessPoolExecutor(3) as pool:
            for key in pool.map(baseline,rows):
                print(key,flush=True)
