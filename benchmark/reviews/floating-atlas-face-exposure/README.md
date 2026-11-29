# One atlas across lighting, and which faces it knows

**Experiment completed.** Keep one canonical Java 26.3 sprite atlas and its face index. Rebuild those assets when a client or resource-pack change alters the sprite pixels, layout, block models or states. Time of day changes the appearance of a photographed face, so it belongs in the matching step. The current atlas can supply the same stone, copper or log pixels in any light. No action is needed from Jeremy.

**Promotion.** Keep `experiment/floating-atlas-exposure-face-audit` experimental. Source-estimated normalization won on verified crops, but only five of fourteen exact-ID gains in decoded exports had strong support from the credited, photographed block. The branch contains benchmark scripts, empirical gain profiles and replay receipts. The ordinary build on `main` at `d391937` remains the comparator.

**Challenger changes.** Retain bounded, per-image RGB normalization as a material challenger for verified whole-face crops. Retire the per-time sprite color profiles in this trial. **Next planned test.** On the same four held-out families, gate correction on agreement between two independent whole-face rulers and compare strongly face-backed exact IDs, losses and remaining abstentions on the same decoded coordinates. Separately test oriented logs and stairs on screenshots that actually contain those states.

## Which side the matcher knows

The calibrated index records eligible block IDs for each sprite on each of the six physical faces of a default-state, opaque, untinted full cube. It resolves inherited Java models, X/Y quarter-turn blockstate rotations and full-face UV rectangles. It stores the resulting texture name. It drops UV rotation, handedness, UV lock and state properties. The ordinary last material pass unions the four wall direction lists, tries eight rotations/reflections of each sprite, and skips top and bottom cells. The earlier atlas reader still assigns those cells. The final wall reader already fits a bounded scalar gain from 0.22 to 1.25 per candidate and requires the color-prior and exposure-adjusted rankings to agree. [Catalog builder](../../../engine/catalog.py) · [Model resolver](../../../calibration/models.py) · [Projected reader](../../../engine/floating_atlas_material.py)

The verified 26.3 index covers 448 usable sprites and 384 block IDs. The actual client resolves oak end grain to east/west for an X-axis log, up/down for a Y-axis log, and north/south for a Z-axis log. The frozen index records the Y-axis default. Turning the bark sprite on screen cannot produce end grain or cause the writer to place a horizontal log. Regular sandstone has distinct top, bottom and side sprites. Waxed and unwaxed oxidized copper share art and remain observationally ambiguous. The full-cube resolver rejects oxidized cut copper stairs even when supplied with the complete facing, half, shape and waterlogged state. A state-and-shape catalog can reuse the canonical art and retain the per-model faces, UVs, transforms and state required by the writer. [Client-checked examples and hashes](state-audit.json)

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

Replay all 24 held-out photographs on the selected charts. Verify every baseline against its pinned decoded pack and material-change counts before grading the candidate. The source-only arm estimates its channel gains from at most 64 evenly spaced eligible wall crops. It uses the current mask, selected charts and observed image. It then repeats the ordinary agreement step on those corrected colors with the original upstream IDs. All 7,628 eligible cells retained their coordinates. Every output pack was decoded and checked. The geometry-selected translation, assigned/fallback counts and coverage are identical. The experiment changes IDs only. [Per-view decoded readbacks and first-hit audits](decoded-cases.json.gz) · [Pooled scores](decoded-summary.json)

Four views changed the exact-ID count. Water Tower 012 noon gained one face-backed match, Water Tower 026 morning gained two, and Windmill 027 noon gained one. Windmill 027 afternoon gained ten and lost one. Among those ten, only one had majority first-hit pixels from the credited block and full-face IoU of at least 0.50. Five had minority pixels, one had weak face overlap and three had zero pixels from the credited block. The loss also had minority pixels. Treat the export result as five strongly supported gains. A different exposure estimate cannot recover a missing placement or correct a half-size ruler.

To reproduce from the experiment checkout, use the benchmark Python environment with its pinned OpenCV directory on `PYTHONPATH` and `MCIR_PREPARED_ATLAS_26_3` pointing to the restored Java 26.3 dataset atlas. The runs root contains the archived source grids, coplanar handoffs and pinned packs. The face and profile programs verify source and reference hashes. The physical-side checker verifies the client JAR before resolving its models.

```powershell
$runs = 'C:/code/minecraft/minecraft-image-reconstruction/runs'
$bank = "$runs/floating-grid-headroom-round/grid-bank"
python -m benchmark.floating_atlas_physical_sides runs/face-exposure/state-audit.json
python -m benchmark.floating_atlas_face_exposure $bank runs/face-exposure
python -m benchmark.floating_atlas_time_banks $bank runs/time-banks
python -m benchmark.floating_atlas_exposure_exports $runs runs/decoded
```

## Floating branch scorecard

Baseline is `d391937`. The measured 24-view cohort comprises two validation and two test families at three lights, eight layouts per light. Placement counts are correct/missed/extra for both arms. Every geometry change is zero. Typed F1 requires exact block ID and position. No behavior from this experiment landed on the integration branch.

| Cohort | Placement F1 strict / facade | Placement counts | Typed F1 baseline → normalized strict / facade | IDs gained / lost |
| --- | ---: | ---: | ---: | ---: |
| Morning, 8 | 44.57% / 45.34% | 2,057 / 3,459 / 1,658 | 8.36% / 8.51% → 8.41% / 8.55% | 2 / 0 |
| Noon, 8 | 58.17% / 59.32% | 2,349 / 3,167 / 212 | 55.07% / 56.16% → 55.12% / 56.21% | 2 / 0 |
| Afternoon, 8 | 47.20% / 48.11% | 1,952 / 3,564 / 803 | 13.88% / 14.15% → 14.10% / 14.37% | 10 / 1 |
| All 24 | 49.71% / 50.65% | 6,358 / 10,190 / 2,673 | 24.90% / 25.36% → 25.00% / 25.47% | 14 / 1 |

Carried-forward Front 100 noon at the same integration revision has 41.16% / 43.33% placement F1, 36.31% / 38.23% typed F1, and 40,763 / 100,809 / 15,719 positions. The full 100 and decorative noon cohorts were not replayed in this trial. [Integration scorecard](../floating-selected-wall-orientation/README.md)
