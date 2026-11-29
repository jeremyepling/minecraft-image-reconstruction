# A state-aware atlas on native full and decorative faces

**State-atlas comparison completed.** No input is needed from Jeremy.

**Promotion.** Keep `experiment/floating-state-aware-atlas` experimental. The ordinary reconstruction on `main` at `58bab0d` supplies the comparator. The experiment merges that revision with the preceding exposure challenger at `295979b`. Its engine, runtime and calibration trees match main. No default change landed.

**Challenger changes.** One canonical Java 26.3 sheet now has a physical face index for 223 explicit states of 82 block IDs and 66 sprites. It records model inheritance, direction, element bounds, clockwise X/Y blockstate rotations, UV lock, explicit UV subrectangles, per-face quarter turns and the sprite UV of each physical vertex. Weighted model alternatives stay separate across multiple visible faces on one block. The index reuses opaque vanilla pixel art for every light, including the smooth-stone slab side omitted by the ordinary full-cube placement index. Its 48 distinct plane-and-bounds combinations include full cubes and selected straight stairs and top/bottom slabs. [Versioned index and canonical sheet digest](canonical-state-index.json.gz) · [Index generator](../../state_face_atlas.py)

A log with axis X exposes end grain on east/west and bark on its four other sides. Axis Y and Z move the ends to up/down and north/south. The UV at each vertex specifies how the bark runs on the other faces. Sandstone keeps distinct side, top and bottom sprites. Clear wax and uncoated oxidized copper map to identical art at identical UVs. A screenshot cannot identify wax from those pixels. The pilot outputs both IDs in the top tie. [State resolver checks](../../../tests/test_state_face_atlas.py) · [Offset Steps, annotated native image](labeled/offset-steps-noon-materials.jpg)

## Known-face and state diagnostic

These comparisons give every arm the same native first-hit ownership, physical directions, 3D quad corners and frozen block coordinates. A candidate receives the photographed portions of the block, including the true bounds of a visible half-face, before choosing among the complete fixed state vocabulary. The corresponding server ID and properties are reserved for grading. This tests the material handoff with a privileged grid and pose. The source-only test below instead uses the screenshot and its predicted grids.

Require an eight-pixel shortest edge, 90% crop coverage, and at least 16 interior native samples. Within each block-ID stratum, select up to two visible coordinates per Front image and three per Curriculum image by a fixed layout-coordinate hash. Evaluate all pilot coordinates. Take one vote per admissible face for the ordinary exact-crop atlas reader, including its projected agreement pass on walls. A baseline ID that supports axis/half properties receives its vanilla default state. The protected exposure fallback keeps accepted original substitutions and only consults an image-estimated channel gain on remaining walls. Here the gain is estimated from the sampled known crops.

For the state ranker, compare native source pixel centers to the corresponding canonical texels after a bounded scalar brightness fit per face. Add the scores of all available quads of the same candidate model variant and position. The baseline ID can resolve visual ties. Record the remaining tied states in the receipts. The free-UV control uses the same vocabulary, geometry, source pixels and scorer but can rotate or flip the sampled sprite eight ways per observed face. When any face receives an ordinary accepted substitution and the observed shape still permits a full cube, the guarded block reader retains the ordinary majority-vote ID. None of these rules were trained on the scored photographs.

| Native diagnostic images | Selected → admitted coordinates | Ordinary exact ID / state | Exposure fallback ID / state | Free-UV atlas ID / state | Physical UV ID / state | Guarded physical UV ID / state |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Front decorative noon, 28 held-out layouts in four families | 276 → 180 | 89 / 89 | 90 / 90 | 161 / 161 | 165 / 165 | 164 / 164 |
| Grid curriculum, 48 views of two held-out structural families, six palettes, two lights and two angles | 432 → 370 | 221 / 189 | 222 / 190 | 344 / 324 | 344 / 344 | 338 / 338 |
| New decorative pilot, four views, two layouts and two lights | 130 → 114 | 60 / 40 | 61 / 41 | 100 / 96 | 100 / 100 | 96 / 96 |
| Pilot test family only, Offset Steps, two views | 58 → 42 | 25 / 16 | 25 / 16 | 37 / 33 | 37 / 37 | 36 / 36 |

With no pixel score, choosing among geometry-eligible states using the exposure fallback and the same tie rule recovered 90/180, 190/370 and 41/114 exact states. Those totals equal the exposure fallback on the three cohorts. The remaining selected coordinates had no usable first-hit crop. All admitted coordinates included their true state in the geometry-eligible catalog. Ties include the ground truth at best appearance score for 173/180 Front, 357/370 Curriculum and 110/114 pilot positions. The UV-only comparison gained four, twenty and four exact states respectively and lost none. The wider change from the ordinary material reader also changes the candidate vocabulary, geometric eligibility and appearance score. [Front per-position records](front-faces.json.gz) · [Curriculum records](curriculum-faces.json.gz) · [Pilot records](pilot-faces.json.gz)

The guarded Front reader recovered 96/102 sampled full cubes, 40/41 slabs and 28/37 stairs with exact states. The ordinary scorer recovered 89, zero and zero. On the new pilot, guarded exact states were 78/88 full cubes, 8/12 slabs and 10/14 stairs. The pilot adds wood, copper and deepslate stairs/slabs beyond Front's stone-brick stair and brick slab. Scores include only the selected straight, dry states. Unknown curvature, waterlogging, transparent materials and concealed surfaces cannot be recovered from these measurements. [Front groups](front-summary.json) · [Curriculum groups](curriculum-summary.json) · [Pilot groups](pilot-summary.json)

## Source-only placement and readback

On each fresh native RGB, run the ordinary Floating builder with its pinned normal/depth models. Its own masks, detected charts, source homographies and selected exported coordinates provide the material candidates. A cell contributes a sample only with the same projected-size and visible-support tests used for known faces. One chart per observed physical side contributes. The scorer accepts a changed full-cube axis state with an appearance score of at least 0.58 and a margin of 0.12 over the next eligible state. It includes the prior abstention-only exposure pass and keeps every original accepted ID substitution. A unit-sized predicted face cannot by itself propose a stair or slab.

The benchmark writes a sparse 26.3 structure pack with explicit lower-case `id` and `properties` entries, reads back each template and placement origin, and verifies every coordinate and state. Only then does the evaluator open the pose and reference labels. Each arm uses the geometry-selected yaw and translation. Rotation of a registered whole build also rotates horizontal log axes. The state score requires the full state on each correct position. For every changed source claim, count native first-hit pixels from its credited block and overlap with that block's projected faces. [Source consumer and sparse writer](../../state_atlas_source.py) · [Source-only scorer](../../floating_state_atlas_exports.py)

Two native traces locate the difference. On Split Portal mortar at noon the selected chart had median projected cell/reference-face area ratio 0.999. All 68 registered positions had majority target pixels and face IoU of at least 0.50. The state reader rotated 39 dark oak logs. On Offset Steps at noon the selected chart spanned 46 × 21 grid indices. All 737 emitted cells covered less than half a native model face; their median area was 0.00425 of one face. Its nine registered positions had zero native pixels from the credited blocks. A state chooser receives the wrong spatial samples in that case. [Split Portal source-only changes](labeled/split-portal-noon-source-only.jpg) · [Split Portal chart audit](grid-split-portal-mortar-high-right-noon-trace.json) · [Offset Steps chart audit](offset-steps-noon-trace.json)

The independent exposure replay used every additional camera/palette photograph of the prior 23-layout transfer suite. These 69 photos share layouts with that suite and were new to the frozen fallback check. It gained one exact ID and lost eight, all with majority first-hit support and face IoU ≥ 0.50. Six losses occurred on Sawtooth 2 earth low-left. The previous gain of 22 and loss of two on the primary 23 photos did not carry across their other views. [69 per-image decoded receipts](alternate-exports.json.gz) · [Matched pooled scores](alternate-summary.json) · [Prior fallback trial](../floating-atlas-face-exposure/README.md)

## Native targeted fixture and reproduction

The four new Java 26.3 pictures include three axis choices on each of four log species, both slab halves, four stair facings, chiseled stone, sandstone, copper/wax, terracotta and concrete. Each capture has server readback, per-pixel frontmost model face and depth, and a native camera/light receipt. An early noon/afternoon pair rendered identical pixels and was discarded. The emitted noon/dusk fixture passed camera, per-cell light and visible-pixel change checks independently. [Exact placements, split, capture steps and verification contract](../../../training/ATLAS_STATE_PILOT.md)

Use the benchmark Python, pinned OpenCV and ONNX runtime, the prepared 26.3 atlas and the two model paths from the [shared dataset guide](../../FLOATING_SHARED_DATASETS.md). Run from this branch with private outputs.

```powershell
$shared = 'C:/code/minecraft/workspace/artifacts/reconstruction-fixtures'
$runs = 'C:/code/minecraft/minecraft-image-reconstruction/runs'
python -m training.atlas_state_pilot stage --out runs/new-native-pilot
python -m benchmark.state_face_atlas runs/atlas-index.json.gz
python -m benchmark.floating_state_atlas_probe "$shared/floating-front-100-v1-java26.3/frames/floating-front-100-v1" runs/front --cohort front
python -m benchmark.floating_state_atlas_probe "$shared/training-datasets/floating-grid-curriculum-v1/full/frames" runs/curriculum --cohort curriculum
python -m benchmark.floating_state_atlas_probe "$shared/training-datasets/floating-state-atlas-dusk-v1/frames" runs/pilot --cohort pilot
python -m benchmark.floating_atlas_exposure_exports $runs runs/alternate --additional-views --keep-ordinary
python -m benchmark.floating_state_atlas_exports build $shared runs/state-export --workers 3 --all-heldout
python -m benchmark.floating_state_atlas_exports score $shared runs/state-export --workers 2 --all-heldout
python -m benchmark.floating_state_atlas_exports collect $shared runs/state-export --workers 2 --all-heldout
python -m unittest tests.test_state_face_atlas tests.test_decorative_labels
```

## Floating branch scorecard

Baseline engine revision `58bab0d`, tested in the matching engine tree at `295979b`. The state-aware reader and writer live only on the experiment branch. No method from this experiment landed on the integration branch. All rows have **zero** correct positions gained or lost and **zero** extras added or removed.

| Fresh source-only cohort | Correct / missed / extra | Placement F1 strict / facade | Position + ID F1 strict / facade, baseline → challenger | Position + exact state F1 strict / facade, baseline → challenger |
| --- | ---: | ---: | ---: | ---: |
| Grid curriculum, all 48 held-out views | 2,087 / 5,677 / 6,872 | 24.96% / 25.44% | 15.89% / 16.35% → 15.89% / 16.35% | **13.67% / 14.06% → 15.44% / 15.88%** |
| Decorative pilot, all 4 native views | 48 / 82 / 1,277 | 6.60% / 6.60% | 0% / 0% → 0% / 0% | 0% / 0% → 0% / 0% |
| 69 additional views of 23 layouts, exposure fallback only | 5,377 / 11,715 / 2,139 | 43.70% / 47.29% | 27.11% / 29.84% → 27.05% / 29.78% | Unmeasured |

On the 48 held-out curriculum views, the state reader corrected **148** states and lost **zero**, from 1,143 to 1,291 of 2,087 correct positions. Every changed state was a horizontal log whose ordinary block ID was already correct. At high-right noon, Offset Balcony gained 11 dark oak axis Z and Split Portal gained 39. Split Portal high-right dusk gained 33 more. At low-left noon, Split Portal gained 39 dark oak axis Z and 26 birch axis X. Every gain passed the majority first-hit and 0.50 face-IoU test. The remaining 43 views tied. The state reader received 5,710 eligible positions among 8,959 exports; six pictures exported nothing. The ordinary and challenger each had 1,329 correct IDs. On the four pilot views, 1,305 of 1,325 exported positions provided crops and one view exported nothing. An independent replay of every pack and source-model field checksum passed. [52-view decoded evidence, source hashes and face-support traces](state-exports.json.gz) · [Pooled strict, facade, ID and state scores](export-summary.json)

**Next planned test.** Keep the state-preserving writer and face index as an experimental challenger. Compare a version restricted to refining the axis of an already-correct block ID against the ordinary reader on new multi-species façades with horizontal logs and tempting vertical-grain controls. Separate the exposure fallback from this arm. For the decorative pilot, verify model-sized quads against source-image silhouettes before offering any partial placement. Source-only transfer to other stair materials and orientations is still unmeasured.

Carried forward on the 100 ordinary Front noon integration views: placement 41.16% / 43.33%, position plus ID 36.31% / 38.23%, and 40,763 correct / 100,809 missed / 15,719 extra. This experiment's Front decorative test used native reference quads; it supplies no new end-to-end Front 100 score. [Integration scorecard](../floating-selected-wall-orientation/README.md)
