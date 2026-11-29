"""Replay development checkpoint gates through a common assembler and choose a guarded candidate."""

import argparse
from hashlib import sha256
import json
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from benchmark.expanded_baseline import digest, read, save
from benchmark.visible_block_training_score import BASELINE_REVISION, _compare
from runtime.mode import mark_image_only


GATES = (('all', 0.), ('half', .50), ('high', .80))
QUANTILES = (('q75', .75), ('q90', .90))
RULE = ('Require a gain in exported target-face matches and exact registered IDs over Appearance Grid, '
        'zero lost neighbors, and no strict or facade F1 regression against either Appearance Grid or the '
        'source ruler. Rank by strict and facade position-plus-ID F1, strict and facade placement F1, '
        'then supported target faces and a higher certainty threshold.')


def _report(summary, arm):
    arm = summary['groups']['all']['arms'][arm]
    target = arm['eligible_uncharted_walls']
    return dict(placement=arm['geometry'],
                position_plus_id={mode: arm['scores'][mode] for mode in ('strict', 'facade')},
                eligible_neither=target['walls'], proposals=target['proposed'],
                dimension_pairs=target['predicted_dimension_pairs'],
                stage_faces={stage: target[stage]['matched'] for stage in ('sampled', 'offered', 'retained', 'exported')},
                paired=arm.get('paired'))


def exported_faces(arm):
    return sum(arm['stage_faces']['exported'].values())


def reconstruction_rank(candidate):
    metrics = candidate['metrics']
    return (metrics['position_plus_id']['strict']['f1'], metrics['position_plus_id']['facade']['f1'],
            metrics['placement']['strict']['f1'], metrics['placement']['facade']['f1'],
            exported_faces(metrics), candidate['threshold'])


def _failure_reasons(candidate, baseline, ruler):
    failure = []
    if exported_faces(candidate) <= exported_faces(baseline):
        failure.append('no newly exported matching face on an eligible wall')
    if candidate['position_plus_id']['strict']['correct'] <= baseline['position_plus_id']['strict']['correct']:
        failure.append('no gain in exact registered block IDs')
    if candidate['paired']['lost_neighbor_positions']:
        failure.append('previously correct neighboring blocks lost')
    for arm, reference in (('Appearance Grid', baseline), ('source ruler', ruler)):
        for metric in ('placement', 'position_plus_id'):
            for mode in ('strict', 'facade'):
                if candidate[metric][mode]['f1'] < reference[metric][mode]['f1']:
                    failure.append(f'{metric} {mode} F1 below {arm}')
    return failure


def review(args):
    fixture_path = args.baseline / 'fixtures.json'
    fixture_sha = digest(fixture_path)
    fixtures = read(fixture_path)['cases']
    ids = {row['id'] for row in fixtures}
    if not fixtures or len(ids) != len(fixtures) or any(row['split'] != 'validation' for row in fixtures):
        raise ValueError('Choose a nonempty, frozen development validation selection')
    if (args.out / 'selection.json').exists():
        raise ValueError('Choose a new output directory to preserve the completed validation review')
    shortlist_path = args.model / 'shortlist.json'
    shortlist = read(shortlist_path)['shortlist']
    if not shortlist:
        raise ValueError('The candidate checkpoint shortlist is empty')
    input_sha = digest(args.proposal_baseline / 'fixtures.json') if args.proposal_baseline else fixture_sha
    table = []
    for model in shortlist:
        checkpoint = args.model / model['path']
        if digest(checkpoint) != model['sha256']:
            raise ValueError(f'Candidate checkpoint changed: {checkpoint}')
        source = args.proposals / checkpoint.stem
        all_cases = read(source / 'gate-all.json')['cases']
        confidence = [row['confidence'] for walls in all_cases.values() for row in walls.values()]
        gates = list(GATES)
        for gate, quantile in QUANTILES:
            if (source / f'gate-{gate}.json').is_file():
                threshold = float(np.quantile(confidence, quantile, method='linear')) if confidence else 1.0
                gates.append((gate, threshold))
        for gate, threshold in gates:
            path = source / f'gate-{gate}.json'
            predictions = read(path)
            cases = {frame_id: {wall: row for wall, row in walls.items() if row['confidence'] >= threshold}
                     for frame_id, walls in all_cases.items()}
            if (predictions['fixtures_sha256'] != input_sha or predictions['checkpoint_sha256'] != model['sha256']
                    or predictions['threshold'] != threshold or predictions['epoch'] != model['epoch']
                    or not ids <= cases.keys() or predictions['cases'] != cases):
                raise ValueError(f'Proposal receipt mismatch: {path}')
            table.append((model, gate, threshold, path, predictions))
    baseline = ruler = ruler_sha = None
    ruler_reference = args.ruler_reference
    if ruler_reference:
        reference = read(ruler_reference)
        if (reference['fixtures_sha256'] != fixture_sha or reference['baseline_revision'] != BASELINE_REVISION
                or not reference['source_ruler'] or reference['predictions_sha256'] is not None):
            raise ValueError('The source ruler receipt must be an independent run on the same frozen fixtures')
        baseline, ruler = (_report(reference, arm) for arm in ('appearance_grid', 'source_ruler'))
        ruler_sha = digest(ruler_reference)
    candidates = []
    scored_masks = {}
    for number, (model, gate, threshold, path, predictions) in enumerate(table):
        run = args.out / f'epoch-{model["epoch"]:03}' / gate
        subset = run.parent / f'gate-{gate}.json'
        evaluated = {case: walls for case, walls in predictions['cases'].items() if case in ids}
        save(subset, dict(predictions, cases=evaluated,
                          original_proposals_sha256=digest(path), evaluated_fixtures_sha256=fixture_sha))
        subset_sha = digest(subset)
        # Preserve insertion order because tied components can inherit chart order in assembly.
        offer_sha = sha256(json.dumps(evaluated, separators=(',', ':')).encode()).hexdigest()
        run_ruler = number == 0 and not ruler_reference
        if offer_sha in scored_masks:
            score_path, scored_proposals_sha, run_ruler = scored_masks[offer_sha]
        else:
            score_path = run / 'summary.json'
            scored_proposals_sha = subset_sha
            if not score_path.is_file():
                _compare(SimpleNamespace(baseline=args.baseline, proposals=subset, out=run, frozen_receipt=None,
                                         workers=args.workers, skip_ruler=not run_ruler))
            scored_masks[offer_sha] = score_path, scored_proposals_sha, run_ruler
        score = read(score_path)
        if (score['fixtures_sha256'] != fixture_sha or score['predictions_sha256'] != scored_proposals_sha
                or score['source_ruler'] != run_ruler):
            raise ValueError(f'Score receipt does not match inputs: {score_path}')
        current = _report(score, 'appearance_grid')
        if baseline is None:
            baseline, ruler, ruler_sha = current, _report(score, 'source_ruler'), digest(score_path)
        if baseline != current:
            raise ValueError(f'Ordinary baseline differs across candidate measurements: {score_path}')
        candidate = _report(score, 'learned')
        reasons = _failure_reasons(candidate, baseline, ruler)
        candidates.append(dict(epoch=model['epoch'], gate=gate, threshold=threshold, checkpoint_sha256=model['sha256'],
                               proposals_sha256=digest(path), evaluated_proposals_sha256=subset_sha,
                               scored_proposals_sha256=scored_proposals_sha, evaluated_offers_sha256=offer_sha,
                               score_sha256=digest(score_path), score_path=score_path.relative_to(args.out).as_posix(),
                               passed=not reasons, reasons=reasons, metrics=candidate))
        print(model['epoch'], gate, 'passed' if not reasons else '; '.join(reasons), flush=True)
    passing = [row for row in candidates if row['passed']]
    selected = max(passing, key=reconstruction_rank, default=None)
    best = max(candidates, key=reconstruction_rank)
    best_offering = max((row for row in candidates if row['metrics']['proposals']),
                        key=reconstruction_rank, default=None)
    save(args.out / 'selection.json', dict(passed=bool(passing), selected=selected, best=best,
                                           best_offering=best_offering, candidates=candidates,
                                           rule=RULE, validation_frames=len(ids), baseline_revision=BASELINE_REVISION,
                                           shortlist_sha256=digest(shortlist_path), validation_fixtures_sha256=fixture_sha,
                                           appearance_grid=baseline, source_ruler=ruler, source_ruler_score_sha256=ruler_sha,
                                           unique_replays=len(scored_masks)))


def main(argv=None):
    mark_image_only()
    parser = argparse.ArgumentParser(description=__doc__)
    for arg in ('baseline', 'model', 'proposals', 'out'):
        parser.add_argument('--' + arg, type=Path, required=True)
    parser.add_argument('--proposal-baseline', type=Path, help='Original proposal fixture root, if larger than evaluation.')
    parser.add_argument('--ruler-reference', type=Path, help='A matching scorecard run without candidate proposals.')
    parser.add_argument('--workers', type=int, default=1)
    args = parser.parse_args(argv)
    if args.workers < 1:
        parser.error('--workers must be at least one')
    review(args)


if __name__ == '__main__':
    main()
