"""Render frozen native-image and decoded-placement audit receipts as reviewable Markdown."""

import argparse
import json
from pathlib import Path


METHODS = {
    'baseline': ('Baseline', 'Expanded Split-Border'),
    'orientation-only': ('Challenger', 'Orientation-only'),
    'full-grid': ('Challenger', 'Full-grid ownership'),
    'source-size': ('Experiment', 'Source-only size check'),
    'appearance': ('Challenger', 'Independent grids with photographed appearance'),
    'all': ('Experiment', 'Independent grids with unrestricted footprints'),
    'nearby': ('Experiment', 'Independent grids with nearby support'),
    'verified': ('Experiment', 'Independent grids with atlas-verified footprints'),
    'folded': ('Experiment', 'Folded-pixel grid bank'),
    'local': ('Experiment', 'Local texture correspondences'),
    'local-join': ('Experiment', 'Locally corroborated plane joins'),
    'wide-join': ('Experiment', 'Wider corner seam tolerance'),
    'folded-local-join': ('Experiment', 'Folded grids with local plane joins'),
    'peer': ('Experiment', 'Neighbor ruler reuse'),
    'exact-in-observed-masks': ('Experiment', 'Reference grid inside retained masks'),
    'exact-all-visible-walls': ('Experiment', 'Reference masks and grid'),
}
DISPOSITIONS = {
    'baseline': 'Current default',
    'orientation-only': 'Retained challenger',
    'full-grid': 'Retained challenger',
    'appearance': 'New challenger',
    'exact-in-observed-masks': 'Reference only',
    'exact-all-visible-walls': 'Reference only',
}
GROUPS = {
    'new-layouts': '23 distinct layout transfer views',
    'additional-views': '69 additional views of the same 23 layouts',
    'portico': 'Portico 075 afternoon',
    'afternoon-controls': 'Water Tower 054 and Crane 081 afternoon',
    'afternoon-transfer': '14 predeclared afternoon controls',
    'noon': 'Fixed Front 100 noon, independent grids',
    'independent-morning': 'Fixed Front 100 morning, independent grids',
    'independent-afternoon': 'Fixed Front 100 afternoon, independent grids',
    'harmonic-noon': 'Fixed Front 100 noon, harmonic grids and size check',
    'harmonic-morning': 'Fixed Front 100 morning, harmonic grids and size check',
    'harmonic-afternoon': 'Fixed Front 100 afternoon, harmonic grids and size check',
    'peer-front100-pilot': '12 development views, neighboring ruler reuse',
}

WALL_HEADER = (
    'Visible', 'Masked', 'Seed', 'Expanded', 'Split eligible', 'Oriented wall',
    'Visible wall faces matched', 'Matched face IDs',
)
EXPORT_HEADER = ('Packed blocks', 'Strict correct / missed / extra', 'Strict placement F1',
                 'Facade placement F1', 'Strict XYZ + ID F1', 'Facade XYZ + ID F1')


def table(header, lines):
    return '\n'.join('| ' + ' | '.join(map(str, row)) + ' |'
                     for row in (header, ('---',) * len(header), *lines))


def number(n):
    return f'{n:,}'


def earlier(cases, name):
    found = [row[name]['grid_faces'] for row in cases if name in row]
    if len(found) != len(cases):
        return '—' if not found else f'— ({len(found)}/{len(cases)} traced)'
    return number(sum(found))


def wall_columns(method, counts, cases):
    mask = sum(row['faces_with_mask'] for row in cases)
    visible = sum(row['wall_faces'] for row in cases)
    reference = method.startswith('exact-')
    return (
        number(visible),
        'Bypass' if method == 'exact-all-visible-walls' else number(mask),
        'Bypass' if reference else earlier(cases, 'baseline_seed'),
        'Bypass' if reference else earlier(cases, 'baseline_expanded'),
        number(counts['grid_faces']),
        number(counts['oriented_faces']),
        f"{counts['selected_wall_faces']:,} ({counts['selected_wall_faces'] / max(1, visible):.1%})",
        number(counts['selected_wall_face_ids']),
    )


def score_columns(receipt, include_f1):
    counts, geometry = receipt['counts'], receipt['geometry']
    strict = geometry['strict']
    result = [number(counts['packed_blocks']), ' / '.join(number(strict[key]) for key in ('correct', 'missed', 'extras'))]
    if include_f1:
        result.extend(f"{r[scope]['f1']:.2%}" for r in (geometry, receipt['scores']) for scope in ('strict', 'facade'))
    else:
        result.extend((f"{strict['f1']:.2%}", number(receipt['scores']['strict']['correct'])))
    return tuple(result)


def render_group(key, data):
    cases = data['cases']
    summary, individual = [], []
    for method, (role, label) in METHODS.items():
        if method not in data['aggregate']:
            continue
        aggregate = data['aggregate'][method]
        if aggregate['frames'] != len(cases):
            raise ValueError(f'{key} has an incomplete {method} comparison')
        disposition = DISPOSITIONS.get(method, 'Experimental')
        summary.append((role, label, disposition, *wall_columns(method, aggregate['counts'], cases),
                        *score_columns(aggregate, True)))
    for case in cases:
        for method, (_, label) in METHODS.items():
            if method not in case['arms']:
                continue
            row = case['arms'][method]
            score = dict(row['score'], counts=row['counts'])
            individual.append((case['id'], label, *wall_columns(method, row['counts'], [case]), *score_columns(score, False)))
    unit = 'screenshot' if len(cases) == 1 else 'screenshots'
    return '\n\n'.join((
        f'# {GROUPS[key]}',
        f"Measured {len(cases)} {unit}. Fixture SHA-256 `{data['fixture_sha256']}`. [Measurement definitions](stage-dropoff.md)",
        '## Pooled results',
        table(('Role', 'Run', 'Disposition', *WALL_HEADER, *EXPORT_HEADER), summary),
        '## Each screenshot and run',
        table(('Build and view', 'Run', *WALL_HEADER, *EXPORT_HEADER[:3], 'Strict exact IDs'), individual),
    )) + '\n'


INTRO = """# Pipeline stage drop-off

Start with the distinct-layout transfer and Portico 075. The fixed lighting suite shows scale on familiar builds. The 69 extra captures measure angle and palette sensitivity on the same 23 layouts. The afternoon panel is a development transfer slice of the fixed suite. Each link has pooled results and a row for every screenshot and method in that comparison.

## Measurement definitions

| Checkpoint | Count and denominator |
| --- | --- |
| Visible | Distinct, first-hit full-cube vertical faces in the recorded photograph. This is the wall-face denominator. |
| Masked | At least half of a face's visible pixels are inside one retained vertical Surface Finder mask. |
| Seed | Distinct native faces matched by initial atlas and shared-row charts. |
| Expanded | Distinct native faces matched after ordinary chart expansion and repairs. |
| Split eligible | Distinct native faces matched by the actual chart packet offered to assembly, excluding cells marked for the sky veto. This is the first altered input for grid challengers. |
| Oriented wall | Distinct native faces matched by oriented, export-eligible wall charts before the join solver chooses a component. Horizontal proposals are included in the solver but have no wall-face denominator. |
| Visible wall faces matched | Distinct native faces matched by the source quads of blocks actually written in the decoded pack. This counts the correct cell on the photographed wall independently of the final XYZ. |
| Matched face IDs | Matched native faces with the correct material ID on a contributing packed block. |
| Packed blocks | Verified unique decoded local positions. The Java writer has zero placement and ID loss relative to the export it receives. |
| Final placement | Strict and facade geometry and exact block ID scores after one common whole-build alignment. Correct, missed and extra are unique 3D blocks under the strict benchmark, including supported horizontal faces. |

For all grid columns a projected cell must have the recorded face as first-hit owner of at least half the cell pixels and at least 0.50 intersection-over-union with that full projected face. The same face is counted once per image and checkpoint. The count can rise when a later stage recovers a face. A difference between adjacent columns is net attrition, and individual recovered faces can differ. The seed and expansion counts are the ordinary shared source path, recovered by replay only when the final ordinary handoff matched the saved original. A dash indicates unavailable replay. The reference-grid arms inject recorded face geometry at the chart handoff and have their historical stages marked Bypass.

Native wall and final XYZ counts use different populations. See the report overview for mutually exclusive first-failure counts on the actual missed strict blocks. [Architecture](../../../ARCHITECTURE.md) · [Round results](README.md)
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--receipts', required=True, type=Path)
    parser.add_argument('--out', required=True, type=Path)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    links = []
    for key, title in GROUPS.items():
        path = args.receipts / key / 'report.json'
        if path.is_file():
            data = json.loads(path.read_text(encoding='utf-8'))
            filename = key + '.md'
            (args.out / filename).write_text(render_group(key, data), encoding='utf-8', newline='\n')
            links.append(f'- [{title}]({filename})')
    if not links:
        parser.error('No known measured cohort receipts')
    first, following = INTRO.split('## Measurement definitions', 1)
    index = first + '\n'.join(links) + '\n\n## Measurement definitions' + following
    (args.out / 'stage-dropoff.md').write_text(index, encoding='utf-8', newline='\n')


if __name__ == '__main__':
    main()
