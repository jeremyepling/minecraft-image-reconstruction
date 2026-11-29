"""Check missing orientation evidence using a selected wall and the unchanged export."""

import argparse
from pathlib import Path

from PIL import Image

from benchmark.expanded_baseline import read, save
from benchmark.expanded_scores import load_reference, pooled_typed
from benchmark.floating_appearance_join import attach as earlier_attach
from benchmark.floating_appearance_join_replay import native_reference
from benchmark.floating_candidate_bank import COHORTS, current_pack, native_lookup, native_votes
from benchmark.floating_expanded_run import score_export
from benchmark.mask_blocks import decoded_pack
from benchmark.typed_structures import pooled_scores
from engine.floating_coplanar_placement import attach


def run(row, case, runs, guard, baseline):
    """Use existing selected and oriented charts. Block coordinates and IDs are read-only."""
    result = dict(id=row['id'], cohort=row['cohort'], baseline=row['baseline'], score=row['baseline'])
    if row['baseline']['registration_status'] != 'unresolved':
        return result
    key, cohort = row['id'], row['cohort']
    bank = runs/'floating-grid-headroom-round/grid-bank'/f'guard-{cohort}'/'appearance/original'/key
    pack, origins, record = current_pack(case,cohort,runs,guard,bank,baseline)
    if record['orientation'] is not None:
        return result
    charts = read(bank/'oriented-charts.json')['charts']
    walls = [c for c in charts if c['id'] in origins and abs(c['normal_axis']) != 2 and c.get('normal_camera')]
    if not walls:
        return result
    chosen = max(walls,key=lambda c:(sum(not p.get('fallback') for p in c['cells']),
                                     len(c['cells']),c['id']))
    archive = decoded_pack(bank/'reconstruction.zip')
    main = dict(origins=dict(record['selected_origins']), blocks=archive,
                assigned=set(map(tuple,record['assigned'])))
    source = Path(case['variants']['original']['image'])
    with Image.open(source) as image:
        earlier_attach(charts,main,record['joins'],image.size,{})
        attach(charts,main,record['joins'],image.size)
    original=decoded_pack(pack)
    if main['origins']!=origins or main['blocks'].keys()!=original.keys():
        raise ValueError(f'Current placement changed: {key}')
    orientation = dict(normal_camera=chosen['normal_camera'], local_normal_axis=chosen['normal_axis'])
    candidate = dict(record, orientation=orientation, size=len(original), assigned=main['assigned'])
    reference = load_reference(case)
    score, aligned = score_export(case,pack,candidate,reference=reference)
    native = native_votes(native_lookup(charts,origins,original.keys()),score,
                          aligned.keys()&reference.truth.keys(),reference,native_reference(case,reference))
    return dict(result, anchor=chosen['id'], score=score, native=native)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ('runs','guard','bank','out'):
        parser.add_argument(key,type=Path)
    args=parser.parse_args()
    cohorts = {}
    for row in read(args.bank)['rows']:
        cohorts.setdefault(row['cohort'],[]).append(row)
    answers = {}
    for cohort, rows in cohorts.items():
        fixture = (args.runs/'floating-grid-headroom-round/grid-bank'
                   /f'guard-{cohort}'/'appearance/fixtures.json')
        entries = {c['id']:c for c in read(fixture)['cases']}
        atlas=args.runs/'floating-grid-depth-next-round/atlas'
        score_files=[atlas/f'fixed-{COHORTS[cohort]}'/'results.json.gz',
                     atlas/f'combined-{cohort}'/'results.json.gz']
        lookup={c['id']:c['trials']['projected-consensus'] for file in score_files if file.exists()
                for c in read(file)['cases']}
        matched = [run(r,entries[r['id']],args.runs,args.guard,lookup[r['id']]) for r in rows]
        scores = {name:dict(geometry=pooled_scores([p[name]['geometry'] for p in matched]),
                            material=pooled_typed([p[name]['scores'] for p in matched]))
                  for name in ('baseline','score')}
        changed=[r for r in matched if r.get('anchor')]
        print(cohort,'orientation-only attempts',len(changed),
              [(r['id'],r['anchor'],r['score']['geometry']['strict']['correct'],r['native']) for r in changed],
              flush=True)
        answers[cohort]=dict(tested=len(rows),scores=scores,changed=changed)
    save(args.out,answers)


if __name__=='__main__':
    main()
