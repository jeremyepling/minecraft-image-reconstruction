"""Native projective wall-grid proposals. Only RGB, image-only masks, charts and an atlas enter."""
import cv2
import numpy as np

from benchmark.expanded_wall_rulers import jacobian
from benchmark.full_block_lattice import atlas, verify_sprite
from engine.atlas_count import _shortlist
from engine.geometry import UNIT, project


def pencil(segments, anchor, axis):
    """Robust local line pencil from native LSD segments near the source wall."""
    ends = (segments.reshape(-1, 2, 2) - anchor) / 1000.
    delta = ends[:, 1] - ends[:, 0]
    length = np.linalg.norm(delta, axis=1)
    direction = delta / np.maximum(1e-8, length[:, None])
    keep = (abs(direction[:, 1-axis]) < .25) & (length > .012)
    ends, direction, length = ends[keep], direction[keep], length[keep]
    if len(ends) < 4:
        return
    mid = ends.mean(1)
    normal = direction[:, ::-1].copy()
    normal[:, 0] *= -1
    equations = np.c_[normal, -(mid*normal).sum(1)]
    top = np.argsort(-length)[:80]
    a, b = np.triu_indices(len(top), 1)
    trial = np.vstack((np.cross(equations[top[a]], equations[top[b]]), np.c_[direction[top], np.zeros(len(top))]))
    trial /= np.maximum(np.linalg.norm(trial, axis=1)[:, None], 1e-8)
    weight = np.minimum(length, .12)
    def votes(vps):
        distance = np.linalg.norm(vps[:, None, :2] - mid[None] * vps[:, None, 2:], axis=2)
        error = abs(vps @ equations.T) / np.maximum(distance, 1e-7)
        return np.maximum(0, 1 - (error/.017)**2), distance
    scores = np.concatenate([votes(part)[0] @ weight for part in np.array_split(trial, 12)])
    vp = trial[scores.argmax()]
    for _ in range(4):
        agreement, distance = votes(vp[None])
        w = (agreement[0]**2 * weight) / np.maximum(distance[0]**2, .002)
        vp = np.linalg.eigh((equations*w[:, None]).T @ equations)[1][:, 0]
    if vp[axis] < 0:
        vp = -vp
    vp /= np.linalg.norm(vp[:2])
    return np.r_[vp[:2] + anchor * vp[2]/1000., vp[2]/1000.]


def source_rectification(rgb, mask, scale=.38):
    yy, xx = np.where(mask)
    anchor = np.array([np.median(xx), np.median(yy)])
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    segments = cv2.createLineSegmentDetector().detect(gray)[0]
    if segments is None:
        return
    segments = segments[:, 0]
    near = cv2.dilate(mask.astype('B'), np.ones((21, 21), 'B'))
    x, y = np.rint(segments.reshape(-1, 2, 2).mean(1)).astype(int).T
    lines = segments[near[y, x] > 0]
    axes = [pencil(lines, anchor, i) for i in (0, 1)]
    if any(a is None for a in axes):
        return
    # Positive image right and down for template search, one local unit per source pixel.
    h = np.column_stack((*axes, np.r_[anchor, 1]))
    corners = project(np.linalg.inv(h), np.c_[xx[::16], yy[::16]])
    low = corners.min(0)-3
    high = corners.max(0)+3
    size = np.ceil((high-low)*scale).astype(int)
    if min(size) < 10 or max(size) > 1400:
        return
    h = h @ np.array([[1/scale, 0, low[0]], [0, 1/scale, low[1]], [0, 0, 1]])
    yy, xx = np.indices(tuple(size[::-1]))
    x, y = np.moveaxis(project(h, np.stack((xx+.5, yy+.5), axis=-1)), -1, 0)
    maps = ((x-.5).astype('f'), (y-.5).astype('f'))
    return (h, cv2.remap(rgb, *maps, cv2.INTER_LINEAR),
            cv2.remap(mask.astype('B'), *maps, cv2.INTER_NEAREST).astype(bool))


def repeated_centers(gray, support, key, rotation, size, h):
    """Estimate native whole-block periods and projective drift from separated sprite detections."""
    cat=atlas()
    tile=cv2.resize(cat.patterns[key,rotation],(size,size),interpolation=cv2.INTER_LINEAR)
    response=cv2.matchTemplate(gray,tile,cv2.TM_CCOEFF_NORMED)
    integ=cv2.integral(support.astype('B'))
    counts=integ[size:,size:]-integ[:-size,size:]-integ[size:,:-size]+integ[:-size,:-size]
    response[counts<.83*size**2]=-1
    local=cv2.dilate(response,np.ones((max(3,int(.7*size)),)*2,'B'))
    y,x=np.where((response>=local-1e-5)&(response>=max(.57,.78*float(response.max()))))
    if len(x)<8:
        return
    ranked=np.argsort(-response[y,x],kind='stable')[:280]
    points=np.c_[x[ranked],y[ranked]]+size/2
    pairs=points[:,None]-points[None,:]
    axes=[]
    for axis in (0,1):
        gap=pairs[:,:,axis]/size
        n=np.rint(gap)
        aligned=(n>=1)&(n<=4)&(abs(gap-n)<.22)&(abs(pairs[:,:,1-axis])<.19*size)
        if aligned.sum()<3:
            return
        axes.append(np.median(pairs[aligned]/n[aligned,None],axis=0))
    # The coarse peak spacing can be a few percent wrong, enough to lose alignment across a long wall.
    directions=np.column_stack(axes)
    if np.linalg.det(directions)<.3*size*size:
        return
    best=None
    for center in points[:8]:
        coords=np.linalg.solve(directions,(points-center).T).T
        lattice=np.rint(coords)
        valid=(abs(lattice-coords).max(1)<.31)
        lattice=lattice[valid]*[1,-1]+.5
        if len(lattice)<8 or np.linalg.matrix_rank(lattice-lattice.mean(0))<2:
            continue
        matrix, inlier=cv2.findHomography(lattice,points[valid],cv2.RANSAC,max(.65,.075*size))
        if matrix is None or inlier.sum()<7:
            continue
        quality=int(inlier.sum())
        if best is None or quality>best[0]:
            best=quality,matrix
    return h@best[1] if best else None


def template_proposals(rgb, mask, scale=.38, *, repeat=False):
    rectified = source_rectification(rgb, mask, scale)
    if rectified is None:
        return [], {}
    h, patch, valid = rectified
    cat = atlas()
    gray = np.ascontiguousarray(patch.mean(2).astype('f'))
    # A wall can contain brick, wood and stone. Give each source color group its own search.
    smooth = cv2.blur(patch, (7, 7)).astype('f')
    cv2.setRNGSeed(20261128)
    sample = smooth[valid][::4]
    _, _, colors = cv2.kmeans(sample, min(5, len(sample)), None,
                              (cv2.TERM_CRITERIA_COUNT, 30, 0.), 1, cv2.KMEANS_PP_CENTERS)
    groups = ((smooth[:, :, None]-colors)**2).sum(3).argmin(2)
    proposals = []
    for group in range(len(colors)):
        support = valid & (groups == group)
        if support.sum() < 140:
            continue
        keys, loss = _shortlist(patch, support, cat)
        area = cv2.integral(support.astype('B'))
        picks = []
        for size in range(6, min(min(gray.shape), 46)+1):
            covered = area[size:, size:]-area[:-size, size:]-area[size:, :-size]+area[:-size, :-size]
            allowed = covered >= .83*size**2
            if not allowed.any():
                continue
            for key in keys[:8]:
                if cat.spreads[key].mean() < 2:
                    continue
                for rotation in (0, 2, 4, 6):
                    tile = cv2.resize(cat.patterns[key, rotation], (size, size), interpolation=cv2.INTER_LINEAR)
                    match = cv2.matchTemplate(gray, tile, cv2.TM_CCOEFF_NORMED)
                    match[~allowed] = -1
                    _, score, _, xy = cv2.minMaxLoc(match)
                    if score >= .62:
                        picks.append((score, size, xy, int(key), rotation))
        # Keep distinct scales and origins, allowing competition between texture families.
        kept = []
        for score, size, xy, key, rot in sorted(picks, reverse=True):
            if any(abs(size-other)<2 and np.max(abs((np.subtract(xy, pos)/size+.5)%1-.5)) < .18
                   for other, pos in kept):
                continue
            kept.append((size, xy))
            warp = h @ np.array([[size, 0, xy[0]], [0, -size, xy[1]+size], [0, 0, 1]])
            if repeat:
                fitted=repeated_centers(gray,support,key,rot,size,h)
                if fitted is not None:
                    proposals.append((f'repeated-{group}-{len(kept)}',fitted))
            else:
                proposals.append((f'native-{group}-{len(kept)}', warp))
            if len(kept) >= 4:
                break
    return proposals, dict(rectifier=h.tolist(), groups=len(colors), native_proposals=len(proposals))


def supported_cells(h, points, mask, *, max_cells=1800):
    from benchmark.shared_corner_rows import sample
    from benchmark.expanded_wall_rulers import SAMPLES
    uv = project(np.linalg.inv(h), points)
    if not np.isfinite(uv).all() or abs(uv).max() > 1e5:
        return np.empty((0, 2), int)
    bins = np.unique(np.floor(uv).astype(int), axis=0)
    centers = project(h, bins + .5)
    bins = bins[sample(mask, centers, 1)]
    if len(bins) > max_cells:
        return np.empty((0, 2), int)
    support = sample(mask, project(h, bins[:, None, None, :]+SAMPLES), 1).mean((1, 2))
    return bins[support >= .78]


def judge(h, points, mask, rgb, *, max_cells=1800):
    bins = supported_cells(h, points, mask, max_cells=max_cells)
    if not len(bins):
        return 0., {}
    # Same native atlas validator as the downstream matcher, including checks on each texture half.
    chosen = bins[np.linspace(0, len(bins)-1, min(40, len(bins))).astype(int)]
    quads = project(h, chosen[:, None]+UNIT)
    hits = [verify_sprite(rgb, q[[3, 2, 1, 0]]) for q in quads]
    quality = np.array([r[2] if r else 0. for r in hits])
    # Reward the coverage of coherent, above-threshold native whole sprites.
    area = np.array([abs(cv2.contourArea(q.astype('f'))) for q in quads])
    score = (area*quality**2).mean()*len(bins)/mask.sum()
    verified_centers = quads[quality>0].mean(1)
    extent = np.ptp(quads.mean(1), axis=0)
    span = np.ptp(verified_centers,axis=0) if len(verified_centers) else np.zeros(2)
    return float(score), dict(viable_cells=len(bins), verified=sum(r is not None for r in hits),
                              tested=len(chosen), mean_corr=float(quality.mean()),
                              verified_span_fraction=float(np.linalg.norm(span)/max(1., np.linalg.norm(extent))))


def refine(h, mask, rgb, points, *, max_cells=1800):
    """Refit a shared H to native template centers independently recovered at many observed cells."""
    bins = supported_cells(h, points, mask, max_cells=max_cells)
    if len(bins) < 4:
        return
    bins = bins[np.linspace(0, len(bins)-1, min(110, len(bins))).astype(int)]
    cat = atlas()
    tangents = np.mgrid[-.25:1.251:1/32, -.25:1.251:1/32][::-1].transpose(1,2,0) + .5/32
    origins, pixels = [], []
    for uv in bins:
        xy = project(h, uv + tangents)
        native = cv2.remap(rgb, (xy[:,:,0]-.5).astype('f'), (xy[:,:,1]-.5).astype('f'), cv2.INTER_LINEAR)
        center = native[8:40, 8:40]
        keys, _ = _shortlist(center, np.ones((32, 32),bool), cat)
        gray = np.ascontiguousarray(native.mean(2).astype('f'))
        best = (.67, None, None)
        for key in keys[:10]:
            for rot in (0, 2, 4, 6, 1, 3, 5, 7):
                tile = cv2.resize(cat.patterns[key, rot], (32, 32), interpolation=cv2.INTER_LINEAR)
                score = cv2.matchTemplate(gray, tile, cv2.TM_CCOEFF_NORMED)
                _, peak, _, at = cv2.minMaxLoc(score)
                if peak > best[0]:
                    best = (peak, at, key)
        if best[1] is not None:
            # Exact fractional texel boundaries would be ±1/64 of this measurement.
            delta = (np.asarray(best[1])-8)/32
            origins.append(uv+.5)
            pixels.append(project(h, uv+.5+delta))
    if len(origins) < 5 or np.linalg.matrix_rank(np.subtract(origins, np.mean(origins,axis=0))) < 2:
        return
    updated, good = cv2.findHomography(np.asarray(origins), np.asarray(pixels), cv2.RANSAC, 1.8)
    if updated is None or good.sum() < max(5, len(origins)*.50):
        return
    # Guard distant poles and implausible local scale changes on the source support.
    anchor = np.mean(origins, axis=0)
    old = np.linalg.norm(jacobian(h, anchor), axis=0)
    new = np.linalg.norm(jacobian(updated, anchor), axis=0)
    if min(new/old) > .80 and max(new/old) < 1.25:
        return updated
