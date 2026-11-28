# Local wall ordering and the Crane chart collapse

**Decision for the next round** — Keep Expanded Split-Border with Depth Anything V2 on main. Retire the DA3 local-sign substitution on this pilot. The proposed assembly sign has no active input. In the ordinary pre-grid wall separator both model signs already match the only certified pair. Keep this branch experimental. Test source support for a replacement grid before discarding an expanded chart.

## Where the order can affect the build

The assembler takes the selected chart packet, surface planes, RGB and an empty split-membership map. Its ordinary call omits the optional relative-depth field. Shared-edge joins skip parallel charts. Coplanar joins have a zero normal offset. Across 12 frozen builds there were two joins, one coplanar and one between different axes. Crane 081, Windmill 055 and Vault 070 each had no joins. A signed depth correction cannot move one of these parallel charts through the existing join interface. [Assembly call](../../floating_selective_replay.py) · [Join solver](../../relative_face_assembly.py)

The active intervention was the signed local step returned by the pre-grid wall separator's edge vote. That step corroborates the broad V2 residual before a proposed cut can win. All arms retain the original normalized V2 inverse-depth magnitude and joint image-edge confidence. They rerun actual broad-residual corroboration, fallback plane fits, cut selection, grid generation, assembly, Java export and scoring. Earlier V2 foreground evidence, normals, color refinement, input-mask depth patches and proposed cuts are hash-checked. Grid hypotheses can change downstream when a signed vote changes the winning cut. [Intervention](../../front100_perfect_wall_order.py) · [Ordinary consumer](../../../engine/surface_wall_split.py)

The no-op first freezes each valid source vote on a vertical wall, its source sites and its DA3 prediction. The four sites are five and ten mask-grid pixels on either side of the actual interface normal. Both models use the same slope-corrected local difference. On each frozen offer the offline grader projects the four sites to native pixel centers. The near/far target requires first hits on distinct same-facing world planes, the same surface identity on each side's inner and outer sample, and at least half a block of camera-Z separation at the inner samples. At least four sites and 70% of the source support must agree on one ordered pair of surface IDs and direction. Unsupported oracle offers retain V2. The DA3 source arm sees no reference gate. Positive sign means that the side marked true by the proposed cut is nearer the camera. [Frozen proposals and first-hit summaries](sign-summary.json)

On 12/12 pilot frames, the separator examined 305 input masks and made 916 cut-score calls. Six eligible V2 local votes survived the source checks. Vault 014, Water Tower 040 and Vault 070 contributed one, two and three respectively. The two Water Tower votes refer to one south-facing pair (surface IDs 2 and 1, world Z planes 1 and 0). On the first cut 90 of 92 sites agreed, on the second 82 of 84. For example, native pixels (341,279) and (323,275) hit cells (15362,150,0) and (15361,150,-1) at camera depths 8.350 and 9.207 blocks. V2 and DA3 get both votes right. DA3 flips one Vault 070 vote with zero certified parallel-wall sites. All 36 no-op, DA3 and exact outputs reproduce the ordinary aligned block positions and IDs.

Reversing the two certified signs deliberately changes Water Tower 040. A rectangle fallback replaces the rectangle-edge cut. The selected export shrinks from 568 to 54 cells. Eight correct cells are lost, four extras are added, and 510 extras are removed. Strict placement rises from 15.60% to 61.43% despite the physically wrong sign. This confirms the signed hook reaches the final build and demonstrates how an oversized downstream grid changes the score. The other eleven outputs are unchanged.

## Crane 081

The full-field DA3 regression lost 760 previously correct positions and gained eight, a net loss of 752. No eligible sign-bearing cut exists on this frame. The parent mask's intersection-over-union between V2 and full DA3 is 98.39%. V2 expands its 19-cell seed into 1,186 cells and passes that grid to assembly. DA3 expands its seven-cell seed into 1,169 cells. The large grid exists before contraction. The replacement rule then drops it for a 24-cell grid, so it is absent when the two disconnected components compete. The surviving 145-cell chart wins.

On V2 mask-0, none of the 43 source tile proposals clears the matching rule. On DA3 mask-0, two of 44 clear it. The winning proposal matches bone block with correlation 0.8785, edge score 1.0, zero verified neighbor matches and total score 0.9535. The current rule accepts an edge score of at least 0.62 as an alternative to a verified neighbor. It ranks accepted proposals against each other and contracts when the replacement has at most one quarter as many cells as the grown chart. The grid pitch at its median cell center changes from 14.10 × 13.79 to 82.22 × 85.05 native pixels. The winning quad spans 5.88 × 5.71 cells of the grown grid. At native first hits it contains 102 face IDs from quartz bricks, polished diorite and deepslate tiles. Its largest face accounts for 3.21% of first-hit pixels. [Source proposal and reference measurements](crane-source-measurements.json) · [Source matcher](../../floating_face_proposals.py)

| Crane 081 diagnostic | Strict / facade placement | Strict / facade position + ID | Strict correct / missed / extra |
| --- | ---: | ---: | ---: |
| V2 ordinary and V2 mask-0 bypass | 54.33% / 60.59% | 9.53% / 10.62% | 884 / 1,199 / 287 |
| Full DA3 ordinary | 11.85% / 13.95% | 1.17% / 1.37% | 132 / 1,951 / 13 |
| Full DA3 bypass only mask-0 contraction | 54.24% / 60.49% | 10.21% / 11.39% | 882 / 1,201 / 287 |

The matched bypass restores 758 correct positions and loses eight against full DA3, for a net gain of 750. It adds 283 extras and removes nine. Against V2 it loses six correct positions and restores four, with seven extras added and seven removed. This is a retrospective single-image diagnostic. A candidate source-only guard could require supporting neighbor matches when the proposed pitch increases severalfold in both axes. Its effect on other buildings needs an independent replay. [Chart tracing and bypass](../../front100_crane_chart_trace.py)

## Replay

Run these commands from experiment/front100-perfect-wall-order in a fresh private output directory. The local pilot includes the DA3 field receipts and verified V2 archive. The source-grid overlay and enlarged first-hit crop are private outputs under crane-trace-v2/overlays. The trace retains both complete chart payloads and all offered source tiles.

```powershell
$main = 'C:/code/minecraft/minecraft-image-reconstruction'
$pilot = "$main/runs/front100-pretrained-pilot/depth"
$fixtures = "$main/runs/front100-perfect-handoffs/baseline/fixtures.json"
$atlas = 'C:/code/minecraft/workspace/artifacts/reconstruction-fixtures/floating-front-100-v1-java26.3/atlas'
$out = "$main/runs/front100-perfect-handoffs/repeat-depth"
$py = "$pilot/venv/Scripts/python.exe"
foreach ($arm in 'noop','grade','da3','exact','reverse-exact','summarize') {
    & $py -B -m benchmark.front100_perfect_wall_order $fixtures "$pilot/noop/archive" "$pilot/predictions" $atlas $out $arm --workers 3
}
foreach ($arm in 'noop','candidate') {
    & $py -B -m benchmark.front100_crane_chart_trace $pilot $atlas "$out/crane-trace-v2" $arm
}
& $py -B -m benchmark.front100_crane_grid_evidence $fixtures "$out/crane-trace-v2" "$out/crane-trace-v2/overlays"
```

## Floating branch scorecard

Frozen twelve clean full-block noon views from the 100-frame cohort. The integration branch at e5d37d6 carries the b0b6e3b predictor. Its carried-forward ordinary outputs were independently decoded and reproduced by the new no-op. Experimental base 01aa1f9 has identical production code. The candidate arms were measured on the same twelve views. No behavior landed on main.

| Method | Strict / facade placement F1 | Strict / facade position + ID F1 | Strict correct / missed / extra | Δ correct / extra |
| --- | ---: | ---: | ---: | ---: |
| Baseline — V2 ordinary, 12/12 | 18.61% / 19.11% | 2.25% / 2.31% | 2,510 / 7,856 / 14,100 | — |
| Candidate 1 — V2 sign no-op | 18.61% / 19.11% | 2.25% / 2.31% | 2,510 / 7,856 / 14,100 | 0 / 0 |
| Candidate 2 — DA3 local sign | 18.61% / 19.11% | 2.25% / 2.31% | 2,510 / 7,856 / 14,100 | 0 / 0 |
| Candidate 3 — exact first-hit sign where certified | 18.61% / 19.11% | 2.25% / 2.31% | 2,510 / 7,856 / 14,100 | 0 / 0 |
| Sensitivity — deliberately reverse both certified votes | 18.91% / 19.42% | 2.34% / 2.41% | 2,502 / 7,864 / 13,594 | −8 / −506 |
