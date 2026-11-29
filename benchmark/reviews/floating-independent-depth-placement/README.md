# Independent depth placement for isolated walls

The two requested tests finished. The combined challenger recovered an isolated wall on Gabled Hall and transferred to three other buildings. Keep the branch experimental pending a replay on the full Floating guards. The integration revision is `2dfdc52`.

![Blue anchor and gold donor cells over the source image](gabled-afternoon.jpg)

## Source measurements

Keep the incumbent anchored assembly. Choose its chart with the largest count of full-face texture witnesses. An eligible independent grid has at least 12 high-coverage, confident, non-fallback matches spanning at least three columns and rows. Decompose the two pixel homographies using the centered camera's assumed vertical field of view. A one-block image tangent supplies the metric scale for camera-space range. Fit orthonormal axes on the anchor, compare the two chart centers and subtract their known local grid coordinates to estimate the donor origin in anchor XYZ. This can estimate a parallel wall at a different depth from a single planar anchor. The estimate inherits the grid pitch, camera intrinsics and orientation errors.

The permissive arm rounds each XYZ offset. The consistency arm also requires all independently scaled tangents to predict positions within 0.75 block of that result and orientations within six degrees. A third arm handles a normal-axis rounding ambiguity. For unrelated parallel surfaces whose independent tangents straddle exactly one integer rounding boundary, choose the shallower absolute separation of those two integers. The combined arm applies consistency and ambiguity handling together. Occupied target coordinates veto the whole chart. Preserve same-parent depth splits, retain the donor's visible export mask and leave all gaps empty in the sparse placement list. The scorer assigns one compass and one translation to the whole package.

The three individual arms and the transfer frame IDs were frozen in `f9ef641` before transfer scoring. A missing method tag in some old-layout charts was handled as ineligible. The combined arm was tested after inspecting transfer scores, so this is a paired replay of frozen choices, not a new blind validation. The 18 frames are selected regression and transfer examples and include previously seen families.

## What changed

| Frame | Incumbent check | Relative XYZ | Combined strict change, correct / extras | Full-face backed gains |
|---|---|---|---:|---:|
| Gabled Hall 080 afternoon | Reciprocal offsets disagree | −42, +10, 0 | +182 / 0 | 182 |
| Portico 075 noon | Same-plane depth separation 0.517 exceeded 0.35 | −32, +2, 0 | +382 / +19 | 382 |
| Crane 081 noon | Reciprocal offsets disagree | +47, +22, 0 | +84 / 0 | 84 |
| Terrace 088 afternoon | Reciprocal offsets disagree | −9, −4, +1 | +19 / 0 | 19 |

Gabled Hall's raw range estimates put the centers 21.39 and 23.49 blocks from the camera along optical Z. After orientation and center correction the wall-normal offset is +0.530, with tangent estimates from +0.396 to +0.667. Simple rounding moved the donor one layer, changing whole-build registration and losing 175 previously correct positions while gaining 228. The source-only ambiguity rule preserved the anchor registration and recovered all 182 donor cells. The donor has 182 exportable cells, so 182 is also the upper bound on new native matches contributed by this particular donor. The native owner check confirmed every one. This ceiling excludes the 36 incumbent extras caused by the mixed-depth anchor. In Terrace 088 all estimates support the separate plane (+0.767 to +0.859).

Cloister 3 had no qualifying incumbent anchor and Terrace 060 had only one oriented chart. Meanwhile, Gabled 080 morning and noon already included the large donor. The permissive transfer arm added 178 extras and zero correct on Portico 033. Gatehouse 051 gained 1,165 correct and lost 741 with 799 added extras; 624 gains had majority native/full-face support. Gabled Hall 066 gained 350 and lost 59 with 411 net extra; none of its 350 gains had any native pixels from the credited block. The consistency gate rejected these three. It accepted all 485 native gains on the other transfer frames with 19 extras and no lost positions. The 19 extras are confined to Portico 075. The permissive transfer arm increased aggregate position F1 further, but its 1,407 net extras and wrong-wall credits make it unsuitable for promotion.

**Next planned test.** Replay the combined challenger unchanged against the entire integration guard, including native support on every changed building and an audit of the 19 Portico extras. Existing evidence covers four changed frames across these selected cohorts.

Run from this worktree with the documented shared Python runtime and OpenCV path:

```powershell
$bank = "C:/code/minecraft/minecraft-image-reconstruction/runs/floating-grid-headroom-round/grid-bank"
$base = "C:/code/minecraft/minecraft-image-reconstruction/runs/floating-appearance-grid-promotion/anchored-replay-integrity"
python -m benchmark.floating_independent_depth_placement $bank $base runs/independent-depth debug
python -m benchmark.floating_independent_depth_placement $bank $base runs/independent-depth transfer
```

[Machine-readable receipts, source/chart/assembly and pack hashes, offsets, native attribution and per-image scores](measurements.json.gz)

## Floating branch scorecard

Placement and position-plus-material F1 use one rigid registration of the decoded pack. Counts are strict correct / missed / extra; the receipt also includes facade and material counts. Main retained `2dfdc52`. No inference change was merged.

| Cohort and arm | Strict F1 | Facade F1 | Strict typed F1 | Facade typed F1 | Strict counts |
|---|---:|---:|---:|---:|---|
| Debug 5, integration | .31237 | .32349 | .21171 | .21925 | 1,232 / 5,227 / 197 |
| Debug 5, permissive or consistency | .31846 | .32910 | .21809 | .22573 | 1,285 / 5,174 / 326 |
| Debug 5, ambiguity or combined | .35043 | .36261 | .24957 | .25824 | 1,414 / 5,045 / 197 |
| Transfer 18, integration | .45375 | .47718 | .40026 | .42098 | 7,685 / 17,777 / 726 |
| Transfer 18, permissive or ambiguity | .48712 | .51038 | .42429 | .44460 | 8,885 / 16,577 / 2,133 |
| Transfer 18, consistency or combined | .47532 | .49948 | .41958 | .44097 | 8,170 / 17,292 / 745 |


