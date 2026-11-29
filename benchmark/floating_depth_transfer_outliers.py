"""Check the native cell sizes and receiver boundaries of all large-extra controls."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from benchmark.expanded_baseline import read,save
from benchmark.floating_depth_split_transfer import OUT,cases
from benchmark.floating_depth_transfer_results import REVIEW
from benchmark.floating_plane_change_evidence import map_exports
from benchmark.expanded_scores import load_reference
from benchmark.front100_grid_match_provenance import audit_cells,chart_stats


def examine(job):
    entry,summary=job
    key=entry['id']
    reference=load_reference(entry)
    frame=Path(entry['frame'])
    labels=read(frame/'labels.json')
    faces={f['id']:f for f in labels['faces']}
    blocks={b['id']:b for b in labels['blocks']}
    with np.load(frame/'labels.npz') as data:
        owners=data['face_id']
    rows={}
    for arm in dict.fromkeys(('baseline',summary['guard'])):
        folder=OUT/key/arm
        registered,_=map_exports(entry,reference,folder)
        audit,groups=audit_cells(list(registered.values()),owners,faces,blocks)
        methods={c['id']:c.get('method') for c in read(folder/'option.json.gz')['charts']}
        output={}
        for k,values in groups.items():
            ratios=[]
            planes=set()
            for c in values:
                if c['dominant_face']:
                    face=faces[c['dominant_face']]
                    prior=np.ptp(np.asarray(face['corners_px']),axis=0)
                    if min(prior)>0:
                        ratios.append(np.ptp(c['quad'],axis=0)/prior)
                    planes.add(c['dominant_plane'])
            output[k]=dict(cells=len(values),method=methods.get(k),distinct_owner_planes=len(planes),
                           median_native_xy_ratio=np.median(ratios,axis=0).tolist() if ratios else None,
                           size_eligible=len(ratios),chart=chart_stats(values))
        rows[arm]=output
    return dict(id=key,source=entry['rgb_sha256'],extras=summary['baseline']['geometry']['strict']['extras'],
                guard=summary['guard'],charts=rows)


if __name__=='__main__':
    rows=read(REVIEW/'rows.json.gz')
    cases_by_id={e['id']:e for _,e in [*cases(),*cases(True),*cases(shapes=True),
                                        *cases(native='native'),*cases(native='native-extra')]}
    selected=[(cases_by_id[r['id']],r) for r in rows if r['baseline']['geometry']['strict']['extras']>=900]
    with ProcessPoolExecutor(4) as pool:
        audit=list(pool.map(examine,selected))
    save(REVIEW/'outliers.json.gz',audit)
