"""Audit physical face mappings for the frozen Java 26.3 material catalog against its source client."""

from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

from benchmark.expanded_baseline import digest, save
from calibration.models import DIRECTIONS, Models
from engine.atlas import discover
from engine.floating_atlas_material import _catalog


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    parser.add_argument('--jar', type=Path)
    args = parser.parse_args()
    client = args.jar or discover('26.3')
    atlas, _, _ = _catalog()
    if digest(client) != atlas.provenance['client_sha256']:
        raise ValueError('Client does not match the frozen atlas.')
    examples = {}
    plain = ('stone', 'sandstone', 'tuff', 'deepslate_tiles', 'oxidized_copper',
             'waxed_oxidized_copper', 'oxidized_cut_copper_stairs', 'red_terracotta',
             'cyan_concrete', 'oak_planks', 'spruce_planks', 'white_wool')
    states = [(name, {}) for name in plain]
    states.extend(('oak_log', {'axis': axis}) for axis in 'xyz')
    states.extend(('deepslate', {'axis': axis}) for axis in 'xyz')
    states.append(('oxidized_cut_copper_stairs', dict(facing='east', half='bottom', shape='straight',
                                                       waterlogged='false')))
    with ZipFile(client) as archive:
        models = Models(archive)
        for block, properties in states:
            key = block + (str(properties) if properties else '')
            physical = {direction: models.front(block, properties, direction) for direction in DIRECTIONS}
            options = {direction: [s for s, names in atlas.face_choices[direction].items() if block in names]
                       for direction in DIRECTIONS}
            stored = {side: {s: atlas.face_choices[side][s] for s in names} for side, names in options.items()}
            examples[key] = dict(block=block, properties=properties, resolved_sprites=physical,
                                 indexed_default_choices=stored)
    for axis, direction in [('x', 'east'), ('y', 'up'), ('z', 'south')]:
        result = examples['oak_log' + str({'axis': axis})]
        assert result['resolved_sprites'][direction] == 'oak_log_top'
    count = Counter({side: len(maps) for side, maps in atlas.face_choices.items()})
    save(args.out, dict(atlas=atlas.provenance, texture_keys_per_facing=count, examples=examples))


if __name__ == '__main__':
    main()
