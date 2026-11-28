# Whole-face atlas fallback for empty exports

**Disposition.** Keep the verified-only form as a challenger for ordinary empty exports. It placed 1,558 correct visible blocks and five extras on two of five available empty captures. An independent native-pixel face audit found evidence from the credited face for all 1,558 correct positions. None of the three other captures accepted a grid. Expanded Split-Border at `e5d37d6` remains the default. The frozen lighting comparison excludes this follow-up.

The experiment starts from ordinary's unchanged photographed mask and checks no more than four largest visible vertical planes. It proposes an independent native atlas ruler at two rectification scales, then optionally refits it from separated sprite centers. The source-only acceptance rule uses the existing harmonic fit thresholds for whole-sprite coverage, spread and source score. Assembly and writing use the ordinary path. The verified-only arm includes only cells with a strict whole-sprite match. The other arm fills the measured ruler on supported mask cells and allows the usual fallback material.

| Capture | Verified-only correct / missed / extra | Strict exact IDs |
|---|---:|---:|
| Arcade 015 morning | 1,345 / 3,125 / 0 | 346 |
| Viaduct 021 morning | 0 / 5,163 / 0 | 0 |
| Bell Tower 020 afternoon | 213 / 436 / 5 | 199 |
| Viaduct 021 afternoon | 0 / 5,163 / 0 | 0 |
| Water Tower 054 afternoon | 0 / 3,135 / 0 | 0 |

On Bell Tower 020 the unfiltered arm placed 221 correct and 208 extra blocks with 199 exact IDs. Keeping only verified tiles removed 203 extras, lost eight correct positions and preserved all 199 exact IDs. On Water Tower 054, the ordinary atlas seeder and the replacement both abstained although the detected wall persisted across lighting. The five captures form a targeted study of empty outputs among cases finished at the experiment checkpoint. Broader empty-output transfer remains open.

## Reproduction

Use the pinned shared Java 26.3 atlas and the OpenCV benchmark environment. The root must contain verified ordinary results and their fixture manifest. `--case` can reselect the same snapshot.

```powershell
$round = 'C:/code/minecraft/minecraft-image-reconstruction/runs/front100-lighting-material-round'
python -m benchmark.front100_empty_grid_atlas_fallback --baseline "$round/morning-baseline" `
    --out "$round/empty-fallback/morning-verified-panel" --verified-only `
    --case front-015-arcade-full-morning front-021-viaduct-full-morning
python -m benchmark.front100_empty_grid_atlas_fallback --baseline "$round/afternoon-baseline" `
    --out "$round/empty-fallback/afternoon-verified-panel" --verified-only `
    --case front-020-bell-tower-full-afternoon front-021-viaduct-full-afternoon front-054-water-tower-full-afternoon
```
