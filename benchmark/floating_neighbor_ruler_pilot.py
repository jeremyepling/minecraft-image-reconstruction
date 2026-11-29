"""Test visible neighboring chart rulers on evaluator-selected masks with no existing grid."""
import argparse
from pathlib import Path
import numpy as np
from PIL import Image

from benchmark.expanded_baseline import read,save
from benchmark.floating_dense_grid_data import sha
from benchmark.floating_expanded_run import score_export
from benchmark.floating_package_rechecks import native_mask,border_filter
from benchmark.floating_seam_options import handoff
from benchmark.floating_selective_replay import assemble_arm
from benchmark.floating_unseeded_ruler import first_hit
from benchmark.front100_single_plane_fit import judge,refine
from benchmark.texture_grid_support import empirical_cells
from engine.floating_appearance_grid import _fit_chart
from engine.floating_sky import sky_support
from engine.geometry import project


def offer(charts,plane,rgb,mask,planes):
    normal=np.array(plane["normal_camera"])
    donors=[]
    for c in charts:
        if c.get("cells") and c.get("normal_camera"):
            agree=float(normal@np.array(c["normal_camera"]))
            if agree>.78:
                donors.append((agree,len(c["cells"]),c["id"],c))
    donors.sort(key=lambda x:x[:3],reverse=True)
    y,x=np.nonzero(mask[::3,::3])
    points=np.column_stack([3*x+.5,3*y+.5])
    rows=[]
    for agree,_,cid,c in donors[:3]:
        H=np.asarray(c["H"],np.float64)
        center=project(np.linalg.inv(H),np.median(points,axis=0))
        # Relative inverse depth and a matched unit-pitch option supply scale.
        source_depth=planes.get(cid,{}).get("relative_inverse_depth") or c.get("relative_inverse_depth")
        ratio=np.clip(plane["relative_inverse_depth"]/source_depth,.65,1.6) if source_depth else 1.
        for scale in sorted({1.,float(round(ratio,2))}):
            for du in (-.333,0,.333):
                for dv in (-.333,0,.333):
                    T=np.diag([scale,scale,1.])
                    T[:2,2]=center*(1-scale)+[du,dv]
                    h=H@T
                    score,proof=judge(h,points,mask,rgb)
                    rows.append(dict(donor=cid,agreement=agree,scale=scale,shift=[du,dv],H=h.tolist(),
                                     score=score,proof=proof))
    for row in sorted(rows,key=lambda r:r["score"],reverse=True)[:2]:
        if row["proof"].get("verified",0)>=3:
            h=refine(np.asarray(row["H"]),mask,rgb,points)
            if h is not None:
                score,proof=judge(h,points,mask,rgb)
                rows.append(dict(row,H=h.tolist(),score=score,proof=proof,refined=True))
    good=[r for r in rows if r["proof"].get("verified",0)>=3 and r["proof"]["verified_span_fraction"]>.25]
    return max(good,key=lambda r:r["score"],default=None),rows


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("bank",type=Path)
    p.add_argument("out",type=Path)
    p.add_argument("pairs",nargs="+")
    a=p.parse_args()
    entries={r["id"]:(g,r) for g in ("afternoon-full","new-layouts") for r in read(a.bank/g/"fixtures.json")["cases"]}
    result=[]
    for pair in a.pairs:
        key,cid=pair.rsplit("/",1)
        g,case=entries[key]
        folder=a.bank/("guard-"+g)/"appearance/original"/key
        packet=read(folder/"charts.json")
        assert sha(folder/"charts.json")==read(folder/"case.json")["charts_sha256"]
        path=Path(case["variants"]["original"]["image"])
        source=handoff(a.bank,g,key)
        assert sha(path)==case["rgb_sha256"]==packet["source_sha256"] and sha(source)==packet["surfaces_sha256"]
        rgb=np.asarray(Image.open(path).convert("RGB"))
        planes=read(source)["planes"]
        plane=next(p for p in planes if p["id"]==cid)
        assert all(c["id"]!=cid for c in packet["charts"])
        sky=sky_support(Image.fromarray(rgb))
        mask=native_mask(plane,rgb.shape[1::-1]) & ~sky
        best,rows=offer(packet["charts"],plane,rgb,mask,{p["id"]:p for p in planes})
        new=[]
        if best:
            c=border_filter([_fit_chart(plane,{},best,"independent-texture-fold",mask,rgb)],sky)[0][0]
            supported=empirical_cells(c,rgb)
            new=[dict(c,cells=[v for v in c["cells"] if (v["u"],v["v"]) in supported])]
        out=a.out/key/cid
        out.mkdir(parents=True,exist_ok=True)
        save(out/"source.json.gz",dict(choices=rows,best=best,new=new))
        rec=dict(case=key,plane=cid,options=len(rows),best=best,native=first_hit(new[0],case) if new else None)
        for name,addition in (("baseline",[]),("neighbor",new)):
            dest=out/name
            assembly=assemble_arm(dict(packet,charts=packet["charts"]+addition),planes,rgb,{},2.5,dest,save_trace=True,
                                  appearance_join=True,coplanar_placement=True,projected_material=True,selected_orientation=True)
            rec[name]=score_export(case,dest/"reconstruction.zip",assembly)[0]
            rec[name+"_selected"]=assembly["selected"]
        result.append(rec)
        save(a.out/"summary.json.gz",result)
        print(key,"offers",len(rows),"native",rec["native"],"decoded",rec["neighbor"]["geometry"]["strict"],flush=True)


if __name__=="__main__":
    main()
