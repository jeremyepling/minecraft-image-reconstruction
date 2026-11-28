# Where the extra blocks landed

This compares the same 392 captures under the ordinary grid and the independent appearance grid, each with its original assembly. The 23 distinct layout captures, 69 additional views of those layouts, and fixed noon, morning and afternoon panels are reported separately in the underlying evidence. The three lighting panels repeat the same 100 layouts. These pooled counts describe captures, not independently sampled buildings.

## Distance to any visible block

Distances count unit steps along Minecraft axes. One step sideways plus one step forward has distance two. The closest target can belong to another wall. A separate column counts extras for which the score could assign no whole-build registration.

| Frozen input | Strict extras | Aligned extras | 1 block | 2 blocks | 3 blocks | More than 3 | Unregistered |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ordinary | 191,593 | 191,217 | 25,274 | 12,210 | 14,103 | 139,630 | 376 |
| Appearance | 68,328 | 67,984 | 8,197 | 4,168 | 4,197 | 51,422 | 344 |

On ordinary grids, 11,187 extras were one block from any **currently missing** target. On appearance grids, 4,333 were. These are proximity counts. Source-face attribution narrows the set considerably.

## Direction relative to the photographed block

Every extra in this table has a unique dominant first-hit source owner with at least half the projected cell pixels and at least 0.50 full-face intersection-over-union. Front means outward along a photographed vertical wall's normal. Behind means inward. Sideways means a lateral shift in the wall plane at the same height. A mixed error has both a normal and a tangential component.

| Direction | Ordinary, 1 / 2 / 3 / more steps | Appearance, 1 / 2 / 3 / more steps |
| --- | ---: | ---: |
| In front of a wall | 357 / 102 / 92 / 21 | 677 / 101 / 21 / 0 |
| Behind a wall | 89 / 103 / 0 / 15 | 4 / 43 / 16 / 8 |
| Sideways, same height | 191 / 76 / 24 / 174 | 77 / 16 / 20 / 173 |
| Vertical, in the wall plane | 278 / 55 / 60 / 221 | 65 / 9 / 54 / 5 |
| Both lateral and vertical, in plane | 0 / 256 / 250 / 2,629 | 0 / 60 / 26 / 367 |
| Normal and tangential shift | 0 / 1,514 / 533 / 6,431 | 0 / 1,115 / 216 / 1,710 |
| Above a horizontal face | 0 / 3 / 0 / 0 | 0 / 0 / 8 / 0 |
| Below a horizontal face | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |

The audit verified **13,474** ordinary and **4,791** appearance source owners. It could not certify a full-face source owner for **177,743** aligned ordinary and **63,193** aligned appearance extras. The unverified extras should not be assigned a direction based on the distance to a nearby block.

An exact wall-normal move also needs a missing destination. The audit found **442 / 205 / 92** distinct one-, two- and three-block ordinary targets and **676 / 144 / 37** appearance targets. The decoded replay recovered **739** and **854** respectively. A few appearance candidates failed its additional matching signed-normal check. Eight exact three-block upward roof targets are separate from that wall-only replay.

## Cases to test

- **Observatory 078** has **88 noon, 92 morning, and 85 afternoon** appearance-grid extras one block in front of their own photographed wall faces. All three appear within the same selected chart as roughly 1,100 correctly placed cells. Correct the local layer within the chart. Moving the whole chart would displace that correctly placed wall.
- **Water Tower 054 morning** on ordinary grids offers **66 one-block** and **34 two-block** wall-normal errors with over 1,100 already-correct placements in the same selected chart. **Bell Tower 006 morning** offers **85 three-block** wall-normal errors. Use these to verify that the layer and signed displacement remain separate from which block ID the crop predicts.
- **Gabled Hall 080** has a shorter, distinctive depth error on every lighting view. The source-depth signal is cleaner here than on Observatory 078, making it a useful positive control for a gated source-only trial.

[Compact per-cohort distances and signed direction audit](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/floating-extra-depth-audit/benchmark/reviews/floating-extra-depth-audit) · [Decoded one- to three-block replay and source evidence](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/floating-one-block-depth-offset/benchmark/reviews/floating-one-block-depth-offset)
