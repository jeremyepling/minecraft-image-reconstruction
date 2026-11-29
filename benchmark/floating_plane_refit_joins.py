"""Probe signed joins between independently refitted siblings using DA3 agreement."""
from unittest.mock import patch
import numpy as np
from benchmark.floating_selective_replay import v1
from benchmark.floating_plane_source_offsets import source_offsets
from engine.floating_coplanar_placement import _lift,_measure
from engine.surface_model import intrinsic,SETTINGS

def check(labels,parents,raw,trace):
    solver=v1.horizontal.solver
    ordinary=solver.propose_joins
    h,w=labels.shape
    camera=intrinsic((w,h),h/(2*np.tan(np.deg2rad(SETTINGS['assumed_vertical_fov_degrees']/2))))
    def additional(charts,*args,**kwargs):
        edges,vetoes=ordinary(charts,*args,**kwargs)
        siblings=[(i,c,_lift(c,camera)) for i,c in enumerate(charts) if c['id'] in parents]
        siblings=[row for row in siblings if row[-1] is not None]
        if len(siblings)<2:
            return edges,vetoes
        i,anchor,measure=max(siblings,key=lambda t:len(t[1]['cells']))
        counts={parents[c['id']]:len(c['cells']) for _,c,_ in siblings}
        predicted,evidence=source_offsets(labels,anchor,counts,raw)
        trace['depth']=evidence
        for j,donor,other in siblings:
            if i==j or anchor['normal_axis']!=donor['normal_axis']:
                continue
            delta,integer,trials,spread,angle=_measure(measure,other)
            axis=abs(anchor['normal_axis'])-1
            expected=None if predicted is None else predicted[parents[donor['id']]]
            signed=int(integer[axis])*int(np.sign(anchor['normal_axis']))
            valid=expected==signed and signed!=0 and spread<=.75 and angle<=6.
            trace.setdefault('joins',[]).append(dict(anchor=anchor['id'],donor=donor['id'],delta=delta.tolist(),
                    proposed=integer.tolist(),angle=angle,spread=spread,da3=expected,accepted=valid))
            if valid:
                edges.append(dict(i=i,j=j,kind='independent grids and DA3',edges=0,error=spread,
                                  image_edges=[],shift=integer.tolist()))
        return edges,vetoes
    return patch.object(solver,'propose_joins',additional)
