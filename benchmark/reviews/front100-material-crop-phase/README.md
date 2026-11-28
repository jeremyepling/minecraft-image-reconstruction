# Material-only crop phase correction

The verifier is strongly sensitive to phase when the exact face is already known. This experiment tests whether a single image can determine one common shift for a photographed wall and improve its exported material labels while holding placement fixed.

For each selected vertical chart, sample separate regions on either side of its longer axis. Search offsets up to a quarter block per axis using the existing whole-sprite atlas verifier on one region. A shift can change an ID only if it improves verification in the separated region, stays within the observed source mask, and improves material evidence over the unshifted crop. Strong incumbent material reads are preserved. The offset is used for the crop only. The original oriented charts, component and position keys remain fixed. A changed export is decoded and re-scored with the same orientation and translation.

| Matched saved views | Position changes | ID changes | Exact IDs |
|---|---:|---:|---:|
| 12 noon · ordinary | 0 | 0 | 303 → 303 |
| 12 noon · full grid challenger | 0 | 0 | 631 → 631 |
| 14 morning · full grid challenger | 0 | 0 | 1,280 → 1,280 |
| 14 afternoon · full grid challenger | 0 | 0 | 692 → 692 |

Every chart abstained. On Crane 081 noon, the two regions disagreed. The first went from zero to one whole-sprite hit and the opposite region went from one to zero, leaving one hit overall. Windmill 055 noon also favored a shift that reduced the other region's verified matches. Keep this branch experimental. The geometrically independent whole-cell experiment is the next candidate for material recovery. Expanded Split-Border at `e5d37d6` remains the baseline.

## Reproduce

Use the shared pinned atlas and OpenCV runtime. The two compared `--input` roots are the ordinary saved pack and the full grid pack, independently. `--baseline` always supplies the original source-handoff folder. The runner records every zero-change case in `results.json` and writes a pack only when the method changes an ID.

```powershell
$runs = 'C:/code/minecraft/minecraft-image-reconstruction/runs'
$ordinary = "$runs/front100-expanded-split-border-20261128"
$repeated = "$runs/front100-grid-skew-round/extras-harmonics/repeated100/assembly/compass-area-owner"
$fixtures = "$runs/front100-perfect-handoffs/baseline/fixtures.json"
python -m benchmark.front100_material_crop_phase --fixtures $fixtures --baseline $ordinary `
    --input $repeated --out "$runs/front100-lighting-material-round/crop-phase/noon-harmonic"
```
