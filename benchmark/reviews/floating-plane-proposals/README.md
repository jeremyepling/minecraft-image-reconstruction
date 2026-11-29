# Separating visible walls before fitting their block grids

**Promotion.** Keep `experiment/floating-plane-proposals` experimental. The gated local DA3 refit gained 577 correct placements and removed 1,286 extras on all 100 noon views. It fired on two Terraces and one Crane. The recovered photographed surfaces warrant retaining this challenger. Three decisions across two families give limited evidence for changing the default. The existing predictor at `c23fd2c` supplied every baseline. This branch adds benchmark code and receipts.

**Challenger changes.** Retain local DA3 inverse-depth plane fitting followed by the ordinary Appearance Grid as a candidate. Keep SAM 2.1 tiny as a separate prompted-mask comparison. The simpler histogram split abstained on Terrace. Supplying masks to the existing grid without refitting generally discarded otherwise useful cells.

**Next planned test.** Preserve an existing component while placing independently verified, refitted siblings with a signed depth and two tangent offsets. Test the fitted-ruler uncertainty on Terrace and independent stepped structures. A sibling addition needs direct support from its photographed blocks.

## Terrace 060 in afternoon light

The photographed receiver spans several parallel walls. On its 468,066 non-sky source-mask pixels, the original single mask achieved 29.1% area-weighted plane IoU. Local affine DA3 fits reached 65.0% and SAM 2.1 reached 59.6%. Each independently resolved two of eight recorded planes of at least 1,000 pixels at IoU 0.50. The local depth boundaries recovered 46.7% of recorded internal boundary pixels within two native pixels. SAM recovered 6.7%. Boundary precision was 33.0% and 29.3%, respectively.

![Terrace 060 afternoon source, reference, local DA3 planes and SAM 2.1 masks](terrace-060-plane-masks.jpg)

The reference column shows first-hit face ownership grouped by facing and world plane. Each proposed region uses the color of its most common recorded plane for display. White lines indicate its actual boundary.

| Terrace step | Correct | Missed | Extra |
|---|---:|---:|---:|
| Current grid | 247 | 3,217 | 47 |
| Split with local DA3 and reuse the existing grid | 158 | 3,306 | 2 |
| Refit the ordinary grid in those DA3 regions | 777 | 2,687 | 5 |
| Refit within prompted SAM regions | 434 | 3,030 | 0 |
| Reference-only exact receiver partition and grid refit | 824 | 2,640 | 0 |

The local refit gained 555 registered positions, each with majority first-hit pixels from the credited block and at least 0.50 projected face IoU. Its 25 lost correct positions had no first-hit pixels from the block credited to the old grid. The selected chart increased from 161 to 731 high-confidence full-face witnesses. The assembler retained one of the three refitted child grids. On Gabled Hall 080 afternoon the same method gained seven photographed placements and lost 20 photographed placements. On Cloister 3 cool high-right both models abstained.

## Source-only masks on the 19-view panel

The panel includes the three named debug views, 12 Front noon views, and four distinct-layout controls. The largest ordinary wall chart had to contain at least 12 cells and cover at least 1,000 non-sky native receiver pixels. The 19 masks cover 3,844,531 pixels. Of these, 3,800,564 belong to a recorded full-cube face. Each algorithm divides only pixels already in the receiver. No pixel outside the receiver or its existing openings enters the proposed footprint.

| Method | Changed receivers | Area-weighted best plane IoU | Large planes matched at IoU ≥0.50 | Internal boundary precision / recall |
|---|---:|---:|---:|---:|
| Original receiver | 0 | 63.43% | 18 / 62 | no internal boundary / 0.00% |
| DA3, common slope and disparity valleys | 3 | 70.91% | 21 / 62 | 48.85% / 9.35% |
| DA3, independent local affine fits | 13 | 64.92% | 21 / 62 | 26.98% / 34.45% |
| SAM 2.1 tiny, point prompts | 12 | 62.83% | 19 / 62 | 23.76% / 10.76% |

DA3 reads the matching cached `DA3MONO-LARGE` inverse-depth field. Local gradient planes seed a deterministic consensus fit. The fitted planes compete over the receiver. The SAM 2.1 tiny adapter uses Meta's official image predictor. Within a 3×3 array of source-mask tiles, it prompts the most interior pixel of each sufficiently wide tile. It retains confident masks with substantial receiver support, resolves overlap, and preserves the residual receiver. GPU inference, prompt decoding, and output serialization took a median of 0.27 seconds per frame after model loading. Checkpoint and source hashes accompany every inference record. [SAM 2.1 upstream](https://github.com/facebookresearch/sam2/tree/2b90b9f5ceec907a1c18123530e92e794ad901a4)

Meta's official SAM 3 checkpoint returned HTTP 401 `GatedRepo`. This machine had no existing Hugging Face authorization. The official PlaneRecTR demo at `3e11535` failed to import Detectron2. Its documented setup requires Python 3.7, PyTorch 1.10, Detectron2 0.6 and the compiled MSDeformAttn CUDA operator. The available Windows GPU runtime used Python 3.13 and PyTorch 2.11. The WSL inventory returned no installed distribution. Neither model produced a score. [SAM 3 access requirements](https://github.com/facebookresearch/sam3) · [PlaneRecTR setup](https://github.com/SJingjia/PlaneRecTR/tree/3e11535ac8a1850e06121d440a8d64d46539c3ad)

## Separating the mask and depth interventions

These diagnostics replace ownership **within the single receiver being tested**. The global reference pose and world origins never enter the grid or joiner. Exact masks group the native first-hit full-cube faces by signed axis and plane coordinate. Original unit cells are assigned to a child by nine projected pixel samples. The exact-mask arm sends these disjoint children through the normal assembler with the old pitch and phase. Distinct sibling charts can therefore fall into separate components.

Two additional arms connect matching-facing sibling charts by an explicit integer normal translation. Both hold the original tangent translations at zero and use the same predicted ruler and downstream assembler. The zero-gap control connects the siblings at the same depth. The exact-depth arm supplies only their measured signed plane difference in blocks. Across 19 views, exact masks alone lost 269 correct placements and removed 160 extras. Zero-gap restored the baseline correct count with one fewer extra. Replacing zero with the true signed gap gained 56 correct placements and removed 56 more extras. On Gabled Hall, zero-gap gave 357 correct and 36 extras versus 393 correct and zero extras with the true gap. On Terrace, zero-gap gave 247 / 47 versus 242 / 52. This is headroom for one depth handoff with fixed tangent registration.

A separate source-only experiment used the anchor grid's unit length and assumed camera focal length to calibrate DA3 disparity. Two spatial halves of the anchor had to reproduce the signed estimates within one block. Applying those signed normal offsets with the old pitch regressed overall. A further arm refitted each child, then attempted an integer 3D join only when the independent grid lifts and DA3 agreed on the signed normal offset. One join passed on the 19 views, on Gabled Hall. It reduced that local-refit pack from 344 correct and 20 extra to 201 correct and 21 extra. On Terrace the two lift estimates differed from DA3 and had up to 2.44 blocks of spread. Neither joined. The pooled counts and individual alternatives are in the [scored receipts](pilot.json.gz).

## Floating branch scorecard

Each row uses the same frozen 19 screenshots. Placement and position-plus-material F1 are strict / facade. Counts are strict correct / missed / extra. Exact masks and measured depth rows are reference-only diagnostics. The benchmark replay decoded every control and verified positions and IDs against its corresponding published baseline pack.

| Method | Placement F1 | Position + material F1 | Correct / missed / extra |
|---|---:|---:|---:|
| Current baseline, `c23fd2c` | 35.99% / 37.68% | 29.39% / 30.78% | 3,986 / 11,874 / 2,307 |
| DA3 common-slope split, old grid | 34.75% / 36.41% | 28.24% / 29.59% | 3,811 / 12,049 / 2,263 |
| DA3 local split, old grid | 30.00% / 31.50% | 24.01% / 25.22% | 3,152 / 12,708 / 2,001 |
| SAM 2.1 split, old grid | 34.69% / 36.38% | 27.96% / 29.33% | 3,737 / 12,123 / 1,948 |
| DA3 local split, refit each grid | 36.32% / 38.06% | 32.16% / 33.71% | 3,965 / 11,895 / 2,010 |
| SAM 2.1 split, refit each grid | 36.45% / 38.21% | 31.98% / 33.53% | 3,956 / 11,904 / 1,892 |
| Source-only refit selection | 39.89% / 41.73% | 35.54% / 37.19% | 4,516 / 11,344 / 2,265 |
| Exact masks, old grid | 34.22% / 35.87% | 28.51% / 29.89% | 3,717 / 12,143 / 2,147 |
| Exact masks, connect at zero gap | 35.99% / 37.69% | 29.39% / 30.78% | 3,986 / 11,874 / 2,306 |
| Exact masks, connect at measured signed gap | 36.49% / 38.22% | 29.72% / 31.13% | 4,042 / 11,818 / 2,250 |

The source-only selector requires a successfully refitted child in the selected component, retains previously selected neighboring charts, and requires at least 12 and 15% more verified full-face witnesses than the old receiver. It chose DA3 on Terrace and kept the original pack on the other 18. On the 16 transfer controls, the baseline and selector both had 3,300 correct, 7,899 missed and 2,136 extras. Unconditionally using DA3 local refits on those controls lost 538 correct and removed 239 extras. Unconditional SAM refits lost 195 correct and removed 368 extras. [Pilot scores by split](pilot-summary.json)

The follow-up applied the frozen local-DA3 witness rule across **all 100 clean noon views**, which include the 12 noon panel views. The other lighting and layout conditions are separate cohorts. Every noon baseline was independently decoded and matched its published pack.

| Full noon cohort | Placement F1 | Position + material F1 | Correct / missed / extra |
|---|---:|---:|---:|
| Current baseline | 41.16% / 43.33% | 36.31% / 38.23% | 40,763 / 100,809 / 15,719 |
| Unconditional local DA3 partition and independent grid refit | 33.85% / 35.74% | 29.81% / 31.49% | 31,711 / 109,861 / 14,105 |
| Source-only local DA3 witness gate | 41.90% / 44.11% | 37.70% / 39.70% | 41,340 / 100,232 / 14,433 |

The rule kept the original pack on 97 views. On the other three, every newly correct block had majority first-hit support and at least 0.50 face IoU. The three cases gained 1,647 such photographed placements while losing eight with equivalent support. Position scores also credit overlaps with geometry photographed elsewhere.

| Accepted noon view | Correct gained / lost | Extras added / removed | Photographed majority + full-face matches gained / lost |
|---|---:|---:|---:|
| Terrace 018 | 831 / 107 | 44 / 0 | 831 / 0 |
| Crane 053 | 27 / 102 | 0 / 102 | 27 / 8 |
| Terrace 060 | 789 / 861 | 5 / 1,233 | 789 / 0 |

Terrace 018 is a different structure within the same family as the debug case. Noon Terrace 060 shares the debug structure. On Crane 053, the independent family, the method lost 75 scored positions and removed 102 extras. These outcomes support retaining the proposal for further evaluation. [Per-view source choices and decoded score receipts](noon.json.gz) · [Noon totals](noon-summary.json) · [Replay instructions](REPLAY.md)

The integration score carried forward from the 392-view release remains 38.14% / 40.14% placement F1 and 28.41% / 29.94% position-plus-material F1, with 121,504 correct, 325,700 missed and 68,471 extra. No behavior from this branch landed on main. The fixed-104 exterior suite and decorative cohort were not measured in this round. [Integration report](../floating-projected-atlas-materials/README.md)
