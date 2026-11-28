# Independent wall grids from the photographed texture

**The source-grid experiment completed.** No action is required from Jeremy. The default remains Expanded Split-Border on `main` at `e5d37d6`. The experimental source implementation is `6c2e046` on `experiment/floating-independent-grid-bank`, built on the documented whole-sprite comparator at `d1f1506`. All replays used saved screenshot RGB, source-derived wall masks and the prepared Java 26.3 atlas. The evaluator opened the visibility records after source prediction and pack export.

**Promotion.** Keep the guarded combination with the appearance check as a challenger. The full noon suite and separate buildings improve, but coverage is still limited by missing grid options and source partitions. Review the relative joins, ambiguous component selection and non-full blocks before changing the integration default.

**Challenger changes.** Retain the unrestricted guarded combination as the recall comparison. The first source method measures directional texture autocorrelation in each rectified wall, then folds repeated pixels to estimate a whole-sprite phase. The second measures local repeated patches and fits a shared projective grid from multiple materials at separated locations. Both compare against the incumbent. A local replacement needs ≥80 distinct matched coordinates across ≥8 spatial windows or agreement with the independent folded grid. A previously tested repeated-sprite fallback runs only on an empty incumbent when both new generators abstain. It supplied Arcade 015 morning and never fired on the 100 noon or 14 afternoon controls.

The appearance check keeps direct atlas matches, then accepts other photographed cells of the same grid when their sampled tile agrees with a confirmed cell across the whole patch and four half-patches. It adds no cells outside the ordinary source support, and leaves assigned IDs intact. The nearby comparison instead requires ≥40% directly verified neighbors in the observed five-by-five area.

**Next planned test.** Try more than one source grid on separately supported depths within the same large mask. Preserve each measured footprint through joins, then compare native IoU and the decoded pack with the guarded appearance challenger on the same cohorts.

## Native grid coverage before assembly

An eligible target is a recorded visible vertical block face with at least half its first-hit pixels inside one of up to three tested unsplit source-wall masks. A cell matches if its native pixel-center polygon overlaps the photographed first-hit owner by the indicated IoU. The union is deduplicated by face within a capture. The one-grid diagnostic selects the best joint combination over all offered grids, allowing one grid per detected mask. The union of every option includes conflicting grids and estimates further generation headroom. Coverage in this table precedes any appearance filter, 3D assembly or registration.

| Cohort | All visible wall faces | Eligible wall faces | IoU | Incumbent | Chosen | Best one per mask | All-options union | Missing from every option |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Front 100 noon | 135,897 | 104,886 | 0.5 | 14,869 | 52,882 | 66,175 | 84,542 | 20,344 |
| Front 100 noon | 135,897 | 104,886 | 0.8 | 3,184 | 47,025 | 55,708 | 66,551 | 38,335 |
| Front 087–100 afternoon | 20,506 | 16,746 | 0.5 | 1,380 | 6,117 | 9,398 | 12,458 | 4,288 |
| Front 087–100 afternoon | 20,506 | 16,746 | 0.8 | 281 | 5,533 | 7,017 | 8,492 | 8,254 |
| 23 additional layouts | 4,859 | 3,414 | 0.5 | 1,743 | 2,076 | 2,289 | 2,452 | 962 |
| 23 additional layouts | 4,859 | 3,414 | 0.8 | 1,233 | 1,840 | 1,926 | 2,055 | 1,359 |
| 69 alternate captures of those same 23 layouts | 14,575 | 10,179 | 0.5 | 5,798 | 6,232 | 6,856 | 7,459 | 2,720 |
| 69 alternate captures of those same 23 layouts | 14,575 | 10,179 | 0.8 | 3,675 | 4,978 | 5,209 | 5,773 | 4,406 |
| Two morning failure controls | 5,030 | 3,996 | 0.5 | 22 | 1,798 | 2,000 | 2,343 | 1,653 |
| Two morning failure controls | 5,030 | 3,996 | 0.8 | 0 | 1,770 | 1,776 | 1,785 | 2,211 |
| Two afternoon failure controls | 4,878 | 3,996 | 0.5 | 277 | 2,591 | 2,660 | 3,127 | 869 |
| Two afternoon failure controls | 4,878 | 3,996 | 0.8 | 12 | 1,936 | 2,060 | 2,255 | 1,741 |

[Native face counts and per-option receipts](native-headroom.json.gz).

## Decoded builds

All position and exact position-plus-ID F1 values are pooled over the same cases. C/M/E denotes correct, missed and extra positions. The perfect whole-pack choice maximizes pooled strict placement F1 across the frozen source outputs, including the incumbent, and is a reference-only diagnostic. A high score from choosing whole packs does not show which individual chart inside the pack was correct.

### Front 100 noon

| Method | Strict / facade placement F1 | Strict / facade exact-ID F1 | C / M / E | Δ correct / extras / exact IDs |
|---|---:|---:|---:|---:|
| Baseline | 0.2357 / 0.2466 | 0.0467 / 0.0489 | 25,960 / 115,612 / 52,734 | +0 / +0 / +0 |
| Texture folds | 0.2921 / 0.3073 | 0.1599 / 0.1683 | 29,099 / 112,473 / 28,564 | +3,139 / -24,170 / +10,781 |
| Local anchors | 0.3643 / 0.3806 | 0.2653 / 0.2774 | 41,748 / 99,824 / 45,890 | +15,788 / -6,844 / +25,266 |
| Guarded, all supported cells | 0.3786 / 0.3972 | 0.2919 / 0.3064 | 39,765 / 101,807 / 28,739 | +13,805 / -23,995 / +25,512 |
| Guarded, nearby verified | 0.3877 / 0.4082 | 0.3151 / 0.3319 | 38,234 / 103,338 / 17,434 | +12,274 / -35,300 / +25,932 |
| Guarded, direct verification | 0.3697 / 0.3898 | 0.3267 / 0.3446 | 35,511 / 106,061 / 15,025 | +9,551 / -37,709 / +26,234 |
| Challenger, photographed appearance | 0.3876 / 0.4084 | 0.3217 / 0.3390 | 37,798 / 103,774 / 15,660 | +11,838 / -37,074 / +26,224 |
| Perfect frozen-pack choice | 0.4136 / 0.4350 | 0.3283 / 0.3454 | 41,751 / 99,821 / 18,555 | +15,791 / -34,179 / +27,994 |

[Per-case scores, joins, hashes and options](noon.json.gz).

### Front 087–100 afternoon

| Method | Strict / facade placement F1 | Strict / facade exact-ID F1 | C / M / E | Δ correct / extras / exact IDs |
|---|---:|---:|---:|---:|
| Baseline | 0.2024 / 0.2124 | 0.0308 / 0.0323 | 3,233 / 18,273 / 7,214 | +0 / +0 / +0 |
| Texture folds | 0.2884 / 0.3044 | 0.1828 / 0.1931 | 4,152 / 17,354 / 3,139 | +919 / -4,075 / +2,140 |
| Local anchors | 0.3559 / 0.3717 | 0.1639 / 0.1712 | 6,363 / 15,143 / 7,888 | +3,130 / +674 / +2,439 |
| Guarded, all supported cells | 0.3227 / 0.3404 | 0.2163 / 0.2282 | 4,715 / 16,791 / 3,004 | +1,482 / -4,210 / +2,668 |
| Guarded, nearby verified | 0.3277 / 0.3471 | 0.2326 / 0.2465 | 4,449 / 17,057 / 1,199 | +1,216 / -6,015 / +2,666 |
| Guarded, direct verification | 0.3124 / 0.3315 | 0.2524 / 0.2679 | 4,145 / 17,361 / 884 | +912 / -6,330 / +2,857 |
| Challenger, photographed appearance | 0.3369 / 0.3571 | 0.2478 / 0.2627 | 4,556 / 16,950 / 983 | +1,323 / -6,231 / +2,859 |
| Perfect frozen-pack choice | 0.4393 / 0.4636 | 0.2364 / 0.2495 | 6,385 / 15,121 / 1,178 | +3,152 / -6,036 / +2,944 |

[Per-case scores, joins, hashes and options](afternoon-transfer.json.gz).

### 23 additional layouts

| Method | Strict / facade placement F1 | Strict / facade exact-ID F1 | C / M / E | Δ correct / extras / exact IDs |
|---|---:|---:|---:|---:|
| Baseline | 0.3708 / 0.3833 | 0.1455 / 0.1518 | 1,491 / 3,905 / 1,156 | +0 / +0 / +0 |
| Texture folds | 0.3963 / 0.4098 | 0.1945 / 0.2027 | 1,642 / 3,754 / 1,248 | +151 / +92 / +221 |
| Local anchors | 0.3410 / 0.3511 | 0.1432 / 0.1489 | 1,496 / 3,900 / 1,881 | +5 / +725 / +43 |
| Guarded, all supported cells | 0.3987 / 0.4122 | 0.1969 / 0.2052 | 1,654 / 3,742 / 1,248 | +163 / +92 / +232 |
| Guarded, nearby verified | 0.3879 / 0.4013 | 0.2015 / 0.2102 | 1,569 / 3,827 / 1,125 | +78 / -31 / +230 |
| Guarded, direct verification | 0.3819 / 0.3953 | 0.2003 / 0.2090 | 1,522 / 3,874 / 1,052 | +31 / -104 / +213 |
| Challenger, photographed appearance | 0.3868 / 0.4003 | 0.1995 / 0.2082 | 1,547 / 3,849 / 1,056 | +56 / -100 / +213 |
| Perfect frozen-pack choice | 0.4043 / 0.4184 | 0.1968 / 0.2053 | 1,635 / 3,761 / 1,058 | +144 / -98 / +211 |

[Per-case scores, joins, hashes and options](new-layouts.json.gz).

### 69 alternate captures of those same 23 layouts

| Method | Strict / facade placement F1 | Strict / facade exact-ID F1 | C / M / E | Δ correct / extras / exact IDs |
|---|---:|---:|---:|---:|
| Baseline | 0.4032 / 0.4326 | 0.1506 / 0.1646 | 5,093 / 11,999 / 3,081 | +0 / +0 / +0 |
| Texture folds | 0.4177 / 0.4497 | 0.2145 / 0.2343 | 5,286 / 11,806 / 2,933 | +193 / -148 / +812 |
| Local anchors | 0.4080 / 0.4384 | 0.1990 / 0.2176 | 5,235 / 11,857 / 3,336 | +142 / +255 / +651 |
| Guarded, all supported cells | 0.4178 / 0.4499 | 0.2158 / 0.2358 | 5,287 / 11,805 / 2,929 | +194 / -152 / +829 |
| Guarded, nearby verified | 0.4163 / 0.4500 | 0.2352 / 0.2585 | 5,173 / 11,919 / 2,590 | +80 / -491 / +1,021 |
| Guarded, direct verification | 0.4124 / 0.4464 | 0.2430 / 0.2674 | 5,061 / 12,031 / 2,391 | -32 / -690 / +1,080 |
| Challenger, photographed appearance | 0.4149 / 0.4491 | 0.2445 / 0.2690 | 5,100 / 11,992 / 2,392 | +7 / -689 / +1,103 |
| Perfect frozen-pack choice | 0.4449 / 0.4785 | 0.2208 / 0.2422 | 5,665 / 11,427 / 2,711 | +572 / -370 / +910 |

[Per-case scores, joins, hashes and options](additional-views.json.gz).

### Two morning failure controls

| Method | Strict / facade placement F1 | Strict / facade exact-ID F1 | C / M / E | Δ correct / extras / exact IDs |
|---|---:|---:|---:|---:|
| Baseline | 0.0647 / 0.0676 | 0.0003 / 0.0003 | 255 / 4,864 / 2,508 | +0 / +0 / +0 |
| Texture folds | 0.0796 / 0.0848 | 0.0270 / 0.0288 | 221 / 4,898 / 216 | -34 / -2,292 / +74 |
| Local anchors | 0.0634 / 0.0662 | 0.0000 / 0.0000 | 255 / 4,864 / 2,673 | +0 / +165 / -1 |
| Guarded, all supported cells | 0.4538 / 0.4775 | 0.1220 / 0.1284 | 1,566 / 3,553 / 216 | +1,311 / -2,292 / +420 |
| Guarded, nearby verified | 0.4646 / 0.4894 | 0.1251 / 0.1318 | 1,563 / 3,556 / 47 | +1,308 / -2,461 / +420 |
| Guarded, direct verification | 0.4590 / 0.4838 | 0.1265 / 0.1334 | 1,527 / 3,592 / 8 | +1,272 / -2,500 / +420 |
| Challenger, photographed appearance | 0.4673 / 0.4925 | 0.1256 / 0.1324 | 1,566 / 3,553 / 17 | +1,311 / -2,491 / +420 |
| Perfect frozen-pack choice | 0.4673 / 0.4925 | 0.1256 / 0.1324 | 1,566 / 3,553 / 17 | +1,311 / -2,491 / +420 |

[Per-case scores, joins, hashes and options](morning.json.gz).

### Two afternoon failure controls

| Method | Strict / facade placement F1 | Strict / facade exact-ID F1 | C / M / E | Δ correct / extras / exact IDs |
|---|---:|---:|---:|---:|
| Baseline | 0.2410 / 0.2637 | 0.0278 / 0.0304 | 737 / 4,481 / 160 | +0 / +0 / +0 |
| Texture folds | 0.2410 / 0.2637 | 0.0278 / 0.0304 | 737 / 4,481 / 160 | +0 / +0 / +0 |
| Local anchors | 0.5444 / 0.5817 | 0.2432 / 0.2598 | 2,232 / 2,986 / 750 | +1,495 / +590 / +912 |
| Guarded, all supported cells | 0.5444 / 0.5817 | 0.2432 / 0.2598 | 2,232 / 2,986 / 750 | +1,495 / +590 / +912 |
| Guarded, nearby verified | 0.4161 / 0.4517 | 0.2989 / 0.3244 | 1,388 / 3,830 / 66 | +651 / -94 / +912 |
| Guarded, direct verification | 0.3456 / 0.3769 | 0.3152 / 0.3438 | 1,093 / 4,125 / 15 | +356 / -145 / +912 |
| Challenger, photographed appearance | 0.5077 / 0.5486 | 0.2825 / 0.3052 | 1,792 / 3,426 / 49 | +1,055 / -111 / +912 |
| Perfect frozen-pack choice | 0.5444 / 0.5817 | 0.2432 / 0.2598 | 2,232 / 2,986 / 750 | +1,495 / +590 / +912 |

[Per-case scores, joins, hashes and options](afternoon.json.gz).

## Traced controls

Water Tower 054 afternoon returned no blocks from the incumbent. The projective correspondence fit supplied a grid with 1,482 distinct photographed faces at IoU ≥0.5 and 836 at ≥0.8. Sampling all supported cells yielded 1,234 correct and 677 extra positions. Photographed appearance kept 858 correct and 46 extras. Direct verification alone kept 329 correct and 13 extras.

Crane 081 afternoon had 217 photographed primary-wall faces at IoU ≥0.5 and five at ≥0.8. The local projective fit returned 1,007 and 998 respectively. Secondary-wall counts went from 60 and seven to 102 at both thresholds. The appearance export moved from 737 correct and 160 extras to 934 correct and three extras.

Bell Tower 020 morning exposed a local texture alias. The local-only bank added 165 extras without gaining a position. The combined chooser preferred the independent fold and cut extras. On Arcade 015 morning neither new source method supplied a verified grid. The older repeated-sprite fallback recovered 1,345 correct, zero extras.

[Water Tower and Crane selected-chart overlays](labeled/afternoon-water-tower-054-crane-081-native-grid.png).

On the five noon cases with the greatest net losses, the incumbent lost 1,558 previously credited coordinates gross. Of those, 1,500 had no native pixels from the credited block, 57 had minority source support, and one had majority support but a poor full-face overlap. None met both native majority and 0.50 full-face IoU. These diagnostics complement the ordinary position metric. [Lost-position attribution](concentrated-losses.json.gz).

The independent 100-noon audit attributed each credited final coordinate back to the photographed block. Of 17,187 gained and 5,349 lost registered positions, 15,516 gains and 35 losses had majority support from their own native first-hit block and at least 0.50 full-face overlap. Including unchanged coordinates, strongly supported correct positions rose from 1,196 to 32,438 and strongly supported exact IDs from 672 to 29,041. [Per-case decoded attribution](decoded-native-attribution.json.gz).

## Replay

The experiment uses the pinned OpenCV and Java 26.3 atlas environment described in [the fixture guide](../../FLOATING_SHARED_DATASETS.md). Set `$base` to an ordinary replay directory containing its full source handoffs and `$out` to a private output directory. Test score files specify all source RGB and output pack hashes. On this PC, the recorded output root is `C:/code/minecraft/minecraft-image-reconstruction/runs/floating-grid-headroom-round/grid-bank`. Noon uses `runs/front100-expanded-split-border-20261128`. The 23/69 panels use `runs/floating-grid-headroom-round/baseline/{new-layouts,additional-views}`. Lighting uses `runs/front100-lighting-material-round/{morning,afternoon}-baseline`. The 14-family afternoon transfer panel is the last 14 numbered layouts, 087–100.

```powershell
python -m benchmark.independent_grid_replay --baseline $base --out "$out/fold" --case all --workers 4
python -m benchmark.independent_grid_replay --baseline $base --out "$out/local" --case all --local --workers 4
python -m benchmark.independent_grid_fusion --baseline $base --banks "$out/fold" "$out/local" --out "$out/guard" --guard-local --legacy-empty --policies all nearby verified appearance --case all
python -m benchmark.independent_grid_headroom --baseline $base --banks "$out/fold" "$out/local" --fused "$out/guard/all" --out "$out/native-headroom" --cases all
```

## Matched full lighting cohorts

These 200 changed-lighting captures share the 100 noon layouts. Morning and afternoon each replay the full source pipeline from its own saved pixels and native source masks. The final 14-family afternoon transfer panel and named failure controls above are subsets of these cohorts.

### Morning · 100 captures

| Method | Strict / facade placement F1 | Strict / facade position-plus-ID F1 | Correct / missed / extras | Δ correct / extras / exact IDs |
|---|---:|---:|---:|---:|
| Baseline | 0.2336 / 0.2435 | 0.0454 / 0.0474 | 27,941 / 113,631 / 69,680 | +0 / +0 / +0 |
| Texture folds | 0.2687 / 0.2820 | 0.1024 / 0.1076 | 27,891 / 113,681 / 38,150 | -50 / -31,530 / +5,196 |
| Local anchors | 0.2943 / 0.3069 | 0.1229 / 0.1282 | 35,334 / 106,238 / 63,199 | +7,393 / -6,481 / +9,318 |
| Guarded, unrestricted footprint | 0.3364 / 0.3525 | 0.1573 / 0.1650 | 36,354 / 105,218 / 38,210 | +8,413 / -31,470 / +11,572 |
| Challenger, photographed appearance | 0.3393 / 0.3566 | 0.1779 / 0.1870 | 34,614 / 106,958 / 27,845 | +6,673 / -41,835 / +12,714 |
| Reference-only best frozen pack | 0.3508 / 0.3682 | 0.1716 / 0.1802 | 36,687 / 104,885 / 30,922 | +8,746 / -38,758 / +12,514 |

The earlier empty-export fallback supplied 1 of the 100 cases. Those cases contributed 1,345 net correct positions. [Per-case sources, results and hashes](morning-full.json.gz).

### Afternoon · 100 captures

| Method | Strict / facade placement F1 | Strict / facade position-plus-ID F1 | Correct / missed / extras | Δ correct / extras / exact IDs |
|---|---:|---:|---:|---:|
| Baseline | 0.2478 / 0.2584 | 0.0482 / 0.0503 | 29,200 / 112,372 / 64,942 | +0 / +0 / +0 |
| Texture folds | 0.3033 / 0.3183 | 0.1382 / 0.1452 | 31,546 / 110,026 / 34,914 | +2,346 / -30,028 / +8,697 |
| Local anchors | 0.3463 / 0.3611 | 0.1892 / 0.1973 | 41,717 / 99,855 / 57,609 | +12,517 / -7,333 / +17,104 |
| Guarded, unrestricted footprint | 0.3551 / 0.3723 | 0.2178 / 0.2285 | 37,937 / 103,635 / 34,162 | +8,737 / -30,780 / +17,591 |
| Challenger, photographed appearance | 0.3596 / 0.3785 | 0.2366 / 0.2491 | 35,719 / 105,853 / 21,375 | +6,519 / -43,567 / +17,823 |
| Reference-only best frozen pack | 0.4021 / 0.4221 | 0.2431 / 0.2552 | 42,126 / 99,446 / 25,808 | +12,926 / -39,134 / +19,784 |

The earlier empty-export fallback supplied 0 of the 100 cases. [Per-case sources, results and hashes](afternoon-full.json.gz).

## Floating branch scorecard

The measured integration comparator is Expanded Split-Border, `main` at `e5d37d6`, on 100 Front 100 full-block noon captures. Strict/facade placement F1 is **0.2357 / 0.2466** and exact position-plus-ID F1 is **0.0467 / 0.0489**, with **25,960 correct / 115,612 missed / 52,734 extras**.

The guarded appearance challenger reaches **0.3876 / 0.4084** placement F1 and **0.3217 / 0.3390** exact position-plus-ID F1, with **37,798 correct / 103,774 missed / 15,660 extras** on the same 100 images. Strict placement F1 increases **0.1519**, with **11,838 more correct** and **37,074 fewer extras**. The algorithm and evidence landed on the experiment branch. No behavior change landed on the integration branch.
