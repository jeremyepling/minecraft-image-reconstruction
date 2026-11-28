# Single-plane native grid proposals

Keep the branch experimental. The largest gains transferred to Windmill 013. Vault 070 exposed an assembly issue when a dense neighboring chart overtook the refitted wall. The ordinary integration remains Expanded Split-Border.

The experiment changes the largest incumbent vertical chart in each designated image. The source-only DA3 partition with the greatest pixel overlap supplies the mask. Two native line pencils define a projective rectification. Multi-size atlas template matches produce independent grid pitches and origins on that rectification. The proposal bank also includes the incoming V2 grid and the corresponding DA3 grid. Up to three proposals receive a new homography fitted to native matched sprite centers from multiple cells. The score uses verified whole-tile texture area over the photographed mask. The ordinary center and 78% coverage rules, sky filter, assembly, pack and evaluator then run. The separately tested material veto removes cells that fail ordinary whole-tile matching.

| Frame | Ordinary correct / extra / exact ID | Selected correct / extra / exact ID | What changed |
|---|---:|---:|---|
| Vault 014 | 40 / 76 / 0 | 20 / 0 / 13 | DA3 refit placed 17 of 20 active cells at ≥80% IoU with the photographed center face. Ordinary had zero of 116. |
| Windmill 055 | 38 / 26 / 5 | 63 / 10 / 61 | DA3 refit placed 63 of 73 cells at ≥80% IoU. The independent native proposal also achieved 63 of 73 and matched all 63 block IDs. |
| Windmill 013, frozen family check | 32 / 8 / 12 | 50 / 0 / 50 | Independent native proposal won. All 50 exports matched their positions and materials. |
| Vault 070, frozen family check | 28 / 638 / 4 | 27 / 440 / 1 | Untouched mask-2-wall-1 overtook refitted mask-1. Its 440 extra positions survived. |

All four no-op assemblies and decoded positions and IDs reproduced the original. Labels enter only after exports freeze. [Focused receipts](focused.json) and [family control receipts](controls.json) contain hashes, footprints and strict, facade and material counts.

Run `python -B -m benchmark.front100_single_wall_replay --out <private-output> --frame <id>` from the branch with the shared OpenCV and ONNX Runtime paths and the calibrated Java 26.3 atlas in `MCIR_PREPARED_ATLAS_26_3`. The default paths refer to the frozen pretrained pilot and ordinary Expanded Split-Border outputs. [Prediction and replay](../../front100_single_wall_replay.py)

## Floating branch scorecard

Integration `e5d37d6`, measured baseline `b0b6e3b`. Frozen 12 full-block noon views. Only the four designated cases were freshly exported. The eight others carry forward their checked baseline packs. No behavior landed on main.

| Method | Strict / facade F1 | Strict correct / missed / extra | Facade correct / missed / extra | Strict / facade position + material F1 | Δ correct / extra |
|---|---:|---:|---:|---:|---:|
| Ordinary | 18.609 / 19.105% | 2,510 / 7,856 / 14,100 | 2,509 / 7,147 / 14,100 | 2.246 / 2.307% | — |
| Selected single-wall grid | 18.966 / 19.477% | 2,532 / 7,834 / 13,802 | 2,531 / 7,125 / 13,802 | 3.049 / 3.132% | +22 / −298 |
