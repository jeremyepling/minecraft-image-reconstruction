# Preserving visible wall joins

**Round handoff.** This is the joining lane of the 30-minute Floating assembly round. The five matched cohorts finished. Jeremy has no action on this experiment.

**Promotion.** Keep the source changes on `experiment/floating-relaxed-joining`, measured from `b2a4fce`. Expanded Split-Border remains the default. These are benchmark runners. No runtime change landed on main.

**Challenger changes.** Retain the independent appearance grids with relaxed joins corroborated by opposing export-eligible cell interiors. Retain transported source seams as a separate comparator for future grid replacements. Combining the two reproduced every aligned position and material of the opposing-interiors arm in all 392 views. Combining the unrestricted photo-corroborated rule with transport likewise reproduced the photo arm. Endpoint rollback, ordinary-chart relaxation, the source depth veto and the contradiction-only veto remain experiments.

**Next planned test.** Compare the opposing-interiors rule with a width-aware join that measures cross-seam displacement in each neighboring chart's local block pitch. Freeze the rule before running independent multi-depth facades. The existing transfer and fixed cohorts trade 79 correct positions for 178 fewer extras between two source rules. New capture families can establish which behavior transfers.

[Placement, material, native-stage and paired coordinate results for every arm](paired-results.md) · [Machine-readable counts, per-case changes, join offsets, fixture and private-receipt digests](paired-evidence.json.gz)

## What the photographed seam recovered

![Three aligned source views of Cloister 3 showing the ordinary seam, the dropped component and the repaired folded grid](cloister-seam.png)

On Cloister 3 cool high-right, replacing a 123-cell chart with a 126-cell folded fit broke a nine-edge seam to the adjacent wall. The selected component lost 119 correct positions. Six shared segments survived a source-only transfer into the new coordinate system. They agreed on an integer translation of (0, −9, 18). This restored 122 correct positions with zero additional extras. The export selected 134 native wall faces, compared with seven before transport and 131 in the ordinary build. The guarded appearance version fitted a different chart and retained 114 cells. Five shared segments there agreed on (0, −4, 14) and restored 112 correct positions with zero additional extras.

The transport finds former selected-component joins with at least two distinct photographed unit edges. If the replacement removes the join, it maps the old edge endpoints through both new image homographies. Both charts must measure a unit segment with a neighboring observed cell. Each endpoint must be within 0.19 cells of an integer knot and within both five pixels and 19% of the segment length. At least two distinct segments must vote for the same 3D integer shift, with no tied alternative. It adds a constraint between existing source charts and exports the same grid cells through the normal writer.

Across the 69 paired views, appearance-grid transport gained 209 correct positions with 47 additional extras. Folded-grid transport gained 219 with 47 additional extras. Neither changed final placements on the 23 primary views or the 300 fixed-light views. Rolling back the changed endpoints instead of carrying the seam gained 269 correct with 191 extras on the 69 appearance views, lost five correct with four extras on the 23, and lost 78 correct with 469 extras at noon. Seams that survive replacement do not require the original chart.

## How relaxed joins transferred

The ordinary matcher checks corresponding projected endpoints within 2.5 pixels and 19% of the shorter unit edge length. The sensitivity arm raises the pixel cap to five. We verified the 23 archived wide builds against the input and oriented chart digests, accepted join records and decoded packs. The ordinary no-op reproduced every accepted constraint, selected origin, assigned material and decoded local coordinate on all 392 views.

The corroborated rule preserves the ordinary proposals in their order. A new 5-pixel pair must have two distinct agreeing edges or a sustained local RGB boundary on its proposed segment. A single photographed boundary requires seven of nine cross-seam samples to disagree by at least 25 RGB units and 1.5 times the larger same-side contrast. The opposing-interiors variant additionally requires at least 75% of the measured segments to put one export-eligible adjacent cell on either side. A missing or ambiguous cell abstains. Both measurements use the same source chart grids and reference-free orientation. The guarded appearance packet was frozen before these replays.

| Cohort | Additional correct / extras from opposing interiors vs strict appearance | Additional correct / extras from photo corroboration vs strict appearance |
| --- | ---: | ---: |
| 23 distinct layouts | +13 / −1 | +13 / −1 |
| 69 camera and palette changes on the same layouts | +222 / +47 | +301 / +50 |
| Front 100 noon | +3 / 0 | +3 / 0 |
| Front 100 morning | 0 / 0 | 0 / 0 |
| Front 100 afternoon | +8 / +1 | +8 / +176 |

The extra 175 afternoon errors come from Arcade 029. The seven-edge join on the rejected chart differs by only 4–5 pixels, but that gap amounts to 0.44–0.49 cells across the foreshortened wall. A separate two-edge join on the same image survives the guard. On Sawtooth 3 cool low-left, a 0.37–0.42-cell cross-seam gap also causes abstention. Admitting that edge on the 69-view suite gained 79 correct placements and three extras. A rule that accepts unknown side relationships and rejects explicit contradictions retained both results of the looser photo arm. On ordinary grids, the photo and opposing-interiors arms both earned 27 correct with zero new extras on the 23 distinct layouts, while both added 26 extras on Sawtooth 044 morning. A verified source-depth continuity check on relaxed edges produced identical placement scores to photo corroboration.

The finite per-view reference chooser among the tested appearance options gives 1,560 correct and 1,049 extras on the 23 layouts versus 1,560 and 1,055 for the source-only opposing guard. On the 69 it gives 5,463 correct and 2,442 extras versus 5,322 and 2,439. The chooser maximizes per-view strict placement F1 and keeps the incumbent on ties. It has the same pooled placement as the opposing guard on each fixed light suite. Previously reviewed layouts and repeated views remain labeled as such. No learned chooser was trained.

## Testing only the integer offset

The diagnostic freezes the selected component, the orientation, the observed cells, materials and accepted graph. It verifies that feeding all original offsets through that consumer reproduces its entire decoded pack and assignment set. The reference can substitute an integer shift only when each endpoint chart has a majority offset measured on at least two native face matches. Each match requires the correct signed face normal, a native center hit, projected face IoU of at least 0.50 and majority first-hit pixel ownership. Missing source joins and rejected components are outside this intervention.

Of 19 accepted edge joins in selected, camera-registered ordinary components on the 23 primary views, 18 had sufficient evidence at both ends and two shifts changed. Correct placements stayed level and extras rose by one. On the 69 views, 58 of 75 were eligible and three shifts changed, giving five more correct placements and one fewer extra. Among the 14 newly admitted photo edges in selected components on those views, 13 were eligible and one changed. This cost eight correct and added 12 extras. A physical offset can improve the fit of a pair while reducing globally scored matches to another wall.

On Sawtooth 044 morning the added chart had 28 of 28 native matches voting for one origin. Its receiver had 245 matched cells, with only 73 at the most common origin and 42 at the second. A single reference-certified relative shift was unavailable. The extra 26 selected wall faces and zero correct registered coordinates are consistent with the receiver combining conflicting local offsets.

## Replay

Use the [shared fixture Python environment](../../FLOATING_SHARED_DATASETS.md). Each cohort needs its frozen ordinary or replacement chart packet, the reference-stage receipt from the previous round, and a private output folder. Run these modules from the experiment checkout.

```powershell
$prior = 'C:/code/minecraft/minecraft-image-reconstruction/runs/floating-grid-headroom-round'
$out = 'C:/code/minecraft/minecraft-image-reconstruction/runs/floating-assembly-next-round/joins'
$base = "$prior/baseline/new-layouts"
$app = "$prior/grid-bank/guard-new-layouts/appearance"
$stages = "$prior/headroom/new-layouts"
& $benchmarkPython -m benchmark.floating_corroborated_joins --input $base --stages $stages --historical-wide "$prior/joins/wide-ordinary" --out "$out/new-layouts"
& $benchmarkPython -m benchmark.floating_seam_preservation --baseline $base --alternate $app --stages $stages --stage-arm appearance --out "$out/seams-appearance-new-layouts"
& $benchmarkPython -m benchmark.floating_corroborated_joins --input $app --stages $stages --stage-arm appearance --side-check --preservation "$out/seams-appearance-new-layouts" --out "$out/side-combined-appearance-new-layouts"
& $benchmarkPython -m benchmark.floating_join_offsets --fixtures "$base/fixtures.json" --joined "$out/new-layouts" --out "$out/offset-new-layouts"
```

The paired-report module documents all run-directory names and arm keys. The native counts compare source projections with recorded frontmost face owners at IoU ≥0.50. Geometry and material counts are decoded after a fixed source-derived yaw and one whole-build integer translation. The last column separates charged extras for packs whose orientation cannot be registered. The ordinary grids, guarded appearance and folded grids are different inputs. Each join-only arm compares identical input and oriented chart packets within its stated grid family. Decorated noon and the fixed-104 production trend were not run.

## Floating branch scorecard

The ordinary 23-layout receipts measured main at `e5d37d6`. The source and scorer paths match the `b2a4fce` experiment base. On those same views, strict/facade placement F1 was **37.08% / 38.33%**, position-plus-material F1 **14.55% / 15.18%**, with **1,491 correct / 3,905 missed / 1,156 extra**. The existing guarded appearance grid had **1,547 / 3,849 / 1,056**. With opposing-interiors joins it reached **38.95% / 40.31%** placement and **20.30% / 21.18%** position-plus-material, with **1,560 / 3,836 / 1,055**. The join change gained 13 correct and cut one extra on that same grid. Against ordinary it gained 69 correct and cut 101 extras. Expanded Split-Border remains the integration behavior. The challenger and measurements live on this experiment branch.
