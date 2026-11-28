"""Summarize matched graph, native-face and decoded paired receipts from the relaxed-joining round."""

import argparse
from collections import Counter
from functools import cache
from pathlib import Path

from benchmark.expanded_baseline import digest, read, save
from benchmark.floating_wall_grid_headroom import aggregate


COHORTS = ('new-layouts', 'additional-views', 'noon', 'morning', 'afternoon')
NAMES = ('23 distinct layouts', '69 additional captures of those layouts', 'Front 100 noon',
         'Front 100 morning', 'Front 100 afternoon')
RULES = (
    ('', 'strict', 'Ordinary', 'baseline'),
    ('', 'wide', 'Ordinary • 5 px unrestricted', 'ordinary'),
    ('', 'two-edge', 'Ordinary • two edges', 'ordinary'),
    ('', 'photo-edge', 'Ordinary • photo or two edges', 'ordinary'),
    ('depth-', 'photo-depth', 'Ordinary • additional source depth test', 'ordinary'),
    ('sides-ordinary-', 'opposing-interiors', 'Ordinary • require opposing interiors', 'ordinary'),
    ('sides-ordinary-', 'same-side-veto', 'Ordinary • veto contradictory interiors', 'ordinary'),
    ('seams-folded-', 'alternate', 'Folded grid', 'ordinary'),
    ('seams-folded-', 'rollback', 'Folded • endpoint rollback', 'folded'),
    ('seams-folded-', 'transport', 'Folded • transported seam', 'folded'),
    ('combined-appearance-', 'strict', 'Appearance grid', 'ordinary'),
    ('seams-appearance-', 'rollback', 'Appearance • endpoint rollback', 'appearance'),
    ('combined-appearance-', 'transport', 'Appearance • transported seam', 'appearance'),
    ('combined-appearance-', 'photo-edge', 'Appearance • photo or two edges', 'appearance'),
    ('combined-appearance-', 'combined', 'Appearance • photo and seam transport', 'appearance'),
    ('sides-appearance-', 'opposing-interiors', 'Appearance • require opposing interiors', 'appearance'),
    ('sides-appearance-', 'same-side-veto', 'Appearance • veto contradictory interiors', 'appearance'),
    ('side-combined-appearance-', 'opposing-with-transport', 'Appearance • opposing interiors and seam transport', 'appearance'),
    ('side-combined-appearance-', 'veto-with-transport', 'Appearance • contradiction veto and seam transport', 'appearance'),
    ('offset-', 'strict-offset', 'Reference • selected strict edge offsets', 'ordinary'),
    ('offset-', 'photo-offset', 'Reference • selected photo edge offsets', 'photo'),
    ('offset-', 'relaxed-only-offset', 'Reference • admitted photo edge offsets only', 'photo'),
)


def definitions(runs, group, cohort):
    lit = cohort in ('morning', 'afternoon')
    fixed = lit or cohort == 'noon'
    baseline = (runs / 'front100-lighting-material-round' / (cohort + '-baseline') if lit else
                runs / 'front100-expanded-split-border-20261128' if fixed else group / 'baseline' / cohort)
    folded = group / 'grid-bank' / (cohort + ('-full' if lit else ''))
    stages = group / 'headroom' / ('independent-' + cohort if lit else cohort)
    return baseline, folded, stages


@cache
def truth(frame):
    return {tuple(b['xyz_world']) for b in read(frame / 'labels.json')['blocks']}


@cache
def aligned(folder):
    return {tuple(r[:3]) for r in read(folder / 'aligned-placements.json.gz')}


def changed(before, after, entry, a, b):
    if before == after or a['score']['pack_sha256'] == b['score']['pack_sha256'] and a['score']['translation'] == b['score']['translation']:
        return (0, 0, 0, 0, 0)
    entered = aligned(after) - aligned(before)
    left = aligned(before) - aligned(after)
    pending = [(arm['score']['geometry']['strict']['extras'] if arm['score']['registration_status'] == 'unresolved' else 0)
               for arm in (a, b)]
    if not (entered or left):
        return (0, 0, 0, 0, pending[1] - pending[0])
    visible = truth(Path(entry['frame']))
    amounts = (len(entered & visible), len(left & visible), len(entered - visible), len(left - visible), pending[1] - pending[0])
    assert amounts[0] - amounts[1] == b['score']['geometry']['strict']['correct'] - a['score']['geometry']['strict']['correct']
    assert amounts[2] - amounts[3] + amounts[4] == b['score']['geometry']['strict']['extras'] - a['score']['geometry']['strict']['extras'], entry['id']
    return amounts


def table(head, rows):
    return '\n'.join('| ' + ' | '.join(map(str, row)) + ' |' for row in (head, ['---'] * len(head), *rows))


def short_score(stats):
    return {m: {s: stats[m][s] for s in ('strict', 'facade')} for m in ('geometry', 'scores')}


def run_group(runs, joins, cohort):
    group = runs / 'floating-grid-headroom-round'
    base, folded, stages = definitions(runs, group, cohort)
    fixture = base / 'fixtures.json'
    fixture_sha = digest(fixture)
    entries = {e['id']: e for e in read(fixture)['cases']}
    original_stage = read(stages / 'report.json')
    assert original_stage['fixture_sha256'] == fixture_sha
    originals = {r['id']: r for r in original_stage['cases']}
    shared = dict(frames=len(entries), visible=sum(r['wall_faces'] for r in originals.values()),
                  masked=sum(r['faces_with_mask'] for r in originals.values()),
                  seed=sum(r.get('baseline_seed', {}).get('grid_faces', 0) for r in originals.values()),
                  expanded=sum(r.get('baseline_expanded', {}).get('grid_faces', 0) for r in originals.values()),
                  seed_views=sum('baseline_seed' in r for r in originals.values()))
    summary = dict(fixture=fixture_sha, shared=shared, arms={}, manifests={}, cases={})
    md = []
    before_roots = dict(baseline=joins / cohort / 'strict', ordinary=joins / cohort / 'strict', folded=folded,
                        appearance=joins / ('combined-appearance-' + cohort) / 'strict',
                        photo=joins / cohort / 'photo-edge')
    results = {}
    def getreport(prefix):
        if prefix not in results:
            p = joins / (prefix + cohort) / 'report.json'
            report = read(p)
            assert report['fixture_sha256'] == fixture_sha and {r['id'] for r in report['cases']} == entries.keys()
            summary['manifests'][prefix or 'ordinary'] = digest(p)
            results[prefix] = (report['aggregate'], {r['id']: r for r in report['cases']})
        return results[prefix]
    for prefix, arm, name, comparator in RULES:
        totals, rows = getreport(prefix)
        after_root = folded if prefix == 'seams-folded-' and arm == 'alternate' else joins / (prefix + cohort) / arm
        before_root = before_roots[comparator]
        pooled = totals[arm]
        keys = ['grid_faces', 'oriented_faces', 'joins', 'selected_charts', 'selected_wall_faces', 'selected_wall_face_ids', 'packed_blocks']
        totals_diff = Counter()
        changed_rows = []
        for n, e in entries.items():
            after = rows[n]['arms'][arm]
            before = (originals[n]['arms']['folded'] if comparator == 'folded' else
                      originals[n]['arms']['appearance'] if comparator == 'appearance' else
                      getreport('')[1][n]['arms']['photo-edge'] if comparator == 'photo' else originals[n]['arms']['baseline'])
            a, b = (p / 'original' / n for p in (before_root, after_root))
            delta = changed(a, b, e, before, after)
            for k, v in zip(('gained_correct', 'lost_correct', 'added_extra', 'removed_extra', 'unregistered_charge_delta'), delta, strict=True):
                totals_diff[k] += v
            if any(delta) or before['score']['scores']['strict'] != after['score']['scores']['strict']:
                changed_rows.append(dict(id=n, counts=delta, selected_faces=after['counts']['selected_wall_faces'] - before['counts']['selected_wall_faces'],
                    exact_id=after['score']['scores']['strict']['correct'] - before['score']['scores']['strict']['correct']))
        summary['arms'][name] = dict(comparator=comparator, counts={k: pooled['counts'][k] for k in keys},
                                      scores=short_score(pooled), paired=dict(totals_diff), changed=changed_rows,
                                      empty=pooled['empty'], unresolved=pooled['unresolved'])
        counts = pooled['counts']
        strict = pooled['geometry']['strict']
        geo = ' / '.join(f"{pooled['geometry'][key]['f1']:.2%}" for key in ('strict','facade'))
        ids = ' / '.join(f"{pooled['scores'][key]['f1']:.2%}" for key in ('strict','facade'))
        md.append((name, comparator, f"{counts['grid_faces']:,} / {counts['oriented_faces']:,}", f"{counts['joins']:,} / {counts['selected_charts']:,}",
                   f"{counts['selected_wall_faces']:,} / {counts['selected_wall_face_ids']:,}",
                   ' / '.join(f"{strict[k]:,}" for k in ('correct','missed','extras')), geo, ids,
                   f"+{totals_diff['gained_correct']}/−{totals_diff['lost_correct']}", f"+{totals_diff['added_extra']}/−{totals_diff['removed_extra']}",
                   totals_diff['unregistered_charge_delta']))
    # Exact per-frame best among actual frozen alternatives, ties keep the baseline.
    for label, options in [('ordinary', [('', 'strict'), ('', 'wide'), ('', 'two-edge'), ('', 'photo-edge'),
                                        ('sides-ordinary-', 'opposing-interiors'), ('sides-ordinary-', 'same-side-veto')]),
                           ('appearance', [('combined-appearance-', 'strict'), ('combined-appearance-', 'photo-edge'),
                                           ('combined-appearance-', 'transport'), ('seams-appearance-', 'rollback'),
                                           ('side-combined-appearance-', 'opposing-with-transport'),
                                           ('side-combined-appearance-', 'veto-with-transport')])]:
        best = []
        for n in entries:
            scored = [(getreport(prefix)[1][n]['arms'][arm], arm) for prefix, arm in options]
            winner, arm = max(scored, key=lambda x: x[0]['score']['geometry']['strict']['f1'])
            best.append(dict(arms={'oracle': winner}, wall_faces=originals[n]['wall_faces']))
            summary['cases'].setdefault(n, dict(family=entries[n]['family'], split=entries[n]['split']))[label+'_chooser'] = arm
        scores = aggregate(best)['oracle']
        summary[label + '_chooser'] = short_score(scores)
    offset = getreport('offset-')[1]
    summary['offset_evidence'] = {k: dict(audited=sum(len(row['edges'][k]) for row in offset.values()),
        eligible=sum(e['reliable'] for row in offset.values() for e in row['edges'][k]),
        changed=sum(e['changed'] for row in offset.values() for e in row['edges'][k]))
        for k in ('strict-offset','photo-offset','relaxed-only-offset')}
    for n in entries:
        summary['cases'][n]['offsets'] = offset[n]['edges']
        summary['cases'][n]['seams'] = {a: dict(lost=getreport('seams-' + a + '-')[1][n]['lost'],
            carried=[dict(i=e['i'], j=e['j'], edges=e['edges'], shift=e['shift'])
                     for e in getreport('seams-' + a + '-')[1][n]['transported']])
            for a in ('folded', 'appearance')}
    aligned.cache_clear()
    truth.cache_clear()
    return summary, table(('Method','Compared with','Native grid / oriented','Joins / charts selected','Native selected / exact IDs',
                           'Strict correct / missed / extras','Placement strict / facade','XYZ + ID strict / facade',
                           'Correct gained / lost','Extras added / removed','Unregistered extras Δ'), md)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--runs', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    joins = args.runs / 'floating-assembly-next-round' / 'joins'
    evidence = {}
    content = ['# Paired source and decoded results', '',
               'The comparator column controls the paired changes in the final three columns. All views use the documented whole-build translation. Only the offset diagnostic and per-frame chooser use reference labels to make a decision.', '']
    for cohort, name in zip(COHORTS, NAMES, strict=True):
        summary, rows = run_group(args.runs, joins, cohort)
        evidence[cohort] = summary
        s = summary['shared']
        content.extend([f'## {name}', '', f"Source masks cover {s['masked']:,} of {s['visible']:,} native full-block wall faces. Seed and expanded counts were recovered on {s['seed_views']}/{s['frames']} views ({s['seed']:,} and {s['expanded']:,} faces).", '', rows, ''])
    save(args.out / 'paired-evidence.json.gz', evidence)
    (args.out / 'paired-results.md').write_text('\n'.join(content), encoding='utf-8', newline='\n')


if __name__ == '__main__':
    main()
