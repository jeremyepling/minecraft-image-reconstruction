# Distance and direction of extra Floating blocks

The audit found **739 ordinary** and **857 guarded appearance** extra blocks that could each move one, two or three blocks along the photographed wall normal to a uniquely claimed missing position. Eight more guarded appearance cells sit three blocks above their photographed roof faces. These are reference-assisted placement opportunities on the saved packs. They leave all currently correct coordinates in place by construction.

The comparison uses Expanded Split-Border from integration revision `e5d37d6` and the prior round’s independent grid with photographed appearance. It includes 23 distinct Visible Builds layouts, 69 more captures of the same layouts and the 100 fixed Front 100 layouts under three lighting conditions. The pooled 392 captures include repeat views of those layouts. The noon ordinary packs were originally measured at `b0b6e3b`, which shares the relevant predictor and scorer with `e5d37d6`. [Per-cohort counts and fixture fingerprints](numeric-evidence.json)

## Pooled extras

The nearest block is measured against any visible truth position. Distance is the number of block-axis steps. The independently decoded pack is scored at one whole-build alignment. Direction uses the photographed face claimed by the source quadrilateral that actually supplied that exported block. A verified face must supply at least half the native first-hit pixels inside the quad and have projected IoU of at least 0.50. Front and behind use the signed outward normal of a vertical wall. Above and below use world Y for horizontal faces. Mixed moves have both normal and in-plane steps.

| Export | Strict extras | Aligned | Unresolved | Verified source owner | Aligned without a verified owner | Nearest any visible block at 1 / 2 / 3 / >3 | Adjacent to any missing block |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ordinary | 191,593 | 191,217 | 376 | 13,474 | 177,743 | 25,274 / 12,210 / 14,103 / 139,630 | 11,187 |
| Guarded appearance | 68,328 | 67,984 | 344 | 4,791 | 63,193 | 8,197 / 4,168 / 4,197 / 51,422 | 4,333 |

| Direction from photographed owner | Ordinary at 1 / 2 / 3 / >3 | Guarded appearance at 1 / 2 / 3 / >3 |
| --- | ---: | ---: |
| In front of wall | 357 / 102 / 92 / 21 | 677 / 101 / 21 / 0 |
| Behind wall | 89 / 103 / 0 / 15 | 4 / 43 / 16 / 8 |
| Above horizontal face | 0 / 3 / 0 / 0 | 0 / 0 / 8 / 0 |
| Below horizontal face | 0 / 0 / 0 / 0 | 0 / 0 / 0 / 0 |
| Sideways at the same height | 191 / 76 / 24 / 174 | 77 / 16 / 20 / 173 |
| Vertical within the same plane | 278 / 55 / 60 / 221 | 65 / 9 / 54 / 5 |
| Sideways and vertical within the same plane | 0 / 256 / 250 / 2,629 | 0 / 60 / 26 / 367 |
| Mixed normal and in-plane | 0 / 1,514 / 533 / 6,431 | 0 / 1,115 / 216 / 1,710 |
| **Unique missing wall-normal target** | **442 / 205 / 92 / 36** | **676 / 144 / 37 / 8** |

An eligible target has one verified extra claimant across all directions and no exported block at its position. The numeric evidence records both eligible positions and the subset that already carry the target’s block ID. A three-block side or diagonal displacement fits the same distance convention as a three-block depth displacement.

## What the strongest cases show

- Steppedhall 3 earth low-left has 40 uniquely missed wall cells one block behind their photographed surface. All 40 come from `mask-0`. At the saved alignment, moving the entire chart one block would gain 65 credited positions and lose 92.
- On the appearance export for Observatory 078, one wall chart supplies 88, 92 and 85 uniquely missed cells one block in front of their own photographed faces at noon, morning and afternoon. That same chart already supplies 1,104, 1,100 and 1,105 strong own-face positions respectively. A depth-layer repair needs to preserve those while moving the supported subset.
- The strongest two-block ordinary case is Sawtooth 002 morning, with 46 uniquely missed cells behind their photographed wall. Bell Tower 006 morning has 85 uniquely missed cells three blocks in front. Terrace 2 earth high-right supplies all eight eligible three-block upward claims in the additional-view appearance panel.

## Reproduce the audit

Run from this checkout with the benchmark Python environment. Supply the frozen paired run roots, each containing `fixtures.json` and `original/<frame>` with the saved case, chart, oriented chart, assembly, aligned placements and Java pack. `--claims` retains the exact source quad, reference owner, normal, coordinates and typed ID for each verified extra.

```powershell
python -B -m benchmark.floating_extra_depth_audit audit `
  --fixtures "$ordinary/fixtures.json" --ordinary $ordinary --appearance $appearance `
  --workers 3 --claims --out "$audit/new-layouts.json"

python -B -m benchmark.floating_extra_depth_audit summarize `
  --receipts "new-layouts=$audit/new-layouts.json" "additional-views=$audit/additional-views.json" `
             "noon=$audit/noon.json" "morning=$audit/morning.json" "afternoon=$audit/afternoon.json" `
  --transfer new-layouts additional-views --fixed-lighting noon morning afternoon `
  --out benchmark/reviews/floating-extra-depth-audit/numeric-evidence.json
```

The audit verifies screenshot and label hashes, replays each decoded export’s winning source cells and checks the aligned position counts. The source labels supply the displacement and are confined to evaluation. [Audit implementation](../../floating_extra_depth_audit.py)

## Floating branch scorecard

Integration `e5d37d6` uses Expanded Split-Border. The audit is reference-only and should remain experimental. The table uses the 23 distinct layouts. The guarded appearance arm gains 56 correct placements and removes 100 extras on the same images. The remaining cohorts have separate matched results. [Previous round’s complete placement scorecard](../floating-grid-headroom-round/README.md#floating-branch-scorecard)

| Role | Method | Strict / facade placement F1 | Strict / facade position-plus-ID F1 | Strict correct / missed / extra |
| --- | --- | ---: | ---: | ---: |
| Baseline | Expanded Split-Border | 37.08% / 38.33% | 14.55% / 15.18% | 1,491 / 3,905 / 1,156 |
| Retained challenger | Independent grids with photographed appearance | 38.68% / 40.03% | 19.95% / 20.82% | 1,547 / 3,849 / 1,056 |
