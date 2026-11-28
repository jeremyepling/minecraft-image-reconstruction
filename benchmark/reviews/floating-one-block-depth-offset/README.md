# Replay one- to three-block wall-depth errors

The reference selects extras with a verified full-cube wall face, majority first-hit ownership, at least 0.50 full-face overlap, and agreeing chart and recorded wall directions. When that exact photographed block is missing and lies one, two, or three blocks away along the wall normal, the diagnostic moves only that exported cell. Every other local coordinate and material is checked unchanged. Destinations are unique, and the diagnostic leaves already-filled targets alone. The contiguous arm additionally requires another UV-neighbor on the same chart with the same displacement.

| Correct placements gained and extras removed | 23 layouts | 69 views | Noon 100 | Morning 100 | Afternoon 100 | Total |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Ordinary grids | 40 | 36 | 35 | 565 | 63 | 739 |
| Appearance grids | 0 | 0 | 155 | 507 | 192 | 854 |

This is the effect of a recorded wall-normal answer. Half or three-quarter tiles and source cells with unknown owners stay excluded. The comparison also includes one-block-only arms and a nearby-target audit independent of reconstruction. [Stage results and direction counts](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/floating-depth-first-scale-recovery/benchmark/reviews/floating-assembly-next-round) · [Replay runner](../../floating_one_block_depth_offset.py)

## Source depth signal

In the fixed appearance grid on Gabled Hall 080, a recorded-answer threshold on the cached screenshot-only depth field separates 7 of 7 / 17 of 17 / 36 of 36 misplaced cells at noon/morning/afternoon with 1 / 1 / 3 false selections among already-correct cells. On Observatory 078 each capture has more than 80 one-block errors, but the best threshold recovers only 40 / 40 / 38 and misclassifies 18 / 28 / 19 already-correct cells. Removing the local slant estimate reduced the available separation on this case. The unsupervised depth-valley rule found no useful cutoff on these controls. The thresholds used the answers independently for each image, so this measures how informative the field is. A deployable rule needs a source boundary or nearby stable anchor, and must preserve already-correct cells. [Source separation runner](../../floating_depth_layer_evidence.py)

## Floating branch scorecard

On the 23 layouts, integration `e5d37d6` has 1,491 correct, 3,905 missed and 1,156 extra. The one- to three-block ordinary-grid depth diagnostic has 1,531 / 3,865 / 1,116 and the same 1,094 visible wall faces matched. This branch contains reference diagnostics only.
