"""Source-feature extraction and bounded ranker reused from the 5b28271 option-bank experiment."""


import numpy as np
from engine.geometry import UNIT, project


FEATURES = ('atlas_coverage_delta', 'confident_cells_delta', 'density_log_ratio', 'join_delta',
            'orientation_resolved', 'kept_chart', 'atlas_change_fraction', 'edge_delta',
            'anchor_cell_fraction', 'same_sprite_pairs_delta')


def chart_features(chart, gray, mask):
    cells = chart['cells']
    allowed = set(map(tuple, chart['export_uv'])) if 'export_uv' in chart else None
    used = [c for c in cells if allowed is None or (c['u'], c['v']) in allowed]
    verified = {(c['u'], c['v']): c['block_id'] for c in used if not c.get('fallback')}
    near = sum(verified.get((u+du,v+dv)) == material for (u,v),material in verified.items()
               for du,dv in ((1,0),(0,1)))
    edge = 0.
    if used:
        sample = used[::max(1, len(used)//192)]
        bins = np.asarray([(c['u'],c['v']) for c in sample])
        offsets = np.array([[.5,0.], [0.,.5], [.5,.25], [.25,.5]])
        points = np.floor(project(np.asarray(chart['H']), bins[:,None,:]+offsets)).astype(int)
        x = np.clip(points[...,0], 0, mask.shape[1]-1)
        y = np.clip(points[...,1], 0, mask.shape[0]-1)
        visible = mask[y,x].all(axis=1)
        values = gray[y,x][visible]
        if len(values):
            edge = float((values[:,:2].mean() - values[:,2:].mean()) / 255.)
    return dict(verified=len(verified)/max(1,len(used)), confidence=np.mean(
        [float(c.get('confidence',0)) for c in used]) if used else 0.,
        count=len(used), edge=edge, pairs=near/max(1,len(used)))


def vector(base, trial, current, assembly, cid):
    chart_origins, blocks, old = current
    return dict(atlas_coverage_delta=trial['verified']-base['verified'],
                confident_cells_delta=trial['confidence']-base['confidence'],
                density_log_ratio=float(np.log((1+trial['count'])/(1+base['count']))),
                join_delta=len(assembly['joins'])-len(old['joins']),
                orientation_resolved=int(bool(assembly['orientation'])),
                kept_chart=int(cid in assembly['selected_origins']),
                atlas_change_fraction=assembly['projected_material']['changed']/max(1,assembly['size']),
                edge_delta=trial['edge']-base['edge'],
                anchor_cell_fraction=sum(cid_ in chart_origins for cid_ in assembly['selected_origins']) /
                max(1,len(chart_origins)),
                same_sprite_pairs_delta=trial['pairs']-base['pairs'])


def native_lookup(charts, origins, coords):
    from benchmark.relative_face_assembly import axis_vector
    by_id = {c['id']:c for c in charts}
    visible = {}
    for cid in sorted(origins, key=lambda key: -by_id[key].get('confidence',0.)):
        chart = by_id[cid]
        u,v = (axis_vector(a) for a in chart['axes'])
        n = axis_vector(chart['normal_axis'])
        at = np.asarray(origins[cid])+np.minimum(0,u)+np.minimum(0,v)-np.maximum(0,n)
        allowed = set(map(tuple,chart['export_uv'])) if 'export_uv' in chart else None
        for cell in chart['cells']:
            uv = cell['u'],cell['v']
            if allowed is not None and uv not in allowed:
                continue
            xyz = tuple((at+uv[0]*u+uv[1]*v).tolist())
            if xyz in coords and xyz not in visible:
                visible[xyz] = dict(xyz=xyz, chart=cid, uv=uv,
                                    quad=project(np.asarray(chart['H']),UNIT+uv))
    if visible.keys() != coords:
        raise ValueError('Source chart projection does not cover the decoded placement pack')
    return visible


def summarize(parts, gray, mask):
    groups = [chart_features(part,gray,mask) for part in parts]
    sizes = [part['count'] for part in groups]
    total = sum(sizes)
    if not total:
        return dict(verified=0.,confidence=0.,edge=0.,pairs=0.,count=0)
    return dict(count=total,**{name:float(np.average([part[name] for part in groups],weights=sizes))
                               for name in ('verified','confidence','edge','pairs')})


NATIVE = 'same_block_majority_and_full_face_overlap'


STUMPS = 24


LEARNING_RATE = .15


def utility(row, option, extra_cost):
    before = row['baseline']['geometry']['strict']
    after = option['score']['geometry']['strict']
    votes = option['paired']
    native = votes['gain_native'].get(NATIVE,0) - votes['loss_native'].get(NATIVE,0)
    return native - extra_cost*(after['extras']-before['extras'])


def eligible_features(option):
    f = option['features']
    return bool(f['orientation_resolved'] and f['anchor_cell_fraction'] >= .75 and f['join_delta'] >= 0)


def best(row, rank, *, minimum=0.):
    options = row['options']
    if not options:
        return None
    selected = max(options,key=rank)
    return selected if rank(selected) > minimum else None


def train(rows):
    inputs, targets, weights = [], [], []
    for row in rows:
        options = [p for p in row['options'] if eligible_features(p)]
        for option in options:
            inputs.append([option['features'][f] for f in FEATURES])
            targets.append(np.clip(utility(row,option,1.)/max(20,row['baseline']['exported']), -2., 2.))
            weights.append(1./len(options))
    if not inputs:
        return []
    x, truth, w = np.array(inputs), np.array(targets), np.array(weights)
    predicted = np.zeros(len(x))
    tests = []
    for feature in range(x.shape[1]):
        thresholds = np.unique(np.quantile(x[:,feature], np.linspace(.10,.90,17)))
        for boundary in thresholds:
            left = x[:,feature] <= boundary
            if left.sum() >= 8 and (~left).sum() >= 8:
                tests.append((feature,float(boundary),left))
    model = []
    for _ in range(STUMPS):
        residual = truth - predicted
        best_test = None
        best_error = float((w*residual**2).sum())
        for feature, boundary, left in tests:
            a = float(np.average(residual[left],weights=w[left]))
            b = float(np.average(residual[~left],weights=w[~left]))
            correction = LEARNING_RATE*np.where(left,a,b)
            error = float((w*(residual-correction)**2).sum())
            if error < best_error:
                best_error = error
                best_test = feature,boundary,LEARNING_RATE*a,LEARNING_RATE*b,correction
        if best_test is None:
            break
        feature,boundary,a,b,delta = best_test
        model.append([FEATURES[feature],boundary,a,b])
        predicted += delta
    return model


def predict(model, option):
    if not eligible_features(option):
        return 0.
    return sum(a if option['features'][feature] <= boundary else b
               for feature,boundary,a,b in model)
