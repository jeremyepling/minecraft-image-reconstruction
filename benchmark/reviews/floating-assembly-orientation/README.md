# Floating wall orientation and compass registration

The isolated comparison finished on 392 screenshots with two chart inputs per screenshot. Jeremy has no decision to make on this branch. The branch `experiment/floating-relaxed-orientation` records the replay and findings. The ordinary predictor measured at `e5d37d680cb9c940d7b6fc24c2355a839d5e9df3` supplied the baseline. The experiment started from the matching report revision `b2a4fce0769b31c80c9835baa20a9c8513a3cf63`.

**Promotion.** Carry the independent compass hint to the integration comparison. It describes a coordinate frame the assembler already established. On both grid inputs, all 784 paired local position-to-material maps stayed identical. Keep the winding fallback experimental. Its largest source-supported placement recovery comes from two lights on one physical Viaduct. The comparison branch contains benchmark code and results. The integration and default branches belong to the coordinator.

**Challenger changes.** We measured looser direction thresholds, a seam-confirmed axis rescue, the gate bypass, a projected-winding cue, the compass hint, winding plus the hint, and a source-gated fallback combining winding with the hint. Each arm was tested on ordinary grids and on previously frozen independent grids with photographed appearance. The independent grids' scores in this report always have their own matched no-op.

## What the gate decides

The original compass picks a nonempty wall by cell count, confidence and ID. Its horizontalized normal defines local +Z. The best horizontal normal must score at least 0.65. A wall must have a projected tangent with verticality at least 0.75, at least 0.20 ahead of the other tangent. The side axis needs a screen-X component of at least 0.12. An accepted wall can support a join, take part in component selection and contribute cells to the pack. A separate output hint tells the evaluator how the local compass was constructed. The old code omitted that hint whenever the anchor's own grid failed any orientation gate, even if other admitted walls used its compass.

| Arm | Single-image decision |
| --- | --- |
| Ordinary | Preserve the existing compass rules. The no-op verifies the complete oriented chart list, assembly metadata and decoded XYZ/material map against its archived input. |
| Hint only | Preserve every chart and local placement. When the original anchor established the frame and at least one wall was admitted, return that anchor normal paired with local +Z. |
| Lenient | Lower normal alignment to 0.55, verticality to 0.60 and the tangent margin to 0.08. Keep the side-axis gate. |
| Seam | Enumerate perpendicular wall normal and U/V choices on rejected charts. Require a candidate normal cosine of 0.22, verticality of 0.40 and a side-axis screen-X component of 0.05. An already oriented neighbor must supply at least two matching edge units at the ordinary 2.5 px tolerance. Equal support needs a 0.4 px lead in mean error. Each wall is assessed against preexisting neighbors, preventing mutual self-confirmation. |
| Bypass | Remove the orientation confidence, tangent-separation and side-axis gates while retaining the existing wall population, original anchor, nondegenerate homographies and best signed horizontal-normal choice. |
| Winding | Retain the ordinary normal and tangent confidence gates. For a camera-facing normal, derive the side sign from the winding of the two measured tangents. Reject near-degenerate projected tangents below 0.08 absolute normalized determinant. |
| Winding + hint | Apply both isolated decisions. |
| Winding fallback | Apply winding only if the ordinary source compass omitted its hint. Return the independent hint whenever any wall is admitted. This fallback was designed after the noon Viaduct trace. Other lighting views repeat the same physical layouts. |

Winding uses the fact that the outward normal of a visible front face points toward the camera. With image Y increasing downward, the determinant of projected U/V and the orientation of their signed cross product relative to the outward normal have opposite signs. All 116 ordinarily accepted walls on the primary ordinary grid had that sign relationship. Neither rule consumes a camera pose, a source-world block, or a recorded normal. Native first-hit data and camera registration enter during scoring.

## Results

Each cohort report contains all eight arms on both grid inputs, native face and ID counts, saved writer ownership, exact XYZ scores, and two reference-only perfect choices. Each choice selects one actual arm per frame with the answers available and maximizes its named pooled F1. The compressed receipt includes all changed cases, attribution categories, fixture fingerprints and per-cohort review hashes. [23 distinct layouts](new-layouts.md) · [69 paired angles and palettes](additional-views.md) · [Front 100 noon](noon.md) · [Front 100 morning](morning.md) · [Front 100 afternoon](afternoon.md) · [Machine-readable results](results.json.gz)

On the 23 distinct layouts the ordinary compass admitted 116 of 117 eligible wall charts. The single reject belonged to Cloister 2. Giving it a seam-supported orientation on ordinary grids gained 29 registered coordinates, reduced charged extras by 12 and gained one exact ID. All 29 gained coordinates had zero source pixels from the photographed block at the credited position. Switching the exported component lost 54 distinct native wall faces and gained six. On appearance grids, the seam rejected the uncertain chart. The complete bypass selected it alone and sacrificed 86 native matches. [Cloister 2 source and selected grids](labeled/validation-cloister2-cool-low-left.jpg)

The independent hint retained the original component. Ordinary grids then received credit for 78 positions, 41 with the exact material. Of those 78 coordinates, 48 had majority source ownership and at least 0.50 full-face IoU, eight had majority ownership with poorer overlap, and 22 had minority ownership. On appearance grids all 86 newly registered positions had full-face evidence and exact IDs. Both results equal the per-image perfect strict choice across the frozen options.

Three charts failed ordinary orientation on the 69 paired views. The lenient, seam and bypass arms recovered all three and produced the same placement scores. They gained 377 correct positions on ordinary grids or 386 on appearance grids, with respectively one or two additional native wall faces. The hint alone registered 246 ordinary and 253 appearance positions on two Cloisters, every one of them supported by majority native ownership and full-face overlap. Its local packs, selected charts and native coverage stayed identical. [Cloister 3 source and hint-only result](labeled/validation-cloister3-cool-low-left.jpg)

On fixed noon ordinary grids, winding plus the hint gained 700 correct positions and six extras, with 280 additional native wall faces. At midday the source-gated fallback retained 669 of that net correct gain, added 14 extras and gained 241 native faces. At afternoon it gained 689 correct and 64 extras, and recovered 264 native faces. Morning's 56 correct positions on Arcade 099 contributed zero additional native faces. Appearance grids already resolved the main Viaduct wall. Applying winding there unconditionally lost 469 net exact IDs at noon and 433 in afternoon despite gaining native side faces. Gating by the ordinary hint preserved those IDs. The gate also skipped genuine near-axis recoveries on Viaduct 077.

Viaduct 063 explains the placement/material trade. Its noon appearance grid exported 1,532 correct positions and 1,416 correct IDs from the front wall. Four source seam units at mean error 1.31 px attached the oblique side. The geometry-maximizing translation shifted the retained front wall one X block. The scored result was 1,859 correct positions with 892 exact IDs. All 278 lost correct coordinates previously had majority native ownership and full-face overlap. Holding the old front wall in place gives 1,540 correct positions and 1,416 exact IDs on the same combined pack. Afternoon repeated the one-block shift with three seam units at 1.85 px. The fixed-translation values use the old reference alignment and are diagnostic. [Noon source and selected grids](labeled/front-063-viaduct-full-noon.jpg) · [Noon alignment diagnostic](labeled/front-063-viaduct-full-noon.json) · [Afternoon source](labeled/front-063-viaduct-full-afternoon.jpg) · [Afternoon alignment diagnostic](labeled/front-063-viaduct-full-afternoon.json)

## Replay

The two frozen grid runs share screenshots and source handoffs. Horizontal charts are reused from the matching grid's ordinary orientation trace so that admitting another wall cannot generate a different roof grid. The production solver reruns its 2.5 px edge test, component ranking, export visibility filter and Java pack writer. The scorer loads the archived per-frame first-hit reference, applies its fixed anchor yaw and chooses one integer XYZ translation by whole-build geometry. Native wall matches require at least 50% first-hit ownership and 0.50 full-face IoU. Counts include one occurrence per photographed face per image.

Two single-image builds also regenerated the charts from the original screenshot and verified model fields. Applying only the compass-hint change inside the ordinary wall-orientation function reproduced the replay's chart packet, oriented charts, assembly, decoded XYZ/ID map and registered scores. Cloister 2 was the affected case and Twinspire 1 was the ordinary resolved control. Eight focused unit tests passed, including a mirrored near-axis wall and a rejected anchor with an independently oriented neighbor. [Single-image receipts](single-image-proofs.json)

From this checkout, after loading the [shared runtime](../../FLOATING_SHARED_DATASETS.md), the following PowerShell commands reproduce the primary ordinary-grid arm. Set `$source` to the archived `grid-bank/guard-new-layouts/appearance` directory to replay the independent grid, and give it a separate output. Use the original prior report's `appearance` key for its review. The lighting reports use the respective `headroom/independent-morning` and `headroom/independent-afternoon` prior receipts.

```powershell
$runs = 'C:/code/minecraft/minecraft-image-reconstruction/runs'
$prior = "$runs/floating-grid-headroom-round"
$baseline = "$prior/baseline/new-layouts"
$source = $baseline
$output = "$runs/floating-assembly-next-round/orientation/new-layouts/ordinary-grid"
$arms = 'ordinary','lenient','seam','bypass','winding','hint-only','winding-hint','winding-fallback'
& $benchmarkPython -B -m benchmark.floating_relaxed_orientation --baseline $baseline --source $source --out $output --arms $arms --workers 3
& $benchmarkPython -B -m benchmark.floating_orientation_review --grid $output --prior "$prior/headroom/new-layouts/report.json" --prior-arm baseline --arms $arms --workers 3
```

**Next planned test.** Combine the independent hint with the selected assembly challenger. Verify decoded geometry and native ownership alongside registration on these same layouts. For changes to winding, test the relative corner phase before trying to admit additional near-axis charts. A source-only rule should preserve the photographed front-wall placement and exact IDs when adding the side wall.

## Floating branch scorecard

The measured integration predictor `e5d37d6` on the 23 distinct layouts had 37.08% strict and 38.33% facade placement F1, 14.55% strict and 15.18% facade position-plus-ID F1, with 1,491 correct, 3,905 missed and 1,156 extras. The hint-only experiment on those identical ordinary grids scored 39.02% / 40.35% placement and 15.57% / 16.24% position plus ID, with 1,569 correct, 3,827 missed and 1,078 extras. All 78 additional correct positions came from registering an existing pack. No reconstruction behavior was merged by this experiment.
