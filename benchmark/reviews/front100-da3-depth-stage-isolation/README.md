# Isolating Depth Anything 3 in Floating

## Decision for the next round

Keep Depth Anything V2 in Expanded Split-Border. On the three motivating views, changing the late depth input has no effect. Use the earlier DA3 handoff as the anchor when testing the Crane contraction repair. The crossed replay is diagnostic evidence for where to intervene.

## Intervention

Run all four combinations of the archived V2 and DA3 fields at the two callers that normally receive the same field. The early caller builds the source handoff through counts. The late caller supplies depth to the Split-Border chart partition where that partition is eligible. The screenshot, MoGe normal bytes, atlas, scorer, grid consumers and assembler are shared. DA3 is the same reciprocal field and preprocessing used in the [pretrained pilot](https://github.com/jeremyepling/minecraft-image-reconstruction/blob/fdade28eb96898737553ea336b085423fa68e3c1/benchmark/reviews/front100-pretrained-pilot/README.md). The replay verifies both cached receipts before using them.

The three Front 100 full-block noon views are Windmill 055, Vault 070 and Crane 081. The ordinary V2 field is the baseline, measured at `b0b6e3b` and carried forward to `e5d37d6`. All exports were nonempty with resolved orientation. The split-border partition flags were empty on all three views for both early fields. Chart geometry, assembly and decoded results were the same for the two late fields given the same early field. The case receipt records the early and late field hashes separately.

Early V2 retains 79 masks and orients 13 of 14 charts. Early DA3 retains 71 masks and orients 11 of 12 charts. Each arm selects three charts with zero joins. Early DA3 alone triggers Crane's contraction and reproduces the full DA3 result, including the changes on Windmill and Vault.

## Reproduce

Use the benchmark Python runtime from the [shared replay guide](../../FLOATING_SHARED_DATASETS.md). Pass the previous pilot's V2 no-op and DA3 `archive` folders, each keyed by source SHA-256.

```powershell
& $benchmarkPython -B -m benchmark.front100_depth_stage_isolation $frozenFixtures $v2Archive $da3Archive $preparedAtlas $privateOut --case front-055-windmill-full-noon --case front-070-vault-full-noon --case front-081-crane-full-noon
```

## Floating branch scorecard

| Early field / late field | Strict / facade placement F1 | Strict / facade position + material F1 | Strict correct / missed / extra |
| --- | ---: | ---: | ---: |
| V2 / V2 | 45.01% / 49.07% | 7.77% / 8.48% | 950 / 1,370 / 951 |
| V2 / DA3 | 45.01% / 49.07% | 7.77% / 8.48% | 950 / 1,370 / 951 |
| DA3 / V2 | 12.40% / 13.68% | 4.23% / 4.68% | 223 / 2,097 / 1,055 |
| DA3 / DA3 | 12.40% / 13.68% | 4.23% / 4.68% | 223 / 2,097 / 1,055 |

Either early DA3 arm gains 33 and loses 760 correct cells, and adds 582 and removes 478 extras versus V2. The runtime default on the integration branch remains V2.
