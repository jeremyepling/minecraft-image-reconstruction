# What happens when the builder gets the right wall grid?

Giving the builder the right grid and a list of visible cells improved the 48 validation builds by **257 correct block positions and 178 correct position-and-material matches**, with nine fewer extra blocks. The same images also show where a better counter will have limited effect. The material check discarded 1,894 of the 2,409 distinct photographed faces that made it through grid sampling. For 1,752 of those losses, the material matcher failed to recognize even one reference texture on any wall region offering the face. [Decoded scores](oracle-result.json) · [Material-check evidence](oracle-material-check.json)

## What the experiment supplied

We reused the exact 48 pilot validation screenshots and the wall regions Appearance Grid found in them. Of 760 previously uncounted regions, 410 had at least 128 first-visible pixels and at least 60% of their area on a single vertical plane of full cubes. We set aside 185 with mixed or insufficient plane coverage, 28 with too few pixels, and 137 with no visible ordinary wall. For each accepted region the reference supplied its visible integer extent, projected grid and the local cells with photographed faces. The largest error against the recorded native corners was 0.000066 pixels. Hidden cells remained absent. Material recognition, choices among wall regions, placement and export ran through the same pipeline as the baseline. The assembler received no world positions or material answers.

## Where faces disappeared

| Stage | Distinct photographed faces |
| --- | ---: |
| Supplied to the builder | 3,450 |
| Sampled from the screenshot | 2,409 |
| Kept by the material check | 515 |
| Written into the exported build by that same wall cell | 158 |
| Written at that face's correct position | 157 |
| At the correct position with the correct material | 75 |

Each face counts once per image even if two regions offer it. Of the placements we could trace directly to their photographed faces, 147 positions and 70 exact material placements were new relative to the baseline. The whole-build score also reflects changes to the way other walls fit together. Across both methods 287 correct positions were gained and 30 were lost. All 30 losses were on neighboring walls in two screenshots. One extra position was added and ten extras disappeared. See the [independent pack and face verification](oracle-replay-verification.json).

- **Recessed loggia.** Of 83 visible faces, the grid sampler accepted 60. The material check kept zero. [See the same pixels at each stage](oracle-loggia.jpg)
- **Log cabin stoop.** Of 63 visible faces, the grid sampler accepted 60. The material check kept 47. All 47 landed at the correct position with the correct material, including 42 newly correct blocks. [See the same pixels at each stage](oracle-stoop.jpg)

These are results with reference answers. A screenshot-only reader would have to estimate both the grid and the visible cells. Keeping the same dataset and watching face retention alongside counting accuracy would make the next pilot easier to interpret.

## Reproduce the offline diagnostic

Run from the feature worktree with the shared fixture library, the scoring Python environment and the prepared Java 26.3 atlas. Close the capture clients for scoring. The replay expects a fresh output directory. A second verification command checks the saved decoded builds, source texture matches, and face projections against the original 48-image receipts. Bulk results on this PC are in `evaluations/grid-oracle-v1` and `evaluations/grid-oracle-v1-verify` inside the dataset library. [Original validation input fingerprints](oracle-input-verification.json)

```powershell
$shared = 'C:/code/minecraft/workspace/artifacts/reconstruction-fixtures'
$data = "$shared/training-datasets/visible-block-training-v1"
$base = "$data/pilot-source-v2/validation"
$out = "$data/evaluations/grid-oracle-repeat"
$verify = "$data/evaluations/grid-oracle-repeat-verify"
$py = 'C:/Users/jerem/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
$env:PYTHONPATH = "$shared/runtime/onnxruntime-1.23.2;$shared/runtime/opencv-4.12.0.88"
$env:MCIR_PREPARED_ATLAS_26_3 = "$shared/floating-front-100-v1-java26.3/atlas"
$env:OPENBLAS_NUM_THREADS = '1'
$env:OMP_NUM_THREADS = '1'
& $py -m training.visible_block_grid_oracle prepare --baseline $base --out $out
& $py -m training.visible_block_grid_oracle score --baseline $base --out $out --workers 4
New-Item -ItemType Directory -Force $verify | Out-Null
Copy-Item training/visible-block-v1-evidence/oracle-input-verification.json "$verify/input-verification.json"
& $py -m training.visible_block_grid_oracle_verify --baseline $base --control "$data/evaluations/pv2ctrl" --oracle $out --out $verify
```

## Floating branch scorecard

Integration baseline `58bab0d` and the reference-grid replay used the same images, material atlas, assembler and whole-build registration. The table reports placement and position-plus-block-ID F1. Strict includes all visible targets. Facade gives priority to substantial visible faces. Mixed scenes still received reference grids only on ordinary full-cube wall faces. Production and the sealed test were outside this diagnostic.

| Validation cohort | Method | Placement, strict / facade | Position + ID, strict / facade | Correct / missed / extra |
| --- | --- | ---: | ---: | ---: |
| All 48 | Appearance Grid | 21.00% / 21.99% | 10.19% / 10.68% | 1,940 / 11,363 / 3,234 |
| All 48 | Reference grids | 23.47% / 24.56% | 11.95% / 12.53% | 2,197 / 11,106 / 3,225 |
| 33 full cube | Appearance Grid | 21.54% / 22.82% | 9.62% / 10.16% | 1,088 / 6,993 / 932 |
| 33 full cube | Reference grids | 24.94% / 26.38% | 12.44% / 13.14% | 1,283 / 6,798 / 923 |
| 15 decorated | Appearance Grid | 20.34% / 21.01% | 10.86% / 11.30% | 852 / 4,370 / 2,302 |
| 15 decorated | Reference grids | 21.66% / 22.38% | 11.35% / 11.81% | 914 / 4,308 / 2,302 |
