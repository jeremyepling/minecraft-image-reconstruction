# DA3 at the wall separator alone

**Decision for the next round** — Keep Expanded Split-Border with V2. Retire DA3 as a replacement for the full depth input of the wall separator on this pilot. It separated 340 more sampled wall pairs and added 107 false splits. Those stage gains recovered zero exported positions and added 78 net extras. Keep this branch experimental. A follow-up on Gabled Hall could measure whether a source-supported join can preserve the incumbent and an accurately placed child together.

## One source-only intervention

The wall separator receives the usual V2 foreground, MoGe normals, color-refined masks, rectangle hypotheses and RGB. At its actual call to surface_wall_split.refine, the challenger replaces the V2 inverse-depth array with the cached DA3 reciprocal-depth prediction, resized bilinearly to the V2 lattice. V2 continues to feed the earlier foreground detector and normal-mask subdivision, and all later stages that read depth. The separator continues its ordinary percentile normalization, candidate generation, cut acceptance, fitted-plane fallback and child metadata. This intervention changes depth shape and magnitudes throughout that consumer. Its own depth-derived cut candidates can move. The comparison holds the incoming mask supports and rectangle hypotheses fixed and verifies their contents for every frame. [Replay implementation](../../front100_da3_wall_partition_only.py)

All 12 V2 no-op runs reproduced the frozen ordinary surface receipts, assemblies, decoded packs and aligned IDs. Seven DA3 outgoing mask partitions changed. Counted surfaces grew from 314 to 319, charts from 44 to 50, oriented charts from 40 to 46 and recorded joins from 2 to 24. Only Viaduct 049 changed its exported map. It lost the V2 cut of mask-1 into 3,903 and 12,308 support pixels. A 941-cell mask-1 chart overtook the prior 872-cell mask-2 winner. The same 40 correct cells remained, with 720 extras added and 642 removed. Validation and test each reproduced all ordinary exports. [Matched input receipts, source changes and split scores](comparison.json)

## What happened to the better cuts

Native first-hit observations give 42,012 eight-pixel pairs across distinct same-facing wall planes with a camera-Z difference of at least half a block. Of these, 31,422 pairs have both sample locations within one common unambiguous predicted parent mask in both arms. Each horizontal or vertical pair is sampled at a two-pixel stride. A correct cut assigns its two endpoints different children. For same-plane pairs, that assignment is a false cut. The measure is restricted to supported parent masks reaching the saved surface handoff. Distinct planes use the world X or Z coordinate of the first-hit vertical face. No labels enter prediction.

| Pair type within matched parent mask | Eligible | V2 split | DA3 split | Change |
| --- | ---: | ---: | ---: | ---: |
| Distinct parallel walls | 31,422 | 513 (1.63%) | 853 (2.71%) | +340 |
| Same wall plane | 2,334,790 | 1,761 (0.075%) | 1,868 (0.080%) | +107 |

Gabled Hall 066 gained 187 distinct-plane splits and Vault 014 gained 170. Observatory 008 lost 13 and Crane 081 lost four. The improved Gabled Hall partition produced 765- and 604-cell mask-0 charts. Both remained separate from the selected mask-1 and mask-4-wall-0 component. On Vault 014, the new mask-5-wall-0 produced only a three-cell oriented chart. The original 116-cell mask-0-wall-0 won again. On Crane 081 the changed cuts affected mask-3 and mask-4. Its 1,186-cell mask-0 chart stayed available and won in both arms. The earlier full-field Crane regression depended on other depth uses. [Native pair measurement](../../front100_da3_partition_analysis.py)

## Bounded component chooser

Each option is a complete component returned by the ordinary assembly solver after visibility filtering. The incumbent remains an option and wins ties. The diagnostic decodes each component's Java pack, preserves the source-derived orientation of the common chart coordinate system, applies one whole-build translation, and picks the component with the highest strict placement F1 on that frame. Components are never combined. Independent per-option translations measure stand-alone placement quality and cannot position two components relative to each other. Every incumbent reproduced its archived assembly and local material IDs. [All options and displacement counts](bounded-components.json) · [Bounded replay](../../front100_da3_partition_components.py)

| Gabled Hall 066 DA3 option | Correct / missed / extra | Strict F1 | Correct gained / lost against incumbent |
| --- | ---: | ---: | ---: |
| Incumbent mask-1 and mask-4-wall-0 | 501 / 3,049 / 806 | 20.63% | 0 / 0 |
| mask-0-wall-0 | 419 / 3,131 / 329 | 19.50% | 419 / 501 |
| mask-0-wall-1 | 386 / 3,164 / 202 | 18.66% | 386 / 501 |

Both children matched visible cells that the incumbent missed under their own registrations. Either replacement would discard all 501 incumbent correct placements. On Vault 014, replacing the incumbent by mask-5-wall-0 gained three and lost 40. The remaining alternatives on these two frames also scored below their incumbents.

Across all 12 views there were 38 ordinary V2 options and 37 on DA3. The reference chooser switched six frames in each arm. Both sets attained the same pooled scores. The aggregate F1 improves largely by selecting much smaller components, sacrificing 130 correct placements while removing 12,450 extras against V2. This experiment measures whole-component selection headroom. It leaves the relative placement required to attach additional components unmeasured.

## Replay

Use the prepared DA3 runtime and a fresh private output directory. The prediction manifest pins the model and each field to the matching source SHA-256. The full per-frame field receipts, decoded packs and assembly decisions remain in the private output.

```powershell
$main = 'C:/code/minecraft/minecraft-image-reconstruction'
$pilot = "$main/runs/front100-pretrained-pilot/depth"
$fixtures = "$main/runs/front100-perfect-handoffs/baseline/fixtures.json"
$atlas = 'C:/code/minecraft/workspace/artifacts/reconstruction-fixtures/floating-front-100-v1-java26.3/atlas'
$out = "$main/runs/front100-perfect-handoffs/repeat-depth-partition-only"
$py = "$pilot/venv/Scripts/python.exe"
foreach ($arm in 'noop','da3') {
    & $py -B -m benchmark.front100_da3_wall_partition_only $fixtures "$pilot/noop/archive" "$pilot/predictions" $atlas $out $arm --workers 4
}
& $py -B -m benchmark.front100_da3_partition_analysis $out --ordinary "$main/runs/front100-expanded-split-border-20261128"
& $py -B -m benchmark.front100_da3_partition_components $out --workers 4
```

## Floating branch scorecard

Twelve of 100 full-block noon views from the frozen pretrained pilot. The V2 predictor was measured on b0b6e3b and carried forward on integration e5d37d6. Both new arms ran at e5d37d6. No predictor change landed on main.

| Method | Strict / facade placement F1 | Strict / facade position + ID F1 | Strict correct / missed / extra | Δ correct / extra vs ordinary V2 |
| --- | ---: | ---: | ---: | ---: |
| Baseline — V2 Expanded Split-Border and matched no-op | 18.61% / 19.11% | 2.25% / 2.31% | 2,510 / 7,856 / 14,100 | — |
| Candidate 1 — DA3 only inside wall separation | 18.56% / 19.05% | 2.24% / 2.30% | 2,510 / 7,856 / 14,178 | 0 / +78 |
| Diagnostic — best actual component per image on V2 | 33.06% / 34.78% | 4.67% / 4.91% | 2,380 / 7,986 / 1,650 | −130 / −12,450 |
| Diagnostic — best actual component per image on DA3 | 33.06% / 34.78% | 4.67% / 4.91% | 2,380 / 7,986 / 1,650 | −130 / −12,450 |
