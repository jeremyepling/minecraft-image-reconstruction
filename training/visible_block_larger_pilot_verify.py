"""Audit the larger pilot against the original 48-view scores and checkpoint policy."""
import argparse
from collections import Counter
from pathlib import Path

from benchmark.expanded_baseline import digest, read, save
from benchmark.visible_block_validation_shortlist import _report, reconstruction_rank


ARMS = ('appearance_grid', 'learned')
KINDS = ('correct', 'missed', 'extras')
STAGES = ('sampled', 'offered', 'retained', 'exported')


def _pool(rows, result, arm):
    for variant in ('geometry', 'scores'):
        for mode in ('strict', 'facade'):
            expected = result[variant][mode]
            summed = [sum(row['arms'][arm]['score'][variant][mode][key] for row in rows) for key in KINDS]
            assert list(expected[key] for key in KINDS) == summed
            tp, fn, fp = summed
            assert expected['f1'] == (2 * tp / (2 * tp + fn + fp) if 2 * tp + fn + fp else None)
    walls = [wall for row in rows for wall in row['walls'] if wall['eligible']]
    eligible = result['eligible_uncharted_walls']
    assert eligible['walls'] == len(walls)
    assert eligible['proposed'] == sum(wall['arms'][arm]['proposed'] for wall in walls)
    for stage in STAGES:
        assert eligible[stage]['cells'] == sum(wall['arms'][arm][stage]['cells'] for wall in walls)
        for kind in ('full_cube', 'decorative'):
            assert eligible[stage]['matched'][kind] == sum(wall['arms'][arm][stage]['matched'][kind] for wall in walls)


def _case_receipt(folder, row, baseline, expected):
    receipt = folder / 'source-receipt.json'
    assert digest(receipt) == expected
    proof = read(receipt)
    assert proof['source_sha256'] == row['rgb_sha256'] == baseline['rgb_sha256']
    assert proof['source_proposals_sha256'] == digest(folder / 'source-proposals.json.gz')
    for field, prior in [('original_charts_sha256', 'original_chart'), ('original_assembly_sha256', 'original_assembly'),
                         ('original_pack_sha256', 'original_pack')]:
        assert proof[field] == baseline[prior]
    for arm, files in proof['arms'].items():
        assert all(digest(folder / arm / name) == sha for name, sha in files.items())
    saved = read(folder / 'score.json')
    assert saved['source_sha256'] == row['rgb_sha256']
    assert saved['reference_sha256'] == row['reference_sha256'] == baseline['reference_sha256']
    for arm in ARMS:
        assert saved['arms'][arm]['score']['pack_sha256'] == proof['arms'][arm]['reconstruction.zip']
    return saved


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--data', type=Path, required=True)
    p.add_argument('--model', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--dataset-index', type=Path)
    a = p.parse_args()
    proof=read(a.out/'input-verification.json')
    selection_file=a.out/'selection.json'
    select=read(selection_file)
    first_path=a.data/'evaluations/pv2v/selection.json'
    first=read(first_path)
    assert digest(first_path)==proof['first_pilot_selection_sha256']
    assert select['validation_fixtures_sha256']==first['validation_fixtures_sha256']==proof['frozen_fixture_sha256']
    assert select['source_ruler_score_sha256']==first['source_ruler_score_sha256']==proof['source_ruler_control_sha256']
    assert select['rule']==first['rule']
    assert select['appearance_grid']==first['appearance_grid'] and select['source_ruler']==first['source_ruler']
    assert select['validation_frames']==first['validation_frames']==48
    assert select['shortlist_sha256']==digest(a.model/'shortlist.json')
    fit=read(a.model/'shortlist.json')
    first_fit=read(a.data/'pilot-v2/fit/shortlist.json')
    for key in ('source_sha256','seed','initial_checkpoint_sha256'):
        assert fit[key]==first_fit[key]
    assert [row['epoch'] for row in fit['history']]==[row['epoch'] for row in first_fit['history']]
    if a.dataset_index:
        assert fit['dataset_index_sha256']==digest(a.dataset_index)
    frozen=read(a.data/'pilot-source-v2/validation/fixtures.json')['cases']
    original=read(a.data/'evaluations/grid-oracle-v1-verify/input-verification.json')['frames']
    control=a.data/'evaluations/pv2ctrl/cases'
    sums={}
    checked_paths=set()
    for candidate in select['candidates']:
        path=a.out/candidate['score_path']
        assert digest(path)==candidate['score_sha256']
        epoch=candidate['epoch']
        checkpoint=a.model/f'epoch-{epoch:03}.pt'
        gate=a.model/'proposals'/checkpoint.stem/f'gate-{candidate["gate"]}.json'
        assert digest(checkpoint)==candidate['checkpoint_sha256'] and digest(gate)==candidate['proposals_sha256']
        score=read(path)
        assert score['predictions_sha256']==candidate['scored_proposals_sha256']
        assert score['fixtures_sha256']==select['validation_fixtures_sha256']
        assert score['scorer_sha256']==proof['common_source_code_sha256']['benchmark/visible_block_training_score.py']
        assert _report(score,'learned')==candidate['metrics']
        sums[epoch,candidate['gate']]=score
        if path in checked_paths:
            continue
        checked_paths.add(path)
        receipts=read(path.parent/'source-receipts.json')
        assert receipts==score['source_receipts'] and receipts.keys()=={row['id'] for row in frozen}
        rows=[]
        for frame in frozen:
            fid=frame['id']
            row=_case_receipt(path.parent/'cases'/fid,frame,original[fid],receipts[fid])
            prior=read(control/fid/'score.json')['arms']['appearance_grid']['score']
            matched=row['arms']['appearance_grid']['score']
            assert matched==dict(prior,pack_sha256=matched['pack_sha256'])
            rows.append(row)
        for group, by_condition in [('all',score['groups']['all']),*score['groups']['condition'].items()]:
            portion=[row for row in rows if group=='all' or row['condition']==group]
            assert len(portion)==by_condition['frames']
            for arm in ARMS:
                _pool(portion,by_condition['arms'][arm],arm)
            paired=Counter()
            for row in portion:
                changes=row['arms']['learned']['paired']
                paired.update({key:value for key,value in changes.items() if key!='lost_neighbors'})
                paired.update(lost_neighbor_positions=sum(changes['lost_neighbors'].values()))
            assert paired==by_condition['arms']['learned']['paired']
    matched={}
    for gate in ('all','half','high','q75','q90'):
        matched[gate]=[max((c for c in run['candidates'] if c['gate']==gate),key=reconstruction_rank)
                       for run in (first,select)]
    result=dict(verified_frames=48, reviewed_candidates=len(select['candidates']),unique_replays=len(checked_paths),
        verified_source_receipts=len(checked_paths)*48, selection_sha256=digest(selection_file),
        first_pilot_selection_sha256=digest(first_path), first_pilot_epochs=first_fit['history'][-1]['epoch'],
        larger_pilot_epochs=fit['history'][-1]['epoch'], prior_best=first['best'], larger_best=select['best'],
        larger_best_offering=select['best_offering'], passed=select['passed'], matched_gates_prior_then_larger=matched,
        evidence='The source-only ruler and benchmark configuration are byte-identical. Quantile gates use their own predetermined confidence distributions.')
    save(a.out/'comparison-verification.json',result)
    print(result['verified_source_receipts'], 'verified source receipts and all saved arm products')
    print('Verification SHA-256',digest(a.out/'comparison-verification.json'))


if __name__=='__main__':
    main()
