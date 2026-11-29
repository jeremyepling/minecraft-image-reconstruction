"""Freeze source-only development cohorts and inventory the incumbent wall measurements."""

import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from pathlib import Path

from benchmark.expanded_baseline import digest, read, save
from benchmark.visible_block_training_score import (
    AXIS_CATEGORIES, BASELINE_REVISION, TARGET_DATASET, SourceWallInputs, capture_fixtures,
)
from runtime.mode import mark_image_only


SPLITS = ('train', 'validation')
TINY = {'train': 16, 'validation': 8}
PILOT = {'train': 144, 'validation': 48}
SELECTION = 'Check all eight archetypes per split, reserve distinct layouts first, then add at most one more view per layout.'
PALETTE_GROUPS = {
    'concrete': 'low-contrast', 'terracotta': 'low-contrast', 'masonry': 'mortar',
    'stone': 'mortar', 'deepslate': 'mortar', 'tuff': 'mortar', 'mixed': 'mixed',
}


def characteristics(view):
    condition = ('decorative' if view['pair_kind'] == 'decorated-decorated'
                 or view['pair_kind'] == 'cube-decorated' and view['member'] == 1 else 'full')
    return dict(condition=condition, palette_group=PALETTE_GROUPS.get(view['palette_id'], 'other'),
                angle_group='near-frontal' if view['angle'] == 'near-frontal' else 'oblique',
                light_group='noon' if view['lighting'] == 'noon' else 'paired-light')


def choose_views(views, total):
    """Choose by frozen recipe descriptors without opening pixels or evaluator targets."""
    groups = defaultdict(list)
    for view in views:
        groups[view['archetype']].append(view)
    if len(groups) != 8:
        raise ValueError(f'Expected eight available source archetypes, found {sorted(groups)}')
    layout_counts = Counter()
    coverage = Counter()
    attributes = {view['id']: list(characteristics(view).items()) for view in views}
    ties = {view['id']: sha256(f'visible-block-source-pilot-v2/{view["id"]}'.encode()).hexdigest() for view in views}
    ratios = {'full': .65, 'decorative': .35, 'low-contrast': .28, 'mortar': .30, 'mixed': .20,
              'other': .22, 'near-frontal': .33, 'oblique': .67, 'noon': .65, 'paired-light': .35}
    chosen = []
    while len(chosen) < total:
        for archetype in sorted(groups):
            choices = [view for view in groups[archetype] if layout_counts[view['layout']] < 2]
            if not choices:
                continue
            view = min(choices, key=lambda row: (
                layout_counts[row['layout']],
                sum(coverage[field, value] / ratios[value] for field, value in attributes[row['id']]),
                ties[row['id']],
            ))
            groups[archetype].remove(view)
            chosen.append(view)
            layout_counts[view['layout']] += 1
            coverage.update(attributes[view['id']])
            if len(chosen) == total:
                return chosen
        if not any(layout_counts[row['layout']] < 2 for group in groups.values() for row in group):
            raise ValueError(f'Only {len(chosen)} eligible views from distinct-layout pairs, need {total}')
    return chosen


def _frozen(path, obj):
    if path.exists():
        if read(path) != obj:
            raise ValueError(f'Use a new output root for a different source snapshot: {path}')
    else:
        save(path, obj)


def _cohort(capture_root, out, split, chosen, snapshot, rule, plan_sha, *, archived_plan=None):
    by_id = {row['id']: row for row in chosen}
    selection = capture_fixtures(capture_root, split, ids=by_id)
    if selection['capture_plan_sha256'] != plan_sha:
        if archived_plan is None or digest(archived_plan) != plan_sha:
            raise ValueError('Selected photos need their original frozen plan')
        # A lighting continuation preserves admitted frames. Reproduce the historical
        # cohort only if every selected row has exactly the same plan fields in both versions.
        for path in (archived_plan, capture_root / 'plan.json'):
            selected = {view['id']: view for batch in read(path)['batches'] for view in batch if view['id'] in by_id}
            if selected != by_id:
                raise ValueError('A selected historical photo changed in the capture plan')
        for entry in selection['cases']:
            entry['dataset_manifest_sha256'] = plan_sha
    entries = {row['id']: row for row in selection['cases']}
    selection['cases'] = [dict(entries[key], archetype=by_id[key]['archetype'], palette=by_id[key]['palette_id'],
                               angle=by_id[key]['angle'], **characteristics(by_id[key])) for key in by_id]
    selection.update(available_at_snapshot=len(snapshot), selection_rule=rule, capture_plan_sha256=plan_sha)
    _frozen(out / split / 'fixtures.json', selection)
    return dict(ids=list(by_id), frames=len(by_id), layouts=len({row['layout'] for row in chosen}),
                families=len({row['family'] for row in chosen}), cohort_sha256=digest(out / split / 'fixtures.json'),
                archetypes=dict(Counter(row['archetype'] for row in chosen)),
                **{key: dict(Counter(characteristics(row)[key] for row in chosen)) for key in characteristics(chosen[0])})


def freeze(capture_root, root, *, census=False):
    plan_path = capture_root / 'plan.json'
    capture_plan = read(plan_path)
    if capture_plan['dataset'] != TARGET_DATASET or capture_plan['version'] != '26.3':
        raise ValueError('Select a Java 26.3 visible-block capture root')
    plan_sha = digest(plan_path)
    available = {split: [row for batch in capture_plan['batches'] for row in batch if row['split'] == split
                         and (capture_root / 'frames' / row['id'] / 'frame.json').is_file()] for split in SPLITS}
    for split, views in available.items():
        if not views:
            raise ValueError(f'No admitted {split} views')
    names = ('incumbent-census-v2',) if census else ('tiny-source-v2', 'pilot-source-v2')
    selected = {split: choose_views(views, PILOT[split]) for split, views in available.items()} if not census else available
    for name in names:
        run = root / name
        rule = 'All admitted development frames in frozen plan order.' if census else SELECTION
        details = {split: _cohort(capture_root, run, split,
                                  selected[split][:TINY[split]] if name == 'tiny-source-v2' else selected[split],
                                  available[split], rule, plan_sha) for split in SPLITS}
        _frozen(run / 'selection.json', dict(schema=1, cohort=name, selection_rule=rule,
                                            capture_plan_sha256=plan_sha, baseline_revision=BASELINE_REVISION,
                                            available={key: len(rows) for key, rows in available.items()}, splits=details))
        print(name, {split: row['frames'] for split, row in details.items()}, flush=True)


def inventory(baseline):
    """Summarize completed source packets and report progress without scoring labels."""
    fixtures = baseline / 'fixtures.json'
    entries = read(fixtures)['cases']
    frames = {}
    for entry in entries:
        if entry['split'] not in SPLITS:
            raise ValueError('Incumbent development inventory excludes sealed fixtures')
        path = baseline / 'original' / entry['id']
        if not (path / 'charts.json').is_file():
            continue
        inputs = SourceWallInputs.load(Path(entry['variants']['original']['image']), path)
        if inputs.source_sha256 != entry['rgb_sha256']:
            raise ValueError(f'Fixture RGB differs: {entry["id"]}')
        frames[entry['id']] = dict(source_sha256=inputs.source_sha256, charts_sha256=digest(path / 'charts.json'),
                                   archetype=entry['archetype'], condition=entry['condition'],
                                   measurements=inputs.wall_measurements, eligible_neither=sorted(inputs.walls))
    totals = Counter(wall['category'] for frame in frames.values() for wall in frame['measurements'].values())
    counter_axes = Counter(AXIS_CATEGORIES[sum(wall['counter_axes'])]
                           for frame in frames.values() for wall in frame['measurements'].values())
    return dict(fixtures_sha256=digest(fixtures), prepared=len(frames), selected=len(entries),
                categories={category: totals[category] for category in AXIS_CATEGORIES},
                counter_categories={category: counter_axes[category] for category in AXIS_CATEGORIES},
                recovered_2d_grids=totals['both'] - counter_axes['both'],
                eligible_neither=sum(len(row['eligible_neither']) for row in frames.values()), frames=frames)


def main(argv=None):
    mark_image_only()
    p = argparse.ArgumentParser(description=__doc__)
    cmds = p.add_subparsers(dest='command', required=True)
    frozen = cmds.add_parser('freeze')
    frozen.add_argument('--capture-root', type=Path, required=True)
    frozen.add_argument('--out', type=Path, required=True)
    frozen.add_argument('--census', action='store_true')
    report = cmds.add_parser('inventory')
    report.add_argument('--baseline', type=Path, required=True)
    report.add_argument('--out', type=Path, required=True)
    a = p.parse_args(argv)
    if a.command == 'freeze':
        freeze(a.capture_root, a.out, census=a.census)
    else:
        save(a.out, inventory(a.baseline))


if __name__ == '__main__':
    main()
