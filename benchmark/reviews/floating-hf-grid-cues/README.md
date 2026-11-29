# Block intersections, structural lines and brick registration

**Experiment complete.** A brick-specific tie-breaker attached a second photographed wall on Gabled Hall 066, recovering 339 correct blocks and adding nine extras. Every recovered block had majority first-hit pixels from the credited block and projected face IoU of at least 0.50. This was a training-family layout. The rule found no new correct positions on the held-out families. Jeremy has no action.

**Promotion.** Keep `experiment/floating-hf-grid-cues` experimental. **Challenger changes.** Retain the hard-negative brick classifier for attachment investigations. Keep the measured SuperPoint fields for proposing intersections. The ScaleLSD ruler lost five photographed blocks. The experiment branch contains the offline comparison. Main keeps the selected-wall orientation behavior at `d391937`.

**Next planned test.** Find independent layouts with an existing unattached brick wall and at least two verified source registrations. Freeze these using source evidence before checking their labels. Test a direct attachment check against the learned brick selection and retaining the incumbent. The recorded test and transfer offers in this round had zero decoded placement headroom for individual substitutions.

## Can the detectors see block intersections?

All methods received the same 100 clean Front 100 noon screenshots. A target is a projected wall vertex with four adjacent coplanar full-block faces. Each face must own the native pixel sampled 2.5 px inward, both projected edges must be at least 8 px, and the two directions must diverge by at least 15°. Occluded corners and internal texture junctions cannot supply labels. SuperPoint returns zero-indexed pixel locations. Scoring adds 0.5 px to both coordinates to place detections at the native pixel centers. The 14 Vault and Windmill test views were held out by family. The line test requires both true directions within 3° and 2 px of the vertex on finite segments. The point test measures position within 2 px. A point alone supplies no direction or scale. [Per-frame results](intersections.json.gz)

| Source cue | Noon hits / 72,591 | Held-out noon hits / 4,804 |
| --- | ---: | ---: |
| Classical LSD, both directions | 1,762 | 111 |
| Native DeepLSD, both directions | 2,493 | 146 |
| ScaleLSD v2, both directions | 492 | 38 |
| SuperPoint, position | 48,815 (67.25%) | 3,449 (71.79%) |
| Classical or SuperPoint | 48,911 | 3,454 |

Only 48,815 of 409,526 SuperPoint detections over wall pixels (11.92%) landed near a four-face target. Other points can mark a silhouette, opening or an interior texture feature. Recovering a photographed grid from these points still requires a ruler. The overlay marks true intersections hit in green and missed in red. [Vault 014 labeled source](labeled/front-014-vault-block-intersections.jpg)

## Structural lines and global directions

The existing three-axis solver returned a solution on 58/100 ScaleLSD, 75/100 classical and 63/100 native DeepLSD frames. Requiring at least 90% of eligible faces to be within 2° yielded 40, 67 and 51 usable frames respectively. On the 14 held-out frames the corresponding counts were 8, 8 and 6. The exact-fraction requirement here can differ at the threshold from an interpolated p90.

| Native structural target | Observations | Classical | Native DeepLSD | ScaleLSD v2 |
| --- | ---: | ---: | ---: | ---: |
| Vertical building corner | 42,485 | 16,453 | 19,277 | 7,082 |
| Roof meeting sky | 22,198 | 20,293 | 17,120 | 16,327 |
| Roof meeting wall | 19,115 | 9,263 | 9,080 | 5,238 |
| Side silhouette | 43,696 | 37,883 | 36,100 | 21,891 |
| Enclosed opening | 15,267 | 13,317 | 11,917 | 8,489 |
| Two oriented line endpoints at a structural junction | 3,708 | 1,556 | 1,010 | 1,029 |

SuperPoint localized 3,270/3,708 structural junctions within 3 px without an endpoint-direction check. The labels, distance tolerances and source hashes for the line comparison are shared with the HAWP benchmark. [Structural receipts](structural.json.gz) · [Metric and prior controls](../floating-hawp-structural-rims/README.md)

## Choosing a source ruler

The candidates are the incumbent and its existing atlas-backed alternatives from the same wall. Both require atlas score ≥0.12, at least four verified whole sprites, a verification rate ≥30%, and verified span ≥0.35. Scores must be within 0.10 of the incumbent. After integer translation and axis permutation/reflection, every original cell center must map within 0.35 cell of its corresponding candidate center on both axes. All candidate centers must remain on that visible wall's sky-filtered native mask. Each replacement retains every photographed chart cell and its original input ID. It adds zero grid cells. Ordinary assembly and projected material assignment rerun afterward.

Each line detector votes for a vertex only when both estimated grid axes match nearby segments. SuperPoint votes for a vertex within 2 px. Each method uses the same up to 80 four-cell intersections, requires at least eight, and needs a score improvement >0.05. The brick classifier instead reads up to 48 RGB boundary/mid-tile strip pairs on adjacent verified cells whose measured atlas ID is the same brick material. At least eight pairs and a mean seam-minus-interior probability improvement >0.08 are required. The simple gradient control requires >0.03 normalized differential gain on the identical strips. The rules were specified before running the label scorer.

Of 222 noon chart banks, 142 included the current atlas-supported grid, 91 had an atlas tie, and 78 had a distinct alternative preserving all original centers. Some small or discontinuous charts lacked eight internal vertices. The count below sums distinct ground-truth faces with 0.8 native IoU per wall, and the bound permits the best preserved offer on each eligible wall. [Source decisions](offers.json.gz) · [Per-wall bounded headroom](headroom.json.gz)

| Noon rule | Eligible walls | Incumbent native face matches | Chosen | Best offered, reference only |
| --- | ---: | ---: | ---: | ---: |
| Classical / native / ScaleLSD / SuperPoint | 55 each | 6,956 | 6,955 / 6,954 / 6,954 / 6,955 | 6,963 |
| Same-brick gradient / learned seam | 49 each | 6,732 | 6,732 / 6,736 | 6,739 |

The three eligible held-out intersection charts had 104 incumbent matches and a bound of 104. No noon test-family chart had enough same-brick strips. The 56 transfer captures cover 14 layouts in five distinct families across four views. These families were excluded from model fitting and also appeared in the earlier seam evaluation. There were 22 cell-preserving ties and three qualifying brick charts, with 229 matches for the incumbent, the classifier, and the bound. Each of the **13** eligible individual substitutions on held-out noon charts and **four** on transfer brick charts was also decoded. None improved within-frame strict placement F1 over keeping the incumbent. This bound tests one changed wall at a time. [Decoded single-wall alternatives](oracle.json.gz)

## Why Gabled Hall changed

Gabled Hall 066’s 408-cell incumbent grid won the original atlas ranking 0.460 to 0.412. On 48 shared brick edges the learned seam differential favored the alternative 0.736 to 0.572. Replacing the homography reduced the disagreement between the incumbent and the second wall from 0.952 to 0.688 block. The existing coplanar attachment then accepted all 348 cells of the second wall. Those cells were already photographed and represented by the input charts. Nine became extras in the registered build. The 339 correct additions all passed first-hit majority and whole-face overlap checks. The donor’s median projected face IoU was 0.971. [Gabled Hall 066 source overlay](labeled/front-066-gabled-hall-brick-attachment.jpg) · [Native block attribution](front-066-gabled-hall-full-noon-brick-attribution.json.gz)

The gains were concentrated in this one noon image. Morning on the same layout selected an alternative but produced an identical decoded pack. Afternoon lacked a qualifying pair. All 28 held-out Vault and Windmill lighting controls kept their existing grids for the brick rule. On Arcade 071 ScaleLSD lost five correct blocks when an existing chart dropped out of assembly. All five had majority native support and whole-face overlap from their credited blocks. On Windmill 055, SuperPoint preserved placements and lost one correct material. [Lighting choices](lighting-offers.json.gz) · [Lighting replay](lighting-decoded.json.gz) · [Arcade 071 native attribution](front-071-arcade-full-noon-scale-attribution.json.gz)

The official CUDA checkpoints ran on an RTX 4080. Across the 100 noon frames ScaleLSD took 8.07 s and SuperPoint took 1.84 s, excluding model setup and disk I/O. ScaleLSD used the authors’ learned-only 512-square inference and votes >10. SuperPoint used native grayscale and its released threshold and NMS settings. Strict state loading succeeded for both. [Frozen native fields and hashes](fields.zip) · [Replay commands](REPLAY.md)

## Floating branch scorecard

Measured integration `d391937`, selected-wall orientation with ordinary projected atlas IDs. The same frozen 100 noon sources and decoded baseline packs support every row. Twenty-one affected frames reran the unchanged path and reproduced their archived voxel coordinates, materials and scores. Other baseline entries were carried forward. The source-only arms reran every changed decision. No behavior landed on main. [Frame scores and paired counts](decoded.json.gz)

| Front 100 noon, 100/100 | Placement F1 strict / facade | Position + ID F1 strict / facade | Strict correct / missed / extras | Δ correct / extras |
| --- | ---: | ---: | ---: | ---: |
| Baseline | 41.1635% / 43.3341% | 36.3053% / 38.2309% | 40,763 / 100,809 / 15,719 | — |
| Classical, native DeepLSD, or brick gradient | 41.1635% / 43.3341% | 36.3053% / 38.2309% | 40,763 / 100,809 / 15,719 | 0 / 0 |
| ScaleLSD tie-breaker | 41.1595% / 43.3300% | 36.3011% / 38.2266% | 40,758 / 100,814 / 15,719 | −5 / 0 |
| SuperPoint tie-breaker | 41.1635% / 43.3341% | 36.3042% / 38.2299% | 40,763 / 100,809 / 15,719 | 0 / 0 |
| Learned brick tie-breaker | 41.4331% / 43.6139% | 36.5803% / 38.5170% | 41,102 / 100,470 / 15,728 | +339 / +9 |

| Held-out panels | Placement F1 strict / facade | Position + ID F1 strict / facade | Strict correct / missed / extras | Δ correct / extras |
| --- | ---: | ---: | ---: | ---: |
| Noon, 14/14, baseline and all except SuperPoint material | 37.7642% / 41.6704% | 33.7323% / 37.2667% | 3,297 / 9,739 / 1,128 | 0 / 0 |
| Noon, 14/14, SuperPoint | 37.7642% / 41.6704% | 33.7209% / 37.2540% | 3,297 / 9,739 / 1,128 | 0 / 0 |
| Transfer brick, 56/56, baseline and candidate (carried forward on abstention) | 47.0103% / 50.8599% | 30.5557% / 33.2786% | 4,674 / 9,146 / 1,391 | 0 / 0 |
