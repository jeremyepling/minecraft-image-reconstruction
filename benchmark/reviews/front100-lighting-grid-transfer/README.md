# Frozen repeated grids under morning and afternoon lighting

**Round ended at the 30-minute limit.** All 200 lighting captures were scheduled before the cutoff. At 20:59 UTC, both arms had finished 82 matched layouts. The remaining scheduled exports and verification subsequently finished. Jeremy has no action.

This experiment replays the two final arms from the [noon grid experiment](../front100-extras-grid-harmonics/README.md) on the original layouts' saved morning and afternoon captures. Each frame starts from its own ordinary Expanded Split-Border export. The source predictor sees one RGB image, its screenshot-derived V2 charts, and the Java 26.3 atlas. Visible block labels and the camera record enter during scoring.

## Reproduction

Use an ordinary replay root containing separate `morning-baseline` and `afternoon-baseline` directories, each with the complete 100-frame fixture manifest. Configure the [shared Python runtime and prepared atlas](../../FLOATING_SHARED_DATASETS.md). These commands create trial artifacts under the replay root's `grid` directory.

```powershell
& $python -B -m benchmark.front100_lighting_grid_transfer --root $root --workers 6
& $python -B -m benchmark.front100_lighting_grid_scores --root $root --out "$root/grid/paired-final.json" --noon-baseline $noonBaseline --noon-assembly $noonAssembly
& $python -B -m benchmark.front100_lighting_owner_replay --root $root --out "$root/grid/owner-areas.json" --also-frame front-017-skybridge-full-morning front-003-skybridge-full-afternoon
```

For the carried-forward noon comparison, `$noonBaseline` points to the 100 ordinary noon cases and `$noonAssembly` to the prior `repeated100/assembly` directory. The runner calls the frozen `d1f1506` functions in their original order, fitting parents first, then split children, then repeated sprite centers where the prior bank abstained. Both arms preserve the original compass. The full arm can also retain an incumbent component whose verified source footprint covers at least as many pixels as the competing component. A separate rerun of the original four CLI commands on afternoon Skybridge 003 and Vault 070 matched all 46 saved predictions, chart packets, assemblies and aligned placements checked. All four exported ZIPs matched member for member. [Replay fingerprints](serial-replay-equivalence.json)

The score report includes only layouts completed under both lighting conditions for every arm. It verifies each exported ZIP's digest and the saved source and reference fingerprints. Each frame uses its geometry-selected whole-build translation for both position and exact-ID scores. Unresolved nonempty exports retain their extra penalties. The source attribution audit follows credited placements back to the native screenshot as a separate diagnostic.

## Findings

All three arms were scored on the same 100 layouts in each light. The noon comparison uses the same layouts and their stored exports. Every morning and afternoon first-hit label array matched the corresponding noon array. [Frame counts, scores, split breakdowns, source and pack hashes](results.json)

**Morning.** 67 layouts offered an eligible grid. 27 of 110 charts passed the frozen gate on 20 layouts. The full arm changed correct positions by -362, extras by -37,331 and exact IDs by +581. Area ownership selected a different component from the original-compass-only arm on 6 layouts.
Compared with the original-compass-only arm, area ownership removed 2,723 additional extras and lost 82 additional correct positions. A loss function that charges separate costs per miss and extra breaks even between these arms when one miss costs 33.2 extras.

**Afternoon.** 61 layouts offered an eligible grid. 27 of 96 charts passed the frozen gate on 21 layouts. The full arm changed correct positions by -864, extras by -36,149 and exact IDs by +676. Area ownership selected a different component from the original-compass-only arm on 7 layouts.
Compared with the original-compass-only arm, area ownership removed 1,501 additional extras and lost 343 additional correct positions. A loss function that charges separate costs per miss and extra breaks even between these arms when one miss costs 4.4 extras.

| Light and split | Layouts | Ordinary / original compass / full placement F1 | Full Δ correct / extras / exact IDs |
|---|---:|---:|---:|
| Morning train | 72 | 20.505% / 24.465% / 24.788% | -317 / -36,474 / +583 |
| Morning validation | 14 | 39.841% / 39.841% / 39.841% | +0 / +0 / +0 |
| Morning test | 14 | 34.623% / 35.715% / 35.715% | -45 / -857 / -2 |
| Afternoon train | 72 | 23.208% / 27.356% / 27.238% | -842 / -34,600 / +490 |
| Afternoon validation | 14 | 33.423% / 33.423% / 33.423% | +0 / +0 / +0 |
| Afternoon test | 14 | 32.547% / 34.888% / 35.020% | -22 / -1,549 / +186 |

Skybridge 017 in morning light illustrates how ownership can change after a grid improves its scale. Its original mask-0 chart had 3,965 cells. Coarsening it to 172 left it competing with the unchanged 271-cell mask-1. The former owner covered 183,342 verified source pixels and the competing footprint covered 184,393. Both arms selected mask-1, losing 200 correct positions, removing 3,400 extras and gaining 47 exact IDs. Afternoon Skybridge 003 also changed components. Its old component covered 45,425 verified pixels against 158,620 for its competitor. Native tracing showed that none of its 86 individually lost positions had any photographed pixels from the scored block. The final pack gained nine different correct positions. [Ownership replays and measured areas](owner-areas.json) · [Skybridge 003 native attribution](skybridge-afternoon-attribution.json)

On afternoon Portico 075, area ownership removed 224 extras relative to the original-compass-only arm while losing 251 net correct positions and 124 exact IDs. The former mask-1 export had median projected area 0.689 of a true face and median dominant-face IoU 0.349. The retained mask-0 owner was too coarse. Its median area was 3.991 true faces and its median IoU was 0.249. Of 279 cells, 276 measured more than twice the area of one face and all 279 crossed first-hit owner boundaries. The 252 gross lost coordinates and one gained coordinate all had zero native pixels from the block credited by whole-build registration. [Direct ownership comparison](portico075-ownership-attribution.json)

**Promotion.** Keep the frozen full and original-compass arms experimental. The whole-build evaluation trades some visibly registered positions for fewer extras. No predictor behavior landed on main.

**Challenger changes.** Both noon configurations retain their original settings. On afternoon Portico 075 the area rule credited 141,729 verified source pixels to the oversize mask-0 versus 98,338 for mask-1. This decision accounts for 251 of the 343 net correct-position losses from adding area ownership in afternoon light.

**Next planned test.** Compare support-preserving assembly against these same frozen arms on buildings where a coarser source grid displaced another valid component. Measure native support for each lost and recovered position alongside whole-build scores.

## Floating branch scorecard

Integration `e5d37d6` retains Expanded Split-Border, previously measured at `b0b6e3b`. The two challengers retain the frozen `d1f1506` behavior. Each lighting table uses its own whole-build registration for each arm and exactly the same photographed layouts.

### Morning (100/100)

| Method | Strict / facade placement F1 | Strict / facade position + ID F1 | Strict correct / missed / extra | Facade correct / missed / extra | Exact IDs | Δ correct / extras |
|---|---:|---:|---:|---:|---:|---:|
| Expanded Split-Border | 23.363% / 24.354% | 4.542% / 4.738% | 27,941 / 113,631 / 69,680 | 27,909 / 103,699 / 69,680 | 5,432 | — |
| Repeated grids with original compass | 27.078% / 28.443% | 5.844% / 6.143% | 27,661 / 113,911 / 35,072 | 27,634 / 103,974 / 35,072 | 5,970 | -280 / -34,608 |
| Repeated grids with original compass and area ownership | 27.374% / 28.774% | 5.968% / 6.278% | 27,579 / 113,993 / 32,349 | 27,552 / 104,056 / 32,349 | 6,013 | -362 / -37,331 |

### Afternoon (100/100)

| Method | Strict / facade placement F1 | Strict / facade position + ID F1 | Strict correct / missed / extra | Facade correct / missed / extra | Exact IDs | Δ correct / extras |
|---|---:|---:|---:|---:|---:|---:|
| Expanded Split-Border | 24.776% / 25.844% | 4.819% / 5.031% | 29,200 / 112,372 / 64,942 | 29,167 / 102,441 / 64,942 | 5,680 | — |
| Repeated grids with original compass | 28.601% / 30.068% | 6.390% / 6.723% | 28,679 / 112,893 / 30,294 | 28,647 / 102,961 / 30,294 | 6,407 | -521 / -34,648 |
| Repeated grids with original compass and area ownership | 28.521% / 30.000% | 6.398% / 6.734% | 28,336 / 113,236 / 28,793 | 28,306 / 103,302 / 28,793 | 6,356 | -864 / -36,149 |

### Noon, carried forward (100/100)

| Method | Strict / facade placement F1 | Strict / facade position + ID F1 | Strict correct / missed / extra | Facade correct / missed / extra | Exact IDs | Δ correct / extras |
|---|---:|---:|---:|---:|---:|---:|
| Expanded Split-Border | 23.571% / 24.664% | 4.671% / 4.893% | 25,960 / 115,612 / 52,734 | 25,931 / 105,677 / 52,734 | 5,144 | — |
| Repeated grids with original compass | 26.995% / 28.453% | 6.810% / 7.184% | 25,851 / 115,721 / 24,098 | 25,826 / 105,782 / 24,098 | 6,521 | -109 / -28,636 |
| Repeated grids with original compass and area ownership | 27.124% / 28.601% | 6.879% / 7.261% | 25,778 / 115,794 / 22,727 | 25,754 / 105,854 / 22,727 | 6,538 | -182 / -30,007 |
