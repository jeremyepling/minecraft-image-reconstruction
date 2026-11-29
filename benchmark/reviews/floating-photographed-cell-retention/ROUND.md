# Thirty-minute Floating grid and atlas round

**Round ended at the 30-minute limit. Jeremy has no action.**

Promotion did not change the predictor. Current integration is `58bab0d`, with the Appearance Grid reconstruction behavior from `d391937`. Retain the curriculum reader with neighbor retention and the state-aware log matcher as separate challengers pending transfer checks. A combined grid-and-state matcher was unmeasured.

## Comparisons

- [Grid factorial and labeled source views](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/b0e371e47a4eb9d9dd1c8324f38310a7063f8e99/benchmark/reviews/floating-current-grid-factorial). On 23 current-baseline layouts, exact membership removes 965 extras and recovers 13 correct blocks net. Correcting all three grid geometry inputs and membership recovers 1,062 correct and removes 931 extras. Fully measured charts in existing source masks reach 87.38% strict F1. These are reference-only controls.
- [Neighbor retention, stricter footprints and consensus](README.md). The source-only combined challenger gains 21 correct and adds three extras across 56 transfer views, after the raw reader lost 110 and added 150. The original-reader and equal-budget training controls, held-out lighting and 100-noon comparisons are available separately. A per-cell overlap requirement loses worthwhile lighting-view repairs.
- [Visible-cell pruning and source gates](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/33cb8d4f0ee8c41c5defdad7f09229bd3b6a589a/benchmark/reviews/floating-visible-cell-membership). Learned pruning drops extras from 1,391 to 16 but loses 1,369 correct blocks on 56 transfer views. Protecting strong atlas evidence and adding conservative adoption checks failed to establish a transfer gain.
- [Wider-context grid reader and unseeded mask tests](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/ebae3cfe0d19f1914872fddfced23165313bf189/benchmark/reviews/floating-wide-grid-reader). The best guarded rectified verifier gains 108 correct on 42 lighting views, all from two views of Windmill 041. On five-family transfer it loses 56 correct and adds three extras. The three evaluation-selected chartless masks yield zero verified cells across the tested source methods.
- [Physical face atlas, verified decorative captures and source-only state export](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/60a38d75ca8b05271add96b00d0cf6b05cf0d00e/benchmark/reviews/floating-state-aware-atlas). On 48 held-out curriculum views it adds 148 correct photographed log states while keeping placements and IDs fixed. The independent larger check of the older exposure fallback loses seven net IDs on 69 additional views. Four new decorative frames verify labels and light variation and expose undersized grids before state matching.

All 549 integration tests passed. A read-only verification re-pooled the factorial, retention and membership scores from their case receipts and verified the 56-view baseline rows match exactly. The 100 noon comparison is separate from both 56 transfer and 42 held-out lighting views.

## Next planned test

Offer an independent physical-scale grid on source wall masks that no current counter can measure in either direction. Freeze a development batch and score on separate building families. Use the guarded Appearance Grid as the comparator. Count photographed cells offered, selected, serialized and ultimately registered, and check for retained neighboring walls. Evaluate state-aware log assignments in parallel on player-like independent layouts and measure additional decorative states only where source geometry supports their faces.

## Floating branch scorecard

Matched 56 transfer photos from five construction families. Carried-forward Appearance Grid behavior at `d391937`.

| Role | Placement F1 strict / facade | Position + material F1 strict / facade | Correct / missed / extras |
| --- | ---: | ---: | ---: |
| Baseline · Appearance Grid | 47.01% / 50.86% | 30.56% / 33.28% | 4,674 / 9,146 / 1,391 |
| Challenger · Curriculum reader with neighbors preserved | 47.16% / 51.02% | 30.75% / 33.49% | 4,695 / 9,125 / 1,394 |
| Experiment · Wider verifier with neighbors preserved | 46.57% / 50.39% | 29.96% / 32.64% | 4,618 / 9,202 / 1,394 |
