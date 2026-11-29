# HAWP on structural corners, rooflines and windows

**Experiment complete.** The official HAWPv3 Wireframe checkpoint ran on all 100 clean noon Front views at its default 512-pixel resolution and at 768 pixels. Classical LSD, native DeepLSD and the integration chart directions were evaluated on the same screenshots. Jeremy has no action.

**Promotion.** Keep `experiment/floating-hawp-structural-rims` experimental. HAWP improved two local face matches on Viaduct 035 but its corrected chart was outside the exported assembly. The high-resolution pass substantially improved corner endpoints, yet classical LSD still recovered more true corners and native DeepLSD recovered more true window rims. The only decoded improvement came from a native DeepLSD refit on one earlier training-family example.

**Challenger changes.** Preserve the two HAWP segment resolutions as experimental measurements. Keep the native DeepLSD rim refit as a candidate for attachment checks. No new behavior landed in the integration predictor.

**Next planned test.** On Arcade 029 and independent views with suspicious attachments, check whether the image evidence can identify a false attachment before introducing a new ruler. Require a held-out reduction in extras that also preserves correct placements.

## Direction accuracy and abstentions

The same existing three-direction solver consumed each detector's native pixel-coordinate segments. A wall face qualified when the first horizontal projected edge was at least eight pixels long. The error for that face is the larger error of its two distinct best-matching directions. A frame was usable if at least 90% of its scored faces had an error within 2°. Across the 100 frames there were 129,987 eligible full-cube wall faces. The source-only chart row measures the existing homography at face centers inside its predicted cell footprints. Chart coverage is local, while a three-direction solution covers the whole frame.

| Source directions | Frames returned / usable | Faces scored | Within 2° | Median / p90 error |
| --- | ---: | ---: | ---: | ---: |
| Ordinary Appearance Grid chart | 98 / 54 | 62,813 | 55,032 | 0.033° / 5.426° |
| Classical LSD | 75 / 68 | 95,887 | 94,754 | 0.212° / 0.533° |
| Native DeepLSD | 63 / 51 | 84,823 | 79,121 | 0.132° / 1.158° |
| HAWP 512 | 74 / 28 | 97,023 | 69,428 | 0.566° / 8.146° |
| HAWP 768 | 68 / 33 | 85,827 | 63,417 | 0.531° / 7.642° |
| Classical, then native on abstention | 79 / 70 | 99,858 | 97,592 | 0.216° / 0.618° |
| Classical, then HAWP 512 on abstention | 86 / 73 | 109,100 | 104,249 | 0.232° / 0.870° |

On the identical **21,699 faces across 41 views** where every method had a direction, median/p90 errors were 0.028°/3.264° for Appearance Grid, 0.157°/0.464° for classical, 0.083°/0.254° for native DeepLSD, 0.401°/6.100° for HAWP 512 and 0.366°/5.670° for HAWP 768. On the 14 held-out test-family views, classical returned eight usable frames, native six, HAWP 512 two and HAWP 768 five. Among HAWP 512's worst families, Gabled Hall and Sawtooth had pooled p90 errors of 24.70° and 19.04°. The worst single-frame p90s were 52.52° for Sawtooth 002 at 512 and 59.69° for Gabled Hall 010 at 768.

The historical 33-frame cohort was fixed before inference from the union of 25 classical abstentions and 12 cached pilot views. The 67 remaining noon frames served as controls. All historical classical and native angle arrays and outer-rim counts reproduced. On the 25 abstentions HAWP 512 returned eleven frames. Observatory 008, Terrace 032 and 074, Bell Tower 076 and Water Tower 096 met the 2° target. Six returns failed it, including Bell Tower 034 at 32.65°. Native DeepLSD returned four frames, two usable. HAWP 768 returned eleven, four usable.

A source-only guard tested whether the three axes were within 3° of perpendicular under a centered camera with the predictor's assumed 70° vertical FOV. On abstentions this retained Terrace 032 (0.91°), Bell Tower 076 (0.83°) and Sawtooth 100 (4.59°) at 512. At 768 it retained only Terrace 032 (0.32°). Requiring all three axes to agree within 2° at nine source-image positions between the resolutions or with native DeepLSD admitted zero fallback frames. Restricting the guard to sufficiently observed chart axes is a separate untested use. [Frame and family scores](summary.json) · [Guard decisions](guard.json)

## Native structural evidence

An edge sample required a finite detected segment at least eight pixels long, within two native pixels and 3° of its known tangent. The five samples along each true unit edge were checked against first-hit owners on both sides. A physical corner shared the actual world edge of two distinct visible perpendicular faces. A junction required two structural edges meeting at a true visible vertex, separated by at least 15°. Both detected segments had to end within three pixels of the vertex and match their true tangents within 3°.

The generator identifies each intentionally open window and recessed accent panel. The evaluator reproduced the release design and verified every recorded block's material and world position. A rim sample needed a visible wall face touching the authored opening and a clear line of sight at the adjacent aperture pixel. This includes openings with a deeper photographed wall behind them. Arcade and Viaduct have authored arches rather than these window cuts. The broader enclosed-sky metric also includes arch gaps and excludes windows backed by masonry.

| Structural target | Samples | Classical LSD | Native DeepLSD | HAWP 512 | HAWP 768 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Vertical shared wall corner | 42,485 | 38.7% | **45.4%** | 17.2% | 23.5% |
| Horizontal roof-to-wall corner | 19,115 | **48.5%** | 47.5% | 21.3% | 25.7% |
| Upper wall edge against sky | 22,198 | **91.4%** | 77.1% | 67.6% | 77.0% |
| Authored open window, 78 frames | 30,930 | 67.7% | **71.8%** | 47.6% | 58.9% |
| Authored recessed window, 72 frames | 24,531 | 59.3% | **71.3%** | 45.8% | 53.2% |
| Enclosed sky opening | 15,267 | **87.2%** | 78.1% | 48.4% | 62.5% |
| Historical top/side external silhouette | 62,215 | **88.8%** | 82.8% | 59.6% | 69.5% |
| Two-direction vertex, both endpoints | 3,708 | **42.0%** | 27.2% | 23.2% | 39.8% |

The two neural detectors supplied complementary evidence. The union of classical and HAWP 512 raised vertical corner coverage to 46.8% and roof-to-wall coverage to 53.8%. The classical/native union reached 54.9% and 65.8%, respectively. These are recall measurements. False positive segments outside the designated structures were not penalized. [Exact target and detector counts](summary.json) · [True window counts by frame](windows.json)

## What reached the exported build

Each method fitted two local vanishing directions using finite segments that touched the same source wall rim. Up to three ordinary wall charts with at least 24 cells were eligible. The proposal kept the local unit scales and the position of a central observed cell. It required three corroborating segments per direction, limited displacement to 20% of chart span, and had to add at least four verified whole-sprite readings and 0.035 mean squared match strength across at most 40 native sites. The best passing proposal on each frame used the ordinary visible-mask sampler, kept centers inside previously occupied cell footprints, and ran the integration assembler, guarded attachment and projected material code.

| Detector | Chart proposals / selected frames | Decoded outcome |
| --- | ---: | --- |
| Classical LSD | 138 / 2 | No coordinate or material change |
| Native DeepLSD | 140 / 3 | Removed 172 extras on Arcade 029 |
| HAWP 512 | 130 / 2 | No coordinate or material change |
| HAWP 768 | 135 / 1 | No coordinate or material change |

On **Viaduct 035**, HAWP 512 raised the source atlas count from 10 to 16. The number of distinct visible faces matched at native IoU ≥0.50 and majority first-hit ownership rose from four to six (five gained, three lost). The corrected chart was outside the winning component before and after. On Water Tower 040 and Gabled Hall 052, the accepted HAWP repairs gained zero true face matches. Gabled Hall used the 768-pixel sensitivity arm.

On **Arcade 029**, native DeepLSD raised the source atlas count from seven to 13. Both chart versions matched 68 distinct photographed faces (eleven gained, eleven lost). The old assembly attached mask-2 at a wrong relative position. With the refitted ruler this chart dropped out of the winning component. The output preserved all 263 correct positions and their IDs while removing all 172 extras. Resampling the original homography with the same footprint restriction retained the 172 extras and changed 115 IDs at extra coordinates. The direction change caused the break in attachment. The comparison does not establish that removing other such charts would be safe.

All seven original-chart replays matched the archived integration pack at every decoded position and material. Each accepted repair also had a chart-level identity resampling control. Every view with no selected change reused the integration score. The predictors saw RGB, source charts, masks and the frozen vanilla atlas. First-hit labels, authored window locations, pose and block positions entered the separate evaluator. [Per-chart proposals, controls and pack scores](repair.json.gz)

![Native grid before and after the two selected chart repairs](chart-repairs.jpg)

The official HAWPv3 Wireframe checkpoint passed its upstream MD5 and loaded every parameter strictly. With Torch 2.11.0+cu128 on the RTX 4080, the median synchronized 512-pixel forward and output transfer took about 0.050 seconds per image, excluding reading and preprocessing. The 768-pixel pass took 0.052 seconds. The median segment counts were 1,090 for classical, 1,006 for native DeepLSD, 409 for HAWP 512 and 470 for HAWP 768. [Replay and source pins](REPLAY.md) · [Per-frame geometry and hashes](frames.json.gz)

## Floating branch scorecard

Integration revision `c23fd2c`, Appearance Grid with guarded coplanar placement and projected atlas IDs. All rows use the same 100 clean noon Floating Front 100 views. Placement on the other lighting and layout cohorts was unmeasured in this experiment.

| Matched 100-view arm | Strict / facade placement F1 | Strict / facade position + material F1 | Correct / missed / extra | Δ correct / extra |
| --- | ---: | ---: | ---: | ---: |
| Integration baseline, carried forward | 41.16% / 43.33% | 36.31% / 38.23% | 40,763 / 100,809 / 15,719 | — |
| Classical rim repair | 41.16% / 43.33% | 36.31% / 38.23% | 40,763 / 100,809 / 15,719 | 0 / 0 |
| Native DeepLSD rim repair | 41.20% / 43.37% | 36.34% / 38.27% | 40,763 / 100,809 / 15,547 | 0 / −172 |
| HAWP 512 or 768 rim repair | 41.16% / 43.33% | 36.31% / 38.23% | 40,763 / 100,809 / 15,719 | 0 / 0 |

No change from these experiments landed on integration.
