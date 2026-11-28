# Visible-support vetoes for extra placements

**Disposition.** Keep the vetoes experimental. Across the frozen 100 clean noon views, the combined veto removes 3,048 net extras and loses 993 net correct positions. The most severe overcounts survive because their tiny cells are inside a valid photographed wall. Expanded Split-Border remains the integration default at `e5d37d6`.

## Source-only check

Trace every ordinary exported position to the first contributing chart cell and verify the result against its decoded Java pack. Handled cells use their own source mask, the fixed source-image sky veto and pinned normal and V2 depth fields. The tight mask arm requires 92% photographed support on a 9×9 sample and a supported center. The plane arm fits affine inverse depth to robust, similarly facing interior pixels. It rejects a cell when at least 75% of its probes show a strongly different normal or a substantially nearer surface. It abstains without a stable fit. The combined arm applies either veto. The retained local coordinates, IDs, selected component and orientation anchor are identical in every arm. Reference data enters after the local removal decisions are frozen.

| Role and method | Frames replayed + carried | Strict / facade placement F1 | Strict / facade position + ID F1 | Correct / missed / extra | Δ correct / extras |
|---|---:|---:|---:|---:|---:|
| Baseline · Expanded Split-Border | 100 saved | 23.57% / 24.66% | 4.67% / 4.89% | 25,960 / 115,612 / 52,734 | — |
| Experiment · Tight mask | 82 + 18 | 23.10% / 24.19% | 4.57% / 4.79% | 24,979 / 116,593 / 49,738 | −981 / −2,996 |
| Experiment · Plane contradiction | 5 + 95 | 23.57% / 24.66% | 4.67% / 4.89% | 25,946 / 115,626 / 52,669 | −14 / −65 |
| Experiment · Combined | 82 + 18 | 23.09% / 24.19% | 4.57% / 4.79% | 24,967 / 116,605 / 49,686 | −993 / −3,048 |

On the fixed 12-view pilot the combined and tight-mask arms tie at 17.87% / 18.36% placement, 2.26% / 2.32% position plus ID and 2,349 / 8,017 / 13,574 correct / missed / extra. The baseline had 2,510 / 7,856 / 14,100. No pilot cell met the plane veto. Holding the baseline's registration fixed, the combined arm actually removed 180 correct and 507 extra positions on the pilot. Re-optimizing the standard whole-build translation changes the totals. On the full 100 it removes 1,089 correct and 2,950 extra aligned positions at a fixed translation, plus two placements on orientation-unresolved views.

Sawtooth 100 and Observatory 008 each start with over 4,600 extras. Their full-mask footprints pass the stricter native coverage check for almost every false cell. The veto removes 191 and 142 extras respectively, with zero loss of correct blocks on those frames. Correcting the block scale inside the photographed wall is the more direct intervention.

We also tested the veto only on rewritten homographies in the 100-view split-child full-face variant with both assembly checks. The base scored 26.80% / 28.24% placement and 6.34% / 6.69% position plus ID, with 25,822 correct and 25,325 extras. This narrower gate activates on nine views and removes exactly 68 correct and 93 extra positions, including 32 formerly exact IDs. Every affected view keeps its assembly orientation and original optimized translation. The plane-only trial abstains on all 100. The narrower gate is experimental.

## Reproduction

Use the normal Front 100 benchmark environment with its pinned OpenCV and Java 26.3 atlas and verified cached depth fields. Run from this branch. The input and retained Java packs are verified by coordinate and ID, and the audit reports both re-optimized and fixed-registration deltas.

```powershell
$runs = 'C:/code/minecraft/minecraft-image-reconstruction/runs'
$ordinary = "$runs/front100-expanded-split-border-20261128"
python -m benchmark.front100_extras_visible_support --fixtures "$ordinary/fixtures.json" --baseline $ordinary `
    --fields "$runs/front100-main-loop-20261128/baseline" --out "$runs/front100-grid-skew-round/extras-support"

python -m benchmark.front100_extras_visible_support --fixtures "$ordinary/fixtures.json" --baseline $ordinary `
    --fields "$runs/front100-main-loop-20261128/baseline" `
    --candidate "$runs/front100-grid-skew-round/extras-harmonics/split100/assembly/compass-area-owner" `
    --out "$runs/front100-grid-skew-round/extras-limited-support"
```
