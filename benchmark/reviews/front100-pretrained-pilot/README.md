# Front 100 pretrained vision model pilot

## Decision for the next round

Keep Expanded Split-Border as the default on `main`. Retire both tested configurations. Retain DeepLSD for pitch or junction evidence and Depth Anything 3 for a local same-facing wall-order cue. Start any retest by naming the changed consumer and its expected effect on correct exported positions. The experiment branches carry the replays and the round branch carries the evidence and [model inventory](../../FLOATING_PRETRAINED_MODELS.md).

The pilot compares isolated, source-image-only changes to Expanded Split-Border. Each candidate receives the same screenshot as the baseline. The scorer uses the pinned visible labels, a source-derived orientation and a single integer translation of the decoded build. It scores material IDs at that same translation.

## Frozen comparison

The baseline was measured at `b0b6e3b` and verified with the same predictor and scorer on `e5d37d6`. The 12 full-block noon images are a targeted subset of Floating Front 100 v1. They cover known grid-scale and depth failures and controls from nine building families. The validation and test labels below refer to the dataset's original splits. Some families have already been inspected in prior rounds, so use this pilot as a screening comparison. Decorated noon is unmeasured.

| Split | Frozen frame IDs |
| --- | --- |
| Train | `front-008-observatory-full-noon`, `front-034-bell-tower-full-noon`, `front-049-viaduct-full-noon`, `front-066-gabled-hall-full-noon`, `front-100-sawtooth-full-noon` |
| Validation | `front-040-water-tower-full-noon`, `front-054-water-tower-full-noon`, `front-081-crane-full-noon` |
| Test | `front-013-windmill-full-noon`, `front-014-vault-full-noon`, `front-055-windmill-full-noon`, `front-070-vault-full-noon` |

The baseline was independently decoded and rescored on every view. The source images, reference files and model field bytes match their pinned receipts. Observatory 008 and Sawtooth 100 account for 9,536 of the baseline's 14,100 extras, so inspect individual buildings alongside pooled F1.

## Candidate 1 · DeepLSD half-cell phase correction

The official DeepLSD MegaDepth weights ran on all native 1440 × 900 screenshots. A reference-only probe asked which cue favors a photographed interior unit seam over a half-cell offset. Across 1,301 directed test comparisons, DeepLSD preferred the true seam 844 times, tied 184 times and preferred the offset 273 times. Classical LSD had 635 wins, 306 ties and 360 losses. Those diagnostic scores were seen before the source-only adapter was designed. The adapter used only the predicted fields to rephase existing matching wall grids, then ran ordinary joins and export. [Model provenance and cache](../../FLOATING_PRETRAINED_MODELS.md) · [Experiment branch](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/front100-pretrained-line-cue)

The adapter changed only Vault 014 and Windmill 055, both in the original test split. The paired coordinate counts were 1 correct gained, 13 lost, 2 extras added and 34 removed. Five exact ID matches were lost. The embedded no-op reproduced all 12 baseline assemblies and decoded packs. A second identity-resampler control preserved all placement coordinates and lost three exact IDs. Retire this half-cell adapter. Keep the line fields for a different downstream use such as independently validating pitch or junctions.

## Candidate 2 · Depth Anything 3 field swap

DA3 Mono Large ran on all 12 screenshots using its official 504-pixel upper-bound resize. Keep the baseline MoGe normals and convert positive relative depth to reciprocal depth for the existing depth path. On a reference-only ordering probe, DA3 ordered 41,072 of 42,026 nearby pixels on different same-facing walls correctly (97.73%). Depth Anything V2 ordered 38,168 correctly (90.82%). The majority sign agreed on 231 of 239 wall pairs for DA3 and 214 for V2. The probe compares first-hit visible samples eight pixels apart with at least half a block of camera-depth difference. Pixels can share a wall pair. [Model provenance and cache](../../FLOATING_PRETRAINED_MODELS.md) · [Experiment branch](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/front100-pretrained-depth-cue)

The full field swap gained 637 correct coordinates and lost 1,641. It added 5,497 extras and removed 7,341, for a net loss of 1,004 correct placements and net removal of 1,844 extras. Crane 081 lost 752 net correct positions when the changed masks led assembly to select a different wall chart. Windmill 055 gained 25 correct positions and removed 16 extras. Sawtooth 100 kept all 25 of its correct positions while removing 1,519 net extras. Validation strict F1 fell from 37.03% to 15.39% and test strict F1 fell from 19.41% to 17.80%. Replaying the original V2 field through the same adapter reproduced all 12 baseline assemblies and decoded positions and IDs.

Across the full pilot, raising the miss penalty to 3, 5 or 10 increased the decoded cost for both challengers. The one-to-one error cost favored the full depth swap while it lost more than a third of baseline correct placements. The building-level trace and the loss of correct placement decide against this full swap. The next depth use worth testing is the local order signal at a photographed same-facing boundary, with foreground masking and existing grids held fixed.

## Floating branch scorecard

All rows cover the same 12 of 100 full-block noon views. Expanded Split-Border was measured at `b0b6e3b` and carried forward to integration revision `e5d37d6`. All 36 exports resolved orientation and all were nonempty.

| Method | Strict / facade placement F1 | Strict / facade position + material F1 | Strict correct / missed / extra |
| --- | ---: | ---: | ---: |
| Baseline · Expanded Split-Border, carried forward | 18.61% / 19.11% | 2.25% / 2.31% | 2,510 / 7,856 / 14,100 |
| Candidate 1 · DeepLSD half-cell phase correction | 18.55% / 19.05% | 2.21% / 2.27% | 2,498 / 7,868 / 14,068 |
| Candidate 2 · Depth Anything 3 field swap | 12.48% / 12.85% | 1.76% / 1.81% | 1,506 / 8,860 / 12,256 |
