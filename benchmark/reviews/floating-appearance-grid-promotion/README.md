# Appearance Grid default promotion

The default single-screenshot predictor now submits the source-only appearance-grid packet to the ordinary assembler. This is panel 04 from the Gabled Hall 080 review. The implementation reuses the tested texture-period and native-anchor generators from `6c2e046`, including the input-footprint checks, coverage thresholds and the repeated-sprite fallback for empty builds. The [frozen experiment at `c8a29f1`](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/c8a29f11b8d660e03f31f40aade1459fff003f4b/benchmark/reviews/floating-independent-grid-bank) records the earlier source-only recipes and complete historical receipts. Expanded Split-Border remains reproducible at `e5d37d6`.

## Recorded comparison

| Matched view set | Expanded Split-Border correct / missed / extra | Appearance Grid correct / missed / extra | Strict / facade placement F1, previous → current |
| --- | ---: | ---: | ---: |
| 23 separate layouts | 1,491 / 3,905 / 1,156 | 1,547 / 3,849 / 1,056 | 37.08% / 38.33% → 38.68% / 40.03% |
| 69 more camera or palette views | 5,093 / 11,999 / 3,081 | 5,100 / 11,992 / 2,392 | 40.32% / 43.26% → 41.49% / 44.91% |
| Front 100 noon | 25,960 / 115,612 / 52,734 | 37,798 / 103,774 / 15,660 | 23.57% / 24.66% → 38.76% / 40.84% |
| Front 100 morning | 27,941 / 113,631 / 69,680 | 34,614 / 106,958 / 27,845 | 23.36% / 24.35% → 33.93% / 35.66% |
| Front 100 afternoon | 29,200 / 112,372 / 64,942 | 35,719 / 105,853 / 21,375 | 24.78% / 25.84% → 35.96% / 37.85% |

The lighting captures repeat the same 100 layouts. The archive includes exact material scores, input fingerprints and per-case outcomes. [Published frozen comparison](https://github.com/jeremyepling/minecraft-image-reconstruction/blob/c8a29f11b8d660e03f31f40aade1459fff003f4b/benchmark/reviews/floating-independent-grid-bank/README.md)

Ten normal predictor runs on the original screenshots with pinned source feature caches reproduced the archived fitted charts, assembly records, decoded coordinates and IDs, and placement and material scores. These cover transfer layouts, all three lighting conditions, both grid generators, and the empty-build fallback.

## What a picked grid tells assembly

`charts.json` describes each wall's source projection, signed camera-facing normal, and grid cells with local `(u,v)` and material IDs. Assembly resolves signed integer axes, then estimates an integer offset between wall grids from corroborated corner edges or same-plane grid agreement. `oriented-charts.json` shows the input grids after the sign decision. `assembly.json` records the accepted joins, the winning group and its chart origins. Java positions are each selected chart's origin plus its signed grid-cell offsets and the cube-corner correction. The writer reads back the actual positions and IDs in the pack.

- **Terrace 060 afternoon.** The selected appearance grid applies cells of about 3.85 times the area of the dominant reference face. It loses all 341 native wall-face matches before assembly. The assembler sees one oriented wall chart and exports its 294 cells. An attachment rule cannot repair this chart's unit size.
- **Cloister 3 cool high-right.** The replacement `mask-0` contains 114 cells that fit photographed wall faces. Its nearest projected boundary misses a previously shared nine-edge corner. Assembly keeps the six-edge join with `mask-4`, but the 119-block group they form loses to the standalone 170-block `mask-1`. This output loses 119 source-backed positions. [Corner-transport comparison](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/7d82973a669ceae00b7d245ef13ce4add5afba0c/benchmark/reviews/floating-relaxed-joining)
- **Gabled Hall 080 morning.** The left chart has 177 native wall-face matches. Its rounded integer placement agrees with the reference offset, but the same-plane projection test disagrees by up to 0.36 blocks, above the 0.13 limit. The verified reference offset adds all 177 positions with zero new extras. The source-only test for this attachment is tracked separately.

## Floating branch scorecard

On the fixed 100 clean noon captures, Expanded Split-Border at `e5d37d6` has 8,633 visible wall faces matched, 23.57% / 24.66% strict and facade placement F1, and 4.67% / 4.89% position-plus-material F1. Appearance Grid has 35,958 visible wall faces matched, 38.76% / 40.84% placement F1, and 32.17% / 33.90% position-plus-material F1. This grid promotion uses the existing relative assembly contract.
