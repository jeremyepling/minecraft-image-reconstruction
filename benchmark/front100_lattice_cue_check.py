"""Compare frozen 2D lattice hypotheses against line evidence on the same native pixels."""
import argparse
from pathlib import Path

import cv2
import numpy as np

from benchmark.expanded_baseline import digest, read, save
from benchmark.expanded_wall_rulers import reference_chart
from benchmark.floating_package_rechecks import native_mask
from benchmark.front100_perfect_grid_origin import CASES, chart_support
from engine.geometry import project


def variant(h, *, pitch=1., u=0., v=0.):
    matrix = np.diag([pitch, pitch, 1.])
    matrix[:2,2] = u, v
    return h @ matrix


def choices(incumbent, exact, secondary):
    hypotheses = {"incumbent":incumbent, "source_half_shift_v":variant(incumbent,v=.5),
                  "exact_dominant":exact, "exact_half_shift_u":variant(exact,u=.5),
                  "exact_half_shift_v":variant(exact,v=.5), "exact_half_shift_uv":variant(exact,u=.5,v=.5),
                  "exact_twice_line_density":variant(exact,pitch=.5)}
    for u, v in [(0,0),(0,1),(1,0),(1,1)]:
        hypotheses[f"exact_half_line_density_parity_{u}{v}"] = variant(exact,pitch=2.,u=u,v=v)
    if secondary is not None:
        hypotheses["exact_secondary"] = secondary
    return hypotheses


def line_distance(h, xy, uv, axis, phase):
    """Perpendicular native pixel distance to the nearer of the bracketing lines."""
    inverse = np.linalg.inv(h)
    base = np.floor(uv[:,axis] - phase) + phase
    dist = np.full(len(xy), np.inf)
    for position in [base,base+1]:
        image_lines = inverse[axis,None,:] - position[:,None]*inverse[2,None,:]
        normal = np.linalg.norm(image_lines[:,:2],axis=1)
        values = abs(np.sum(image_lines[:,:2]*xy,axis=1) + image_lines[:,2])/normal
        dist = np.minimum(dist,values)
    return dist


def score_region(mask, hypotheses, fields, line_angles=None):
    # Applying identical erosion to the entire domain/signed plane eliminates
    # the silhouette and uncertain trim; every hypothesis sees the same pixels.
    native = cv2.erode(mask.astype(np.uint8),np.ones((5,5),np.uint8)).astype(bool)
    y, x = np.where(native)
    xy = np.column_stack((x,y))+.5
    radius = 1.25
    values={name: np.minimum(data[y,x],5.) for name,data in fields.items()}
    if line_angles is not None:
        angle = line_angles[y,x]
        direction = np.column_stack((np.cos(angle),np.sin(angle)))
    records={}
    for name, h in hypotheses.items():
        uv = project(np.linalg.inv(h),xy)
        seam = [line_distance(h,xy,uv,axis,0.) <= radius for axis in range(2)]
        center = [line_distance(h,xy,uv,axis,.5) <= radius for axis in range(2)]
        both = seam[0] | seam[1]
        arm={}
        for field, distances in values.items():
            axes=[]
            for axis in range(2):
                # Exclude intersections with the chart's transverse seams in both
                # densities. Means normalize for the length and count of measured lines.
                eligible = ~seam[1-axis]
                edge = eligible & seam[axis]
                middle = eligible & center[axis]
                if min(edge.sum(),middle.sum()) < 10:
                    raise ValueError(f"Insufficient native samples in {name} axis {axis}")
                boundary_mean = float(distances[edge].mean())
                middle_mean = float(distances[middle].mean())
                axes.append(dict(axis=axis, seam_pixels=int(edge.sum()), halfway_pixels=int(middle.sum()),
                                 seam_mean_px=boundary_mean, halfway_mean_px=middle_mean,
                                 contrast_px=middle_mean-boundary_mean))
            source = distances <= radius
            common = int((source & both).sum())
            arm[field]=dict(axes=axes, mean_contrast_px=float(np.mean([a["contrast_px"] for a in axes])),
                            line_f1=2*common/(int(source.sum())+int(both.sum())),
                            source_line_pixels=int(source.sum()), grid_line_pixels=int(both.sum()),
                            overlapping_line_pixels=common)
        # Independent check using the second cached field. In DeepLSD's native
        # x-right/y-down convention line_level is tangent angle modulo pi.
        if line_angles is not None:
            by_axis = []
            strength = 5. - values["deeplsd"]
            for axis in range(2):
                step = np.eye(2)[1-axis]
                tangent = project(h, uv+step)-xy
                tangent /= np.linalg.norm(tangent,axis=1)[:,None]
                response = strength * np.sum(tangent * direction,axis=1)**2
                eligible = ~seam[1-axis]
                boundary = float(response[eligible & seam[axis]].mean())
                mid = float(response[eligible & center[axis]].mean())
                by_axis.append(dict(axis=axis,seam_strength=boundary,halfway_strength=mid,contrast_px=boundary-mid))
            arm["oriented_deeplsd"] = dict(axes=by_axis,mean_contrast_px=float(np.mean([a["contrast_px"] for a in by_axis])))
        records[name]=arm
    rankings={field:{metric:sorted(records,key=lambda name:-records[name][field][metric])
                     for metric in ("mean_contrast_px","line_f1")} for field in fields}
    if line_angles is not None:
        rankings["oriented_deeplsd"]={"mean_contrast_px":sorted(records,key=lambda n:-records[n]["oriented_deeplsd"]["mean_contrast_px"])}
    return dict(pixels_before_erosion=int(mask.sum()),pixels=int(native.sum()),hypotheses=records,rankings=rankings)


def run(args):
    fixtures=read(args.fixtures)
    evidence=read(args.grid/"eligibility.json")
    if evidence["fixtures_sha256"] != digest(args.fixtures):
        raise ValueError("Different frozen pilot")
    manifest=read(args.line/"fields/manifest.json")
    rows={}
    for entry in fixtures["cases"]:
        cid=entry["id"]
        if cid not in CASES:
            continue
        target=CASES[cid]
        base=args.baseline/"original"/cid
        gold=args.grid/"lattice-owned/original"/cid
        source=Path(entry["variants"]["original"]["image"])
        if digest(source)!=entry["rgb_sha256"]:
            raise ValueError("Source mismatch")
        frame=Path(entry["frame"])
        for name,sha in entry["reference_sha256"].items():
            if digest(frame/name)!=sha:
                raise ValueError("Reference mismatch")
        labels=read(frame/"labels.json")
        with np.load(frame/"labels.npz") as data:
            owner=data["face_id"]
        kinds={b["id"]:b.get("geometry_kind","full_cube") for b in labels["blocks"]}
        gray=cv2.imread(str(source),cv2.IMREAD_GRAYSCALE)
        provenance=manifest["fields"][cid]
        field_path=args.line/"fields"/provenance["file"]
        if digest(field_path)!=provenance["sha256"] or provenance["source_sha256"]!=entry["rgb_sha256"]:
            raise ValueError("DeepLSD field mismatch")
        with np.load(field_path) as data:
            deep=data["distance"].astype(np.float32)
            angles=data["angle"].astype(np.float32)
        if deep.shape!=gray.shape or owner.shape!=gray.shape:
            raise ValueError("Native source resolution mismatch")
        canny=cv2.Canny(gray,50,150,L2gradient=True)
        classical=cv2.distanceTransform((canny==0).astype(np.uint8),cv2.DIST_L2,cv2.DIST_MASK_PRECISE)
        fields={"deeplsd":deep,"canny":classical}
        chart=next(c for c in read(base/"charts.json")["charts"] if c["id"]==target)
        exact=next(c for c in read(gold/"charts.json")["charts"] if c["id"]==target)
        plane=next(p for p in read(base/"source-handoff/surfaces.json")["planes"] if p["id"]==target)
        domain=chart_support(chart,native_mask(plane,gray.shape[::-1]))
        measurement=read(args.grid/"measure"/(cid+".json"))
        masks={"source_chart":domain}
        secondary=None
        for label, row in [("dominant",measurement)]+[("secondary",r) for r in measurement["secondary_planes"]]:
            faces=[f for f in labels["faces"] if f["direction"]==row["plane"][0] and
                   f["corners_world"][0][np.flatnonzero(f["normal_world"]).item()]==row["plane"][1]]
            masks[label]=domain & np.isin(owner,[f["id"] for f in faces])
            if label=="secondary":
                secondary,_=reference_chart(faces,kinds,np.array(labels["camera"]["world_to_pixel_homogeneous"]))
        hypotheses=choices(np.asarray(chart["H"]),np.asarray(exact["H"]),secondary)
        groups={label:score_region(mask,hypotheses,fields,angles) for label,mask in masks.items()}
        rows[cid]=dict(source_sha256=entry["rgb_sha256"],field_sha256=provenance["sha256"],
                       baseline_chart_sha256=digest(base/"charts.json"),exact_chart_sha256=digest(gold/"charts.json"),
                       target=target,groups=groups)
        for label,group in groups.items():
            print(cid,label,[(cue,group["rankings"][cue]["mean_contrast_px"][:3]) for cue in fields],flush=True)
    report=dict(fixtures_sha256=digest(args.fixtures),checkpoint_sha256=manifest["checkpoint_sha256"],
                measured_baseline="b0b6e3b",integration="e5d37d6",diagnostic_source="87679e3",
                activation="two previously changed test views",radius_pixels=1.25,erosion_kernel_pixels=5,
                response_clip_pixels=5.,cases=rows)
    save(args.out/"scores.json",report)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    for key in ("fixtures","baseline","line","grid","out"):
        parser.add_argument("--"+key,required=True,type=Path)
    run(parser.parse_args())
