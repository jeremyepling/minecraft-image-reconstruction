# A dense reader for photographed block grids

The experiment finished training and decoded the selected rulers. Jeremy has no action. The dense reader improved seam localization and found a better wall grid on Windmill 041. The same rule mistook sandstone texture bands for full blocks on a low-angle Twinspire wall.

**Promotion.** Keep `experiment/floating-dense-grid-reader` experimental. The current default is Appearance Grid with guarded placement, projected atlas IDs and the selected-wall orientation fallback on `main` at `d391937`. **Challenger changes.** This branch contains the trained wall-grid reader, native measurements, frozen source-only phase and full-ruler choices, decoded receipts and replay scripts. All production behavior in this report comes from the existing integration revision. [Checkpoint](dense-grid.pt) · [Commands](REPLAY.md)

## What the model learned

The four heads read horizontal physical wall seams, vertical physical wall seams, visible internal intersections and support for reading a wall. A seam target requires adjacent first-hit pixels on coplanar wall faces of neighboring world blocks. Direction comes from the blocks' world coordinates. An intersection requires a projected visible corner and both native seam directions nearby. Seams and corners exclude other surfaces and a two-pixel band about depth boundaries, silhouettes and other ambiguous transitions. The fourth head learns to abstain there. The predictor receives RGB only. Roof grids, silhouettes, hidden surfaces and predicted occupied cells are outside these targets.

The reader trained on **25,344 different native 64 × 64 crop windows** from all 72 train layouts across ten families. Each frame supplied 352 windows. Crop centers alternated among intersections, seams, high-gradient texture away from seams, wall interiors and near-wall unknown areas. Windows from one image overlap. A further 7,168 windows from 112 nontraining captures were evaluated. The 14 validation layouts cover two families. The 14 official test layouts cover two other families and three lights. A separate 14-layout, five-family panel has four views per layout. Families stay together across all conditions. [Crop and fixture manifest](manifest.json.gz)

All training screenshots came from clear noon. The augmentations flip an image horizontally and multiply global brightness. An audit of the dominant visible wall face in each crop found 23 training materials. Mud bricks, bricks, cut sandstone, mossy stone bricks, tuff bricks and stone bricks dominated 50.9% of windows. Regular sandstone dominated 371 transfer windows and zero training windows. The 10th, median and 90th percentiles of the dominant face’s projected short edge were 11.81, 33.17 and 92.34 pixels. At the near end, a single block face exceeds the 64-pixel window. Every training window contained some wall support. These deliberately wall-centered examples provide limited evidence about broad background, close faces, other lighting and materials with similar texture repeats. [Crop distribution audit](training-distribution.json)

Six epochs of AdamW at 0.0015, batches of 64 and mixed precision took **17.26 seconds elapsed on the GPU stream** on an RTX 4080. The timed interval includes optimizer updates, epoch synchronization and checkpoint writes. Native evaluation selects each head's threshold on validation families. The checkpoint is 95,605 bytes, SHA-256 `2adb247dd9fe668e6c504e7a551ce704c46df4dddd27908d32b3969284034d39`. [Training receipt](training.json) · [Source labels](../../floating_dense_grid_data.py) · [Training code](../../floating_dense_grid_reader.py)

| Native crop pixels, F1 | Horizontal | Vertical | Corners | Readable support |
| --- | ---: | ---: | ---: | ---: |
| Validation, 14 captures, dense | 88.9% | 68.1% | 66.0% | 95.7% |
| Validation, native gradient | 45.4% | 34.3% | 11.9% | 85.2% |
| Official test, 42 captures, dense | 81.6% | 58.5% | 56.1% | 91.8% |
| Official test, native gradient | 32.7% | 27.4% | 9.6% | 84.3% |
| Transfer, 56 captures, dense | 38.8% | 30.8% | 18.0% | 87.0% |
| Transfer, native gradient | 26.5% | 17.5% | 3.9% | 86.5% |

The gradient’s validation-selected support threshold always declares support. Constant-on horizontal, vertical and corner F1 on the official test was 10.5%, 12.7% and 3.6%. The numbers pool crop pixels, so a pixel in overlapping windows can contribute more than once. Cloister corner F1 was only 3.1%. [Per-head confusion counts, thresholds and family scores](native.json) · [Native crop examples](native-examples.jpg)

When supplied the recorded direction and pitch, the dense map chose the exact physical seam among nine eighth-block offsets on **91.56% of 2,655 official test seams**, versus 89.91% for the prior hard-negative strip reader and 70.13% for gradient. Among 3,584 transfer seams those values were 51.31%, 50.75% and 45.40%. The prior strip reader did better on 499 transfer same-brick seams, 90.18% versus 71.74% dense. Its transfer mean absolute offset error was also lower, 0.144 versus 0.165 block. This diagnostic supplied the physical ruler while the decoded tests below estimated rulers from the screenshot. [Nine-phase results and per-frame comparisons](localization.json.gz)

## Which evidence reached the exported pack

**Phase-only.** On the native chart mask, sample eight offsets around each current axis, require eight supported sites, and keep the incumbent on an uncertain margin. Building the source proposals for 114 views took 28.65 seconds including fixture and packet reads, dense inference and line sampling. Five noon frames and two transfer frames received dense proposals. Six finished packs tied the incumbent. All six unchanged cases kept the proposed chart outside the selected assembly, and three returned no verified cells after resampling. On Vault 098 the selected wall shrank from 67 to 35 cells. Five correct blocks were gained and 15 lost, while 21 extras were added and 43 removed. The native gradient and dense rules yielded the same finished packs across these 114 views. [Proposals, no-op checks and decoded phase scores](phase.json.gz)

**Choosing a full ruler.** For each already offered homography the reader measures the coincidence of its prospective grid lines and vertices with predicted native seams and corners, within source wall support. The validation-selected additive weight on this cue was zero. The resulting rule tied every decoded pack on the 14 official held-out noon and 14 separate new layouts. The field-dominated ablation picked the grid with the strongest dense evidence. On the official test, it reached 4,889 distinct visible registered faces at 0.8 overlap across eligible wall proposals, against 4,699 incumbent and 5,171 for the best offered ruler with references. On transfer it gave up 719 matches, dropping from 3,351 to 2,632 against an offered ceiling of 3,419. A face can count in multiple overlapping wall proposals. [Source options, scores and reference ceilings](grid-offers.json.gz) · [Validation-selected replay](offered-replay.json.gz) · [Two single-view panels](pure-replay.json.gz)

**Source-to-export traces.** Windmill 041’s selected wall improved from 155 to 200 distinct recorded face matches and the exported pack gained 52 correct positions for five extras. On training-family Gabled Hall 066 the local ruler improved from 412 to 416 matches. The assembler then selected a second chart, gaining 338 correct blocks for one extra with the original orientation and translation. That one case accounts for more than the entire 100-noon net gain. Vault 084’s selected wall fell from 434 to 332 local matches and the exported pack lost 78 correct blocks. On Twinspire 1 low-left the selected ruler dropped from 36 matching faces to zero even as the empirical cell count rose from 28 to 170. The assembler retained only that chart from the four previously selected charts, losing 59 correct positions and adding 142 extras. The screenshot shows the finer grid following bands inside sandstone blocks. [Source and ruler overlays](grid-overlays.jpg) · [Matched component traces](traced.json.gz)

**Preserving cell count.** A follow-up rule kept the incumbent on any chart whose replacement had fewer surviving cells. It was designed after inspecting the two single-view panels. It recovered 138 net correct positions at a cost of 40 extras on 42 official test lighting views. Across the 56 transfer views it lost 68 correct positions and added 162 extras. The rule blocked Gabled Hall’s useful 408-to-399-cell ruler change and allowed Twinspire’s sixfold expansion. [Matched full-noon replay](full-preserve.json.gz) · [Validation, three-light and four-view replay](heldout-preserve.json.gz)

Confidence is high in these paired outcomes. Changed frames reproduced both the decoded incumbent blocks and the score before their resampling and assembly comparisons. There are only two official test families. The full-ruler reader gained 144 correct positions on Windmill and lost 87 on Vault across the lights. Transfer losses appeared in Twinspire, Arcbridge and Stepped Hall. Multiple captures of a layout cannot establish transfer to more building families. A reference chooser among the three actual exports in the full-ruler replay gained 169 correct for six extras on the official test and 16 correct for three extras on transfer. That diagnostic measures the available per-image choices, including the incumbent. [Paired effects and per-family export oracle](paired-summary.json.gz)

**Next planned test.** Check whether both axes of newly accepted rulers cover repeated, independently supported physical seams across the wall before allowing grid density or the selected assembly to change. Compare the unchanged incumbent on low-angle sandstone and on Windmill 041 and Gabled Hall 066. Require recovery of the good joins alongside fewer false faces across held-out families. This test is planned.

## Floating branch scorecard

Measured integration `d391937`. Scores require a single whole-build translation. Position + ID uses the geometry-selected alignment. Full noon includes training families. The transfer panel includes the integration revision’s Cloister orientation correction. Decorated noon and the separate fixed-104 production trend were unmeasured.

| Matched cohort and method | Placement F1 strict / facade | Position + ID F1 strict / facade | Strict correct / missed / extra | Δ correct / extra |
| --- | ---: | ---: | ---: | ---: |
| Front 100 noon, 100/100, incumbent | 41.164% / 43.334% | 36.305% / 38.231% | 40,763 / 100,809 / 15,719 | — |
| Dense phase, same 100 | 41.160% / 43.331% | 36.311% / 38.237% | 40,753 / 100,819 / 15,697 | −10 / −22 |
| Dense full ruler, same 100 | 41.405% / 43.586% | 36.546% / 38.483% | 41,049 / 100,523 / 15,658 | +286 / −61 |
| Dense full ruler, preserve cell count, same 100 | 41.204% / 43.376% | 36.348% / 38.276% | 40,815 / 100,757 / 15,724 | +52 / +5 |
| Official held-out noon, 14/14, incumbent | 37.764% / 41.670% | 33.732% / 37.267% | 3,297 / 9,739 / 1,128 | — |
| Dense full ruler, same 14 | 37.591% / 41.502% | 33.537% / 37.072% | 3,264 / 9,772 / 1,066 | −33 / −62 |
| Official held-out, three lights, 42/42, incumbent | 39.012% / 42.818% | 24.497% / 26.915% | 10,786 / 28,322 / 5,402 | — |
| Dense full ruler, same 42 | 39.232% / 43.062% | 25.103% / 27.582% | 10,843 / 28,265 / 5,325 | +57 / −77 |
| Dense full ruler, preserve cell count, same 42 | 39.384% / 43.214% | 25.194% / 27.671% | 10,924 / 28,184 / 5,442 | +138 / +40 |
| New-family single-view panel, 14/14 eligible of 23 layouts, incumbent | 46.383% / 48.113% | 28.299% / 29.685% | 1,167 / 2,185 / 513 | — |
| Dense full ruler, same 14 | 46.690% / 48.431% | 28.696% / 30.098% | 1,178 / 2,174 / 516 | +11 / +3 |
| New-family panel, four views, 56/56 eligible, incumbent | 47.010% / 50.860% | 30.556% / 33.279% | 4,674 / 9,146 / 1,391 | — |
| Dense full ruler, same 56 | 45.835% / 49.566% | 28.902% / 31.469% | 4,572 / 9,248 / 1,558 | −102 / +167 |
| Dense full ruler, preserve cell count, same 56 | 46.108% / 49.858% | 29.231% / 31.822% | 4,606 / 9,214 / 1,553 | −68 / +162 |

Eight of 100 noon decoded packs changed under full-ruler selection. Its +286 correct and −61 extras comprised 604 correct gained, 318 lost, 51 extras added and 112 removed. On the 56 transfer views the reader gained 132 correct but lost 234, adding 169 extras and removing two. The dense reader and both selection policies landed only on the experiment branch. [Full noon choices and exports](full-pure.json.gz) · [Held-out lighting and unseen-family exports](heldout-pure.json.gz)
