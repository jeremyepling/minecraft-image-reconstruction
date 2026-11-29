"""Make RGB-only manifests for the missing cached predictions in this comparison."""
import argparse
import gzip
import json
from pathlib import Path

from benchmark.floating_close_wall_depth import read, sha


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('runs','models','coplanar','out'):
        p.add_argument(name,type=Path)
    args=p.parse_args()
    bank=args.runs/'floating-grid-headroom-round/grid-bank'
    frozen=read(args.runs/'floating-boundary-depth-round/baseline/frozen.json')
    deep_cache=args.models/'deeplsd-megadepth/front100-pilot-noon'
    depth_cache=args.models/'depth-anything-3-mono-large'
    old_lines={r['id'] for r in read(deep_cache/'manifest.json')['cases']}
    old_depth={r['id'] for f in depth_cache.glob('*/manifest.json') for r in read(f)['cases']}
    with gzip.open(args.runs/'floating-boundary-depth-round/grid-atlas-front-100.json.gz','rt') as f:
        abstained={r['id'] for r in json.load(f)['cases'] if r['group']=='front-100-noon' and not r['axes']['LSD']}
    records={k:{} for k in ('deep-inputs','rgb-inputs','extra-inputs')}
    for group in frozen['cohorts']:
        fixture=bank/('guard-'+group)/'appearance/fixtures.json'
        if sha(fixture)!=frozen['cohorts'][group]['fixtures_sha256']:
            raise ValueError(fixture)
        for c in read(fixture)['cases']:
            name=c['id']
            row=dict(id=name,image=c['variants']['original']['image'],source_sha256=c['rgb_sha256'])
            if name in abstained-old_lines and group=='noon':
                records['deep-inputs'][name]=row
            selected=(group=='noon' or name in frozen['debug'].get(group,[])+frozen['transfer'].get(group,[]))
            if selected and name not in old_depth:
                records['rgb-inputs'][name]=row
            if name not in old_depth and not selected:
                guard=read(args.coplanar/group/name/'receipt.json')
                if guard['arms']['coplanar-only']['accepted']:
                    records['extra-inputs'][name]=row
    args.out.mkdir(exist_ok=True,parents=True)
    for name,rows in records.items():
        (args.out/(name+'.json')).write_text(json.dumps({'cases':list(rows.values())},indent=2))


if __name__=='__main__':
    main()
