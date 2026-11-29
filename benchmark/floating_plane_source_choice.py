"""Select a split only when refitting gives more verified cells on the observed wall."""
from pathlib import Path
from benchmark.floating_plane_split_proposals import OUT,cases,save,read,digest

def data(folder):
    return read(folder/'export/assembly.json'),read(folder/'export/oriented-charts.json')['charts']

def witnesses(record,charts,parent):
    total=0
    for chart in charts:
        if chart['id'] not in record['selected'] or chart['id'].split('~p')[0]!=parent:
            continue
        allowed=set(map(tuple,chart['export_uv'])) if 'export_uv' in chart else None
        total+=sum((allowed is None or (c['u'],c['v']) in allowed) and not c.get('fallback')
                   and c.get('confidence',0)>=.5 and c.get('mask_coverage',0)>=.9 for c in chart['cells'])
    return total

def choose(entry,arms=('da3-refit','local-refit','sam2-refit'),filename='source-choice.json'):
    out=OUT/entry['id']
    parent=read(out/'source.json')['chart_id']
    baseline,charts=data(out/'baseline')
    original=witnesses(baseline,charts,parent)
    neighbors={i for i in baseline['selected'] if i!=parent}
    best='baseline'
    count=original
    trials={}
    for arm in arms:
        target=out/arm
        options=read(target/'option.json.gz')
        assignments=options.get('cell_assignments') or {}
        actual=assignments.get('refit') or {}
        new=None
        selected=[]
        if actual and (target/'export/assembly.json').exists():
            rec,charts=data(target)
            new=witnesses(rec,charts,parent)
            selected=rec['selected']
            if (neighbors<=set(selected) and any(cid in selected for cid in actual)
                and new>=max(original+12,1.15*original) and new>count):
                best,count=arm,new
        trials[arm]=dict(witnesses=new,refits=list(actual),selected=selected)
    # No reference, scores, or decoded alignment enters this selection.
    save(out/filename,dict(id=entry['id'],choice=best,source_sha256=entry['rgb_sha256'],
         incumbent_witnesses=original,incumbent_neighbors=sorted(neighbors),trials=trials))
    return best

if __name__=='__main__':
    for _,entry in cases():
        print(entry['id'],choose(entry))
