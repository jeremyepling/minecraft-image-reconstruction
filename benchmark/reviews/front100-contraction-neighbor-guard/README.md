# Corroborating extreme wall chart contractions

## Decision for the next round

Keep Expanded Split-Border with Depth Anything V2 as the default and retire this broad source-only guard. Keep the verified Crane and Skybridge recoveries as cases for a stronger way to corroborate block pitch. The simple rule restores correct blocks on those cases and allows thousands of extras on other buildings.

## Candidate

An existing contraction can accept a replacement tile based on strong edges even when its source area contains many real blocks. On Crane 081 the selected candidate claims about 82 × 85 source pixels for one unit against the grown chart's roughly 14 × 14 grid. The candidate has zero neighbors with a matching tile. The pipeline contracts a 1,169-cell wall chart to 24 cells and selects a different wall. [Trace experiment](https://github.com/jeremyepling/minecraft-image-reconstruction/tree/experiment/front100-perfect-wall-order)

Before allowing the ordinary top contraction choice, compare its pitch with the incumbent grid's projected pitch at the same image location. Keep the grown chart if the candidate is at least four times as large in both axes and has zero neighboring tile correlations of at least 0.70. Use that fixed rule across each cohort. The threshold was chosen after tracing Crane. The new decision receives only the screenshot-derived options and charts. Pack scoring uses the ordinary visible reference and single alignment.

## Front 100 pilot

All four arms use the same 12 full-block noon inputs, with cached model fields and the same atlas. All outputs resolve orientation and are nonempty. V2 with the guard reproduces the original assemblies and decoded IDs on all 12, including a change to unselected chart `mask-1` on Sawtooth 100. DA3 with the guard changes only Crane's export. It retains the same measured result as the single-contraction bypass on Crane.

| Arm | Strict / facade placement F1 | Strict / facade position + material F1 | Strict correct / missed / extra |
| --- | ---: | ---: | ---: |
| Expanded Split-Border with V2 | 18.61% / 19.11% | 2.25% / 2.31% | 2,510 / 7,856 / 14,100 |
| V2 plus corroboration guard | 18.61% / 19.11% | 2.25% / 2.31% | 2,510 / 7,856 / 14,100 |
| Full DA3 | 12.48% / 12.85% | 1.76% / 1.81% | 1,506 / 8,860 / 12,256 |
| Full DA3 plus corroboration guard | 17.94% / 18.45% | 2.90% / 2.99% | 2,256 / 8,110 / 12,530 |

Compared with full DA3, the guard recovers 758 correct positions, loses eight and adds 283 extras while removing nine. Its exact ID count rises by 153. Compared with ordinary V2, the combined DA3 route has 254 fewer net correct positions, 1,570 fewer extras and 62 more exact IDs. Validation and test cost both worsen against V2 for miss weights of 3, 5 and 10.

## Expansion beyond the pilot

The V2 controls are all 24 Front 100 noon inputs on which the saved ordinary V2 replay recorded a contraction, covering 22 train and two test views. The guard activates on 10 charts across eight frames and changes seven decoded exports, all train. The five DA3 controls are Skybridge 003, Terrace 004, Portico 005, Gatehouse 023 and Arcade 043. They cover five train families outside the pilot. Both cohorts were selected using the saved V2 contraction decisions. These results establish failures outside the motivating case.

| Cohort and arm | Strict / facade placement F1 | Strict / facade position + material F1 | Strict correct / missed / extra |
| --- | ---: | ---: | ---: |
| 24 V2 contraction controls, original | 11.40% / 11.75% | 1.72% / 1.77% | 2,030 / 13,130 / 18,419 |
| 24 V2 contraction controls, guard | 13.02% / 13.34% | 1.80% / 1.84% | 2,875 / 12,285 / 26,120 |
| Five DA3 family controls, original | 34.65% / 35.59% | 5.38% / 5.53% | 959 / 2,874 / 743 |
| Five DA3 family controls, guard | 20.03% / 20.31% | 2.11% / 2.14% | 1,065 / 2,768 / 5,735 |

V2 controls gain 918 correct placements, lose 73, add 10,870 extras and remove 3,169. Skybridge 087 accounts for 782 of the 845 net correct gains while adding 533 extras. Arcade 043 and Sawtooth 016 together add 4,528 extras for 31 net correct placements. DA3 family controls gain 115 correct positions, lose nine, add 5,022 extras and remove 30. The net cost rises at weights 3 and 5 in V2 controls and at 3, 5 and 10 in DA3 controls. A future rule needs evidence that the incumbent period spans whole blocks across the observed wall, including cases where an uncorroborated contraction prevents over-expansion.

## Why the same rule helps and hurts

Among the saved output pairs, a reference chooser minimizing weighted misses and extras at weights 3, 5 and 10 takes the retentions on Crane 081 and Skybridge 087. It retains the unguarded output on every other frame in those cohorts. This is a reference-only measure of the opportunity in these particular options.

A first-hit footprint audit explains the opposite effects on five traced charts. At 80% projected overlap with the visible face owning the cell center, Crane and Skybridge have zero matching cells after contraction and respectively 50 and 63 without it. On Sawtooth 016, Arcade 043 and Gatehouse 023, the contracted charts have nine, two and ten matching cells, respectively. Retaining the dense chart gives zero matches on each of those three. This diagnostic compares native image footprints independently of whole-build alignment. [Native footprint audit](native-footprints.json)

The same Canny seam-versus-halfway contrast used in the grid experiment prefers the retained Crane and Skybridge charts on their source masks. It also prefers retained charts on examples that worsen the export, including Bell Tower 076 and DA3 Arcade 043. Use it as evidence to assess a proposed period in context. [Source-only contrast measurements](canny-contrast.json)

## Reproduce

Use the [benchmark runtime and atlas](../../FLOATING_SHARED_DATASETS.md). The command accepts the verified V2 no-op and full DA3 replay archives. Use `--method v2` or `--method da3` when running one model's paired controls.

```powershell
& $benchmarkPython -B -m benchmark.front100_contraction_neighbor_guard $frozenFixtures $v2Archive $da3Archive $preparedAtlas $privateOut
```
