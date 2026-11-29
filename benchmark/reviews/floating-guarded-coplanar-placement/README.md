# Guarded same-plane placement

This placement rule follows the existing anchored Appearance Grid assembler. The established anchor stays fixed. The later pass considers isolated visible grids, chooses the anchor chart with the most full-face witnesses, and estimates relative positions from the two unit tangents of each observed grid.

The four independent scale comparisons must agree within 0.75 block of the initial integer offset and the camera rotations must agree within six degrees. When the normal estimates straddle one rounding boundary, the check can choose the closer plane for unrelated grids. The accepted placement needs the same facing and zero normal displacement from the anchor. Occupied cells and explicit sibling splits veto the placement. If the additions together would exceed the original component's block count, the entire offer is skipped. The writer exports only already observed cells and preserves their block IDs.

The broader rule gained 6,172 net correct positions and added 4,450 extras on these same views. Most of the Gatehouse 009 additions were one block off the correct plane. The same-plane check eliminated those failures. The combined size check prevented the Gabled Hall 066 morning candidate from shifting global registration after adding two walls to the smaller incumbent. These are post-hoc restrictions motivated by the frozen full replay.

Gabled Hall 080 afternoon provided the clearest verified addition. All 182 newly placed positions had strong photographic support, with zero additional extras. Across the full suite, 4,702 of 4,718 correct gains passed majority first-hit ownership and at least 0.50 face IoU. The other 16 had minority coverage. None had zero native owner pixels. The two suites that use layouts and angles outside Front 100 were unchanged.

The ordinary predictor records these attempts under `coplanar_placement_checks` in `assembly.json`. The production pass reproduced the guarded replay's decoded coordinates, IDs, selected chart origins and donor decisions on all 392 saved handoffs. Six ordinary screenshot builds with pinned feature fields also reproduced the charts, selected origins, decoded packs and scores. Those cover Gabled Hall 080 noon/afternoon, Gabled Hall 066 morning, Portico 075 noon, and Gatehouse 009 and Sawtooth 072 afternoon. [Saved verification](verification.json.gz) · [Full comparison and outlier audit](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/ec7daf9/benchmark/reviews/floating-independent-depth-full-guard)

Observatory 050 afternoon is the remaining view with a strict placement regression. The ambiguous-depth rule rounded the donor to the anchor plane and added 15 one-layer extras. It is a useful control for testing whether close-range depth estimates can distinguish one-block offsets.

## Floating branch scorecard

Both methods use the same chart packets, source images, visible references and one geometry-chosen registration. The baseline is `main` at `2dfdc52`. Decorated noon was unmeasured.

| Matched cohort | Baseline placement F1 strict / facade | Guarded placement F1 strict / facade | Guarded position + ID F1 strict / facade | Guarded correct / missed / extra |
| --- | ---: | ---: | ---: | ---: |
| Front 100 noon | 39.70% / 41.82% | 41.16% / 43.33% | 34.21% / 36.03% | 40,763 / 100,809 / 15,719 |
| Front 100 morning | 34.59% / 36.34% | 35.29% / 37.07% | 18.66% / 19.61% | 36,304 / 105,268 / 27,867 |
| Front 100 afternoon | 35.98% / 37.87% | 37.62% / 39.58% | 25.23% / 26.55% | 37,766 / 103,806 / 21,437 |
| Distinct layouts, 23 | 38.68% / 40.03% | 38.68% / 40.03% | 19.95% / 20.82% | 1,547 / 3,849 / 1,056 |
| Additional camera and palette views, 69 | 41.64% / 45.08% | 41.64% / 45.08% | 24.62% / 27.08% | 5,124 / 11,968 / 2,392 |
| All 392 | 36.94% / 38.89% | 38.14% / 40.14% | 25.81% / 27.20% | 121,504 / 325,700 / 68,471 |
