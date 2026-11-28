# Frozen repeated grids under morning and afternoon lighting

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

All three arms were scored on the same 50 layouts in each light. The noon comparison uses the same layouts and their stored exports. Every morning and afternoon first-hit label array matched the corresponding noon array. [Frame counts, scores, split breakdowns, source and pack hashes](results.json)

**Morning.** 37 layouts offered an eligible grid. 15 of 60 charts passed the frozen gate on 11 layouts. The full arm changed correct positions by -296, extras by -21,562 and exact IDs by +401. Area ownership selected a different component from the original-compass-only arm on 3 layouts.

**Afternoon.** 34 layouts offered an eligible grid. 15 of 49 charts passed the frozen gate on 12 layouts. The full arm changed correct positions by -162, extras by -21,795 and exact IDs by +944. Area ownership selected a different component from the original-compass-only arm on 3 layouts.

Skybridge 017 in morning light illustrates how ownership can change after a grid improves its scale. Its original mask-0 chart had 3,965 cells. Coarsening it to 172 left it competing with the unchanged 271-cell mask-1. The former owner covered 183,342 verified source pixels and the competing footprint covered 184,393. Both arms selected mask-1, losing 200 correct positions, removing 3,400 extras and gaining 47 exact IDs. Afternoon Skybridge 003 also changed components. Its old component covered 45,425 verified pixels against 158,620 for its competitor. Native tracing showed that none of its 86 individually lost positions had any photographed pixels from the scored block. The final pack gained nine different correct positions. [Ownership replays and measured areas](owner-areas.json) · [Skybridge 003 native attribution](skybridge-afternoon-attribution.json)

**Promotion.** Keep the frozen full and original-compass arms experimental. The whole-build evaluation trades some visibly registered positions for fewer extras. No predictor behavior landed on main.

**Next planned test.** Compare support-preserving assembly against these same frozen arms on buildings where a coarser source grid displaced another valid component. Measure native support for each lost and recovered position alongside whole-build scores.

## Floating branch scorecard

Integration `e5d37d6` retains Expanded Split-Border, previously measured at `b0b6e3b`. The two challengers retain the frozen `d1f1506` behavior. Each lighting table uses its own whole-build registration for each arm and exactly the same photographed layouts.

### Morning (50/100)

| Method | Strict / facade placement F1 | Strict / facade position + ID F1 | Strict correct / missed / extra | Facade correct / missed / extra | Exact IDs | Δ correct / extras |
|---|---:|---:|---:|---:|---:|---:|
| Expanded Split-Border | 23.533% / 24.345% | 4.185% / 4.330% | 13,967 / 51,500 / 39,268 | 13,960 / 47,496 / 39,268 | 2,484 | — |
| Repeated grids with original compass | 27.918% / 29.093% | 5.824% / 6.070% | 13,719 / 51,748 / 19,095 | 13,712 / 47,744 / 19,095 | 2,862 | -248 / -20,173 |
| Repeated grids with original compass and area ownership | 28.233% / 29.440% | 5.958% / 6.214% | 13,671 / 51,796 / 17,706 | 13,664 / 47,792 / 17,706 | 2,885 | -296 / -21,562 |

### Afternoon (50/100)

| Method | Strict / facade placement F1 | Strict / facade position + ID F1 | Strict correct / missed / extra | Facade correct / missed / extra | Exact IDs | Δ correct / extras |
|---|---:|---:|---:|---:|---:|---:|
| Expanded Split-Border | 26.353% / 27.289% | 4.731% / 4.900% | 15,212 / 50,255 / 34,768 | 15,204 / 46,252 / 34,768 | 2,731 | — |
| Repeated grids with original compass | 32.050% / 33.460% | 7.718% / 8.060% | 15,099 / 50,368 / 13,655 | 15,091 / 46,365 / 13,655 | 3,636 | -113 / -21,113 |
| Repeated grids with original compass and area ownership | 32.196% / 33.626% | 7.862% / 8.213% | 15,050 / 50,417 / 12,973 | 15,043 / 46,413 / 12,973 | 3,675 | -162 / -21,795 |

### Noon, carried forward (50/100)

| Method | Strict / facade placement F1 | Strict / facade position + ID F1 | Strict correct / missed / extra | Facade correct / missed / extra | Exact IDs | Δ correct / extras |
|---|---:|---:|---:|---:|---:|---:|
| Expanded Split-Border | 25.704% / 26.695% | 4.899% / 5.093% | 13,614 / 51,853 / 26,849 | 13,602 / 47,854 / 26,849 | 2,595 | — |
| Repeated grids with original compass | 30.043% / 31.429% | 8.131% / 8.514% | 13,427 / 52,040 / 10,492 | 13,414 / 48,042 / 10,492 | 3,634 | -187 / -16,357 |
| Repeated grids with original compass and area ownership | 30.153% / 31.554% | 8.180% / 8.567% | 13,407 / 52,060 / 10,052 | 13,395 / 48,061 / 10,052 | 3,637 | -207 / -16,797 |
