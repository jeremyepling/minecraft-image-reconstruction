"""Reference-only visible grid intervention on the frozen 48 development validation photos."""
import argparse
from collections import Counter, defaultdict
from pathlib import Path
from types import SimpleNamespace

import cv2
import numpy as np

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_scores import load_reference
from benchmark.floating_appearance_join_replay import native_reference
from benchmark.front100_grid_match_provenance import face_overlap
from benchmark.mobile_surface_evidence import parent
from benchmark.visible_block_training_score import SourceWallInputs, _compare, _exported_cells
from engine.geometry import UNIT, project
from runtime.mode import mark_image_only


FIXTURES_SHA = "c72c4e3d3f0e30135cdae968ba5eb2392fd934024b0d1c50a566aa87148af304"
MIN_PLANE_PIXELS = 128
MIN_PURITY = .60
CORNER_TOLERANCE_PX = .002


def selection(baseline):
    path = baseline/"fixtures.json"
    if digest(path) != FIXTURES_SHA:
        raise ValueError("Expected the frozen 48-frame pilot validation selection")
    rows = read(path)["cases"]
    if len(rows) != 48 or any(row["split"] != "validation" for row in rows):
        raise ValueError("Unexpected development partition")
    return rows


def exact_mapping(mask, owners, faces, blocks):
    counts = np.bincount(owners[mask].astype(np.int32))
    planes = defaultdict(list)
    pixels = Counter()
    evidence = dict(mask_pixels=int(mask.sum()))
    for fid in np.flatnonzero(counts[1:])+1:
        face = faces[fid]
        block = blocks[face["block"]]
        if face["normal_world"][1] or block.get("geometry_kind","full_cube") != "full_cube":
            continue
        axis = 0 if face["normal_world"][0] else 2
        key = axis, face["direction"], face["corners_world"][0][axis]
        planes[key].append(int(fid))
        pixels[key] += int(counts[fid])
    if not pixels:
        return None, dict(evidence, status="no_visible_ordinary_wall")
    key, hits = pixels.most_common(1)[0]
    purity = hits/evidence["mask_pixels"]
    evidence.update(dominant_pixels=hits, purity=purity, ordinary_planes=len(planes))
    if purity < MIN_PURITY:
        return None, dict(evidence,status="mixed_or_insufficient_plane_purity")
    if hits < MIN_PLANE_PIXELS:
        return None, dict(evidence,status="insufficient_first_hit_pixels")
    horizontal = 2-key[0]
    observed_faces = [faces[i] for i in planes[key]]
    xyz = np.asarray([f["xyz_world"] for f in observed_faces])
    xy = xyz[:,[horizontal,1]]
    low = xy.min(0)
    dims = xy.max(0)-low+1
    world = np.asarray([f["corners_world"] for f in observed_faces])[:,:,[horizontal,1]]
    target_px = np.asarray([f["corners_px"] for f in observed_faces])
    uv = xy-low
    grid = world-low
    if np.max(abs(grid-np.rint(grid))) > 1e-6:
        raise ValueError("Non-unit corner admitted as a complete cube")
    # Canonical U advances screen-right, V advances in physical height, as in the native atlas sampler.
    reference_face = int(np.argmax([counts[f["id"]] for f in observed_faces]))
    q = grid[reference_face,:,0]
    if target_px[reference_face,q==q.max(),0].mean() < target_px[reference_face,q==q.min(),0].mean():
        grid[:,:,0] = dims[0]-grid[:,:,0]
        uv[:,0] = dims[0]-1-uv[:,0]
    h,_ = cv2.findHomography(grid.reshape(-1,2).astype(float),target_px.reshape(-1,2),0)
    if h is None or not np.isfinite(h).all():
        raise ValueError("Cannot recover observed wall chart")
    deviation = np.linalg.norm(project(h,grid)-target_px,axis=2)
    max_error = float(deviation.max())
    if (max_error > CORNER_TOLERANCE_PX or len(set(map(tuple,uv)))!=len(uv)
            or not np.array_equal(np.ptp(uv,axis=0)+1,dims)):
        raise ValueError(f"Native face/cell projection mismatch: {max_error}")
    upright=project(h,np.mean(uv,axis=0)+.5+np.array([[0,0],[1,0],[0,1]]))
    if upright[1,0]<=upright[0,0] or upright[2,1]>=upright[0,1]:
        raise ValueError("Projected oracle axes must advance right and upward on this wall")
    witness=[]
    for cell,face,quad in zip(uv,observed_faces,grid,strict=True):
        if set(map(tuple,quad-cell))!=set(map(tuple,UNIT)):
            raise ValueError("Supplied UV does not span the witnessed face")
        witness.append(dict(uv=cell.tolist(),face_id=face["id"],xyz=face["xyz_world"],
            block=blocks[face["block"]]["block_id"],mask_pixels=int(counts[face["id"]])))
    witness.sort(key=lambda w:w["uv"])
    proposal=dict(H=h.tolist(),uv_cells=[w["uv"] for w in witness],width=int(dims[0]),height=int(dims[1]),
                  option="reference-only-exact-visible-grid")
    return proposal,dict(evidence,status="supplied",direction=key[1],max_corner_error_px=max_error,faces=witness)


def prepare(baseline,out):
    cases,truth,reasons={}, {}, Counter()
    for case in selection(baseline):
        fid=case["id"]
        inputs=SourceWallInputs.load(Path(case["variants"]["original"]["image"]),baseline/"original"/fid)
        owners,faces,blocks=native_reference(case,load_reference(case))
        choices,records={},{}
        for wall in sorted(inputs.walls):
            option,proof=exact_mapping(inputs.masks[wall],owners,faces,blocks)
            records[wall]=proof
            reasons[proof["status"]]+=1
            if option is not None:
                choices[wall]=option
        cases[fid],truth[fid]=choices,records
    save(out/"proposals.json",dict(reference_only=True,fixtures_sha256=FIXTURES_SHA,cases=cases))
    save(out/"truth.json.gz",dict(reference_only=True,cases=truth))
    save(out/"admission.json",dict(fixtures_sha256=FIXTURES_SHA,frames=len(cases),statuses=dict(reasons),
        eligible_walls=sum(reasons.values()),ordinary_plane_purity=MIN_PURITY,min_first_hit_pixels=MIN_PLANE_PIXELS,
        maximum_corner_tolerance_px=CORNER_TOLERANCE_PX,proposals_sha256=digest(out/"proposals.json"),
        truth_sha256=digest(out/"truth.json.gz"),implementation_sha256=digest(Path(__file__))))
    print(dict(reasons),flush=True)


def trace(baseline,out):
    admission=read(out/"admission.json")
    if (digest(out/"proposals.json")!=admission["proposals_sha256"] or
            digest(out/"truth.json.gz")!=admission["truth_sha256"]):
        raise ValueError("Oracle input receipts changed")
    truth=read(out/"truth.json.gz")["cases"]
    summary=read(out/"replay/summary.json")
    if summary["predictions_sha256"]!=admission["proposals_sha256"]:
        raise ValueError("Comparison used other proposals")
    total=Counter()
    by_condition=defaultdict(Counter)
    all_frames={}
    for case in selection(baseline):
        fid=case["id"]
        folder=out/"replay/cases"/fid
        reference=load_reference(case)
        _,faces,_=native_reference(case,reference)
        stage=read(folder/"source-proposals.json.gz")["learned"]
        row=read(folder/"score.json")
        def exported(arm):
            arm_dir=folder/arm
            return _exported_cells(arm_dir,read(arm_dir/"assembly.json"),row["arms"][arm]["score"])
        _,before=exported("appearance_grid")
        written,after=exported("learned")
        by_uv={(parent(c["chart"]),tuple(c["uv"])):c for c in written}
        registered={(parent(c["chart"]),tuple(c["uv"])):xyz for xyz,c in after.items()}
        seen=defaultdict(set)
        examples=[]
        frame_walls={}
        supplied_keys=set()
        for wall,proof in truth[fid].items():
            if proof["status"]!="supplied":
                continue
            proposal=stage[wall]
            keysets={key:{(c["u"],c["v"]):c for c in (proposal.get(key) or {}).get("cells",[])}
                     for key in ("raw","offered","retained")}
            wall_rows=[]
            for target in proof["faces"]:
                n=target["face_id"]
                uv=tuple(target["uv"])
                expected=tuple(target["xyz"])
                if reference.truth[expected]!=target["block"]:
                    raise ValueError("Native visible target's block ID disagrees with scoring truth")
                events=["supplied"]
                for key in ("raw","offered","retained"):
                    if uv in keysets[key]:
                        events.append(dict(raw="sampled",offered="offered",retained="retained")[key])
                if uv in keysets["offered"] and not keysets["offered"][uv].get("fallback"):
                    events.append("atlas_anchor")
                writer_key=wall,uv
                supplied_keys.add(writer_key)
                writer=by_uv.get(writer_key)
                placed=registered.get(writer_key)
                if writer is not None:
                    if "retained" not in events or face_overlap(np.asarray(writer["quad"]),faces[n])[0]<.999:
                        raise ValueError(f"Unexpected identity for writer {fid}/{wall}/{uv}")
                    events.append("written_same_face")
                if placed==expected:
                    events.append("registered_own_position")
                    if expected not in before:
                        events.append("new_own_position")
                    if writer["block"]==target["block"]:
                        events.append("registered_own_position_id")
                        if before.get(expected,{}).get("block")!=target["block"]:
                            events.append("new_own_position_id")
                elif placed is not None:
                    events.append("written_at_other_truth" if placed in reference.truth else "written_at_extra")
                record=dict(face_id=n,uv=target["uv"],events=events)
                if writer is not None:
                    record.update(registered_xyz=placed,written_block=writer["block"])
                if "new_own_position" in events or "registered_own_position_id" in events:
                    examples.append(dict(record,wall=wall,expected_xyz=expected,expected_block=target["block"]))
                for event in events:
                    seen[event].add(n)
                wall_rows.append(record)
            frame_walls[wall]=wall_rows
        unexpected=[key for key in by_uv if key[0] in stage and key not in supplied_keys]
        if unexpected:
            raise ValueError(f"Writer produced cells outside sparse supplied UVs: {fid}/{unexpected[:3]}")
        counts={k:len(v) for k,v in seen.items()}
        total.update(counts)
        by_condition[case["condition"]].update(counts)
        all_frames[fid]=dict(counts=counts,walls=frame_walls,examples=examples)
    save(out/"trace.json.gz",dict(cases=all_frames))
    arms=summary["groups"]["all"]["arms"]
    report=dict(reference_only=True,admission=admission,
        unique_face_scope="Deduplicate by native face ID within frame across eligible masks. Registered success requires the same writer chart and local UV, verified native face quad, and registered native XYZ.",
        stages=dict(total),condition_stages={k:dict(v) for k,v in by_condition.items()},
        paired=arms["learned"]["paired"],arms={k:{f:arms[k][f] for f in ("geometry","scores","registrations")}
            for k in ("appearance_grid","learned")},replay_sha256=digest(out/"replay/summary.json"),
        trace_sha256=digest(out/"trace.json.gz"))
    examples=[(fid,e) for fid,details in all_frames.items() for e in details["examples"]]
    if examples:
        fid,example=max(examples,key=lambda pair:("new_own_position_id" in pair[1]["events"],"new_own_position" in pair[1]["events"]))
        report["example"]=dict(example,frame=fid)
    save(out/"result.json",report)
    print(report["stages"],flush=True)


def main():
    mark_image_only()
    cv2.setNumThreads(1)
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("command",choices=("prepare","score","trace"))
    p.add_argument("--baseline",required=True,type=Path)
    p.add_argument("--out",required=True,type=Path)
    p.add_argument("--workers",default=4,type=int)
    a=p.parse_args()
    if a.command=="prepare":
        prepare(a.baseline,a.out)
    elif a.command=="score":
        selection(a.baseline)
        _compare(SimpleNamespace(baseline=a.baseline,proposals=a.out/"proposals.json",out=a.out/"replay",
                                 frozen_receipt=None,workers=a.workers,skip_ruler=True))
        trace(a.baseline,a.out)
    else:
        trace(a.baseline,a.out)


if __name__=="__main__":
    main()

