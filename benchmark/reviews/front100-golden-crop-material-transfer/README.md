# Material recognition with a reference ruler and source-only rulers

**Status.** Source-only material rereads were tested on frozen baseline and challenger exports. No change to the ordinary predictor was published. Keep the alternate-ruler material readout experimental alongside the harmonic challenger.

## What the 12 noon views establish

The exact-ruler replay replaced one selected wall homography per view with reference scale, phase and perspective. Occupancy and IDs were sampled again from the screenshot, and assembly ran again. On the same 1,721 occupied evaluator coordinates shared by ordinary and exact-ruler exports, ordinary assigned 188 correct IDs and the reference arm assigned 1,049, fixing 900 and losing 39. Against harmonic on 1,651 common coordinates, the reference arm had 1,045 correct IDs versus 475, fixing 879 and losing 309. Each pack kept its own pre-existing geometry-selected registration. These comparisons include correctly aligned coordinates whose photographed source may depict a different physical block.

Before assembly, 482 identical native first-hit faces had a matched crop from both reference and identity rulers, with IoU at least 0.5 and at least half the crop pixels belonging to that face. A single crop per face was chosen by greatest IoU, independently of its predicted material. On those same faces the same full-sprite matcher read 48 exact IDs with the source homography and 400 with the reference homography. Fallbacks fell from 431 to 76. These paired faces occurred on five charts. Crane 081 and Gabled Hall 066 supplied 335 and 101. Across all 12, 555 unique native faces met the overlap gate for the identity ruler and 3,035 for the reference ruler. With only a native center match, 2,511 faces were common and exact IDs rose from 52 to 1,565.

![Crane 081 source and reference quadrilaterals with the rectified atlas inputs](crane-081-paired-native-atlas-crops.png)

The actual identity resampler also replaces the ordinary material policy. It assigned only 42 exact IDs in the exported packs, versus 303 ordinary, despite almost identical placement. The reference-ruler packs assigned 1,561. The paired native-face comparison isolates crop quality with the resampler and matcher held fixed.

## Image-only material rereads

Export ownership, original integer coordinates, orientation and geometry-selected translation stay frozen. Crop selection reads the RGB, its ordinary source masks and the previous harmonic candidate's source-only homographies and atlas-scout scores. Its gates use source evidence alone. Verified source grid candidates must score at least 0.30 with at least eight verified samples and 0.35 spatial span. Up to three candidates compete with the owning grid. A donor surrounds the native receiver center, covers at least 70% of the receiver quadrilateral, has minimum edge length 3.5 pixels, and passes center plus 78% coverage on a 7×7 native mask sample. The full-sprite verifier must pass its existing whole-face and half-face tests and return correlation at least 0.75. Conflicting IDs need a margin of 0.08. Otherwise the receiver keeps its original ID. The proof reads the actual rewritten Java 26.3 template packs.

The original ordinary pilot labeled 16,610 positions as assigned, including low-confidence IDs. A fallback-only swap with the other saved source grid accepted zero labels in either receiver. Applying the atlas verifier solely to the receiver's own geometry produced zero exact-ID gains in either pilot arm. On all 100 noon frames the own-ruler control fixed one ID in each receiver.

### 100 noon views

| Export | Views | Placement F1, strict / facade | Exact ID F1, strict / facade | Correct / missed / extra positions | Exact IDs |
|---|---:|---:|---:|---:|---:|
| Ordinary baseline | 100 | 23.57% / 24.66% | 4.67% / 4.89% | 25,960 / 115,612 / 52,734 | 5,144 |
| Ordinary + source rulers | 100 | 23.57% / 24.66% | 5.18% / 5.42% | 25,960 / 115,612 / 52,734 | 5,702 |
| Harmonic challenger | 100 | 27.12% / 28.60% | 6.88% / 7.26% | 25,778 / 115,794 / 22,727 | 6,538 |
| Harmonic + source rulers | 100 | 27.12% / 28.60% | 6.95% / 7.33% | 25,778 / 115,794 / 22,727 | 6,603 |

Ordinary fixed 560 IDs and lost 2. Among the fixes, 9 donor crops had majority ownership and at least 0.5 IoU with the credited block's face. Another 546 had zero pixels from the credited block. Harmonic fixed 65 IDs and lost 0. Among the fixes, 64 donor crops had majority ownership and at least 0.5 IoU with the credited block's face. Another 1 had zero pixels from the credited block.

### 14 priority morning views

| Export | Views | Placement F1, strict / facade | Exact ID F1, strict / facade | Correct / missed / extra positions | Exact IDs |
|---|---:|---:|---:|---:|---:|
| Ordinary baseline | 14 | 27.44% / 28.30% | 8.08% / 8.34% | 3,897 / 10,324 / 10,289 | 1,147 |
| Ordinary + source rulers | 14 | 27.44% / 28.30% | 8.32% / 8.59% | 3,897 / 10,324 / 10,289 | 1,182 |
| Harmonic challenger | 14 | 34.16% / 35.52% | 11.21% / 11.66% | 3,901 / 10,320 / 4,715 | 1,280 |
| Harmonic + source rulers | 14 | 34.16% / 35.52% | 11.24% / 11.70% | 3,901 / 10,320 / 4,715 | 1,284 |

Ordinary fixed 35 IDs and lost 0. Among the fixes, 1 donor crop had majority ownership and at least 0.5 IoU with the credited block's face. Another 34 had zero pixels from the credited block. Harmonic fixed 4 IDs and lost 0. Among the fixes, 4 donor crops had majority ownership and at least 0.5 IoU with the credited block's face. Every donor included pixels from the credited block.

### 14 priority afternoon views

| Export | Views | Placement F1, strict / facade | Exact ID F1, strict / facade | Correct / missed / extra positions | Exact IDs |
|---|---:|---:|---:|---:|---:|
| Ordinary baseline | 14 | 18.92% / 19.46% | 1.73% / 1.77% | 2,912 / 11,309 / 13,649 | 266 |
| Ordinary + source rulers | 14 | 18.92% / 19.46% | 2.55% / 2.62% | 2,912 / 11,309 / 13,649 | 393 |
| Harmonic challenger | 14 | 27.27% / 28.47% | 6.71% / 7.00% | 2,811 / 11,410 / 3,587 | 692 |
| Harmonic + source rulers | 14 | 27.27% / 28.47% | 6.75% / 7.04% | 2,811 / 11,410 / 3,587 | 696 |

Ordinary fixed 127 IDs and lost 0. Among the fixes, 1 donor crop had majority ownership and at least 0.5 IoU with the credited block's face. Another 126 had zero pixels from the credited block. Harmonic fixed 4 IDs and lost 0. Among the fixes, 0 donor crops had majority ownership and at least 0.5 IoU with the credited block's face. Another 4 had zero pixels from the credited block.

### 53 matched morning views

| Export | Views | Placement F1, strict / facade | Exact ID F1, strict / facade | Correct / missed / extra positions | Exact IDs |
|---|---:|---:|---:|---:|---:|
| Ordinary baseline | 53 | 22.81% / 23.72% | 4.07% / 4.24% | 14,520 / 58,544 / 39,742 | 2,594 |
| Ordinary + source rulers | 53 | 22.81% / 23.72% | 4.63% / 4.82% | 14,520 / 58,544 / 39,742 | 2,950 |
| Harmonic challenger | 53 | 26.97% / 28.29% | 5.68% / 5.96% | 14,224 / 58,840 / 18,180 | 2,995 |
| Harmonic + source rulers | 53 | 26.97% / 28.29% | 5.71% / 5.99% | 14,224 / 58,840 / 18,180 | 3,012 |

Ordinary fixed 358 IDs and lost 2. Among the fixes, 6 donor crops had majority ownership and at least 0.5 IoU with the credited block's face. Another 350 had zero pixels from the credited block. Harmonic fixed 17 IDs and lost 0. Among the fixes, 12 donor crops had majority ownership and at least 0.5 IoU with the credited block's face. Another 5 had zero pixels from the credited block.

### 53 matched afternoon views

| Export | Views | Placement F1, strict / facade | Exact ID F1, strict / facade | Correct / missed / extra positions | Exact IDs |
|---|---:|---:|---:|---:|---:|
| Ordinary baseline | 53 | 25.77% / 26.82% | 4.60% / 4.79% | 16,030 / 57,034 / 35,336 | 2,862 |
| Ordinary + source rulers | 53 | 25.77% / 26.82% | 5.08% / 5.29% | 16,030 / 57,034 / 35,336 | 3,160 |
| Harmonic challenger | 53 | 30.97% / 32.53% | 7.43% / 7.81% | 15,868 / 57,196 / 13,541 | 3,806 |
| Harmonic + source rulers | 53 | 30.97% / 32.53% | 7.46% / 7.84% | 15,868 / 57,196 / 13,541 | 3,823 |

Ordinary fixed 298 IDs and lost 0. Among the fixes, 5 donor crops had majority ownership and at least 0.5 IoU with the credited block's face. Another 291 had zero pixels from the credited block. Harmonic fixed 17 IDs and lost 0. Among the fixes, 13 donor crops had majority ownership and at least 0.5 IoU with the credited block's face. Another 4 had zero pixels from the credited block.

The 53 buildings had completed in both lighting conditions when this native audit was frozen. The set includes the 14 priority buildings. The 17 harmonic fixes in each condition occurred on training buildings. The validation and test buildings in this subset tied the original harmonic exact-ID count.

### Completed 100 paired lighting views

| Lighting and receiver | Placement F1, strict / facade | Correct / missed / extra positions | Exact ID F1 before → after, strict / facade | Exact IDs before → after | Fixed / lost | Full-face / zero-pixel donors among fixes |
|---|---:|---:|---:|---:|---:|---:|
| Morning ordinary | 23.36% / 24.35% | 27,941 / 113,631 / 69,680 | 4.54% / 4.74% → 4.90% / 5.11% | 5,432 → 5,861 | 432 / 3 | 10 / 418 |
| Morning harmonic | 27.37% / 28.77% | 27,579 / 113,993 / 32,349 | 5.97% / 6.28% → 5.99% / 6.30% | 6,013 → 6,031 | 18 / 0 | 13 / 5 |
| Afternoon ordinary | 24.78% / 25.84% | 29,200 / 112,372 / 64,942 | 4.82% / 5.03% → 4.98% / 5.20% | 5,680 → 5,867 | 333 / 146 | 6 / 323 |
| Afternoon harmonic | 28.52% / 30.00% | 28,336 / 113,236 / 28,793 | 6.40% / 6.73% → 6.41% / 6.75% | 6,356 → 6,373 | 17 / 0 | 13 / 4 |

The full set added one held-out harmonic fix on morning Vault 098. Both the donor and receiver overlapped the credited face with majority pixel ownership and at least 0.5 IoU. Re-reading the receiver's own ruler recovered the same ID. The alternate source rulers added zero further held-out fixes beyond that control. All 17 afternoon harmonic fixes occurred on training layouts.

On afternoon Portico 075, the ordinary receiver lost 146 exact IDs. Its original stone bricks matched the dominant visible material in all 146 donor crops. The alternate ruler read pale oak planks. Of those 146 donor quadrilaterals, 136 contained zero pixels of the credited physical block and the other ten had minority ownership. Keep the ordinary readout unchanged. The [100-pair pooled and split receipts](material-native-100-paired.json) and [per-frame pack and owner evidence](per-frame.json.gz) include both conditions.

## Local crop search

The separate trial tries eight phase shifts of 1/8 block near the owning grid and centered 0.9× and 1.1× scales. A crop needs at least eight pixels on its shortest edge. Two probes must verify the same ID at correlation ≥0.75, the best must reach 0.82, and the margin over a conflicting candidate must reach 0.08. Only cells without a confident source-rulers decision are searched.

Noon covered 100 views. Searching 38,171 cells accepted 47 local donors, fixing 17 and losing 0 further exact IDs. Strict/facade ID F1 reached 6.97%/7.35%. Morning covered 14 views. Searching 4,317 cells accepted 20 local donors, fixing 6 and losing 0 further exact IDs. Strict/facade ID F1 reached 11.30%/11.76%. Afternoon covered 14 views. Searching 5,337 cells accepted 13 local donors, fixing 0 and losing 0 further exact IDs. Strict/facade ID F1 reached 6.75%/7.04%.

The local search added 17 noon fixes beyond the source-ruler arm. Four were full-face matches to the credited physical block and 12 had zero pixels belonging to it. All 17 matched the photographed material. The six morning fixes on Portico 089 were all full-face matches to the credited blocks. The local search added one validation ID at noon and no test IDs in the measured cohorts. Keep it as a separate ablation.

## Reproduce

Use the source predictor at `e5d37d6`, the golden and identity ruler packs from `94bc033`, and the harmonic repeated-mask + compass and area-ownership packs in the previous round's `949481e` report. All ordinary and harmonic inputs were acquired from the same source frame and checked by hash. Native labels enter evaluation after source prediction. The reference intervention modifies one selected wall chart per frame. Every receiver position and ID can be tied to its decoded writer cell.

```powershell
$r = 'C:/code/minecraft/minecraft-image-reconstruction/runs'
$b = "$r/front100-expanded-split-border-20261128"
$g = "$r/front100-grid-skew-round"
$h = "$g/extras-harmonics/repeated100"
$o = "$r/front100-lighting-material-round/material"
$env:PYTHONPATH = 'C:/code/minecraft/workspace/artifacts/reconstruction-fixtures/runtime/opencv-4.12.0.88'
$env:MCIR_PREPARED_ATLAS_26_3 = 'C:/code/minecraft/workspace/artifacts/reconstruction-fixtures/floating-front-100-v1-java26.3/atlas'
$py = "$env:USERPROFILE/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe"
& $py -B -m benchmark.front100_material_transfer --base $b --harmonic "$h/assembly/compass-area-owner" --skew "$g/skew" --out "$o/noon" --workers 4
& $py -B -m benchmark.front100_material_reread --base $b --harmonic "$h/assembly/compass-area-owner" --proposals "$h/predictions" --out "$o/reread-noon" --workers 4
& $py -B -m benchmark.front100_material_donor_audit --base $b --harmonic "$h/assembly/compass-area-owner" --proposals "$h/predictions" --reread "$o/reread-noon" --out "$o/audit-noon" --workers 4
& $py -B -m benchmark.front100_material_local_search --base $b --harmonic "$h/assembly/compass-area-owner" --proposals "$h/predictions" --out "$o/local-noon" --workers 4
```

For other lighting conditions, use `<round>/<lighting>-baseline`, `<round>/grid/<lighting>/repeated100`, a private output and a repeated `--case` argument per frame from the matched cohort. The [pooled receipts](summary.json) identify those frame IDs, split-specific scores, assigned/fallback totals and native-owner counters. The [per-frame receipts](per-frame.json.gz) include pack, photo, atlas and label digests and native audit categories. The decorative cohort was unmeasured.

**Next planned test.** Check native crop support and orientation on held-out receivers whose visible blocks never acquire a trustworthy candidate ruler. Supply successful source face reads to the correct receiver before widening material overrides.

**Floating branch scorecard**

The integration predictor remains `main` at `e5d37d6`. On 100 noon views its placement F1 is 23.57% strict and 24.66% facade. Exact-ID F1 is 4.67% and 4.89%. See the 100-view table for verified counts and the geometry-fixed trials. The combined harmonic source-ruler material trial retains the harmonic geometry, fixes 65 IDs and loses zero. Sixty-four of its fixes match a fully overlapping photographed owner. It improved no held-out noon IDs. No experimental material behavior landed on `main`.
