# One atlas across lighting, and which faces it knows

**Experiment completed.** Keep one canonical Java 26.3 sprite atlas and its face index. Rebuild those assets when a client or resource-pack change alters the sprite pixels, layout, block models or states. Time of day changes the appearance of a photographed face, so it belongs in the matching step. The current atlas can supply the same stone, copper or log pixels in any light. No action is needed from Jeremy.

**Promotion.** Keep `experiment/floating-atlas-exposure-face-audit` experimental. Source-estimated normalization won on known face corners. Applying it throughout the final pass lost 331 net exact IDs on all 84 held-out Front views. A fallback protecting all accepted ordinary substitutions gained 107 net exact IDs on those same views. The branch contains benchmark scripts, empirical gain profiles and replay receipts. The ordinary build on `main` at `d391937` remains the comparator.

**Challenger changes.** Retain the confidence-preserving fallback as an experimental challenger. Retire standalone normalization and the per-time sprite profiles in this trial. **Next planned test.** Test local rather than whole-image illumination on strongly supported faces with repeated stone and tuff textures, and measure the impact on unaffected families before promotion. Separately test oriented logs and stairs on screenshots that actually contain those states.

## Which side the matcher knows

The calibrated index records eligible block IDs for each sprite on each of the six physical faces of a default-state, opaque, untinted full cube. It resolves inherited Java models, X/Y quarter-turn blockstate rotations and full-face UV rectangles. It stores the resulting texture name. It drops UV rotation, handedness, UV lock and state properties. The ordinary last material pass unions the four wall direction lists, tries eight rotations/reflections of each sprite, and skips top and bottom cells. The earlier readers still assign those cells. In refitted wall grids, the native whole-sprite verifier also searches eight transforms of its shortlist across all directions, emits the first legal ID, and falls back to smooth stone when the full face fails verification. The final wall reader already fits a bounded scalar gain from 0.22 to 1.25 per candidate and requires the color-prior and exposure-adjusted rankings to agree. [Catalog builder](../../../engine/catalog.py) · [Model resolver](../../../calibration/models.py) · [Projected reader](../../../engine/floating_atlas_material.py)

The verified 26.3 index covers 448 usable sprites and 384 block IDs. The actual client resolves oak end grain to east/west for an X-axis log, up/down for a Y-axis log, and north/south for a Z-axis log. The frozen index records the Y-axis default. Turning the bark sprite on screen cannot produce end grain or cause the writer to place a horizontal log. Regular sandstone has distinct top, bottom and side sprites. Waxed and unwaxed oxidized copper share art and remain observationally ambiguous. The full-cube resolver rejects oxidized cut copper stairs even when supplied with the complete facing, half, shape and waterlogged state. The sparse structure writer serializes an ID without state properties. A state-and-shape catalog can reuse the canonical art and retain the per-model faces, UVs, transforms and state required by the writer. [Client-checked examples and hashes](state-audit.json)

## Paired photographs

Freeze the first two numbered layouts of each of the 14 Front 100 families before ranking. Twenty layouts from ten train families provide calibration. Eight layouts from Crane, Water Tower, Windmill and Vault provide validation and test. Each layout contributes morning, noon and afternoon photographs. The native first-hit face ID and quad independently verify at least 90% coverage and an eight-pixel shortest edge in each image. For each direction, sample up to ten shared owner coordinates with a fixed shuffle. There are 1,043 identical faces per light, of which 294 are held out. No other photograph supplies pixels to a matching query. This diagnostic supplies exact corners, while the decoded test below uses the detected grids. [All views, hashes and predictions](paired-faces.json.gz) · [Face, split, family and material totals](face-summary.json)

| Exact IDs on the 294 held-out faces per light | Morning | Noon | Afternoon |
| --- | ---: | ---: | ---: |
| Canonical atlas, current matching path | 185 | 214 | 209 |
| Canonical atlas, screenshot-estimated normalization | **219** | **223** | **223** |
| Canonical atlas, known-time global correction learned from paired development crops | 210 | 214 | 214 |
| Empirical noon sprite color profiles for all three photographs | 196 | 206 | 207 |
| One empirical profile per sprite pooled across times | 203 | 200 | 205 |
| Three empirical profiles per sprite, with the correct clock supplied | 210 | 206 | 205 |

The exact-crop incumbent starts with the existing atlas reader's ID. On walls, the ordinary projected agreement pass can revise it. Screenshot normalization uses high-correlation atlas matches to estimate the median red, green and blue corrections across a photograph, capped at 0.80–1.25 per channel. It uses neither the clock nor labeled block IDs. The two known-time tests receive the lighting label at evaluation. The empirical banks apply per-sprite RGB multipliers learned from the same 20 development layouts. Seventeen sprites had support in at least two layouts. All other sprites retain the canonical pixels. These are measured color profiles of existing sprites, not three newly rendered full texture sheets. [Per-sprite profiles](sprite-profiles.json) · [Profile scores](profile-summary.json) · [Individual predictions](profile-faces.json.gz)

Across the three lights, held-out corrected IDs rose from 459 to 483 on 549 wall faces, from 93 to 116 on 192 top faces and from 56 to 66 on 141 bottom faces. An exact-direction diagnostic using the raw pixels recovered 462 wall IDs. Enabling the projected comparator on known horizontal faces alongside exact-direction filtering reached 109 top and 62 bottom IDs. Those horizontal numbers include both changes. This sample contains east, south and west walls. It supplies no north-wall crop. A reference-only chooser among the current, normalized, global known-time and exact-direction predictions could identify 229, 229 and 228 faces across the respective lights.

Corrected versus current exact IDs on the held-out crops include 62 versus 55 on 72 stone-brick faces, 27 versus 22 on 27 tuff-brick faces, 63 versus 64 on 66 polished-tuff faces, and 9 versus 9 on 27 deepslate-tile faces. Cut sandstone improved from 27 to 34 on 60, whereas spruce and dark oak planks tied at 12/21 and 33/39. The sampled photo test does not cover raw sandstone, oxidized copper, oriented logs or stairs. Their catalog behavior above was measured directly on the client.

## Source-only application and readback

In the initial nested diagnostic, replay the 24 held-out photographs on the selected charts. Verify every baseline against its pinned decoded pack and material-change counts before grading the candidate. The source-only arm estimates its channel gains from at most 64 evenly spaced eligible wall crops. It uses the current mask, selected charts and observed image. It then repeats the ordinary agreement step on those corrected colors with the original upstream IDs. All 7,628 eligible cells retained their coordinates. Every output pack was decoded and checked. The geometry-selected translation, assigned/fallback counts and coverage are identical. The experiment changes IDs only. [Per-view decoded readbacks and first-hit audits](decoded-cases.json.gz) · [Pooled scores](decoded-summary.json)

Four views changed the exact-ID count. Water Tower 012 noon gained one face-backed match, Water Tower 026 morning gained two, and Windmill 027 noon gained one. Windmill 027 afternoon gained ten and lost one. Among those ten, only one had majority first-hit pixels from the credited block and full-face IoU of at least 0.50. Five had minority pixels, one had weak face overlap and three had zero pixels from the credited block. The loss also had minority pixels. Treat the export result as five strongly supported gains. A different exposure estimate cannot recover a missing placement or correct a half-size ruler.

The frozen normalization rule was then applied to every held-out Front layout across the three lights, 84 photographs of 28 layouts. The 24 photographs above are a nested subset of these 84. The full cohort had 30,498 eligible wall cells and reversed the sign of the measured effect. Exact IDs fell from 18,343 to 18,012 on the same 25,865 registered positions. The trial gained 135 and lost 466 IDs, with 119 of the gains and 465 of the losses strongly face-backed. Crane 039 afternoon had 459 correctly identified tuff bricks read as stone bricks after applying channel multipliers of 1.157, 1.089 and 1.094. All 459 have majority first-hit and full-face support. This is a material ambiguity even on appropriately fitted cells. [All 84 readbacks](extended-cases.json.gz) · [Pooled scores](extended-summary.json) · [Crane 039, observed tuff-brick faces](labeled/crane-039-afternoon-first-hit-atlas.jpg)

After inspecting Crane, a source-only fallback kept every substitution accepted by the ordinary matcher, then consulted normalization only where the ordinary pass retained its upstream ID. It gained 134 exact IDs and lost 27 on the same 84 views, with 118 gains and 26 losses strongly face-backed. Protecting ordinary changes prevented 435 of the 459 Crane losses. The remaining 24 were still misidentified. Fallback assignments raised exact-ID accuracy on placed coordinates from 70.92% to 71.33%. All arms exported the same 31,511 assigned and 2,944 fallback positions. Those labels reflect original chart provenance. The 84-view fallback score is retrospective because the failure informed its design. [Fallback per-view readbacks](fallback-cases.json.gz) · [Fallback scores](fallback-summary.json)

Freezing this fallback before evaluating the distinct-layout cohort gained another 22 exact IDs and lost two on 23 photographs. Every gain and loss passed the first-hit and full-face test. All 22 gains occurred on Stepped Hall 2, a family absent from Front 100. Twinspire 2 and Sawtooth 2 each lost one accurate label. Five of the eight families in this cohort are absent from Front 100. This shows transfer to one new family and leaves the 24 strongly supported Crane losses unresolved. [Distinct-layout readbacks](distinct-cases.json.gz) · [Distinct-layout scores](distinct-summary.json)

To reproduce from the experiment checkout, use the benchmark Python environment with its pinned OpenCV directory on `PYTHONPATH` and `MCIR_PREPARED_ATLAS_26_3` pointing to the restored Java 26.3 dataset atlas. The runs root contains the archived source grids, coplanar handoffs and pinned packs. The face and profile programs verify source and reference hashes. The physical-side checker verifies the client JAR before resolving its models.

```powershell
$runs = 'C:/code/minecraft/minecraft-image-reconstruction/runs'
$bank = "$runs/floating-grid-headroom-round/grid-bank"
python -m benchmark.floating_atlas_physical_sides runs/face-exposure/state-audit.json
python -m benchmark.floating_atlas_face_exposure $bank runs/face-exposure
python -m benchmark.floating_atlas_time_banks $bank runs/time-banks
python -m benchmark.floating_atlas_exposure_exports $runs runs/decoded
python -m benchmark.floating_atlas_exposure_exports $runs runs/all-heldout --all-heldout
python -m benchmark.floating_atlas_exposure_exports $runs runs/keep-ordinary --all-heldout --keep-ordinary
python -m benchmark.floating_atlas_exposure_exports $runs runs/distinct-keep --distinct-layouts --keep-ordinary
python -m benchmark.floating_atlas_crane_evidence $runs runs/all-heldout runs/labeled/crane-039-afternoon-first-hit-atlas.jpg
```

## Floating branch scorecard

Baseline is `d391937`. The measured 24-view cohort comprises two validation and two test families at three lights, eight layouts per light. Placement counts are correct/missed/extra for both arms. Every geometry change is zero. Typed F1 requires exact block ID and position. No behavior from this experiment landed on the integration branch.

| Cohort | Placement F1 strict / facade | Placement counts | Typed F1 baseline → normalized strict / facade | IDs gained / lost |
| --- | ---: | ---: | ---: | ---: |
| Morning, 8 | 44.57% / 45.34% | 2,057 / 3,459 / 1,658 | 8.36% / 8.51% → 8.41% / 8.55% | 2 / 0 |
| Noon, 8 | 58.17% / 59.32% | 2,349 / 3,167 / 212 | 55.07% / 56.16% → 55.12% / 56.21% | 2 / 0 |
| Afternoon, 8 | 47.20% / 48.11% | 1,952 / 3,564 / 803 | 13.88% / 14.15% → 14.10% / 14.37% | 10 / 1 |
| All 24 | 49.71% / 50.65% | 6,358 / 10,190 / 2,673 | 24.90% / 25.36% → 25.00% / 25.47% | 14 / 1 |

The expanded cohort comprises all seven held-out layouts of each validation and test family, across 84 captures. On these identical exports, all arms have zero correct placements gained or lost and zero extras added or removed.

| Extended cohort | Placement F1 strict / facade | Placement counts | Typed F1 baseline | Typed F1 normalized | Typed F1 fallback | Fallback IDs gained / lost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Morning, 28 | 40.10% / 42.95% | 7,957 / 18,421 / 5,350 | 17.40% / 18.65% | 17.68% / 18.95% | 17.68% / 18.95% | 58 / 2 |
| Noon, 28 | 49.04% / 52.77% | 9,153 / 17,225 / 1,799 | 45.17% / 48.63% | 45.22% / 48.68% | 45.22% / 48.68% | 10 / 0 |
| Afternoon, 28 | 47.88% / 51.61% | 8,755 / 17,623 / 1,441 | 35.32% / 38.08% | 33.16% / 35.75% | 35.54% / 38.32% | 66 / 25 |
| All 84 | 45.54% / 48.95% | 25,865 / 53,269 / 8,590 | 32.30% / 34.73% | 31.71% / 34.10% | 32.49% / 34.93% | 134 / 27 |

The separate 23-layout transfer replay reproduced the integration baseline exactly. Both arms retained 1,633 correct / 3,763 missed / 970 extra positions and 40.83% strict / 42.28% facade placement F1. Typed F1 increased from 24.08% / 25.13% to 24.58% / 25.65%, with 22 exact IDs gained and two lost.

Carried-forward Front 100 noon at the same integration revision has 41.16% / 43.33% placement F1, 36.31% / 38.23% typed F1, and 40,763 / 100,809 / 15,719 positions. The full 100 and decorative noon cohorts were not replayed in this trial. [Integration scorecard](../floating-selected-wall-orientation/README.md)
