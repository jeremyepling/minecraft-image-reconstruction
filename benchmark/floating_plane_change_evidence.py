"""Check whether recovered and lost world placements have photographed block ownership."""
import numpy as np
from benchmark.expanded_baseline import read,save
from benchmark.expanded_scores import load_reference
from benchmark.floating_expanded_run import score_export
from benchmark.floating_plane_split_proposals import OUT,BANK,cases
from benchmark.front100_grid_match_provenance import attribution,audit_cells
from benchmark.mask_blocks import decoded_pack
from benchmark.relative_face_assembly import axis_vector
from benchmark.relative_face_scoring import _yaw
from engine.geometry import project,UNIT
import argparse
from pathlib import Path

def map_exports(entry,reference,folder):
    score=read(folder/'score.json')
    if score.get('choice')=='baseline':
        folder=folder.parent/'baseline'
    root=folder/'export'
    rec=read(root/'assembly.json')
    pack=root/'reconstruction.zip'
    result,aligned=score_export(entry,pack,rec,reference=reference)
    if result['registration_status']!='resolved':
        return {},set()
    blocks=decoded_pack(pack)
    charts={c['id']:c for c in read(root/'oriented-charts.json')['charts']}
    cells={}
    for cid in sorted(rec['selected_origins'],key=lambda k:-charts[k].get('confidence',0)):
        c=charts[cid]
        u,v=map(axis_vector,c['axes'])
        origin=np.asarray(rec['selected_origins'][cid])+np.minimum(0,u)+np.minimum(0,v)-np.maximum(0,axis_vector(c['normal_axis']))
        allowed=set(map(tuple,c['export_uv'])) if 'export_uv' in c else None
        for cell in c['cells']:
            uv=(cell['u'],cell['v'])
            if allowed is not None and uv not in allowed:
                continue
            pos=tuple(int(k) for k in origin+uv[0]*u+uv[1]*v)
            if pos not in cells:
                cells[pos]=dict(xyz=pos,uv=uv,chart=cid,quad=project(np.asarray(c['H']),UNIT+uv).tolist(),block=blocks[pos])
    assert cells.keys()==blocks.keys()
    def world(pos):
        return tuple(a+b for a,b in zip(_yaw(pos,result['yaw_quarters']),result['translation']))
    registered={world(pos):value for pos,value in cells.items()}
    assert {k:c['block'] for k,c in registered.items()}==aligned
    return registered,registered.keys()&reference.truth.keys()

def compare(entry,options,*,before_arm='baseline',filename='placement-provenance.json'):
    frame=Path(entry['frame'])
    out=OUT/entry['id']
    ref=load_reference(entry)
    with np.load(frame/'labels.npz') as f:
        owner=f['face_id']
    labels=read(frame/'labels.json')
    faces={x['id']:x for x in labels['faces']}
    blocks={x['id']:x for x in labels['blocks']}
    before,old=map_exports(entry,ref,out/before_arm)
    rows={}
    for name in options:
        registered,correct=map_exports(entry,ref,out/name)
        gained=correct-old
        lost=old-correct
        trial={}
        for tag,points,record in [('gained',gained,registered),('lost',lost,before)]:
            aud,_=audit_cells([record[p] for p in points],owner,faces,blocks)
            trial[tag]=attribution(points,record,aud,faces,blocks)['categories']
        trial['extra_added']=len((registered.keys()-before.keys())-ref.truth.keys())
        trial['extra_removed']=len((before.keys()-registered.keys())-ref.truth.keys())
        rows[name]=trial
    save(out/filename,rows)
    print(entry['id'],rows,flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('arms',nargs='+')
    parser.add_argument('--ids',nargs='+',required=True)
    opt=parser.parse_args()
    panel={entry['id']:entry for _,entry in cases()}
    panel.update({e['id']:e for e in read(BANK/'guard-noon/appearance/fixtures.json')['cases']})
    for entry in panel.values():
        if entry['id'] in opt.ids:
            compare(entry,opt.arms)
