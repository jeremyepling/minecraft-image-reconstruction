"""Independent rectified texture periods and whole-sprite phase for observed wall masks."""
import cv2
import numpy as np

from benchmark.front100_single_plane_fit import judge, refine, source_rectification
from benchmark.full_block_lattice import atlas
from engine.atlas_count import _shortlist


def period_peaks(gray, support, axis):
    """Normalized self correlation at all supported lags in one rectified axis."""
    pixels, valid = (gray.T, support.T) if axis == 1 else (gray, support)
    size = pixels.shape[1]
    response = np.zeros(min(120, size // 2 + 1))
    for lag in range(4, len(response)):
        keep = valid[:, lag:] & valid[:, :-lag]
        if keep.sum() < 100:
            continue
        left = pixels[:, :-lag][keep]
        right = pixels[:, lag:][keep]
        response[lag] = np.mean(left * right) / max(.01, np.sqrt(np.mean(left**2) * np.mean(right**2)))
    peaks = []
    for i in range(5, len(response)-1):
        a, b, c = response[i-1:i+2]
        if b < .12 or b <= a or b < c:
            continue
        offset = np.clip(.5*(a-c)/(a-2*b+c), -.5, .5)
        # Repeats at several distances resolve noisy one-period measurements.
        steps, positions, weights = [1], [i+offset], [b]
        for n in (2, 3, 4):
            pred = (i+offset)*n
            low, high = max(5, int(pred-2)), min(len(response)-1, int(pred+3))
            if low >= high:
                continue
            j = low + np.argmax(response[low:high])
            if response[j] < .15 or not response[j-1] < response[j] >= response[j+1]:
                continue
            aa, bb, cc = response[j-1:j+2]
            steps.append(n)
            positions.append(j + np.clip(.5*(aa-cc)/(aa-2*bb+cc), -.5, .5))
            weights.append(bb)
        step = np.array(steps)
        pitch = np.dot(np.array(positions)*weights, step) / np.dot(step*weights, step)
        peaks.append((float(b + .12*sum(weights[1:]) - .0008*i), float(pitch)))
    return sorted(peaks, reverse=True)[:5]


def folded_phase(patch, support, pitches):
    """Observe a periodic 16x16 tile, then register its boundary against a real atlas sprite."""
    yy, xx = np.nonzero(support)
    if len(xx) < 300:
        return
    pitch_x, pitch_y = pitches
    x = np.floor((xx+.5)*16/pitch_x).astype(int) % 16
    y = np.floor((yy+.5)*16/pitch_y).astype(int) % 16
    index = x+16*y
    counts = np.bincount(index, minlength=256)
    if np.count_nonzero(counts) < 192:
        return
    g = patch[yy,xx].mean(1)
    avg = np.bincount(index, weights=g, minlength=256)/np.maximum(counts,1)
    avg[counts==0] = np.mean(g)
    avg = avg.reshape(16,16)
    avg -= avg.mean()
    if avg.std() < 1:
        return
    cat = atlas()
    keys, _ = _shortlist(patch, support, cat)
    spectra = np.fft.rfft2(cat.patterns[keys[:16]], axes=(-2,-1))
    corr = np.fft.irfft2(np.fft.rfft2(avg)*spectra.conjugate(), s=(16,16), axes=(-2,-1))/(256*avg.std())
    k, rot, iy, ix = np.unravel_index(corr.argmax(),corr.shape)
    def offset(a,b,c):
        return np.clip(.5*(a-c)/min(-1e-6,a+c-2*b),-.5,.5)
    field = corr[k, rot]
    ox = ix + offset(field[iy,(ix-1)%16],field[iy,ix],field[iy,(ix+1)%16])
    oy = iy + offset(field[(iy-1)%16,ix],field[iy,ix],field[(iy+1)%16,ix])
    return (float(corr.max()), [ox*pitch_x/16,oy*pitch_y/16], str(cat.labels[keys[k]]))


def texture_grid_bank(rgb, mask):
    rect = source_rectification(rgb,mask,scale=.67)
    if rect is None:
        return [], {'reason':'rectification unavailable'}
    h, patch, valid = rect
    gray = patch.mean(2).astype('f')
    highpass = gray-cv2.GaussianBlur(gray,(0,0),3)
    # Colour strata limit interference between material grids on different photographed depths.
    color = cv2.GaussianBlur(patch,(0,0),2).astype('f')
    samples = color[valid][::5]
    if len(samples) < 5:
        return [], {'reason':'insufficient rectified support'}
    cv2.setRNGSeed(20261128)
    _, _, centers = cv2.kmeans(samples,3,None,(cv2.TERM_CRITERIA_COUNT,20,0),1,cv2.KMEANS_PP_CENTERS)
    groups = ((color[:,:,None]-centers)**2).sum(3).argmin(2)
    offers, diag = [], {}
    for name, support in [('all',valid)]+[(str(i),valid & (groups==i)) for i in range(3)]:
        if support.sum() < 500:
            continue
        xs = period_peaks(highpass,support,0)
        ys = period_peaks(highpass,support,1)
        pairs = sorted([(sx+sy,px,py) for sx,px in xs for sy,py in ys if .55 < px/py < 1.65],reverse=True)[:10]
        ranked = []
        for strength,px,py in pairs:
            phase = folded_phase(patch,support,(px,py))
            if phase is None:
                continue
            score, (ox,oy), tile = phase
            matrix = h @ np.array([[px,0,ox],[0,-py,oy],[0,0,1.]])
            ranked.append((score, matrix, [px,py],tile))
        diag[name] = dict(x=xs,y=ys)
        for rank,(score,matrix,pitch,tile) in enumerate(sorted(ranked,key=lambda p:-p[0])[:3]):
            offers.append(dict(name=f'fold-{name}-{rank}',H=matrix.tolist(),pitch=pitch,fold=score,tile=tile))
    return offers, diag


def select_grid(rgb, mask, *, local=False):
    if local:
        from benchmark.local_texture_anchor_grids import local_grid_bank
        opts, diag = local_grid_bank(rgb,mask)
    else:
        opts, diag = texture_grid_bank(rgb,mask)
    cap = 6000 if local else 1800
    samples = np.column_stack(np.nonzero(mask)[::-1])[::5] + .5
    for op in opts:
        op['score'], op['proof'] = judge(np.array(op['H']),samples,mask,rgb,max_cells=cap)
    for op in sorted(opts,key=lambda x:-x['score'])[:2]:
        if op['proof'].get('verified',0) < 3:
            continue
        changed = refine(np.array(op['H']),mask,rgb,samples,max_cells=cap)
        if changed is not None:
            score, proof = judge(changed,samples,mask,rgb,max_cells=cap)
            opts.append(dict(op,name=op['name']+'-refit',H=changed.tolist(),score=score,proof=proof))
    eligible = [op for op in opts if op['score'] >= .12 and op['proof'].get('verified',0)>=max(4,.30*op['proof'].get('tested',0)) and op['proof'].get('verified_span_fraction',0)>=.35]
    return max(eligible,key=lambda o:o['score'],default=None),opts,diag
