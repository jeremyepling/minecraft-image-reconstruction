"""Prepare audited pilot examples. Source tensors are built before opening native targets."""
from collections import Counter
from pathlib import Path

import cv2
import numpy as np

from training.visible_block_reader_data import SIZE, read, sha, write, targets, load_supervision
from training.visible_block_pilot_features import tensor_inputs


def competing_planes(mask, truth):
    """Record label-side alternatives when two photographed planes explain similar mask areas."""
    owner, faces, groups = truth
    counts = np.bincount(owner[mask].astype(np.int32))
    planes = {}
    for fid in np.flatnonzero(counts):
        if fid in groups:
            group = groups[fid]
            pixels, positions = planes.setdefault(group, [0, []])
            planes[group][0] = pixels + int(counts[fid])
            positions.append(faces[fid]["xyz_world"])
    ordered = sorted(planes.items(), key=lambda p:-p[1][0])
    if not ordered:
        return []
    contenders = []
    for group,(pixels,positions) in ordered:
        if pixels < .80*ordered[0][1][0] or pixels < .20*counts.sum():
            continue
        xy = np.asarray(positions)[:,[2-group[0],1]]
        contenders.append(dict(dimensions=(np.ptp(xy,axis=0)+1).tolist(),pixels=pixels,
                               direction=group[1],plane_coordinate=float(group[2])))
    return contenders


def visibility_target(mask, lo, span, dims, quad, truth, depth, camera):
    """Known empty means the photographed ray cleared this wall plane. Nearer first hits remain unknown."""
    owner, faces, groups = truth
    counts = np.bincount(owner[mask].astype(int))
    weights = Counter()
    for fid in np.flatnonzero(counts):
        if fid in groups:
            weights[groups[fid]] += int(counts[fid])
    group = weights.most_common(1)[0][0]
    face_ids = [fid for fid, name in groups.items() if name == group]
    representative = faces[max(face_ids, key=lambda i: counts[i] if i < len(counts) else 0)]
    native_quad = quad * span + lo
    x, y = lo
    r, b = lo + span
    # Inspect every photographed ray in the crop, including openings the source mask excluded.
    height, width = int(span[1]), int(span[0])
    ys, xs = np.indices((height,width), dtype=np.int32).reshape(2,-1)
    points = np.column_stack((xs+x+.5, ys+y+.5, np.ones(len(xs))))
    inv = cv2.getPerspectiveTransform(native_quad.astype("float32"), np.float32([[0,0],[1,0],[1,1],[0,1]]))
    uvw = points @ inv.T
    uv = uvw[:,:2] / uvw[:,2:]
    within = np.all((uv >= 0) & (uv < 1), axis=1)
    # Reciprocal camera depth is affine in image coordinates on this physical plane.
    world = np.asarray(representative["corners_world"])
    z = (world - camera["eye_world"]) @ np.asarray(camera["world_to_camera_rotation"])[2]
    pixel = np.column_stack((representative["corners_px"], np.ones(4)))
    plane_z = 1 / (points @ np.linalg.lstsq(pixel, 1/z, rcond=None)[0])
    first = owner[ys+y,xs+x]
    measured = depth[ys+y,xs+x]
    same = np.isin(first, face_ids)
    # Native background on these audited void scenes has no opaque building hit.
    clear = (first == 0) | (np.isfinite(measured) & (measured > plane_z + .02))
    known = np.zeros((height,width),np.float32)
    positive = np.zeros_like(known)
    known[ys,xs] = within & (same | clear)
    positive[ys,xs] = within & same
    def resized(field):
        return cv2.resize(field, (SIZE,SIZE), interpolation=cv2.INTER_AREA)
    k = resized(known)
    return np.where(k >= .5, resized(positive)/np.maximum(k,1e-6), -1).astype(np.float32), dict(
        seen_own_face=int((within & same).sum()), clear_ray=int((within & ~same & clear).sum()),
        nearer_or_ambiguous=int((within & ~same & ~clear).sum()))


def cell_targets(mask,lo,span,dims,quad,truth,support):
    """Project observed face centers into the target grid; leave obscured empty cells unresolved."""
    owner,faces,groups=truth
    counts=np.bincount(owner[mask].astype(np.int32))
    weights=Counter()
    for fid in np.flatnonzero(counts):
        if fid in groups:
            weights[groups[fid]]+=int(counts[fid])
    group=weights.most_common(1)[0][0]
    chart=cv2.getPerspectiveTransform(np.float32([[0,0],[dims[0],0],dims,[0,dims[1]]]),np.float32(quad))
    photograph=[fid for fid,g in groups.items() if g==group and faces[fid].get("visible_pixels",1)>0]
    centers=np.float32([np.mean(faces[fid]["corners_px"],axis=0) for fid in photograph])
    observed=cv2.perspectiveTransform(np.float32((centers-lo)/span)[None],np.linalg.inv(chart))[0]
    positions=list(map(tuple,np.floor(observed).astype(int)))
    positives={uv for fid,uv in zip(photograph,positions) if fid<len(counts) and counts[fid]>0}
    photographed=set(positions)
    width,height=dims.astype(int)
    coords=np.indices((height,width))[::-1].transpose(1,2,0).reshape(-1,2)
    probes=(np.indices((3,3))[::-1].transpose(1,2,0).reshape(-1,2)+.5)/3
    xy=cv2.perspectiveTransform(np.float32(coords[:,None,:]+probes).reshape(1,-1,2),chart).reshape(-1,9,2)
    onsite=np.all((xy>=0)&(xy<1),axis=2)
    xi,yi=np.clip(xy*SIZE,0,SIZE-1).astype(int).transpose(2,0,1)
    values=support[yi,xi]
    negative=((values>=0)&(values<=.05)&onsite).sum(1)>=7
    rows=[]
    for i,uv in enumerate(coords):
        positive=tuple(uv) in positives
        if positive or negative[i] and tuple(uv) not in photographed:
            # Outside-crop sites cannot support a candidate cell.
            sites=np.where(onsite[i],yi[i]*SIZE+xi[i],SIZE*SIZE)
            rows.append([int(uv[0]),int(uv[1]),int(positive),*sites.tolist()])
    return rows


def prepare(baselines, out, available=False):
    from benchmark import visible_block_training_score as score
    from benchmark.visible_block_training_score import SourceWallInputs
    cv2.setNumThreads(1)
    root=Path(__file__).parent
    schema={name:sha(root/name) for name in ("visible_block_pilot_features.py","visible_block_reader_data.py",
                                             "visible_block_reader_pilot_data.py")}
    schema["source_wall_loader"]=sha(Path(score.__file__))
    old=read(out/"index.json") if (out/"index.json").is_file() else {}
    reusable={}
    if old.get("preprocessing")==schema:
        for row in old["walls"]:
            reusable.setdefault(row["id"],[]).append(row)
    rows, fixture_hashes, families, keys, receipts = [], [], {}, set(), {}
    for base in baselines:
        fixture = base/"fixtures.json"
        fixture_hashes.append(sha(fixture))
        for case in read(fixture)["cases"]:
            fid, split, family = (case[k] for k in ("id","split","family"))
            if split not in ("train","validation") or families.setdefault(family,split) != split:
                raise ValueError("Pilot accepts only disjoint development families")
            if available and not (base/"original"/fid/"charts.json").is_file():
                continue
            if fid in keys:
                raise ValueError(f"Duplicate pilot frame {fid}")
            keys.add(fid)
            folder = Path(case["frame"])
            packet_dir=base/"original"/fid
            receipts[fid]={name:sha(packet_dir/name) for name in (
                "charts.json","source-handoff/surfaces.json","source-handoff/counts.json")}
            receipts[fid].update(rgb=sha(folder/"rgb.png"),labels=sha(folder/"labels.json"),
                                 owners=sha(folder/"labels.npz"),receipt=sha(folder/"frame.json"))
            if (receipts[fid]["rgb"]!=case["rgb_sha256"]
                    or receipts[fid]["labels"]!=case["reference_sha256"]["labels.json"]
                    or receipts[fid]["owners"]!=case["reference_sha256"]["labels.npz"]):
                raise ValueError(f"Frozen fixture data changed for {fid}")
            if (fid in reusable and old.get("frame_receipts",{}).get(fid)==receipts[fid]
                    and all((out/r["file"]).is_file() and r["split"]==split and r["family"]==family
                            for r in reusable[fid])):
                rows.extend(reusable[fid])
                continue
            packet = SourceWallInputs.load(folder/"rgb.png", base/"original"/fid)
            if packet.source_sha256 != case["rgb_sha256"]:
                raise ValueError(f"RGB receipt differs for {fid}")
            source = []
            for wall, measurement in sorted(packet.wall_measurements.items()):
                mask = packet.all_wall_masks[wall]
                inputs = tensor_inputs(packet.rgb, mask)
                if inputs is not None:
                    source.append((wall,measurement,mask,inputs))
            _, truth, files = load_supervision(folder,case)
            labels = read(folder/"labels.json")
            with np.load(folder/"labels.npz") as maps:
                depth = maps["depth_z"]
            for wall,measured,mask,(image,lo,span) in source:
                dims,quad,support,valid = targets(mask,lo,span,truth)
                rivals = competing_planes(mask,truth)
                if len(rivals)>1:
                    valid = 0.
                    support = np.full_like(support,-1.)
                counts, cell_sites = {}, []
                if valid:
                    support,counts = visibility_target(mask,lo,span,dims,quad,truth,depth,labels["camera"])
                    cell_sites = cell_targets(mask,lo,span,dims,quad,truth,support)
                target = out/"examples"/fid/(wall+".npz")
                target.parent.mkdir(parents=True,exist_ok=True)
                np.savez(target,image=image,dims=dims,quad=quad,support=support,valid=np.float32(valid),
                         span=span,lo=lo)
                rows.append(dict(id=fid,wall=wall,split=split,family=family,category=measured["category"],
                    file=str(target.relative_to(out)),sample_sha256=sha(target),rgb_sha256=files["rgb.png"],
                    labels_sha256=files["labels.json"],owner_sha256=files["labels.npz"],valid=bool(valid),
                    dimensions=dims.astype(int).tolist(),condition=case.get("condition"),counts=counts,
                    competing_planes=rivals if len(rivals)>1 else [],
                    cell_sites=cell_sites,
                    frame=str(folder),baseline=str(base),eligible=wall in packet.walls))
    if not rows:
        raise ValueError("No completed source walls in selected fixtures")
    write(out/"index.json",dict(walls=rows,source_fixtures_sha256=fixture_hashes,
        preprocessing=schema,frame_receipts=receipts,available_only=available,frame_count=len(keys),
        source_features="Only whole/native RGB and screenshot-derived support", families=families,
        ambiguity="Exclude single-target losses when competing planes each cover 20% of the source mask and reach 80% of the strongest plane. A valid single plane requires 60% purity.",
        supervision="Visible cube plane extent, projected corners, first-hit ray relationship to the plane. Nearer and ambiguous pixels excluded."))

