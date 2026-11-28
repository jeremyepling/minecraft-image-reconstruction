# Fixed Front 100 noon, independent grids

Measured 100 screenshots. Fixture SHA-256 `45a1ea6ff7e7ee3059a822201616e9acac8ccaf53e866c4fe09ec516d897440c`. [Measurement definitions](stage-dropoff.md)

## Pooled results

| Role | Run | Disposition | Visible | Masked | Seed | Expanded | Split eligible | Oriented wall | Visible wall faces matched | Matched face IDs | Packed blocks | Strict correct / missed / extra | Strict placement F1 | Facade placement F1 | Strict XYZ + ID F1 | Facade XYZ + ID F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Baseline | Expanded Split-Border | Current default | 135,897 | 128,146 | 1,836 | 16,302 | 16,302 | 15,474 | 8,633 (6.4%) | 3,341 | 78,694 | 25,960 / 115,612 / 52,734 | 23.57% | 24.66% | 4.67% | 4.89% |
| Challenger | Independent grids with photographed appearance | New challenger | 135,897 | 128,146 | 1,836 | 16,302 | 48,612 | 47,773 | 35,958 (26.5%) | 31,442 | 53,458 | 37,798 / 103,774 / 15,660 | 38.76% | 40.84% | 32.17% | 33.90% |
| Experiment | Independent grids with unrestricted footprints | Experimental | 135,897 | 128,146 | 1,836 | 16,302 | 54,080 | 53,240 | 41,078 (30.2%) | 31,673 | 68,504 | 39,765 / 101,807 / 28,739 | 37.86% | 39.72% | 29.19% | 30.64% |
| Experiment | Independent grids with nearby support | Experimental | 135,897 | 128,146 | 1,836 | 16,302 | 49,917 | 49,077 | 36,820 (27.1%) | 31,313 | 55,668 | 38,234 / 103,338 / 17,434 | 38.77% | 40.82% | 31.51% | 33.19% |
| Experiment | Independent grids with atlas-verified footprints | Experimental | 135,897 | 128,146 | 1,836 | 16,302 | 45,461 | 44,623 | 33,418 (24.6%) | 31,442 | 50,536 | 35,511 / 106,061 / 15,025 | 36.97% | 38.98% | 32.67% | 34.46% |
| Experiment | Folded-pixel grid bank | Experimental | 135,897 | 128,146 | 1,836 | 16,302 | 32,194 | 31,354 | 21,723 (16.0%) | 15,988 | 57,663 | 29,099 / 112,473 / 28,564 | 29.21% | 30.73% | 15.99% | 16.83% |
| Experiment | Local texture correspondences | Experimental | 135,897 | 128,146 | 1,836 | 16,302 | 56,541 | 55,868 | 41,741 (30.7%) | 31,539 | 87,638 | 41,748 / 99,824 / 45,890 | 36.43% | 38.06% | 26.53% | 27.74% |

## Each screenshot and run

| Build and view | Run | Visible | Masked | Seed | Expanded | Split eligible | Oriented wall | Visible wall faces matched | Matched face IDs | Packed blocks | Strict correct / missed / extra | Strict placement F1 | Strict exact IDs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| front-001-arcade-full-noon | Expanded Split-Border | 252 | 245 | 6 | 4 | 4 | 4 | 0 (0.0%) | 0 | 563 | 101 / 169 / 462 | 24.25% | 0 |
| front-001-arcade-full-noon | Independent grids with photographed appearance | 252 | 245 | 6 | 4 | 143 | 143 | 132 (52.4%) | 132 | 132 | 132 / 138 / 0 | 65.67% | 132 |
| front-001-arcade-full-noon | Independent grids with unrestricted footprints | 252 | 245 | 6 | 4 | 149 | 149 | 138 (54.8%) | 132 | 138 | 138 / 132 / 0 | 67.65% | 132 |
| front-001-arcade-full-noon | Independent grids with nearby support | 252 | 245 | 6 | 4 | 149 | 149 | 138 (54.8%) | 132 | 138 | 138 / 132 / 0 | 67.65% | 132 |
| front-001-arcade-full-noon | Independent grids with atlas-verified footprints | 252 | 245 | 6 | 4 | 143 | 143 | 132 (52.4%) | 132 | 132 | 132 / 138 / 0 | 65.67% | 132 |
| front-001-arcade-full-noon | Folded-pixel grid bank | 252 | 245 | 6 | 4 | 149 | 149 | 138 (54.8%) | 132 | 138 | 138 / 132 / 0 | 67.65% | 132 |
| front-001-arcade-full-noon | Local texture correspondences | 252 | 245 | 6 | 4 | 37 | 37 | 0 (0.0%) | 0 | 563 | 101 / 169 / 462 | 24.25% | 0 |
| front-002-sawtooth-full-noon | Expanded Split-Border | 889 | 846 | 14 | 126 | 126 | 95 | 71 (8.0%) | 35 | 420 | 181 / 679 / 239 | 28.28% | 33 |
| front-002-sawtooth-full-noon | Independent grids with photographed appearance | 889 | 846 | 14 | 126 | 318 | 287 | 188 (21.1%) | 170 | 191 | 186 / 674 / 5 | 35.39% | 169 |
| front-002-sawtooth-full-noon | Independent grids with unrestricted footprints | 889 | 846 | 14 | 126 | 345 | 314 | 215 (24.2%) | 170 | 330 | 202 / 658 / 128 | 33.95% | 169 |
| front-002-sawtooth-full-noon | Independent grids with nearby support | 889 | 846 | 14 | 126 | 330 | 299 | 200 (22.5%) | 170 | 221 | 186 / 674 / 35 | 34.41% | 169 |
| front-002-sawtooth-full-noon | Independent grids with atlas-verified footprints | 889 | 846 | 14 | 126 | 317 | 286 | 187 (21.0%) | 170 | 188 | 185 / 675 / 3 | 35.31% | 169 |
| front-002-sawtooth-full-noon | Folded-pixel grid bank | 889 | 846 | 14 | 126 | 345 | 314 | 215 (24.2%) | 170 | 330 | 202 / 658 / 128 | 33.95% | 169 |
| front-002-sawtooth-full-noon | Local texture correspondences | 889 | 846 | 14 | 126 | 347 | 316 | 217 (24.4%) | 170 | 330 | 202 / 658 / 128 | 33.95% | 169 |
| front-003-skybridge-full-noon | Expanded Split-Border | 2,832 | 2,699 | 14 | 400 | 400 | 400 | 6 (0.2%) | 0 | 1,643 | 813 / 2,040 / 830 | 36.17% | 57 |
| front-003-skybridge-full-noon | Independent grids with photographed appearance | 2,832 | 2,699 | 14 | 400 | 1,877 | 1,877 | 749 (26.4%) | 682 | 749 | 749 / 2,104 / 0 | 41.59% | 682 |
| front-003-skybridge-full-noon | Independent grids with unrestricted footprints | 2,832 | 2,699 | 14 | 400 | 1,960 | 1,960 | 760 (26.8%) | 682 | 784 | 760 / 2,093 / 24 | 41.79% | 682 |
| front-003-skybridge-full-noon | Independent grids with nearby support | 2,832 | 2,699 | 14 | 400 | 1,943 | 1,943 | 759 (26.8%) | 682 | 782 | 759 / 2,094 / 23 | 41.76% | 682 |
| front-003-skybridge-full-noon | Independent grids with atlas-verified footprints | 2,832 | 2,699 | 14 | 400 | 1,612 | 1,612 | 682 (24.1%) | 682 | 682 | 682 / 2,171 / 0 | 38.59% | 682 |
| front-003-skybridge-full-noon | Folded-pixel grid bank | 2,832 | 2,699 | 14 | 400 | 1,365 | 1,365 | 760 (26.8%) | 663 | 784 | 760 / 2,093 / 24 | 41.79% | 663 |
| front-003-skybridge-full-noon | Local texture correspondences | 2,832 | 2,699 | 14 | 400 | 1,967 | 1,967 | 760 (26.8%) | 682 | 784 | 760 / 2,093 / 24 | 41.79% | 682 |
| front-004-terrace-full-noon | Expanded Split-Border | 99 | 94 | 0 | 13 | 13 | 13 | 1 (1.0%) | 0 | 42 | 42 / 81 / 0 | 50.91% | 18 |
| front-004-terrace-full-noon | Independent grids with photographed appearance | 99 | 94 | 0 | 13 | 64 | 64 | 50 (50.5%) | 50 | 50 | 50 / 73 / 0 | 57.80% | 50 |
| front-004-terrace-full-noon | Independent grids with unrestricted footprints | 99 | 94 | 0 | 13 | 64 | 64 | 50 (50.5%) | 50 | 50 | 50 / 73 / 0 | 57.80% | 50 |
| front-004-terrace-full-noon | Independent grids with nearby support | 99 | 94 | 0 | 13 | 64 | 64 | 50 (50.5%) | 50 | 50 | 50 / 73 / 0 | 57.80% | 50 |
| front-004-terrace-full-noon | Independent grids with atlas-verified footprints | 99 | 94 | 0 | 13 | 64 | 64 | 50 (50.5%) | 50 | 50 | 50 / 73 / 0 | 57.80% | 50 |
| front-004-terrace-full-noon | Folded-pixel grid bank | 99 | 94 | 0 | 13 | 64 | 64 | 50 (50.5%) | 50 | 50 | 50 / 73 / 0 | 57.80% | 50 |
| front-004-terrace-full-noon | Local texture correspondences | 99 | 94 | 0 | 13 | 13 | 13 | 1 (1.0%) | 0 | 42 | 42 / 81 / 0 | 50.91% | 18 |
| front-005-portico-full-noon | Expanded Split-Border | 467 | 452 | 125 | 194 | 194 | 97 | 19 (4.1%) | 16 | 43 | 33 / 390 / 10 | 14.16% | 20 |
| front-005-portico-full-noon | Independent grids with photographed appearance | 467 | 452 | 125 | 194 | 247 | 150 | 34 (7.3%) | 34 | 34 | 34 / 389 / 0 | 14.88% | 34 |
| front-005-portico-full-noon | Independent grids with unrestricted footprints | 467 | 452 | 125 | 194 | 264 | 167 | 37 (7.9%) | 26 | 51 | 34 / 389 / 17 | 14.35% | 16 |
| front-005-portico-full-noon | Independent grids with nearby support | 467 | 452 | 125 | 194 | 259 | 162 | 36 (7.7%) | 22 | 41 | 32 / 391 / 9 | 13.79% | 22 |
| front-005-portico-full-noon | Independent grids with atlas-verified footprints | 467 | 452 | 125 | 194 | 237 | 140 | 34 (7.3%) | 34 | 34 | 34 / 389 / 0 | 14.88% | 34 |
| front-005-portico-full-noon | Folded-pixel grid bank | 467 | 452 | 125 | 194 | 264 | 167 | 37 (7.9%) | 26 | 51 | 34 / 389 / 17 | 14.35% | 16 |
| front-005-portico-full-noon | Local texture correspondences | 467 | 452 | 125 | 194 | 194 | 97 | 19 (4.1%) | 16 | 43 | 33 / 390 / 10 | 14.16% | 20 |
| front-006-bell-tower-full-noon | Expanded Split-Border | 2,541 | 2,495 | 18 | 692 | 692 | 692 | 692 (27.2%) | 278 | 2,531 | 1,063 / 1,442 / 1,468 | 42.22% | 283 |
| front-006-bell-tower-full-noon | Independent grids with photographed appearance | 2,541 | 2,495 | 18 | 692 | 1,131 | 1,131 | 1,131 (44.5%) | 1,089 | 1,259 | 1,100 / 1,405 / 159 | 58.45% | 1,083 |
| front-006-bell-tower-full-noon | Independent grids with unrestricted footprints | 2,541 | 2,495 | 18 | 692 | 1,419 | 1,419 | 1,419 (55.8%) | 1,089 | 2,123 | 1,127 / 1,378 / 996 | 48.70% | 1,083 |
| front-006-bell-tower-full-noon | Independent grids with nearby support | 2,541 | 2,495 | 18 | 692 | 1,191 | 1,191 | 1,191 (46.9%) | 1,089 | 1,273 | 1,126 / 1,379 / 147 | 59.61% | 1,083 |
| front-006-bell-tower-full-noon | Independent grids with atlas-verified footprints | 2,541 | 2,495 | 18 | 692 | 1,090 | 1,090 | 1,090 (42.9%) | 1,089 | 1,121 | 1,083 / 1,422 / 38 | 59.74% | 1,083 |
| front-006-bell-tower-full-noon | Folded-pixel grid bank | 2,541 | 2,495 | 18 | 692 | 692 | 692 | 692 (27.2%) | 278 | 2,531 | 1,063 / 1,442 / 1,468 | 42.22% | 283 |
| front-006-bell-tower-full-noon | Local texture correspondences | 2,541 | 2,495 | 18 | 692 | 1,419 | 1,419 | 1,419 (55.8%) | 1,089 | 2,123 | 1,127 / 1,378 / 996 | 48.70% | 1,083 |
| front-007-viaduct-full-noon | Expanded Split-Border | 173 | 171 | 7 | 39 | 39 | 39 | 24 (13.9%) | 11 | 57 | 36 / 124 / 21 | 33.18% | 12 |
| front-007-viaduct-full-noon | Independent grids with photographed appearance | 173 | 171 | 7 | 39 | 58 | 58 | 54 (31.2%) | 54 | 54 | 54 / 106 / 0 | 50.47% | 54 |
| front-007-viaduct-full-noon | Independent grids with unrestricted footprints | 173 | 171 | 7 | 39 | 58 | 58 | 54 (31.2%) | 54 | 54 | 54 / 106 / 0 | 50.47% | 54 |
| front-007-viaduct-full-noon | Independent grids with nearby support | 173 | 171 | 7 | 39 | 58 | 58 | 54 (31.2%) | 54 | 54 | 54 / 106 / 0 | 50.47% | 54 |
| front-007-viaduct-full-noon | Independent grids with atlas-verified footprints | 173 | 171 | 7 | 39 | 58 | 58 | 54 (31.2%) | 54 | 54 | 54 / 106 / 0 | 50.47% | 54 |
| front-007-viaduct-full-noon | Folded-pixel grid bank | 173 | 171 | 7 | 39 | 58 | 58 | 54 (31.2%) | 54 | 54 | 54 / 106 / 0 | 50.47% | 54 |
| front-007-viaduct-full-noon | Local texture correspondences | 173 | 171 | 7 | 39 | 39 | 39 | 24 (13.9%) | 11 | 57 | 36 / 124 / 21 | 33.18% | 12 |
| front-008-observatory-full-noon | Expanded Split-Border | 676 | 646 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 5,058 | 380 / 339 / 4,678 | 13.16% | 1 |
| front-008-observatory-full-noon | Independent grids with photographed appearance | 676 | 646 | 0 | 0 | 441 | 441 | 380 (56.2%) | 248 | 380 | 380 / 339 / 0 | 69.15% | 248 |
| front-008-observatory-full-noon | Independent grids with unrestricted footprints | 676 | 646 | 0 | 0 | 467 | 467 | 404 (59.8%) | 248 | 432 | 380 / 339 / 52 | 66.03% | 248 |
| front-008-observatory-full-noon | Independent grids with nearby support | 676 | 646 | 0 | 0 | 460 | 460 | 400 (59.2%) | 248 | 409 | 380 / 339 / 29 | 67.38% | 248 |
| front-008-observatory-full-noon | Independent grids with atlas-verified footprints | 676 | 646 | 0 | 0 | 439 | 439 | 380 (56.2%) | 248 | 380 | 380 / 339 / 0 | 69.15% | 248 |
| front-008-observatory-full-noon | Folded-pixel grid bank | 676 | 646 | 0 | 0 | 467 | 467 | 404 (59.8%) | 248 | 432 | 380 / 339 / 52 | 66.03% | 248 |
| front-008-observatory-full-noon | Local texture correspondences | 676 | 646 | 0 | 0 | 469 | 469 | 406 (60.1%) | 253 | 434 | 380 / 339 / 54 | 65.92% | 252 |
| front-009-gatehouse-full-noon | Expanded Split-Border | 4,392 | 4,183 | 49 | 1,341 | 1,341 | 1,341 | 367 (8.4%) | 96 | 1,144 | 970 / 3,889 / 174 | 32.32% | 174 |
| front-009-gatehouse-full-noon | Independent grids with photographed appearance | 4,392 | 4,183 | 49 | 1,341 | 1,348 | 1,348 | 367 (8.4%) | 96 | 1,144 | 970 / 3,889 / 174 | 32.32% | 174 |
| front-009-gatehouse-full-noon | Independent grids with unrestricted footprints | 4,392 | 4,183 | 49 | 1,341 | 1,364 | 1,364 | 367 (8.4%) | 96 | 1,144 | 970 / 3,889 / 174 | 32.32% | 174 |
| front-009-gatehouse-full-noon | Independent grids with nearby support | 4,392 | 4,183 | 49 | 1,341 | 1,364 | 1,364 | 367 (8.4%) | 96 | 1,144 | 970 / 3,889 / 174 | 32.32% | 174 |
| front-009-gatehouse-full-noon | Independent grids with atlas-verified footprints | 4,392 | 4,183 | 49 | 1,341 | 1,337 | 1,337 | 367 (8.4%) | 96 | 1,144 | 970 / 3,889 / 174 | 32.32% | 174 |
| front-009-gatehouse-full-noon | Folded-pixel grid bank | 4,392 | 4,183 | 49 | 1,341 | 1,364 | 1,364 | 367 (8.4%) | 96 | 1,144 | 970 / 3,889 / 174 | 32.32% | 174 |
| front-009-gatehouse-full-noon | Local texture correspondences | 4,392 | 4,183 | 49 | 1,341 | 1,364 | 1,364 | 367 (8.4%) | 96 | 1,144 | 970 / 3,889 / 174 | 32.32% | 174 |
| front-010-gabled-hall-full-noon | Expanded Split-Border | 159 | 158 | 35 | 68 | 68 | 63 | 0 (0.0%) | 0 | 558 | 56 / 80 / 502 | 16.14% | 1 |
| front-010-gabled-hall-full-noon | Independent grids with photographed appearance | 159 | 158 | 35 | 68 | 86 | 81 | 0 (0.0%) | 0 | 558 | 56 / 80 / 502 | 16.14% | 1 |
| front-010-gabled-hall-full-noon | Independent grids with unrestricted footprints | 159 | 158 | 35 | 68 | 86 | 81 | 0 (0.0%) | 0 | 558 | 56 / 80 / 502 | 16.14% | 1 |
| front-010-gabled-hall-full-noon | Independent grids with nearby support | 159 | 158 | 35 | 68 | 86 | 81 | 0 (0.0%) | 0 | 558 | 56 / 80 / 502 | 16.14% | 1 |
| front-010-gabled-hall-full-noon | Independent grids with atlas-verified footprints | 159 | 158 | 35 | 68 | 86 | 81 | 0 (0.0%) | 0 | 558 | 56 / 80 / 502 | 16.14% | 1 |
| front-010-gabled-hall-full-noon | Folded-pixel grid bank | 159 | 158 | 35 | 68 | 86 | 81 | 0 (0.0%) | 0 | 558 | 56 / 80 / 502 | 16.14% | 1 |
| front-010-gabled-hall-full-noon | Local texture correspondences | 159 | 158 | 35 | 68 | 49 | 44 | 0 (0.0%) | 0 | 558 | 56 / 80 / 502 | 16.14% | 1 |
| front-011-crane-full-noon | Expanded Split-Border | 241 | 238 | 34 | 82 | 82 | 82 | 43 (17.8%) | 25 | 108 | 69 / 187 / 39 | 37.91% | 33 |
| front-011-crane-full-noon | Independent grids with photographed appearance | 241 | 238 | 34 | 82 | 181 | 181 | 164 (68.0%) | 163 | 175 | 175 / 81 / 0 | 81.21% | 170 |
| front-011-crane-full-noon | Independent grids with unrestricted footprints | 241 | 238 | 34 | 82 | 181 | 181 | 164 (68.0%) | 163 | 175 | 175 / 81 / 0 | 81.21% | 170 |
| front-011-crane-full-noon | Independent grids with nearby support | 241 | 238 | 34 | 82 | 181 | 181 | 164 (68.0%) | 163 | 175 | 175 / 81 / 0 | 81.21% | 170 |
| front-011-crane-full-noon | Independent grids with atlas-verified footprints | 241 | 238 | 34 | 82 | 180 | 180 | 163 (67.6%) | 163 | 174 | 174 / 82 / 0 | 80.93% | 170 |
| front-011-crane-full-noon | Folded-pixel grid bank | 241 | 238 | 34 | 82 | 181 | 181 | 164 (68.0%) | 157 | 174 | 174 / 82 / 0 | 80.93% | 160 |
| front-011-crane-full-noon | Local texture correspondences | 241 | 238 | 34 | 82 | 181 | 181 | 164 (68.0%) | 163 | 175 | 175 / 81 / 0 | 81.21% | 170 |
| front-012-water-tower-full-noon | Expanded Split-Border | 2,237 | 2,058 | 20 | 294 | 294 | 294 | 242 (10.8%) | 52 | 1,008 | 719 / 1,472 / 289 | 44.95% | 53 |
| front-012-water-tower-full-noon | Independent grids with photographed appearance | 2,237 | 2,058 | 20 | 294 | 989 | 989 | 937 (41.9%) | 709 | 940 | 936 / 1,255 / 4 | 59.79% | 709 |
| front-012-water-tower-full-noon | Independent grids with unrestricted footprints | 2,237 | 2,058 | 20 | 294 | 1,043 | 1,043 | 991 (44.3%) | 709 | 1,140 | 955 / 1,236 / 185 | 57.34% | 709 |
| front-012-water-tower-full-noon | Independent grids with nearby support | 2,237 | 2,058 | 20 | 294 | 911 | 911 | 859 (38.4%) | 709 | 896 | 857 / 1,334 / 39 | 55.52% | 709 |
| front-012-water-tower-full-noon | Independent grids with atlas-verified footprints | 2,237 | 2,058 | 20 | 294 | 764 | 764 | 712 (31.8%) | 709 | 712 | 711 / 1,480 / 1 | 48.98% | 709 |
| front-012-water-tower-full-noon | Folded-pixel grid bank | 2,237 | 2,058 | 20 | 294 | 1,043 | 1,043 | 991 (44.3%) | 709 | 1,140 | 955 / 1,236 / 185 | 57.34% | 709 |
| front-012-water-tower-full-noon | Local texture correspondences | 2,237 | 2,058 | 20 | 294 | 1,045 | 1,045 | 993 (44.4%) | 741 | 1,138 | 956 / 1,235 / 182 | 57.43% | 741 |
| front-013-windmill-full-noon | Expanded Split-Border | 92 | 90 | 8 | 31 | 31 | 31 | 23 (25.0%) | 9 | 40 | 32 / 45 / 8 | 54.70% | 12 |
| front-013-windmill-full-noon | Independent grids with photographed appearance | 92 | 90 | 8 | 31 | 50 | 50 | 42 (45.7%) | 42 | 42 | 42 / 35 / 0 | 70.59% | 42 |
| front-013-windmill-full-noon | Independent grids with unrestricted footprints | 92 | 90 | 8 | 31 | 50 | 50 | 42 (45.7%) | 42 | 45 | 42 / 35 / 3 | 68.85% | 42 |
| front-013-windmill-full-noon | Independent grids with nearby support | 92 | 90 | 8 | 31 | 50 | 50 | 42 (45.7%) | 42 | 45 | 42 / 35 / 3 | 68.85% | 42 |
| front-013-windmill-full-noon | Independent grids with atlas-verified footprints | 92 | 90 | 8 | 31 | 50 | 50 | 42 (45.7%) | 42 | 42 | 42 / 35 / 0 | 70.59% | 42 |
| front-013-windmill-full-noon | Folded-pixel grid bank | 92 | 90 | 8 | 31 | 50 | 50 | 42 (45.7%) | 42 | 45 | 42 / 35 / 3 | 68.85% | 42 |
| front-013-windmill-full-noon | Local texture correspondences | 92 | 90 | 8 | 31 | 8 | 8 | 0 (0.0%) | 0 | 506 | 50 / 27 / 456 | 17.15% | 0 |
| front-014-vault-full-noon | Expanded Split-Border | 200 | 191 | 2 | 3 | 3 | 3 | 0 (0.0%) | 0 | 116 | 40 / 182 / 76 | 23.67% | 0 |
| front-014-vault-full-noon | Independent grids with photographed appearance | 200 | 191 | 2 | 3 | 36 | 36 | 27 (13.5%) | 26 | 27 | 27 / 195 / 0 | 21.69% | 26 |
| front-014-vault-full-noon | Independent grids with unrestricted footprints | 200 | 191 | 2 | 3 | 45 | 45 | 31 (15.5%) | 26 | 31 | 31 / 191 / 0 | 24.51% | 26 |
| front-014-vault-full-noon | Independent grids with nearby support | 200 | 191 | 2 | 3 | 44 | 44 | 31 (15.5%) | 26 | 31 | 31 / 191 / 0 | 24.51% | 26 |
| front-014-vault-full-noon | Independent grids with atlas-verified footprints | 200 | 191 | 2 | 3 | 36 | 36 | 27 (13.5%) | 26 | 27 | 27 / 195 / 0 | 21.69% | 26 |
| front-014-vault-full-noon | Folded-pixel grid bank | 200 | 191 | 2 | 3 | 45 | 45 | 31 (15.5%) | 26 | 31 | 31 / 191 / 0 | 24.51% | 26 |
| front-014-vault-full-noon | Local texture correspondences | 200 | 191 | 2 | 3 | 3 | 3 | 0 (0.0%) | 0 | 692 | 49 / 173 / 643 | 10.72% | 0 |
| front-015-arcade-full-noon | Expanded Split-Border | 4,443 | 4,187 | 1 | 196 | 196 | 196 | 196 (4.4%) | 31 | 1,084 | 839 / 3,631 / 245 | 30.21% | 60 |
| front-015-arcade-full-noon | Independent grids with photographed appearance | 4,443 | 4,187 | 1 | 196 | 1,461 | 1,461 | 1,461 (32.9%) | 1,405 | 1,461 | 1,461 / 3,009 / 0 | 49.27% | 1,405 |
| front-015-arcade-full-noon | Independent grids with unrestricted footprints | 4,443 | 4,187 | 1 | 196 | 1,538 | 1,538 | 1,538 (34.6%) | 1,405 | 1,662 | 1,533 / 2,937 / 129 | 50.00% | 1,405 |
| front-015-arcade-full-noon | Independent grids with nearby support | 4,443 | 4,187 | 1 | 196 | 1,534 | 1,534 | 1,534 (34.5%) | 1,405 | 1,588 | 1,533 / 2,937 / 55 | 50.61% | 1,405 |
| front-015-arcade-full-noon | Independent grids with atlas-verified footprints | 4,443 | 4,187 | 1 | 196 | 1,421 | 1,421 | 1,421 (32.0%) | 1,405 | 1,421 | 1,421 / 3,049 / 0 | 48.24% | 1,405 |
| front-015-arcade-full-noon | Folded-pixel grid bank | 4,443 | 4,187 | 1 | 196 | 1,535 | 1,535 | 1,535 (34.5%) | 1,407 | 1,659 | 1,530 / 2,940 / 129 | 49.93% | 1,407 |
| front-015-arcade-full-noon | Local texture correspondences | 4,443 | 4,187 | 1 | 196 | 1,538 | 1,538 | 1,538 (34.6%) | 1,405 | 1,662 | 1,533 / 2,937 / 129 | 50.00% | 1,405 |
| front-016-sawtooth-full-noon | Expanded Split-Border | 181 | 175 | 26 | 79 | 79 | 79 | 25 (13.8%) | 18 | 25 | 25 / 129 / 0 | 27.93% | 18 |
| front-016-sawtooth-full-noon | Independent grids with photographed appearance | 181 | 175 | 26 | 79 | 79 | 79 | 25 (13.8%) | 25 | 25 | 25 / 129 / 0 | 27.93% | 25 |
| front-016-sawtooth-full-noon | Independent grids with unrestricted footprints | 181 | 175 | 26 | 79 | 79 | 79 | 25 (13.8%) | 25 | 25 | 25 / 129 / 0 | 27.93% | 25 |
| front-016-sawtooth-full-noon | Independent grids with nearby support | 181 | 175 | 26 | 79 | 79 | 79 | 25 (13.8%) | 25 | 25 | 25 / 129 / 0 | 27.93% | 25 |
| front-016-sawtooth-full-noon | Independent grids with atlas-verified footprints | 181 | 175 | 26 | 79 | 79 | 79 | 25 (13.8%) | 25 | 25 | 25 / 129 / 0 | 27.93% | 25 |
| front-016-sawtooth-full-noon | Folded-pixel grid bank | 181 | 175 | 26 | 79 | 79 | 79 | 25 (13.8%) | 25 | 25 | 25 / 129 / 0 | 27.93% | 25 |
| front-016-sawtooth-full-noon | Local texture correspondences | 181 | 175 | 26 | 79 | 79 | 79 | 25 (13.8%) | 18 | 25 | 25 / 129 / 0 | 27.93% | 18 |
| front-017-skybridge-full-noon | Expanded Split-Border | 775 | 716 | 2 | 83 | 83 | 83 | 80 (10.3%) | 42 | 735 | 217 / 578 / 518 | 28.37% | 48 |
| front-017-skybridge-full-noon | Independent grids with photographed appearance | 775 | 716 | 2 | 83 | 322 | 322 | 319 (41.2%) | 318 | 319 | 318 / 477 / 1 | 57.09% | 318 |
| front-017-skybridge-full-noon | Independent grids with unrestricted footprints | 775 | 716 | 2 | 83 | 359 | 359 | 356 (45.9%) | 318 | 436 | 318 / 477 / 118 | 51.67% | 318 |
| front-017-skybridge-full-noon | Independent grids with nearby support | 775 | 716 | 2 | 83 | 328 | 328 | 325 (41.9%) | 318 | 357 | 318 / 477 / 39 | 55.21% | 318 |
| front-017-skybridge-full-noon | Independent grids with atlas-verified footprints | 775 | 716 | 2 | 83 | 322 | 322 | 319 (41.2%) | 318 | 319 | 318 / 477 / 1 | 57.09% | 318 |
| front-017-skybridge-full-noon | Folded-pixel grid bank | 775 | 716 | 2 | 83 | 359 | 359 | 356 (45.9%) | 318 | 436 | 318 / 477 / 118 | 51.67% | 318 |
| front-017-skybridge-full-noon | Local texture correspondences | 775 | 716 | 2 | 83 | 359 | 359 | 356 (45.9%) | 318 | 436 | 318 / 477 / 118 | 51.67% | 318 |
| front-018-terrace-full-noon | Expanded Split-Border | 3,709 | 2,897 | 5 | 11 | 11 | 11 | 0 (0.0%) | 0 | 107 | 107 / 3,953 / 0 | 5.14% | 11 |
| front-018-terrace-full-noon | Independent grids with photographed appearance | 3,709 | 2,897 | 5 | 11 | 11 | 11 | 0 (0.0%) | 0 | 107 | 107 / 3,953 / 0 | 5.14% | 11 |
| front-018-terrace-full-noon | Independent grids with unrestricted footprints | 3,709 | 2,897 | 5 | 11 | 11 | 11 | 0 (0.0%) | 0 | 107 | 107 / 3,953 / 0 | 5.14% | 11 |
| front-018-terrace-full-noon | Independent grids with nearby support | 3,709 | 2,897 | 5 | 11 | 11 | 11 | 0 (0.0%) | 0 | 107 | 107 / 3,953 / 0 | 5.14% | 11 |
| front-018-terrace-full-noon | Independent grids with atlas-verified footprints | 3,709 | 2,897 | 5 | 11 | 11 | 11 | 0 (0.0%) | 0 | 107 | 107 / 3,953 / 0 | 5.14% | 11 |
| front-018-terrace-full-noon | Folded-pixel grid bank | 3,709 | 2,897 | 5 | 11 | 11 | 11 | 0 (0.0%) | 0 | 107 | 107 / 3,953 / 0 | 5.14% | 11 |
| front-018-terrace-full-noon | Local texture correspondences | 3,709 | 2,897 | 5 | 11 | 11 | 11 | 0 (0.0%) | 0 | 107 | 107 / 3,953 / 0 | 5.14% | 11 |
| front-019-portico-full-noon | Expanded Split-Border | 104 | 95 | 10 | 43 | 43 | 43 | 0 (0.0%) | 0 | 1,203 | 22 / 81 / 1,181 | 3.37% | 0 |
| front-019-portico-full-noon | Independent grids with photographed appearance | 104 | 95 | 10 | 43 | 30 | 30 | 0 (0.0%) | 0 | 1,203 | 22 / 81 / 1,181 | 3.37% | 0 |
| front-019-portico-full-noon | Independent grids with unrestricted footprints | 104 | 95 | 10 | 43 | 30 | 30 | 0 (0.0%) | 0 | 1,203 | 22 / 81 / 1,181 | 3.37% | 0 |
| front-019-portico-full-noon | Independent grids with nearby support | 104 | 95 | 10 | 43 | 30 | 30 | 0 (0.0%) | 0 | 1,203 | 22 / 81 / 1,181 | 3.37% | 0 |
| front-019-portico-full-noon | Independent grids with atlas-verified footprints | 104 | 95 | 10 | 43 | 29 | 29 | 0 (0.0%) | 0 | 1,203 | 22 / 81 / 1,181 | 3.37% | 0 |
| front-019-portico-full-noon | Folded-pixel grid bank | 104 | 95 | 10 | 43 | 30 | 30 | 0 (0.0%) | 0 | 1,203 | 22 / 81 / 1,181 | 3.37% | 0 |
| front-019-portico-full-noon | Local texture correspondences | 104 | 95 | 10 | 43 | 43 | 43 | 0 (0.0%) | 0 | 1,203 | 22 / 81 / 1,181 | 3.37% | 0 |
| front-020-bell-tower-full-noon | Expanded Split-Border | 587 | 567 | 0 | 51 | 51 | 51 | 51 (8.7%) | 9 | 2,032 | 255 / 394 / 1,777 | 19.02% | 6 |
| front-020-bell-tower-full-noon | Independent grids with photographed appearance | 587 | 567 | 0 | 51 | 224 | 224 | 224 (38.2%) | 215 | 233 | 221 / 428 / 12 | 50.11% | 215 |
| front-020-bell-tower-full-noon | Independent grids with unrestricted footprints | 587 | 567 | 0 | 51 | 245 | 245 | 245 (41.7%) | 215 | 430 | 221 / 428 / 209 | 40.96% | 215 |
| front-020-bell-tower-full-noon | Independent grids with nearby support | 587 | 567 | 0 | 51 | 245 | 245 | 245 (41.7%) | 215 | 270 | 221 / 428 / 49 | 48.10% | 215 |
| front-020-bell-tower-full-noon | Independent grids with atlas-verified footprints | 587 | 567 | 0 | 51 | 220 | 220 | 220 (37.5%) | 215 | 225 | 218 / 431 / 7 | 49.89% | 215 |
| front-020-bell-tower-full-noon | Folded-pixel grid bank | 587 | 567 | 0 | 51 | 245 | 245 | 245 (41.7%) | 215 | 430 | 221 / 428 / 209 | 40.96% | 215 |
| front-020-bell-tower-full-noon | Local texture correspondences | 587 | 567 | 0 | 51 | 51 | 51 | 51 (8.7%) | 9 | 2,032 | 255 / 394 / 1,777 | 19.02% | 6 |
| front-021-viaduct-full-noon | Expanded Split-Border | 4,994 | 4,585 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-021-viaduct-full-noon | Independent grids with photographed appearance | 4,994 | 4,585 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-021-viaduct-full-noon | Independent grids with unrestricted footprints | 4,994 | 4,585 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-021-viaduct-full-noon | Independent grids with nearby support | 4,994 | 4,585 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-021-viaduct-full-noon | Independent grids with atlas-verified footprints | 4,994 | 4,585 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-021-viaduct-full-noon | Folded-pixel grid bank | 4,994 | 4,585 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-021-viaduct-full-noon | Local texture correspondences | 4,994 | 4,585 | 0 | 0 | 2,077 | 2,077 | 2,077 (41.6%) | 1,436 | 2,229 | 2,060 / 3,103 / 169 | 55.74% | 1,436 |
| front-022-observatory-full-noon | Expanded Split-Border | 73 | 70 | 18 | 33 | 33 | 33 | 0 (0.0%) | 0 | 347 | 25 / 49 / 322 | 11.88% | 0 |
| front-022-observatory-full-noon | Independent grids with photographed appearance | 73 | 70 | 18 | 33 | 33 | 33 | 0 (0.0%) | 0 | 347 | 25 / 49 / 322 | 11.88% | 0 |
| front-022-observatory-full-noon | Independent grids with unrestricted footprints | 73 | 70 | 18 | 33 | 33 | 33 | 0 (0.0%) | 0 | 347 | 25 / 49 / 322 | 11.88% | 0 |
| front-022-observatory-full-noon | Independent grids with nearby support | 73 | 70 | 18 | 33 | 33 | 33 | 0 (0.0%) | 0 | 347 | 25 / 49 / 322 | 11.88% | 0 |
| front-022-observatory-full-noon | Independent grids with atlas-verified footprints | 73 | 70 | 18 | 33 | 33 | 33 | 0 (0.0%) | 0 | 347 | 25 / 49 / 322 | 11.88% | 0 |
| front-022-observatory-full-noon | Folded-pixel grid bank | 73 | 70 | 18 | 33 | 33 | 33 | 0 (0.0%) | 0 | 347 | 25 / 49 / 322 | 11.88% | 0 |
| front-022-observatory-full-noon | Local texture correspondences | 73 | 70 | 18 | 33 | 33 | 33 | 0 (0.0%) | 0 | 347 | 25 / 49 / 322 | 11.88% | 0 |
| front-023-gatehouse-full-noon | Expanded Split-Border | 419 | 404 | 29 | 155 | 155 | 155 | 0 (0.0%) | 0 | 106 | 63 / 303 / 43 | 26.69% | 3 |
| front-023-gatehouse-full-noon | Independent grids with photographed appearance | 419 | 404 | 29 | 155 | 163 | 163 | 0 (0.0%) | 0 | 106 | 63 / 303 / 43 | 26.69% | 3 |
| front-023-gatehouse-full-noon | Independent grids with unrestricted footprints | 419 | 404 | 29 | 155 | 194 | 194 | 0 (0.0%) | 0 | 106 | 63 / 303 / 43 | 26.69% | 3 |
| front-023-gatehouse-full-noon | Independent grids with nearby support | 419 | 404 | 29 | 155 | 171 | 171 | 0 (0.0%) | 0 | 106 | 63 / 303 / 43 | 26.69% | 3 |
| front-023-gatehouse-full-noon | Independent grids with atlas-verified footprints | 419 | 404 | 29 | 155 | 155 | 155 | 0 (0.0%) | 0 | 106 | 63 / 303 / 43 | 26.69% | 3 |
| front-023-gatehouse-full-noon | Folded-pixel grid bank | 419 | 404 | 29 | 155 | 194 | 194 | 0 (0.0%) | 0 | 106 | 63 / 303 / 43 | 26.69% | 3 |
| front-023-gatehouse-full-noon | Local texture correspondences | 419 | 404 | 29 | 155 | 156 | 156 | 0 (0.0%) | 0 | 106 | 63 / 303 / 43 | 26.69% | 3 |
| front-024-gabled-hall-full-noon | Expanded Split-Border | 3,218 | 3,080 | 8 | 351 | 351 | 351 | 351 (10.9%) | 56 | 1,468 | 1,021 / 2,210 / 447 | 43.46% | 94 |
| front-024-gabled-hall-full-noon | Independent grids with photographed appearance | 3,218 | 3,080 | 8 | 351 | 2,113 | 2,113 | 1,069 (33.2%) | 1,034 | 1,069 | 1,069 / 2,162 / 0 | 49.72% | 1,034 |
| front-024-gabled-hall-full-noon | Independent grids with unrestricted footprints | 3,218 | 3,080 | 8 | 351 | 2,228 | 2,228 | 1,131 (35.1%) | 922 | 1,158 | 1,075 / 2,156 / 83 | 48.99% | 922 |
| front-024-gabled-hall-full-noon | Independent grids with nearby support | 3,218 | 3,080 | 8 | 351 | 2,223 | 2,223 | 1,127 (35.0%) | 922 | 1,154 | 1,071 / 2,160 / 83 | 48.85% | 922 |
| front-024-gabled-hall-full-noon | Independent grids with atlas-verified footprints | 3,218 | 3,080 | 8 | 351 | 2,065 | 2,065 | 1,048 (32.6%) | 1,034 | 1,048 | 1,048 / 2,183 / 0 | 48.98% | 1,034 |
| front-024-gabled-hall-full-noon | Folded-pixel grid bank | 3,218 | 3,080 | 8 | 351 | 2,229 | 2,229 | 1,131 (35.1%) | 922 | 1,158 | 1,075 / 2,156 / 83 | 48.99% | 922 |
| front-024-gabled-hall-full-noon | Local texture correspondences | 3,218 | 3,080 | 8 | 351 | 2,229 | 2,229 | 1,132 (35.2%) | 941 | 1,159 | 1,076 / 2,155 / 83 | 49.02% | 941 |
| front-025-crane-full-noon | Expanded Split-Border | 64 | 64 | 3 | 5 | 5 | 5 | 0 (0.0%) | 0 | 10 | 9 / 42 / 1 | 29.51% | 0 |
| front-025-crane-full-noon | Independent grids with photographed appearance | 64 | 64 | 3 | 5 | 5 | 5 | 0 (0.0%) | 0 | 10 | 9 / 42 / 1 | 29.51% | 0 |
| front-025-crane-full-noon | Independent grids with unrestricted footprints | 64 | 64 | 3 | 5 | 5 | 5 | 0 (0.0%) | 0 | 10 | 9 / 42 / 1 | 29.51% | 0 |
| front-025-crane-full-noon | Independent grids with nearby support | 64 | 64 | 3 | 5 | 5 | 5 | 0 (0.0%) | 0 | 10 | 9 / 42 / 1 | 29.51% | 0 |
| front-025-crane-full-noon | Independent grids with atlas-verified footprints | 64 | 64 | 3 | 5 | 5 | 5 | 0 (0.0%) | 0 | 10 | 9 / 42 / 1 | 29.51% | 0 |
| front-025-crane-full-noon | Folded-pixel grid bank | 64 | 64 | 3 | 5 | 5 | 5 | 0 (0.0%) | 0 | 10 | 9 / 42 / 1 | 29.51% | 0 |
| front-025-crane-full-noon | Local texture correspondences | 64 | 64 | 3 | 5 | 5 | 5 | 0 (0.0%) | 0 | 10 | 9 / 42 / 1 | 29.51% | 0 |
| front-026-water-tower-full-noon | Expanded Split-Border | 542 | 509 | 25 | 162 | 162 | 162 | 150 (27.7%) | 66 | 333 | 201 / 317 / 132 | 47.24% | 87 |
| front-026-water-tower-full-noon | Independent grids with photographed appearance | 542 | 509 | 25 | 162 | 235 | 235 | 223 (41.1%) | 199 | 223 | 223 / 295 / 0 | 60.19% | 199 |
| front-026-water-tower-full-noon | Independent grids with unrestricted footprints | 542 | 509 | 25 | 162 | 252 | 252 | 240 (44.3%) | 199 | 300 | 223 / 295 / 77 | 54.52% | 199 |
| front-026-water-tower-full-noon | Independent grids with nearby support | 542 | 509 | 25 | 162 | 239 | 239 | 227 (41.9%) | 199 | 250 | 223 / 295 / 27 | 58.07% | 199 |
| front-026-water-tower-full-noon | Independent grids with atlas-verified footprints | 542 | 509 | 25 | 162 | 235 | 235 | 223 (41.1%) | 199 | 223 | 223 / 295 / 0 | 60.19% | 199 |
| front-026-water-tower-full-noon | Folded-pixel grid bank | 542 | 509 | 25 | 162 | 252 | 252 | 240 (44.3%) | 199 | 300 | 223 / 295 / 77 | 54.52% | 199 |
| front-026-water-tower-full-noon | Local texture correspondences | 542 | 509 | 25 | 162 | 252 | 252 | 240 (44.3%) | 199 | 299 | 223 / 295 / 76 | 54.59% | 199 |
| front-027-windmill-full-noon | Expanded Split-Border | 2,152 | 1,980 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 2,042 / 0 | 0.00% | 0 |
| front-027-windmill-full-noon | Independent grids with photographed appearance | 2,152 | 1,980 | 0 | 0 | 921 | 921 | 921 (42.8%) | 666 | 924 | 911 / 1,131 / 13 | 61.43% | 664 |
| front-027-windmill-full-noon | Independent grids with unrestricted footprints | 2,152 | 1,980 | 0 | 0 | 1,193 | 1,193 | 1,193 (55.4%) | 666 | 1,601 | 1,162 / 880 / 439 | 63.79% | 664 |
| front-027-windmill-full-noon | Independent grids with nearby support | 2,152 | 1,980 | 0 | 0 | 913 | 913 | 913 (42.4%) | 666 | 940 | 908 / 1,134 / 32 | 60.90% | 664 |
| front-027-windmill-full-noon | Independent grids with atlas-verified footprints | 2,152 | 1,980 | 0 | 0 | 693 | 693 | 693 (32.2%) | 666 | 694 | 691 / 1,351 / 3 | 50.51% | 664 |
| front-027-windmill-full-noon | Folded-pixel grid bank | 2,152 | 1,980 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 2,042 / 0 | 0.00% | 0 |
| front-027-windmill-full-noon | Local texture correspondences | 2,152 | 1,980 | 0 | 0 | 1,193 | 1,193 | 1,193 (55.4%) | 666 | 1,601 | 1,162 / 880 / 439 | 63.79% | 664 |
| front-028-vault-full-noon | Expanded Split-Border | 142 | 140 | 2 | 5 | 5 | 5 | 0 (0.0%) | 0 | 220 | 26 / 133 / 194 | 13.72% | 0 |
| front-028-vault-full-noon | Independent grids with photographed appearance | 142 | 140 | 2 | 5 | 25 | 25 | 0 (0.0%) | 0 | 220 | 26 / 133 / 194 | 13.72% | 0 |
| front-028-vault-full-noon | Independent grids with unrestricted footprints | 142 | 140 | 2 | 5 | 26 | 26 | 0 (0.0%) | 0 | 220 | 26 / 133 / 194 | 13.72% | 0 |
| front-028-vault-full-noon | Independent grids with nearby support | 142 | 140 | 2 | 5 | 26 | 26 | 0 (0.0%) | 0 | 220 | 26 / 133 / 194 | 13.72% | 0 |
| front-028-vault-full-noon | Independent grids with atlas-verified footprints | 142 | 140 | 2 | 5 | 25 | 25 | 0 (0.0%) | 0 | 220 | 26 / 133 / 194 | 13.72% | 0 |
| front-028-vault-full-noon | Folded-pixel grid bank | 142 | 140 | 2 | 5 | 26 | 26 | 0 (0.0%) | 0 | 220 | 26 / 133 / 194 | 13.72% | 0 |
| front-028-vault-full-noon | Local texture correspondences | 142 | 140 | 2 | 5 | 5 | 5 | 0 (0.0%) | 0 | 220 | 26 / 133 / 194 | 13.72% | 0 |
| front-029-arcade-full-noon | Expanded Split-Border | 714 | 678 | 46 | 202 | 202 | 202 | 79 (11.1%) | 48 | 367 | 169 / 480 / 198 | 33.27% | 57 |
| front-029-arcade-full-noon | Independent grids with photographed appearance | 714 | 678 | 46 | 202 | 371 | 371 | 331 (46.4%) | 307 | 435 | 263 / 386 / 172 | 48.52% | 263 |
| front-029-arcade-full-noon | Independent grids with unrestricted footprints | 714 | 678 | 46 | 202 | 375 | 375 | 331 (46.4%) | 307 | 443 | 263 / 386 / 180 | 48.17% | 263 |
| front-029-arcade-full-noon | Independent grids with nearby support | 714 | 678 | 46 | 202 | 371 | 371 | 331 (46.4%) | 307 | 443 | 263 / 386 / 180 | 48.17% | 263 |
| front-029-arcade-full-noon | Independent grids with atlas-verified footprints | 714 | 678 | 46 | 202 | 371 | 371 | 331 (46.4%) | 307 | 435 | 263 / 386 / 172 | 48.52% | 263 |
| front-029-arcade-full-noon | Folded-pixel grid bank | 714 | 678 | 46 | 202 | 375 | 375 | 331 (46.4%) | 307 | 443 | 263 / 386 / 180 | 48.17% | 263 |
| front-029-arcade-full-noon | Local texture correspondences | 714 | 678 | 46 | 202 | 435 | 435 | 383 (53.6%) | 350 | 498 | 315 / 334 / 183 | 54.93% | 306 |
| front-030-sawtooth-full-noon | Expanded Split-Border | 3,797 | 3,685 | 6 | 362 | 362 | 362 | 62 (1.6%) | 14 | 1,601 | 586 / 3,149 / 1,015 | 21.96% | 47 |
| front-030-sawtooth-full-noon | Independent grids with photographed appearance | 3,797 | 3,685 | 6 | 362 | 1,095 | 1,095 | 710 (18.7%) | 629 | 715 | 704 / 3,031 / 11 | 31.64% | 598 |
| front-030-sawtooth-full-noon | Independent grids with unrestricted footprints | 3,797 | 3,685 | 6 | 362 | 1,318 | 1,318 | 873 (23.0%) | 629 | 1,244 | 765 / 2,970 / 479 | 30.73% | 591 |
| front-030-sawtooth-full-noon | Independent grids with nearby support | 3,797 | 3,685 | 6 | 362 | 1,174 | 1,174 | 764 (20.1%) | 629 | 804 | 735 / 3,000 / 69 | 32.39% | 598 |
| front-030-sawtooth-full-noon | Independent grids with atlas-verified footprints | 3,797 | 3,685 | 6 | 362 | 994 | 994 | 654 (17.2%) | 629 | 656 | 651 / 3,084 / 5 | 29.65% | 598 |
| front-030-sawtooth-full-noon | Folded-pixel grid bank | 3,797 | 3,685 | 6 | 362 | 362 | 362 | 62 (1.6%) | 14 | 1,601 | 586 / 3,149 / 1,015 | 21.96% | 47 |
| front-030-sawtooth-full-noon | Local texture correspondences | 3,797 | 3,685 | 6 | 362 | 1,662 | 1,662 | 873 (23.0%) | 629 | 1,244 | 765 / 2,970 / 479 | 30.73% | 591 |
| front-031-skybridge-full-noon | Expanded Split-Border | 112 | 110 | 9 | 34 | 34 | 34 | 17 (15.2%) | 3 | 32 | 17 / 87 / 15 | 25.00% | 8 |
| front-031-skybridge-full-noon | Independent grids with photographed appearance | 112 | 110 | 9 | 34 | 61 | 61 | 30 (26.8%) | 30 | 30 | 30 / 74 / 0 | 44.78% | 30 |
| front-031-skybridge-full-noon | Independent grids with unrestricted footprints | 112 | 110 | 9 | 34 | 69 | 69 | 30 (26.8%) | 22 | 35 | 22 / 82 / 13 | 31.65% | 22 |
| front-031-skybridge-full-noon | Independent grids with nearby support | 112 | 110 | 9 | 34 | 63 | 63 | 30 (26.8%) | 30 | 30 | 30 / 74 / 0 | 44.78% | 30 |
| front-031-skybridge-full-noon | Independent grids with atlas-verified footprints | 112 | 110 | 9 | 34 | 61 | 61 | 30 (26.8%) | 30 | 30 | 30 / 74 / 0 | 44.78% | 30 |
| front-031-skybridge-full-noon | Folded-pixel grid bank | 112 | 110 | 9 | 34 | 69 | 69 | 30 (26.8%) | 22 | 35 | 22 / 82 / 13 | 31.65% | 22 |
| front-031-skybridge-full-noon | Local texture correspondences | 112 | 110 | 9 | 34 | 34 | 34 | 17 (15.2%) | 3 | 32 | 17 / 87 / 15 | 25.00% | 8 |
| front-032-terrace-full-noon | Expanded Split-Border | 356 | 346 | 0 | 186 | 186 | 186 | 136 (38.2%) | 109 | 175 | 120 / 285 / 55 | 41.38% | 101 |
| front-032-terrace-full-noon | Independent grids with photographed appearance | 356 | 346 | 0 | 186 | 177 | 177 | 121 (34.0%) | 115 | 124 | 120 / 285 / 4 | 45.37% | 114 |
| front-032-terrace-full-noon | Independent grids with unrestricted footprints | 356 | 346 | 0 | 186 | 182 | 182 | 126 (35.4%) | 115 | 175 | 120 / 285 / 55 | 41.38% | 114 |
| front-032-terrace-full-noon | Independent grids with nearby support | 356 | 346 | 0 | 186 | 181 | 181 | 125 (35.1%) | 115 | 141 | 120 / 285 / 21 | 43.96% | 114 |
| front-032-terrace-full-noon | Independent grids with atlas-verified footprints | 356 | 346 | 0 | 186 | 171 | 171 | 115 (32.3%) | 115 | 116 | 114 / 291 / 2 | 43.76% | 114 |
| front-032-terrace-full-noon | Folded-pixel grid bank | 356 | 346 | 0 | 186 | 182 | 182 | 126 (35.4%) | 115 | 175 | 120 / 285 / 55 | 41.38% | 114 |
| front-032-terrace-full-noon | Local texture correspondences | 356 | 346 | 0 | 186 | 186 | 186 | 136 (38.2%) | 109 | 175 | 120 / 285 / 55 | 41.38% | 101 |
| front-033-portico-full-noon | Expanded Split-Border | 5,738 | 5,666 | 85 | 1,354 | 1,354 | 1,354 | 736 (12.8%) | 373 | 2,405 | 1,808 / 3,875 / 597 | 44.71% | 758 |
| front-033-portico-full-noon | Independent grids with photographed appearance | 5,738 | 5,666 | 85 | 1,354 | 2,162 | 2,162 | 1,694 (29.5%) | 1,628 | 1,706 | 1,689 / 3,994 / 17 | 45.72% | 1,628 |
| front-033-portico-full-noon | Independent grids with unrestricted footprints | 5,738 | 5,666 | 85 | 1,354 | 2,502 | 2,502 | 1,929 (33.6%) | 1,628 | 2,275 | 1,843 / 3,840 / 432 | 46.32% | 1,628 |
| front-033-portico-full-noon | Independent grids with nearby support | 5,738 | 5,666 | 85 | 1,354 | 2,398 | 2,398 | 1,888 (32.9%) | 1,628 | 2,029 | 1,806 / 3,877 / 223 | 46.84% | 1,628 |
| front-033-portico-full-noon | Independent grids with atlas-verified footprints | 5,738 | 5,666 | 85 | 1,354 | 2,088 | 2,088 | 1,630 (28.4%) | 1,628 | 1,639 | 1,629 / 4,054 / 10 | 44.50% | 1,628 |
| front-033-portico-full-noon | Folded-pixel grid bank | 5,738 | 5,666 | 85 | 1,354 | 571 | 571 | 515 (9.0%) | 395 | 634 | 547 / 5,136 / 87 | 17.32% | 372 |
| front-033-portico-full-noon | Local texture correspondences | 5,738 | 5,666 | 85 | 1,354 | 3,064 | 3,064 | 1,929 (33.6%) | 1,628 | 2,275 | 1,843 / 3,840 / 432 | 46.32% | 1,628 |
| front-034-bell-tower-full-noon | Expanded Split-Border | 63 | 62 | 0 | 18 | 18 | 18 | 0 (0.0%) | 0 | 1,355 | 24 / 52 / 1,331 | 3.35% | 0 |
| front-034-bell-tower-full-noon | Independent grids with photographed appearance | 63 | 62 | 0 | 18 | 36 | 36 | 18 (28.6%) | 7 | 18 | 18 / 58 / 0 | 38.30% | 7 |
| front-034-bell-tower-full-noon | Independent grids with unrestricted footprints | 63 | 62 | 0 | 18 | 37 | 37 | 18 (28.6%) | 7 | 18 | 18 / 58 / 0 | 38.30% | 7 |
| front-034-bell-tower-full-noon | Independent grids with nearby support | 63 | 62 | 0 | 18 | 37 | 37 | 18 (28.6%) | 7 | 18 | 18 / 58 / 0 | 38.30% | 7 |
| front-034-bell-tower-full-noon | Independent grids with atlas-verified footprints | 63 | 62 | 0 | 18 | 36 | 36 | 18 (28.6%) | 7 | 18 | 18 / 58 / 0 | 38.30% | 7 |
| front-034-bell-tower-full-noon | Folded-pixel grid bank | 63 | 62 | 0 | 18 | 37 | 37 | 18 (28.6%) | 7 | 18 | 18 / 58 / 0 | 38.30% | 7 |
| front-034-bell-tower-full-noon | Local texture correspondences | 63 | 62 | 0 | 18 | 18 | 18 | 0 (0.0%) | 0 | 1,355 | 24 / 52 / 1,331 | 3.35% | 0 |
| front-035-viaduct-full-noon | Expanded Split-Border | 366 | 362 | 35 | 139 | 139 | 139 | 71 (19.4%) | 31 | 169 | 115 / 259 / 54 | 42.36% | 33 |
| front-035-viaduct-full-noon | Independent grids with photographed appearance | 366 | 362 | 35 | 139 | 217 | 217 | 195 (53.3%) | 124 | 195 | 180 / 194 / 15 | 63.27% | 109 |
| front-035-viaduct-full-noon | Independent grids with unrestricted footprints | 366 | 362 | 35 | 139 | 217 | 217 | 195 (53.3%) | 124 | 195 | 180 / 194 / 15 | 63.27% | 109 |
| front-035-viaduct-full-noon | Independent grids with nearby support | 366 | 362 | 35 | 139 | 217 | 217 | 195 (53.3%) | 124 | 195 | 180 / 194 / 15 | 63.27% | 109 |
| front-035-viaduct-full-noon | Independent grids with atlas-verified footprints | 366 | 362 | 35 | 139 | 217 | 217 | 195 (53.3%) | 124 | 195 | 180 / 194 / 15 | 63.27% | 109 |
| front-035-viaduct-full-noon | Folded-pixel grid bank | 366 | 362 | 35 | 139 | 217 | 217 | 195 (53.3%) | 124 | 195 | 180 / 194 / 15 | 63.27% | 109 |
| front-035-viaduct-full-noon | Local texture correspondences | 366 | 362 | 35 | 139 | 68 | 68 | 0 (0.0%) | 0 | 5,006 | 149 / 225 / 4,857 | 5.54% | 0 |
| front-036-observatory-full-noon | Expanded Split-Border | 3,303 | 3,264 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 3,695 / 0 | 0.00% | 0 |
| front-036-observatory-full-noon | Independent grids with photographed appearance | 3,303 | 3,264 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 3,695 / 0 | 0.00% | 0 |
| front-036-observatory-full-noon | Independent grids with unrestricted footprints | 3,303 | 3,264 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 3,695 / 0 | 0.00% | 0 |
| front-036-observatory-full-noon | Independent grids with nearby support | 3,303 | 3,264 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 3,695 / 0 | 0.00% | 0 |
| front-036-observatory-full-noon | Independent grids with atlas-verified footprints | 3,303 | 3,264 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 3,695 / 0 | 0.00% | 0 |
| front-036-observatory-full-noon | Folded-pixel grid bank | 3,303 | 3,264 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 3,695 / 0 | 0.00% | 0 |
| front-036-observatory-full-noon | Local texture correspondences | 3,303 | 3,264 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 3,695 / 0 | 0.00% | 0 |
| front-037-gatehouse-full-noon | Expanded Split-Border | 148 | 145 | 18 | 56 | 56 | 56 | 36 (24.3%) | 27 | 36 | 36 / 92 / 0 | 43.90% | 27 |
| front-037-gatehouse-full-noon | Independent grids with photographed appearance | 148 | 145 | 18 | 56 | 75 | 75 | 36 (24.3%) | 27 | 36 | 36 / 92 / 0 | 43.90% | 27 |
| front-037-gatehouse-full-noon | Independent grids with unrestricted footprints | 148 | 145 | 18 | 56 | 75 | 75 | 36 (24.3%) | 27 | 36 | 36 / 92 / 0 | 43.90% | 27 |
| front-037-gatehouse-full-noon | Independent grids with nearby support | 148 | 145 | 18 | 56 | 75 | 75 | 36 (24.3%) | 27 | 36 | 36 / 92 / 0 | 43.90% | 27 |
| front-037-gatehouse-full-noon | Independent grids with atlas-verified footprints | 148 | 145 | 18 | 56 | 75 | 75 | 36 (24.3%) | 27 | 36 | 36 / 92 / 0 | 43.90% | 27 |
| front-037-gatehouse-full-noon | Folded-pixel grid bank | 148 | 145 | 18 | 56 | 75 | 75 | 36 (24.3%) | 27 | 36 | 36 / 92 / 0 | 43.90% | 27 |
| front-037-gatehouse-full-noon | Local texture correspondences | 148 | 145 | 18 | 56 | 56 | 56 | 36 (24.3%) | 27 | 36 | 36 / 92 / 0 | 43.90% | 27 |
| front-038-gabled-hall-full-noon | Expanded Split-Border | 749 | 725 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 107 | 76 / 624 / 31 | 18.84% | 4 |
| front-038-gabled-hall-full-noon | Independent grids with photographed appearance | 749 | 725 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 107 | 76 / 624 / 31 | 18.84% | 4 |
| front-038-gabled-hall-full-noon | Independent grids with unrestricted footprints | 749 | 725 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 107 | 76 / 624 / 31 | 18.84% | 4 |
| front-038-gabled-hall-full-noon | Independent grids with nearby support | 749 | 725 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 107 | 76 / 624 / 31 | 18.84% | 4 |
| front-038-gabled-hall-full-noon | Independent grids with atlas-verified footprints | 749 | 725 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 107 | 76 / 624 / 31 | 18.84% | 4 |
| front-038-gabled-hall-full-noon | Folded-pixel grid bank | 749 | 725 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 107 | 76 / 624 / 31 | 18.84% | 4 |
| front-038-gabled-hall-full-noon | Local texture correspondences | 749 | 725 | 0 | 0 | 240 | 240 | 240 (32.0%) | 192 | 464 | 206 / 494 / 258 | 35.40% | 192 |
| front-039-crane-full-noon | Expanded Split-Border | 1,508 | 1,473 | 116 | 346 | 346 | 346 | 150 (9.9%) | 43 | 1,223 | 812 / 798 / 411 | 57.32% | 208 |
| front-039-crane-full-noon | Independent grids with photographed appearance | 1,508 | 1,473 | 116 | 346 | 958 | 958 | 779 (51.7%) | 706 | 780 | 779 / 831 / 1 | 65.19% | 706 |
| front-039-crane-full-noon | Independent grids with unrestricted footprints | 1,508 | 1,473 | 116 | 346 | 1,047 | 1,047 | 847 (56.2%) | 706 | 940 | 814 / 796 / 126 | 63.84% | 706 |
| front-039-crane-full-noon | Independent grids with nearby support | 1,508 | 1,473 | 116 | 346 | 1,040 | 1,040 | 844 (56.0%) | 706 | 922 | 814 / 796 / 108 | 64.30% | 706 |
| front-039-crane-full-noon | Independent grids with atlas-verified footprints | 1,508 | 1,473 | 116 | 346 | 906 | 906 | 733 (48.6%) | 706 | 734 | 733 / 877 / 1 | 62.54% | 706 |
| front-039-crane-full-noon | Folded-pixel grid bank | 1,508 | 1,473 | 116 | 346 | 350 | 350 | 150 (9.9%) | 43 | 1,223 | 812 / 798 / 411 | 57.32% | 208 |
| front-039-crane-full-noon | Local texture correspondences | 1,508 | 1,473 | 116 | 346 | 1,043 | 1,043 | 847 (56.2%) | 706 | 940 | 814 / 796 / 126 | 63.84% | 706 |
| front-040-water-tower-full-noon | Expanded Split-Border | 87 | 87 | 3 | 4 | 4 | 4 | 0 (0.0%) | 0 | 568 | 51 / 35 / 517 | 15.60% | 0 |
| front-040-water-tower-full-noon | Independent grids with photographed appearance | 87 | 87 | 3 | 4 | 51 | 51 | 0 (0.0%) | 0 | 568 | 51 / 35 / 517 | 15.60% | 0 |
| front-040-water-tower-full-noon | Independent grids with unrestricted footprints | 87 | 87 | 3 | 4 | 51 | 51 | 0 (0.0%) | 0 | 568 | 51 / 35 / 517 | 15.60% | 0 |
| front-040-water-tower-full-noon | Independent grids with nearby support | 87 | 87 | 3 | 4 | 51 | 51 | 0 (0.0%) | 0 | 568 | 51 / 35 / 517 | 15.60% | 0 |
| front-040-water-tower-full-noon | Independent grids with atlas-verified footprints | 87 | 87 | 3 | 4 | 51 | 51 | 0 (0.0%) | 0 | 568 | 51 / 35 / 517 | 15.60% | 0 |
| front-040-water-tower-full-noon | Folded-pixel grid bank | 87 | 87 | 3 | 4 | 51 | 51 | 0 (0.0%) | 0 | 568 | 51 / 35 / 517 | 15.60% | 0 |
| front-040-water-tower-full-noon | Local texture correspondences | 87 | 87 | 3 | 4 | 4 | 4 | 0 (0.0%) | 0 | 568 | 51 / 35 / 517 | 15.60% | 0 |
| front-041-windmill-full-noon | Expanded Split-Border | 543 | 513 | 0 | 8 | 8 | 8 | 8 (1.5%) | 1 | 1,178 | 221 / 256 / 957 | 26.71% | 12 |
| front-041-windmill-full-noon | Independent grids with photographed appearance | 543 | 513 | 0 | 8 | 151 | 151 | 151 (27.8%) | 146 | 151 | 151 / 326 / 0 | 48.09% | 146 |
| front-041-windmill-full-noon | Independent grids with unrestricted footprints | 543 | 513 | 0 | 8 | 191 | 191 | 191 (35.2%) | 146 | 316 | 172 / 305 / 144 | 43.38% | 4 |
| front-041-windmill-full-noon | Independent grids with nearby support | 543 | 513 | 0 | 8 | 166 | 166 | 166 (30.6%) | 146 | 180 | 151 / 326 / 29 | 45.97% | 146 |
| front-041-windmill-full-noon | Independent grids with atlas-verified footprints | 543 | 513 | 0 | 8 | 151 | 151 | 151 (27.8%) | 146 | 151 | 151 / 326 / 0 | 48.09% | 146 |
| front-041-windmill-full-noon | Folded-pixel grid bank | 543 | 513 | 0 | 8 | 191 | 191 | 191 (35.2%) | 146 | 316 | 172 / 305 / 144 | 43.38% | 4 |
| front-041-windmill-full-noon | Local texture correspondences | 543 | 513 | 0 | 8 | 188 | 188 | 188 (34.6%) | 139 | 315 | 171 / 306 / 144 | 43.18% | 4 |
| front-042-vault-full-noon | Expanded Split-Border | 2,132 | 1,952 | 5 | 165 | 165 | 165 | 89 (4.2%) | 44 | 1,122 | 414 / 2,582 / 708 | 20.11% | 119 |
| front-042-vault-full-noon | Independent grids with photographed appearance | 2,132 | 1,952 | 5 | 165 | 531 | 531 | 455 (21.3%) | 395 | 466 | 457 / 2,539 / 9 | 26.40% | 397 |
| front-042-vault-full-noon | Independent grids with unrestricted footprints | 2,132 | 1,952 | 5 | 165 | 548 | 548 | 472 (22.1%) | 395 | 651 | 473 / 2,523 / 178 | 25.94% | 397 |
| front-042-vault-full-noon | Independent grids with nearby support | 2,132 | 1,952 | 5 | 165 | 535 | 535 | 459 (21.5%) | 395 | 497 | 463 / 2,533 / 34 | 26.51% | 397 |
| front-042-vault-full-noon | Independent grids with atlas-verified footprints | 2,132 | 1,952 | 5 | 165 | 521 | 521 | 445 (20.9%) | 395 | 450 | 446 / 2,550 / 4 | 25.89% | 397 |
| front-042-vault-full-noon | Folded-pixel grid bank | 2,132 | 1,952 | 5 | 165 | 542 | 542 | 466 (21.9%) | 318 | 652 | 473 / 2,523 / 179 | 25.93% | 318 |
| front-042-vault-full-noon | Local texture correspondences | 2,132 | 1,952 | 5 | 165 | 637 | 637 | 472 (22.1%) | 395 | 651 | 473 / 2,523 / 178 | 25.94% | 397 |
| front-043-arcade-full-noon | Expanded Split-Border | 71 | 69 | 0 | 16 | 16 | 16 | 16 (22.5%) | 9 | 27 | 26 / 42 / 1 | 54.74% | 16 |
| front-043-arcade-full-noon | Independent grids with photographed appearance | 71 | 69 | 0 | 16 | 32 | 32 | 32 (45.1%) | 32 | 32 | 32 / 36 / 0 | 64.00% | 32 |
| front-043-arcade-full-noon | Independent grids with unrestricted footprints | 71 | 69 | 0 | 16 | 32 | 32 | 32 (45.1%) | 32 | 32 | 32 / 36 / 0 | 64.00% | 32 |
| front-043-arcade-full-noon | Independent grids with nearby support | 71 | 69 | 0 | 16 | 32 | 32 | 32 (45.1%) | 32 | 32 | 32 / 36 / 0 | 64.00% | 32 |
| front-043-arcade-full-noon | Independent grids with atlas-verified footprints | 71 | 69 | 0 | 16 | 32 | 32 | 32 (45.1%) | 32 | 32 | 32 / 36 / 0 | 64.00% | 32 |
| front-043-arcade-full-noon | Folded-pixel grid bank | 71 | 69 | 0 | 16 | 32 | 32 | 32 (45.1%) | 32 | 32 | 32 / 36 / 0 | 64.00% | 32 |
| front-043-arcade-full-noon | Local texture correspondences | 71 | 69 | 0 | 16 | 0 | 0 | 0 (0.0%) | 0 | 591 | 32 / 36 / 559 | 9.71% | 0 |
| front-044-sawtooth-full-noon | Expanded Split-Border | 907 | 868 | 12 | 160 | 160 | 160 | 160 (17.6%) | 82 | 716 | 322 / 573 / 394 | 39.98% | 80 |
| front-044-sawtooth-full-noon | Independent grids with photographed appearance | 907 | 868 | 12 | 160 | 346 | 346 | 346 (38.1%) | 343 | 360 | 338 / 557 / 22 | 53.86% | 338 |
| front-044-sawtooth-full-noon | Independent grids with unrestricted footprints | 907 | 868 | 12 | 160 | 415 | 415 | 415 (45.8%) | 343 | 598 | 367 / 528 / 231 | 49.16% | 338 |
| front-044-sawtooth-full-noon | Independent grids with nearby support | 907 | 868 | 12 | 160 | 360 | 360 | 360 (39.7%) | 343 | 414 | 359 / 536 / 55 | 54.85% | 338 |
| front-044-sawtooth-full-noon | Independent grids with atlas-verified footprints | 907 | 868 | 12 | 160 | 343 | 343 | 343 (37.8%) | 343 | 351 | 338 / 557 / 13 | 54.25% | 338 |
| front-044-sawtooth-full-noon | Folded-pixel grid bank | 907 | 868 | 12 | 160 | 415 | 415 | 415 (45.8%) | 342 | 599 | 367 / 528 / 232 | 49.13% | 338 |
| front-044-sawtooth-full-noon | Local texture correspondences | 907 | 868 | 12 | 160 | 415 | 415 | 415 (45.8%) | 343 | 598 | 367 / 528 / 231 | 49.16% | 338 |
| front-045-skybridge-full-noon | Expanded Split-Border | 3,366 | 3,267 | 2 | 338 | 338 | 338 | 338 (10.0%) | 126 | 1,295 | 749 / 2,957 / 546 | 29.95% | 167 |
| front-045-skybridge-full-noon | Independent grids with photographed appearance | 3,366 | 3,267 | 2 | 338 | 886 | 886 | 886 (26.3%) | 848 | 893 | 876 / 2,830 / 17 | 38.10% | 848 |
| front-045-skybridge-full-noon | Independent grids with unrestricted footprints | 3,366 | 3,267 | 2 | 338 | 1,129 | 1,129 | 1,129 (33.5%) | 848 | 1,565 | 880 / 2,826 / 685 | 33.39% | 848 |
| front-045-skybridge-full-noon | Independent grids with nearby support | 3,366 | 3,267 | 2 | 338 | 953 | 953 | 953 (28.3%) | 848 | 989 | 879 / 2,827 / 110 | 37.44% | 848 |
| front-045-skybridge-full-noon | Independent grids with atlas-verified footprints | 3,366 | 3,267 | 2 | 338 | 853 | 853 | 853 (25.3%) | 848 | 856 | 848 / 2,858 / 8 | 37.18% | 848 |
| front-045-skybridge-full-noon | Folded-pixel grid bank | 3,366 | 3,267 | 2 | 338 | 338 | 338 | 338 (10.0%) | 126 | 1,295 | 749 / 2,957 / 546 | 29.95% | 167 |
| front-045-skybridge-full-noon | Local texture correspondences | 3,366 | 3,267 | 2 | 338 | 1,129 | 1,129 | 1,129 (33.5%) | 848 | 1,565 | 880 / 2,826 / 685 | 33.39% | 848 |
| front-046-terrace-full-noon | Expanded Split-Border | 147 | 145 | 17 | 41 | 41 | 41 | 0 (0.0%) | 0 | 1,058 | 77 / 104 / 981 | 12.43% | 2 |
| front-046-terrace-full-noon | Independent grids with photographed appearance | 147 | 145 | 17 | 41 | 104 | 104 | 65 (44.2%) | 26 | 65 | 65 / 116 / 0 | 52.85% | 26 |
| front-046-terrace-full-noon | Independent grids with unrestricted footprints | 147 | 145 | 17 | 41 | 104 | 104 | 65 (44.2%) | 26 | 68 | 65 / 116 / 3 | 52.21% | 26 |
| front-046-terrace-full-noon | Independent grids with nearby support | 147 | 145 | 17 | 41 | 104 | 104 | 65 (44.2%) | 26 | 68 | 65 / 116 / 3 | 52.21% | 26 |
| front-046-terrace-full-noon | Independent grids with atlas-verified footprints | 147 | 145 | 17 | 41 | 104 | 104 | 65 (44.2%) | 26 | 65 | 65 / 116 / 0 | 52.85% | 26 |
| front-046-terrace-full-noon | Folded-pixel grid bank | 147 | 145 | 17 | 41 | 104 | 104 | 65 (44.2%) | 26 | 68 | 65 / 116 / 3 | 52.21% | 26 |
| front-046-terrace-full-noon | Local texture correspondences | 147 | 145 | 17 | 41 | 41 | 41 | 0 (0.0%) | 0 | 1,058 | 77 / 104 / 981 | 12.43% | 2 |
| front-047-portico-full-noon | Expanded Split-Border | 1,208 | 1,156 | 76 | 177 | 177 | 177 | 0 (0.0%) | 0 | 798 | 326 / 861 / 472 | 32.85% | 42 |
| front-047-portico-full-noon | Independent grids with photographed appearance | 1,208 | 1,156 | 76 | 177 | 646 | 646 | 406 (33.6%) | 404 | 407 | 404 / 783 / 3 | 50.69% | 404 |
| front-047-portico-full-noon | Independent grids with unrestricted footprints | 1,208 | 1,156 | 76 | 177 | 697 | 697 | 444 (36.8%) | 404 | 505 | 406 / 781 / 99 | 47.99% | 404 |
| front-047-portico-full-noon | Independent grids with nearby support | 1,208 | 1,156 | 76 | 177 | 693 | 693 | 444 (36.8%) | 404 | 505 | 406 / 781 / 99 | 47.99% | 404 |
| front-047-portico-full-noon | Independent grids with atlas-verified footprints | 1,208 | 1,156 | 76 | 177 | 645 | 645 | 405 (33.5%) | 404 | 405 | 404 / 783 / 1 | 50.75% | 404 |
| front-047-portico-full-noon | Folded-pixel grid bank | 1,208 | 1,156 | 76 | 177 | 697 | 697 | 444 (36.8%) | 404 | 505 | 406 / 781 / 99 | 47.99% | 404 |
| front-047-portico-full-noon | Local texture correspondences | 1,208 | 1,156 | 76 | 177 | 335 | 335 | 81 (6.7%) | 25 | 544 | 372 / 815 / 172 | 42.98% | 109 |
| front-048-bell-tower-full-noon | Expanded Split-Border | 2,627 | 2,576 | 12 | 184 | 184 | 184 | 184 (7.0%) | 82 | 2,129 | 1,210 / 1,448 / 919 | 50.55% | 208 |
| front-048-bell-tower-full-noon | Independent grids with photographed appearance | 2,627 | 2,576 | 12 | 184 | 1,256 | 1,256 | 1,256 (47.8%) | 1,186 | 1,279 | 1,223 / 1,435 / 56 | 62.13% | 1,185 |
| front-048-bell-tower-full-noon | Independent grids with unrestricted footprints | 2,627 | 2,576 | 12 | 184 | 1,501 | 1,501 | 1,501 (57.1%) | 1,186 | 2,122 | 1,233 / 1,425 / 889 | 51.59% | 1,185 |
| front-048-bell-tower-full-noon | Independent grids with nearby support | 2,627 | 2,576 | 12 | 184 | 1,247 | 1,247 | 1,247 (47.5%) | 1,186 | 1,329 | 1,233 / 1,425 / 96 | 61.85% | 1,185 |
| front-048-bell-tower-full-noon | Independent grids with atlas-verified footprints | 2,627 | 2,576 | 12 | 184 | 1,214 | 1,214 | 1,214 (46.2%) | 1,186 | 1,217 | 1,213 / 1,445 / 4 | 62.61% | 1,185 |
| front-048-bell-tower-full-noon | Folded-pixel grid bank | 2,627 | 2,576 | 12 | 184 | 184 | 184 | 184 (7.0%) | 82 | 2,129 | 1,210 / 1,448 / 919 | 50.55% | 208 |
| front-048-bell-tower-full-noon | Local texture correspondences | 2,627 | 2,576 | 12 | 184 | 1,501 | 1,501 | 1,501 (57.1%) | 1,186 | 2,122 | 1,233 / 1,425 / 889 | 51.59% | 1,185 |
| front-049-viaduct-full-noon | Expanded Split-Border | 115 | 114 | 20 | 42 | 42 | 21 | 0 (0.0%) | 0 | 852 | 40 / 72 / 812 | 8.30% | 0 |
| front-049-viaduct-full-noon | Independent grids with photographed appearance | 115 | 114 | 20 | 42 | 32 | 0 | 0 (0.0%) | 0 | 852 | 40 / 72 / 812 | 8.30% | 0 |
| front-049-viaduct-full-noon | Independent grids with unrestricted footprints | 115 | 114 | 20 | 42 | 33 | 0 | 0 (0.0%) | 0 | 852 | 40 / 72 / 812 | 8.30% | 0 |
| front-049-viaduct-full-noon | Independent grids with nearby support | 115 | 114 | 20 | 42 | 33 | 0 | 0 (0.0%) | 0 | 852 | 40 / 72 / 812 | 8.30% | 0 |
| front-049-viaduct-full-noon | Independent grids with atlas-verified footprints | 115 | 114 | 20 | 42 | 31 | 0 | 0 (0.0%) | 0 | 852 | 40 / 72 / 812 | 8.30% | 0 |
| front-049-viaduct-full-noon | Folded-pixel grid bank | 115 | 114 | 20 | 42 | 33 | 0 | 0 (0.0%) | 0 | 852 | 40 / 72 / 812 | 8.30% | 0 |
| front-049-viaduct-full-noon | Local texture correspondences | 115 | 114 | 20 | 42 | 21 | 0 | 0 (0.0%) | 0 | 852 | 40 / 72 / 812 | 8.30% | 0 |
| front-050-observatory-full-noon | Expanded Split-Border | 833 | 792 | 84 | 161 | 161 | 161 | 50 (6.0%) | 25 | 593 | 208 / 667 / 385 | 28.34% | 37 |
| front-050-observatory-full-noon | Independent grids with photographed appearance | 833 | 792 | 84 | 161 | 350 | 350 | 205 (24.6%) | 204 | 205 | 204 / 671 / 1 | 37.78% | 204 |
| front-050-observatory-full-noon | Independent grids with unrestricted footprints | 833 | 792 | 84 | 161 | 391 | 391 | 246 (29.5%) | 204 | 293 | 204 / 671 / 89 | 34.93% | 204 |
| front-050-observatory-full-noon | Independent grids with nearby support | 833 | 792 | 84 | 161 | 356 | 356 | 211 (25.3%) | 204 | 224 | 204 / 671 / 20 | 37.12% | 204 |
| front-050-observatory-full-noon | Independent grids with atlas-verified footprints | 833 | 792 | 84 | 161 | 347 | 347 | 205 (24.6%) | 204 | 205 | 204 / 671 / 1 | 37.78% | 204 |
| front-050-observatory-full-noon | Folded-pixel grid bank | 833 | 792 | 84 | 161 | 392 | 392 | 247 (29.7%) | 205 | 295 | 205 / 670 / 90 | 35.04% | 205 |
| front-050-observatory-full-noon | Local texture correspondences | 833 | 792 | 84 | 161 | 391 | 391 | 246 (29.5%) | 204 | 293 | 204 / 671 / 89 | 34.93% | 204 |
| front-051-gatehouse-full-noon | Expanded Split-Border | 3,416 | 3,316 | 52 | 1,131 | 1,131 | 1,131 | 270 (7.9%) | 61 | 856 | 625 / 3,148 / 231 | 27.00% | 73 |
| front-051-gatehouse-full-noon | Independent grids with photographed appearance | 3,416 | 3,316 | 52 | 1,131 | 1,964 | 1,964 | 741 (21.7%) | 587 | 741 | 741 / 3,032 / 0 | 32.83% | 587 |
| front-051-gatehouse-full-noon | Independent grids with unrestricted footprints | 3,416 | 3,316 | 52 | 1,131 | 2,103 | 2,103 | 804 (23.5%) | 587 | 852 | 781 / 2,992 / 71 | 33.77% | 587 |
| front-051-gatehouse-full-noon | Independent grids with nearby support | 3,416 | 3,316 | 52 | 1,131 | 2,088 | 2,088 | 789 (23.1%) | 587 | 812 | 771 / 3,002 / 41 | 33.63% | 587 |
| front-051-gatehouse-full-noon | Independent grids with atlas-verified footprints | 3,416 | 3,316 | 52 | 1,131 | 1,868 | 1,868 | 686 (20.1%) | 587 | 686 | 686 / 3,087 / 0 | 30.77% | 587 |
| front-051-gatehouse-full-noon | Folded-pixel grid bank | 3,416 | 3,316 | 52 | 1,131 | 1,556 | 1,556 | 260 (7.6%) | 44 | 770 | 658 / 3,115 / 112 | 28.97% | 65 |
| front-051-gatehouse-full-noon | Local texture correspondences | 3,416 | 3,316 | 52 | 1,131 | 2,103 | 2,103 | 804 (23.5%) | 587 | 852 | 781 / 2,992 / 71 | 33.77% | 587 |
| front-052-gabled-hall-full-noon | Expanded Split-Border | 238 | 231 | 28 | 73 | 73 | 73 | 26 (10.9%) | 7 | 72 | 34 / 171 / 38 | 24.55% | 2 |
| front-052-gabled-hall-full-noon | Independent grids with photographed appearance | 238 | 231 | 28 | 73 | 90 | 90 | 43 (18.1%) | 43 | 44 | 43 / 162 / 1 | 34.54% | 43 |
| front-052-gabled-hall-full-noon | Independent grids with unrestricted footprints | 238 | 231 | 28 | 73 | 105 | 105 | 58 (24.4%) | 43 | 70 | 48 / 157 / 22 | 34.91% | 43 |
| front-052-gabled-hall-full-noon | Independent grids with nearby support | 238 | 231 | 28 | 73 | 90 | 90 | 43 (18.1%) | 43 | 47 | 43 / 162 / 4 | 34.13% | 43 |
| front-052-gabled-hall-full-noon | Independent grids with atlas-verified footprints | 238 | 231 | 28 | 73 | 90 | 90 | 43 (18.1%) | 43 | 44 | 43 / 162 / 1 | 34.54% | 43 |
| front-052-gabled-hall-full-noon | Folded-pixel grid bank | 238 | 231 | 28 | 73 | 105 | 105 | 58 (24.4%) | 43 | 70 | 48 / 157 / 22 | 34.91% | 43 |
| front-052-gabled-hall-full-noon | Local texture correspondences | 238 | 231 | 28 | 73 | 73 | 73 | 26 (10.9%) | 7 | 72 | 34 / 171 / 38 | 24.55% | 2 |
| front-053-crane-full-noon | Expanded Split-Border | 403 | 397 | 4 | 92 | 92 | 92 | 92 (22.8%) | 54 | 287 | 185 / 242 / 102 | 51.82% | 59 |
| front-053-crane-full-noon | Independent grids with photographed appearance | 403 | 397 | 4 | 92 | 96 | 96 | 92 (22.8%) | 54 | 287 | 185 / 242 / 102 | 51.82% | 59 |
| front-053-crane-full-noon | Independent grids with unrestricted footprints | 403 | 397 | 4 | 92 | 96 | 96 | 92 (22.8%) | 54 | 287 | 185 / 242 / 102 | 51.82% | 59 |
| front-053-crane-full-noon | Independent grids with nearby support | 403 | 397 | 4 | 92 | 96 | 96 | 92 (22.8%) | 54 | 287 | 185 / 242 / 102 | 51.82% | 59 |
| front-053-crane-full-noon | Independent grids with atlas-verified footprints | 403 | 397 | 4 | 92 | 96 | 96 | 92 (22.8%) | 54 | 287 | 185 / 242 / 102 | 51.82% | 59 |
| front-053-crane-full-noon | Folded-pixel grid bank | 403 | 397 | 4 | 92 | 96 | 96 | 92 (22.8%) | 54 | 287 | 185 / 242 / 102 | 51.82% | 59 |
| front-053-crane-full-noon | Local texture correspondences | 403 | 397 | 4 | 92 | 225 | 225 | 225 (55.8%) | 176 | 260 | 225 / 202 / 35 | 65.50% | 176 |
| front-054-water-tower-full-noon | Expanded Split-Border | 3,057 | 2,601 | 0 | 8 | 8 | 8 | 8 (0.3%) | 2 | 530 | 467 / 2,668 / 63 | 25.48% | 30 |
| front-054-water-tower-full-noon | Independent grids with photographed appearance | 3,057 | 2,601 | 0 | 8 | 1,045 | 1,045 | 1,045 (34.2%) | 807 | 1,054 | 1,029 / 2,106 / 25 | 49.13% | 803 |
| front-054-water-tower-full-noon | Independent grids with unrestricted footprints | 3,057 | 2,601 | 0 | 8 | 1,462 | 1,462 | 1,462 (47.8%) | 807 | 1,899 | 1,230 / 1,905 / 669 | 48.87% | 803 |
| front-054-water-tower-full-noon | Independent grids with nearby support | 3,057 | 2,601 | 0 | 8 | 1,026 | 1,026 | 1,026 (33.6%) | 807 | 1,081 | 1,018 / 2,117 / 63 | 48.29% | 803 |
| front-054-water-tower-full-noon | Independent grids with atlas-verified footprints | 3,057 | 2,601 | 0 | 8 | 831 | 831 | 831 (27.2%) | 807 | 836 | 826 / 2,309 / 10 | 41.60% | 803 |
| front-054-water-tower-full-noon | Folded-pixel grid bank | 3,057 | 2,601 | 0 | 8 | 8 | 8 | 8 (0.3%) | 2 | 530 | 467 / 2,668 / 63 | 25.48% | 30 |
| front-054-water-tower-full-noon | Local texture correspondences | 3,057 | 2,601 | 0 | 8 | 1,462 | 1,462 | 1,462 (47.8%) | 807 | 1,899 | 1,230 / 1,905 / 669 | 48.87% | 803 |
| front-055-windmill-full-noon | Expanded Split-Border | 113 | 109 | 33 | 51 | 51 | 51 | 27 (23.9%) | 21 | 64 | 38 / 61 / 26 | 46.63% | 5 |
| front-055-windmill-full-noon | Independent grids with photographed appearance | 113 | 109 | 33 | 51 | 56 | 56 | 32 (28.3%) | 32 | 32 | 32 / 67 / 0 | 48.85% | 32 |
| front-055-windmill-full-noon | Independent grids with unrestricted footprints | 113 | 109 | 33 | 51 | 57 | 57 | 33 (29.2%) | 32 | 41 | 32 / 67 / 9 | 45.71% | 32 |
| front-055-windmill-full-noon | Independent grids with nearby support | 113 | 109 | 33 | 51 | 57 | 57 | 33 (29.2%) | 32 | 41 | 32 / 67 / 9 | 45.71% | 32 |
| front-055-windmill-full-noon | Independent grids with atlas-verified footprints | 113 | 109 | 33 | 51 | 56 | 56 | 32 (28.3%) | 32 | 32 | 32 / 67 / 0 | 48.85% | 32 |
| front-055-windmill-full-noon | Folded-pixel grid bank | 113 | 109 | 33 | 51 | 57 | 57 | 33 (29.2%) | 32 | 41 | 32 / 67 / 9 | 45.71% | 32 |
| front-055-windmill-full-noon | Local texture correspondences | 113 | 109 | 33 | 51 | 51 | 51 | 27 (23.9%) | 21 | 64 | 38 / 61 / 26 | 46.63% | 5 |
| front-056-vault-full-noon | Expanded Split-Border | 555 | 529 | 3 | 54 | 54 | 54 | 42 (7.6%) | 15 | 156 | 107 / 687 / 49 | 22.53% | 21 |
| front-056-vault-full-noon | Independent grids with photographed appearance | 555 | 529 | 3 | 54 | 174 | 174 | 162 (29.2%) | 160 | 162 | 161 / 633 / 1 | 33.68% | 159 |
| front-056-vault-full-noon | Independent grids with unrestricted footprints | 555 | 529 | 3 | 54 | 194 | 194 | 182 (32.8%) | 160 | 204 | 167 / 627 / 37 | 33.47% | 159 |
| front-056-vault-full-noon | Independent grids with nearby support | 555 | 529 | 3 | 54 | 180 | 180 | 168 (30.3%) | 160 | 171 | 163 / 631 / 8 | 33.78% | 159 |
| front-056-vault-full-noon | Independent grids with atlas-verified footprints | 555 | 529 | 3 | 54 | 172 | 172 | 160 (28.8%) | 160 | 160 | 159 / 635 / 1 | 33.33% | 159 |
| front-056-vault-full-noon | Folded-pixel grid bank | 555 | 529 | 3 | 54 | 194 | 194 | 182 (32.8%) | 160 | 204 | 167 / 627 / 37 | 33.47% | 159 |
| front-056-vault-full-noon | Local texture correspondences | 555 | 529 | 3 | 54 | 54 | 54 | 42 (7.6%) | 15 | 156 | 107 / 687 / 49 | 22.53% | 21 |
| front-057-arcade-full-noon | Expanded Split-Border | 5,883 | 5,126 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 6,099 / 0 | 0.00% | 0 |
| front-057-arcade-full-noon | Independent grids with photographed appearance | 5,883 | 5,126 | 0 | 0 | 2,137 | 2,137 | 2,137 (36.3%) | 1,596 | 2,137 | 2,137 / 3,962 / 0 | 51.89% | 1,596 |
| front-057-arcade-full-noon | Independent grids with unrestricted footprints | 5,883 | 5,126 | 0 | 0 | 2,309 | 2,309 | 2,309 (39.2%) | 1,596 | 2,360 | 2,299 / 3,800 / 61 | 54.36% | 1,596 |
| front-057-arcade-full-noon | Independent grids with nearby support | 5,883 | 5,126 | 0 | 0 | 2,290 | 2,290 | 2,290 (38.9%) | 1,596 | 2,321 | 2,280 / 3,819 / 41 | 54.16% | 1,596 |
| front-057-arcade-full-noon | Independent grids with atlas-verified footprints | 5,883 | 5,126 | 0 | 0 | 1,926 | 1,926 | 1,926 (32.7%) | 1,596 | 1,926 | 1,926 / 4,173 / 0 | 48.00% | 1,596 |
| front-057-arcade-full-noon | Folded-pixel grid bank | 5,883 | 5,126 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 6,099 / 0 | 0.00% | 0 |
| front-057-arcade-full-noon | Local texture correspondences | 5,883 | 5,126 | 0 | 0 | 2,309 | 2,309 | 2,309 (39.2%) | 1,596 | 2,360 | 2,299 / 3,800 / 61 | 54.36% | 1,596 |
| front-058-sawtooth-full-noon | Expanded Split-Border | 163 | 161 | 21 | 56 | 56 | 32 | 15 (9.2%) | 6 | 84 | 35 / 114 / 49 | 30.04% | 1 |
| front-058-sawtooth-full-noon | Independent grids with photographed appearance | 163 | 161 | 21 | 56 | 85 | 61 | 0 (0.0%) | 0 | 41 | 20 / 129 / 21 | 21.05% | 0 |
| front-058-sawtooth-full-noon | Independent grids with unrestricted footprints | 163 | 161 | 21 | 56 | 100 | 76 | 48 (29.4%) | 35 | 51 | 35 / 114 / 16 | 35.00% | 35 |
| front-058-sawtooth-full-noon | Independent grids with nearby support | 163 | 161 | 21 | 56 | 88 | 64 | 0 (0.0%) | 0 | 41 | 20 / 129 / 21 | 21.05% | 0 |
| front-058-sawtooth-full-noon | Independent grids with atlas-verified footprints | 163 | 161 | 21 | 56 | 85 | 61 | 0 (0.0%) | 0 | 41 | 20 / 129 / 21 | 21.05% | 0 |
| front-058-sawtooth-full-noon | Folded-pixel grid bank | 163 | 161 | 21 | 56 | 100 | 76 | 48 (29.4%) | 35 | 51 | 35 / 114 / 16 | 35.00% | 35 |
| front-058-sawtooth-full-noon | Local texture correspondences | 163 | 161 | 21 | 56 | 56 | 32 | 15 (9.2%) | 6 | 84 | 35 / 114 / 49 | 30.04% | 1 |
| front-059-skybridge-full-noon | Expanded Split-Border | 612 | 601 | 17 | 134 | 134 | 134 | 39 (6.4%) | 22 | 159 | 100 / 524 / 59 | 25.54% | 27 |
| front-059-skybridge-full-noon | Independent grids with photographed appearance | 612 | 601 | 17 | 134 | 233 | 233 | 109 (17.8%) | 102 | 109 | 109 / 515 / 0 | 29.74% | 102 |
| front-059-skybridge-full-noon | Independent grids with unrestricted footprints | 612 | 601 | 17 | 134 | 235 | 235 | 110 (18.0%) | 102 | 120 | 109 / 515 / 11 | 29.30% | 102 |
| front-059-skybridge-full-noon | Independent grids with nearby support | 612 | 601 | 17 | 134 | 235 | 235 | 110 (18.0%) | 102 | 120 | 109 / 515 / 11 | 29.30% | 102 |
| front-059-skybridge-full-noon | Independent grids with atlas-verified footprints | 612 | 601 | 17 | 134 | 233 | 233 | 109 (17.8%) | 102 | 109 | 109 / 515 / 0 | 29.74% | 102 |
| front-059-skybridge-full-noon | Folded-pixel grid bank | 612 | 601 | 17 | 134 | 235 | 235 | 110 (18.0%) | 102 | 120 | 109 / 515 / 11 | 29.30% | 102 |
| front-059-skybridge-full-noon | Local texture correspondences | 612 | 601 | 17 | 134 | 235 | 235 | 110 (18.0%) | 102 | 120 | 109 / 515 / 11 | 29.30% | 102 |
| front-060-terrace-full-noon | Expanded Split-Border | 3,207 | 3,112 | 0 | 409 | 409 | 409 | 409 (12.8%) | 151 | 2,094 | 861 / 2,603 / 1,233 | 30.98% | 173 |
| front-060-terrace-full-noon | Independent grids with photographed appearance | 3,207 | 3,112 | 0 | 409 | 409 | 409 | 409 (12.8%) | 151 | 2,094 | 861 / 2,603 / 1,233 | 30.98% | 173 |
| front-060-terrace-full-noon | Independent grids with unrestricted footprints | 3,207 | 3,112 | 0 | 409 | 409 | 409 | 409 (12.8%) | 151 | 2,094 | 861 / 2,603 / 1,233 | 30.98% | 173 |
| front-060-terrace-full-noon | Independent grids with nearby support | 3,207 | 3,112 | 0 | 409 | 409 | 409 | 409 (12.8%) | 151 | 2,094 | 861 / 2,603 / 1,233 | 30.98% | 173 |
| front-060-terrace-full-noon | Independent grids with atlas-verified footprints | 3,207 | 3,112 | 0 | 409 | 409 | 409 | 409 (12.8%) | 151 | 2,094 | 861 / 2,603 / 1,233 | 30.98% | 173 |
| front-060-terrace-full-noon | Folded-pixel grid bank | 3,207 | 3,112 | 0 | 409 | 409 | 409 | 409 (12.8%) | 151 | 2,094 | 861 / 2,603 / 1,233 | 30.98% | 173 |
| front-060-terrace-full-noon | Local texture correspondences | 3,207 | 3,112 | 0 | 409 | 1,324 | 1,324 | 1,324 (41.3%) | 752 | 2,541 | 1,054 / 2,410 / 1,487 | 35.10% | 91 |
| front-061-portico-full-noon | Expanded Split-Border | 198 | 191 | 13 | 53 | 53 | 53 | 0 (0.0%) | 0 | 985 | 52 / 137 / 933 | 8.86% | 0 |
| front-061-portico-full-noon | Independent grids with photographed appearance | 198 | 191 | 13 | 53 | 67 | 67 | 0 (0.0%) | 0 | 985 | 52 / 137 / 933 | 8.86% | 0 |
| front-061-portico-full-noon | Independent grids with unrestricted footprints | 198 | 191 | 13 | 53 | 67 | 67 | 0 (0.0%) | 0 | 985 | 52 / 137 / 933 | 8.86% | 0 |
| front-061-portico-full-noon | Independent grids with nearby support | 198 | 191 | 13 | 53 | 67 | 67 | 0 (0.0%) | 0 | 985 | 52 / 137 / 933 | 8.86% | 0 |
| front-061-portico-full-noon | Independent grids with atlas-verified footprints | 198 | 191 | 13 | 53 | 67 | 67 | 0 (0.0%) | 0 | 985 | 52 / 137 / 933 | 8.86% | 0 |
| front-061-portico-full-noon | Folded-pixel grid bank | 198 | 191 | 13 | 53 | 67 | 67 | 0 (0.0%) | 0 | 985 | 52 / 137 / 933 | 8.86% | 0 |
| front-061-portico-full-noon | Local texture correspondences | 198 | 191 | 13 | 53 | 53 | 53 | 0 (0.0%) | 0 | 985 | 52 / 137 / 933 | 8.86% | 0 |
| front-062-bell-tower-full-noon | Expanded Split-Border | 328 | 316 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 1,999 | 130 / 199 / 1,869 | 11.17% | 4 |
| front-062-bell-tower-full-noon | Independent grids with photographed appearance | 328 | 316 | 0 | 0 | 130 | 130 | 130 (39.6%) | 39 | 132 | 130 / 199 / 2 | 56.40% | 39 |
| front-062-bell-tower-full-noon | Independent grids with unrestricted footprints | 328 | 316 | 0 | 0 | 138 | 138 | 138 (42.1%) | 39 | 195 | 130 / 199 / 65 | 49.62% | 39 |
| front-062-bell-tower-full-noon | Independent grids with nearby support | 328 | 316 | 0 | 0 | 133 | 133 | 133 (40.5%) | 39 | 146 | 130 / 199 / 16 | 54.74% | 39 |
| front-062-bell-tower-full-noon | Independent grids with atlas-verified footprints | 328 | 316 | 0 | 0 | 130 | 130 | 130 (39.6%) | 39 | 131 | 130 / 199 / 1 | 56.52% | 39 |
| front-062-bell-tower-full-noon | Folded-pixel grid bank | 328 | 316 | 0 | 0 | 138 | 138 | 138 (42.1%) | 39 | 195 | 130 / 199 / 65 | 49.62% | 39 |
| front-062-bell-tower-full-noon | Local texture correspondences | 328 | 316 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 1,999 | 130 / 199 / 1,869 | 11.17% | 4 |
| front-063-viaduct-full-noon | Expanded Split-Border | 4,512 | 4,254 | 6 | 297 | 297 | 28 | 28 (0.6%) | 5 | 47 | 0 / 4,567 / 47 | 0.00% | 0 |
| front-063-viaduct-full-noon | Independent grids with photographed appearance | 4,512 | 4,254 | 6 | 297 | 1,829 | 1,560 | 1,532 (34.0%) | 1,416 | 1,532 | 1,532 / 3,035 / 0 | 50.24% | 1,416 |
| front-063-viaduct-full-noon | Independent grids with unrestricted footprints | 4,512 | 4,254 | 6 | 297 | 1,845 | 1,576 | 1,548 (34.3%) | 1,416 | 1,613 | 1,541 / 3,026 / 72 | 49.87% | 1,416 |
| front-063-viaduct-full-noon | Independent grids with nearby support | 4,512 | 4,254 | 6 | 297 | 1,838 | 1,569 | 1,541 (34.2%) | 1,416 | 1,566 | 1,541 / 3,026 / 25 | 50.25% | 1,416 |
| front-063-viaduct-full-noon | Independent grids with atlas-verified footprints | 4,512 | 4,254 | 6 | 297 | 1,773 | 1,504 | 1,476 (32.7%) | 1,416 | 1,476 | 1,476 / 3,091 / 0 | 48.85% | 1,416 |
| front-063-viaduct-full-noon | Folded-pixel grid bank | 4,512 | 4,254 | 6 | 297 | 1,847 | 1,578 | 1,550 (34.4%) | 1,413 | 1,616 | 1,544 / 3,023 / 72 | 49.94% | 1,413 |
| front-063-viaduct-full-noon | Local texture correspondences | 4,512 | 4,254 | 6 | 297 | 1,629 | 1,576 | 1,548 (34.3%) | 1,416 | 1,613 | 1,541 / 3,026 / 72 | 49.87% | 1,416 |
| front-064-observatory-full-noon | Expanded Split-Border | 72 | 69 | 2 | 21 | 21 | 21 | 0 (0.0%) | 0 | 2,466 | 28 / 38 / 2,438 | 2.21% | 0 |
| front-064-observatory-full-noon | Independent grids with photographed appearance | 72 | 69 | 2 | 21 | 26 | 26 | 0 (0.0%) | 0 | 2,466 | 28 / 38 / 2,438 | 2.21% | 0 |
| front-064-observatory-full-noon | Independent grids with unrestricted footprints | 72 | 69 | 2 | 21 | 26 | 26 | 0 (0.0%) | 0 | 2,466 | 28 / 38 / 2,438 | 2.21% | 0 |
| front-064-observatory-full-noon | Independent grids with nearby support | 72 | 69 | 2 | 21 | 26 | 26 | 0 (0.0%) | 0 | 2,466 | 28 / 38 / 2,438 | 2.21% | 0 |
| front-064-observatory-full-noon | Independent grids with atlas-verified footprints | 72 | 69 | 2 | 21 | 26 | 26 | 0 (0.0%) | 0 | 2,466 | 28 / 38 / 2,438 | 2.21% | 0 |
| front-064-observatory-full-noon | Folded-pixel grid bank | 72 | 69 | 2 | 21 | 26 | 26 | 0 (0.0%) | 0 | 2,466 | 28 / 38 / 2,438 | 2.21% | 0 |
| front-064-observatory-full-noon | Local texture correspondences | 72 | 69 | 2 | 21 | 21 | 21 | 0 (0.0%) | 0 | 2,466 | 28 / 38 / 2,438 | 2.21% | 0 |
| front-065-gatehouse-full-noon | Expanded Split-Border | 1,061 | 996 | 20 | 234 | 234 | 234 | 97 (9.1%) | 43 | 309 | 188 / 822 / 121 | 28.51% | 37 |
| front-065-gatehouse-full-noon | Independent grids with photographed appearance | 1,061 | 996 | 20 | 234 | 499 | 499 | 217 (20.5%) | 217 | 217 | 217 / 793 / 0 | 35.37% | 217 |
| front-065-gatehouse-full-noon | Independent grids with unrestricted footprints | 1,061 | 996 | 20 | 234 | 514 | 514 | 220 (20.7%) | 212 | 228 | 212 / 798 / 16 | 34.25% | 212 |
| front-065-gatehouse-full-noon | Independent grids with nearby support | 1,061 | 996 | 20 | 234 | 514 | 514 | 220 (20.7%) | 212 | 228 | 212 / 798 / 16 | 34.25% | 212 |
| front-065-gatehouse-full-noon | Independent grids with atlas-verified footprints | 1,061 | 996 | 20 | 234 | 499 | 499 | 217 (20.5%) | 217 | 217 | 217 / 793 / 0 | 35.37% | 217 |
| front-065-gatehouse-full-noon | Folded-pixel grid bank | 1,061 | 996 | 20 | 234 | 514 | 514 | 220 (20.7%) | 212 | 228 | 212 / 798 / 16 | 34.25% | 212 |
| front-065-gatehouse-full-noon | Local texture correspondences | 1,061 | 996 | 20 | 234 | 573 | 573 | 220 (20.7%) | 212 | 228 | 212 / 798 / 16 | 34.25% | 212 |
| front-066-gabled-hall-full-noon | Expanded Split-Border | 3,603 | 3,413 | 43 | 459 | 459 | 459 | 162 (4.5%) | 60 | 1,307 | 501 / 3,049 / 806 | 20.63% | 96 |
| front-066-gabled-hall-full-noon | Independent grids with photographed appearance | 3,603 | 3,413 | 43 | 459 | 1,111 | 1,111 | 404 (11.2%) | 394 | 408 | 394 / 3,156 / 14 | 19.91% | 394 |
| front-066-gabled-hall-full-noon | Independent grids with unrestricted footprints | 3,603 | 3,413 | 43 | 459 | 1,381 | 1,381 | 958 (26.6%) | 723 | 1,451 | 431 / 3,119 / 1,020 | 17.24% | 270 |
| front-066-gabled-hall-full-noon | Independent grids with nearby support | 3,603 | 3,413 | 43 | 459 | 1,167 | 1,167 | 431 (12.0%) | 394 | 462 | 405 / 3,145 / 57 | 20.19% | 393 |
| front-066-gabled-hall-full-noon | Independent grids with atlas-verified footprints | 3,603 | 3,413 | 43 | 459 | 1,088 | 1,088 | 397 (11.0%) | 394 | 398 | 394 / 3,156 / 4 | 19.96% | 394 |
| front-066-gabled-hall-full-noon | Folded-pixel grid bank | 3,603 | 3,413 | 43 | 459 | 1,381 | 1,381 | 960 (26.6%) | 723 | 1,453 | 431 / 3,119 / 1,022 | 17.23% | 270 |
| front-066-gabled-hall-full-noon | Local texture correspondences | 3,603 | 3,413 | 43 | 459 | 1,377 | 1,377 | 517 (14.3%) | 393 | 782 | 407 / 3,143 / 375 | 18.79% | 392 |
| front-067-crane-full-noon | Expanded Split-Border | 56 | 56 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 51 / 0 | 0.00% | 0 |
| front-067-crane-full-noon | Independent grids with photographed appearance | 56 | 56 | 0 | 0 | 34 | 34 | 18 (32.1%) | 18 | 18 | 18 / 33 / 0 | 52.17% | 18 |
| front-067-crane-full-noon | Independent grids with unrestricted footprints | 56 | 56 | 0 | 0 | 34 | 34 | 18 (32.1%) | 18 | 18 | 18 / 33 / 0 | 52.17% | 18 |
| front-067-crane-full-noon | Independent grids with nearby support | 56 | 56 | 0 | 0 | 34 | 34 | 18 (32.1%) | 18 | 18 | 18 / 33 / 0 | 52.17% | 18 |
| front-067-crane-full-noon | Independent grids with atlas-verified footprints | 56 | 56 | 0 | 0 | 34 | 34 | 18 (32.1%) | 18 | 18 | 18 / 33 / 0 | 52.17% | 18 |
| front-067-crane-full-noon | Folded-pixel grid bank | 56 | 56 | 0 | 0 | 34 | 34 | 18 (32.1%) | 18 | 18 | 18 / 33 / 0 | 52.17% | 18 |
| front-067-crane-full-noon | Local texture correspondences | 56 | 56 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 268 | 34 / 17 / 234 | 21.32% | 0 |
| front-068-water-tower-full-noon | Expanded Split-Border | 585 | 576 | 41 | 162 | 162 | 162 | 124 (21.2%) | 76 | 424 | 258 / 352 / 166 | 49.90% | 101 |
| front-068-water-tower-full-noon | Independent grids with photographed appearance | 585 | 576 | 41 | 162 | 306 | 306 | 268 (45.8%) | 268 | 268 | 268 / 342 / 0 | 61.05% | 268 |
| front-068-water-tower-full-noon | Independent grids with unrestricted footprints | 585 | 576 | 41 | 162 | 313 | 313 | 275 (47.0%) | 268 | 338 | 268 / 342 / 70 | 56.54% | 268 |
| front-068-water-tower-full-noon | Independent grids with nearby support | 585 | 576 | 41 | 162 | 313 | 313 | 275 (47.0%) | 268 | 304 | 268 / 342 / 36 | 58.64% | 268 |
| front-068-water-tower-full-noon | Independent grids with atlas-verified footprints | 585 | 576 | 41 | 162 | 306 | 306 | 268 (45.8%) | 268 | 268 | 268 / 342 / 0 | 61.05% | 268 |
| front-068-water-tower-full-noon | Folded-pixel grid bank | 585 | 576 | 41 | 162 | 313 | 313 | 275 (47.0%) | 268 | 338 | 268 / 342 / 70 | 56.54% | 268 |
| front-068-water-tower-full-noon | Local texture correspondences | 585 | 576 | 41 | 162 | 312 | 312 | 274 (46.8%) | 267 | 337 | 267 / 343 / 70 | 56.39% | 267 |
| front-069-windmill-full-noon | Expanded Split-Border | 1,762 | 1,675 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 1,661 / 0 | 0.00% | 0 |
| front-069-windmill-full-noon | Independent grids with photographed appearance | 1,762 | 1,675 | 0 | 0 | 919 | 919 | 919 (52.2%) | 788 | 975 | 883 / 778 / 92 | 67.00% | 770 |
| front-069-windmill-full-noon | Independent grids with unrestricted footprints | 1,762 | 1,675 | 0 | 0 | 1,010 | 1,010 | 1,010 (57.3%) | 788 | 1,407 | 1,007 / 654 / 400 | 65.65% | 770 |
| front-069-windmill-full-noon | Independent grids with nearby support | 1,762 | 1,675 | 0 | 0 | 927 | 927 | 927 (52.6%) | 788 | 1,020 | 920 / 741 / 100 | 68.63% | 770 |
| front-069-windmill-full-noon | Independent grids with atlas-verified footprints | 1,762 | 1,675 | 0 | 0 | 800 | 800 | 800 (45.4%) | 788 | 827 | 781 / 880 / 46 | 62.78% | 770 |
| front-069-windmill-full-noon | Folded-pixel grid bank | 1,762 | 1,675 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 1,661 / 0 | 0.00% | 0 |
| front-069-windmill-full-noon | Local texture correspondences | 1,762 | 1,675 | 0 | 0 | 1,010 | 1,010 | 1,010 (57.3%) | 788 | 1,407 | 1,007 / 654 / 400 | 65.65% | 770 |
| front-070-vault-full-noon | Expanded Split-Border | 127 | 127 | 33 | 59 | 59 | 47 | 0 (0.0%) | 0 | 666 | 28 / 110 / 638 | 6.97% | 4 |
| front-070-vault-full-noon | Independent grids with photographed appearance | 127 | 127 | 33 | 59 | 59 | 47 | 0 (0.0%) | 0 | 666 | 28 / 110 / 638 | 6.97% | 4 |
| front-070-vault-full-noon | Independent grids with unrestricted footprints | 127 | 127 | 33 | 59 | 59 | 47 | 0 (0.0%) | 0 | 666 | 28 / 110 / 638 | 6.97% | 4 |
| front-070-vault-full-noon | Independent grids with nearby support | 127 | 127 | 33 | 59 | 59 | 47 | 0 (0.0%) | 0 | 666 | 28 / 110 / 638 | 6.97% | 4 |
| front-070-vault-full-noon | Independent grids with atlas-verified footprints | 127 | 127 | 33 | 59 | 59 | 47 | 0 (0.0%) | 0 | 666 | 28 / 110 / 638 | 6.97% | 4 |
| front-070-vault-full-noon | Folded-pixel grid bank | 127 | 127 | 33 | 59 | 59 | 47 | 0 (0.0%) | 0 | 666 | 28 / 110 / 638 | 6.97% | 4 |
| front-070-vault-full-noon | Local texture correspondences | 127 | 127 | 33 | 59 | 59 | 47 | 0 (0.0%) | 0 | 666 | 28 / 110 / 638 | 6.97% | 4 |
| front-071-arcade-full-noon | Expanded Split-Border | 505 | 495 | 54 | 167 | 167 | 167 | 114 (22.6%) | 62 | 183 | 126 / 338 / 57 | 38.95% | 63 |
| front-071-arcade-full-noon | Independent grids with photographed appearance | 505 | 495 | 54 | 167 | 231 | 231 | 213 (42.2%) | 210 | 213 | 213 / 251 / 0 | 62.92% | 210 |
| front-071-arcade-full-noon | Independent grids with unrestricted footprints | 505 | 495 | 54 | 167 | 232 | 232 | 214 (42.4%) | 210 | 215 | 213 / 251 / 2 | 62.74% | 210 |
| front-071-arcade-full-noon | Independent grids with nearby support | 505 | 495 | 54 | 167 | 232 | 232 | 214 (42.4%) | 210 | 215 | 213 / 251 / 2 | 62.74% | 210 |
| front-071-arcade-full-noon | Independent grids with atlas-verified footprints | 505 | 495 | 54 | 167 | 228 | 228 | 210 (41.6%) | 210 | 210 | 210 / 254 / 0 | 62.31% | 210 |
| front-071-arcade-full-noon | Folded-pixel grid bank | 505 | 495 | 54 | 167 | 232 | 232 | 214 (42.4%) | 210 | 215 | 213 / 251 / 2 | 62.74% | 210 |
| front-071-arcade-full-noon | Local texture correspondences | 505 | 495 | 54 | 167 | 167 | 167 | 114 (22.6%) | 62 | 183 | 126 / 338 / 57 | 38.95% | 63 |
| front-072-sawtooth-full-noon | Expanded Split-Border | 4,107 | 3,204 | 8 | 280 | 280 | 280 | 280 (6.8%) | 128 | 2,669 | 1,045 / 2,993 / 1,624 | 31.16% | 153 |
| front-072-sawtooth-full-noon | Independent grids with photographed appearance | 4,107 | 3,204 | 8 | 280 | 1,321 | 1,321 | 754 (18.4%) | 651 | 776 | 717 / 3,321 / 59 | 29.79% | 633 |
| front-072-sawtooth-full-noon | Independent grids with unrestricted footprints | 4,107 | 3,204 | 8 | 280 | 1,578 | 1,578 | 987 (24.0%) | 651 | 1,740 | 785 / 3,253 / 955 | 27.17% | 626 |
| front-072-sawtooth-full-noon | Independent grids with nearby support | 4,107 | 3,204 | 8 | 280 | 1,277 | 1,277 | 738 (18.0%) | 651 | 791 | 720 / 3,318 / 71 | 29.82% | 626 |
| front-072-sawtooth-full-noon | Independent grids with atlas-verified footprints | 4,107 | 3,204 | 8 | 280 | 1,056 | 1,056 | 653 (15.9%) | 651 | 664 | 639 / 3,399 / 25 | 27.18% | 626 |
| front-072-sawtooth-full-noon | Folded-pixel grid bank | 4,107 | 3,204 | 8 | 280 | 280 | 280 | 280 (6.8%) | 128 | 2,669 | 1,045 / 2,993 / 1,624 | 31.16% | 153 |
| front-072-sawtooth-full-noon | Local texture correspondences | 4,107 | 3,204 | 8 | 280 | 1,578 | 1,578 | 987 (24.0%) | 651 | 1,740 | 785 / 3,253 / 955 | 27.17% | 626 |
| front-073-skybridge-full-noon | Expanded Split-Border | 102 | 101 | 2 | 20 | 20 | 20 | 0 (0.0%) | 0 | 2,393 | 38 / 59 / 2,355 | 3.05% | 0 |
| front-073-skybridge-full-noon | Independent grids with photographed appearance | 102 | 101 | 2 | 20 | 41 | 41 | 0 (0.0%) | 0 | 2,393 | 38 / 59 / 2,355 | 3.05% | 0 |
| front-073-skybridge-full-noon | Independent grids with unrestricted footprints | 102 | 101 | 2 | 20 | 44 | 44 | 0 (0.0%) | 0 | 2,393 | 38 / 59 / 2,355 | 3.05% | 0 |
| front-073-skybridge-full-noon | Independent grids with nearby support | 102 | 101 | 2 | 20 | 44 | 44 | 0 (0.0%) | 0 | 2,393 | 38 / 59 / 2,355 | 3.05% | 0 |
| front-073-skybridge-full-noon | Independent grids with atlas-verified footprints | 102 | 101 | 2 | 20 | 41 | 41 | 0 (0.0%) | 0 | 2,393 | 38 / 59 / 2,355 | 3.05% | 0 |
| front-073-skybridge-full-noon | Folded-pixel grid bank | 102 | 101 | 2 | 20 | 44 | 44 | 0 (0.0%) | 0 | 2,393 | 38 / 59 / 2,355 | 3.05% | 0 |
| front-073-skybridge-full-noon | Local texture correspondences | 102 | 101 | 2 | 20 | 20 | 20 | 0 (0.0%) | 0 | 2,393 | 38 / 59 / 2,355 | 3.05% | 0 |
| front-074-terrace-full-noon | Expanded Split-Border | 412 | 389 | 0 | 2 | 2 | 2 | 2 (0.5%) | 0 | 80 | 68 / 373 / 12 | 26.10% | 7 |
| front-074-terrace-full-noon | Independent grids with photographed appearance | 412 | 389 | 0 | 2 | 163 | 163 | 147 (35.7%) | 147 | 151 | 146 / 295 / 5 | 49.32% | 146 |
| front-074-terrace-full-noon | Independent grids with unrestricted footprints | 412 | 389 | 0 | 2 | 173 | 173 | 157 (38.1%) | 147 | 268 | 146 / 295 / 122 | 41.18% | 146 |
| front-074-terrace-full-noon | Independent grids with nearby support | 412 | 389 | 0 | 2 | 163 | 163 | 147 (35.7%) | 147 | 152 | 146 / 295 / 6 | 49.24% | 146 |
| front-074-terrace-full-noon | Independent grids with atlas-verified footprints | 412 | 389 | 0 | 2 | 163 | 163 | 147 (35.7%) | 147 | 150 | 146 / 295 / 4 | 49.41% | 146 |
| front-074-terrace-full-noon | Folded-pixel grid bank | 412 | 389 | 0 | 2 | 173 | 173 | 157 (38.1%) | 147 | 268 | 146 / 295 / 122 | 41.18% | 146 |
| front-074-terrace-full-noon | Local texture correspondences | 412 | 389 | 0 | 2 | 2 | 2 | 2 (0.5%) | 0 | 80 | 68 / 373 / 12 | 26.10% | 7 |
| front-075-portico-full-noon | Expanded Split-Border | 4,820 | 4,662 | 61 | 1,224 | 1,224 | 978 | 456 (9.5%) | 187 | 1,157 | 929 / 4,044 / 228 | 30.31% | 352 |
| front-075-portico-full-noon | Independent grids with photographed appearance | 4,820 | 4,662 | 61 | 1,224 | 2,112 | 1,866 | 963 (20.0%) | 881 | 964 | 962 / 4,011 / 2 | 32.41% | 881 |
| front-075-portico-full-noon | Independent grids with unrestricted footprints | 4,820 | 4,662 | 61 | 1,224 | 2,270 | 2,024 | 1,067 (22.1%) | 881 | 1,218 | 996 / 3,977 / 222 | 32.18% | 881 |
| front-075-portico-full-noon | Independent grids with nearby support | 4,820 | 4,662 | 61 | 1,224 | 2,171 | 1,925 | 990 (20.5%) | 881 | 1,041 | 966 / 4,007 / 75 | 32.13% | 881 |
| front-075-portico-full-noon | Independent grids with atlas-verified footprints | 4,820 | 4,662 | 61 | 1,224 | 2,006 | 1,760 | 904 (18.8%) | 881 | 904 | 904 / 4,069 / 0 | 30.76% | 881 |
| front-075-portico-full-noon | Folded-pixel grid bank | 4,820 | 4,662 | 61 | 1,224 | 2,082 | 1,836 | 1,066 (22.1%) | 895 | 1,218 | 996 / 3,977 / 222 | 32.18% | 895 |
| front-075-portico-full-noon | Local texture correspondences | 4,820 | 4,662 | 61 | 1,224 | 2,270 | 2,024 | 1,067 (22.1%) | 881 | 1,218 | 996 / 3,977 / 222 | 32.18% | 881 |
| front-076-bell-tower-full-noon | Expanded Split-Border | 117 | 115 | 5 | 35 | 35 | 35 | 0 (0.0%) | 0 | 1,547 | 54 / 88 / 1,493 | 6.39% | 0 |
| front-076-bell-tower-full-noon | Independent grids with photographed appearance | 117 | 115 | 5 | 35 | 56 | 56 | 0 (0.0%) | 0 | 1,547 | 54 / 88 / 1,493 | 6.39% | 0 |
| front-076-bell-tower-full-noon | Independent grids with unrestricted footprints | 117 | 115 | 5 | 35 | 58 | 58 | 0 (0.0%) | 0 | 1,547 | 54 / 88 / 1,493 | 6.39% | 0 |
| front-076-bell-tower-full-noon | Independent grids with nearby support | 117 | 115 | 5 | 35 | 58 | 58 | 0 (0.0%) | 0 | 1,547 | 54 / 88 / 1,493 | 6.39% | 0 |
| front-076-bell-tower-full-noon | Independent grids with atlas-verified footprints | 117 | 115 | 5 | 35 | 56 | 56 | 0 (0.0%) | 0 | 1,547 | 54 / 88 / 1,493 | 6.39% | 0 |
| front-076-bell-tower-full-noon | Folded-pixel grid bank | 117 | 115 | 5 | 35 | 58 | 58 | 0 (0.0%) | 0 | 1,547 | 54 / 88 / 1,493 | 6.39% | 0 |
| front-076-bell-tower-full-noon | Local texture correspondences | 117 | 115 | 5 | 35 | 35 | 35 | 0 (0.0%) | 0 | 1,547 | 54 / 88 / 1,493 | 6.39% | 0 |
| front-077-viaduct-full-noon | Expanded Split-Border | 520 | 512 | 45 | 96 | 96 | 3 | 0 (0.0%) | 0 | 1,359 | 163 / 293 / 1,196 | 17.96% | 14 |
| front-077-viaduct-full-noon | Independent grids with photographed appearance | 520 | 512 | 45 | 96 | 280 | 187 | 184 (35.4%) | 183 | 184 | 184 / 272 / 0 | 57.50% | 183 |
| front-077-viaduct-full-noon | Independent grids with unrestricted footprints | 520 | 512 | 45 | 96 | 281 | 188 | 185 (35.6%) | 183 | 189 | 184 / 272 / 5 | 57.05% | 183 |
| front-077-viaduct-full-noon | Independent grids with nearby support | 520 | 512 | 45 | 96 | 281 | 188 | 185 (35.6%) | 183 | 189 | 184 / 272 / 5 | 57.05% | 183 |
| front-077-viaduct-full-noon | Independent grids with atlas-verified footprints | 520 | 512 | 45 | 96 | 280 | 187 | 184 (35.4%) | 183 | 184 | 184 / 272 / 0 | 57.50% | 183 |
| front-077-viaduct-full-noon | Folded-pixel grid bank | 520 | 512 | 45 | 96 | 281 | 188 | 185 (35.6%) | 183 | 189 | 184 / 272 / 5 | 57.05% | 183 |
| front-077-viaduct-full-noon | Local texture correspondences | 520 | 512 | 45 | 96 | 157 | 3 | 0 (0.0%) | 0 | 1,359 | 163 / 293 / 1,196 | 17.96% | 14 |
| front-078-observatory-full-noon | Expanded Split-Border | 2,746 | 2,662 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 2,959 / 0 | 0.00% | 0 |
| front-078-observatory-full-noon | Independent grids with photographed appearance | 2,746 | 2,662 | 0 | 0 | 1,203 | 1,203 | 1,203 (43.8%) | 1,123 | 1,255 | 1,104 / 1,855 / 151 | 52.40% | 1,088 |
| front-078-observatory-full-noon | Independent grids with unrestricted footprints | 2,746 | 2,662 | 0 | 0 | 1,452 | 1,452 | 1,452 (52.9%) | 1,123 | 2,157 | 1,125 / 1,834 / 1,032 | 43.98% | 964 |
| front-078-observatory-full-noon | Independent grids with nearby support | 2,746 | 2,662 | 0 | 0 | 1,185 | 1,185 | 1,185 (43.2%) | 1,123 | 1,264 | 1,110 / 1,849 / 154 | 52.57% | 1,088 |
| front-078-observatory-full-noon | Independent grids with atlas-verified footprints | 2,746 | 2,662 | 0 | 0 | 1,124 | 1,124 | 1,124 (40.9%) | 1,123 | 1,140 | 1,088 / 1,871 / 52 | 53.09% | 1,088 |
| front-078-observatory-full-noon | Folded-pixel grid bank | 2,746 | 2,662 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 2,959 / 0 | 0.00% | 0 |
| front-078-observatory-full-noon | Local texture correspondences | 2,746 | 2,662 | 0 | 0 | 1,452 | 1,452 | 1,452 (52.9%) | 1,123 | 2,157 | 1,125 / 1,834 / 1,032 | 43.98% | 964 |
| front-079-gatehouse-full-noon | Expanded Split-Border | 145 | 142 | 5 | 12 | 12 | 12 | 0 (0.0%) | 0 | 1,525 | 26 / 99 / 1,499 | 3.15% | 0 |
| front-079-gatehouse-full-noon | Independent grids with photographed appearance | 145 | 142 | 5 | 12 | 33 | 33 | 0 (0.0%) | 0 | 168 | 42 / 83 / 126 | 28.67% | 3 |
| front-079-gatehouse-full-noon | Independent grids with unrestricted footprints | 145 | 142 | 5 | 12 | 34 | 34 | 0 (0.0%) | 0 | 168 | 42 / 83 / 126 | 28.67% | 3 |
| front-079-gatehouse-full-noon | Independent grids with nearby support | 145 | 142 | 5 | 12 | 34 | 34 | 0 (0.0%) | 0 | 168 | 42 / 83 / 126 | 28.67% | 3 |
| front-079-gatehouse-full-noon | Independent grids with atlas-verified footprints | 145 | 142 | 5 | 12 | 33 | 33 | 0 (0.0%) | 0 | 168 | 42 / 83 / 126 | 28.67% | 3 |
| front-079-gatehouse-full-noon | Folded-pixel grid bank | 145 | 142 | 5 | 12 | 34 | 34 | 0 (0.0%) | 0 | 168 | 42 / 83 / 126 | 28.67% | 3 |
| front-079-gatehouse-full-noon | Local texture correspondences | 145 | 142 | 5 | 12 | 12 | 12 | 0 (0.0%) | 0 | 1,525 | 26 / 99 / 1,499 | 3.15% | 0 |
| front-080-gabled-hall-full-noon | Expanded Split-Border | 962 | 925 | 18 | 198 | 198 | 198 | 150 (15.6%) | 59 | 465 | 196 / 703 / 269 | 28.74% | 35 |
| front-080-gabled-hall-full-noon | Independent grids with photographed appearance | 962 | 925 | 18 | 198 | 386 | 386 | 193 (20.1%) | 175 | 193 | 186 / 713 / 7 | 34.07% | 170 |
| front-080-gabled-hall-full-noon | Independent grids with unrestricted footprints | 962 | 925 | 18 | 198 | 483 | 483 | 287 (29.8%) | 175 | 354 | 190 / 709 / 164 | 30.33% | 109 |
| front-080-gabled-hall-full-noon | Independent grids with nearby support | 962 | 925 | 18 | 198 | 398 | 398 | 202 (21.0%) | 175 | 222 | 186 / 713 / 36 | 33.18% | 170 |
| front-080-gabled-hall-full-noon | Independent grids with atlas-verified footprints | 962 | 925 | 18 | 198 | 384 | 384 | 191 (19.9%) | 175 | 191 | 186 / 713 / 5 | 34.13% | 170 |
| front-080-gabled-hall-full-noon | Folded-pixel grid bank | 962 | 925 | 18 | 198 | 483 | 483 | 287 (29.8%) | 175 | 354 | 190 / 709 / 164 | 30.33% | 109 |
| front-080-gabled-hall-full-noon | Local texture correspondences | 962 | 925 | 18 | 198 | 559 | 559 | 364 (37.8%) | 161 | 377 | 199 / 700 / 178 | 31.19% | 68 |
| front-081-crane-full-noon | Expanded Split-Border | 1,821 | 1,749 | 19 | 350 | 350 | 350 | 350 (19.2%) | 98 | 1,171 | 884 / 1,199 / 287 | 54.33% | 155 |
| front-081-crane-full-noon | Independent grids with photographed appearance | 1,821 | 1,749 | 19 | 350 | 993 | 993 | 909 (49.9%) | 784 | 912 | 908 / 1,175 / 4 | 60.63% | 784 |
| front-081-crane-full-noon | Independent grids with unrestricted footprints | 1,821 | 1,749 | 19 | 350 | 1,107 | 1,107 | 1,005 (55.2%) | 784 | 1,068 | 998 / 1,085 / 70 | 63.34% | 784 |
| front-081-crane-full-noon | Independent grids with nearby support | 1,821 | 1,749 | 19 | 350 | 1,085 | 1,085 | 989 (54.3%) | 784 | 1,020 | 983 / 1,100 / 37 | 63.36% | 784 |
| front-081-crane-full-noon | Independent grids with atlas-verified footprints | 1,821 | 1,749 | 19 | 350 | 880 | 880 | 808 (44.4%) | 784 | 809 | 807 / 1,276 / 2 | 55.81% | 784 |
| front-081-crane-full-noon | Folded-pixel grid bank | 1,821 | 1,749 | 19 | 350 | 451 | 451 | 350 (19.2%) | 98 | 1,171 | 884 / 1,199 / 287 | 54.33% | 155 |
| front-081-crane-full-noon | Local texture correspondences | 1,821 | 1,749 | 19 | 350 | 1,107 | 1,107 | 1,005 (55.2%) | 784 | 1,068 | 998 / 1,085 / 70 | 63.34% | 784 |
| front-082-water-tower-full-noon | Expanded Split-Border | 103 | 103 | 2 | 3 | 3 | 3 | 3 (2.9%) | 3 | 3 | 3 / 84 / 0 | 6.67% | 3 |
| front-082-water-tower-full-noon | Independent grids with photographed appearance | 103 | 103 | 2 | 3 | 53 | 53 | 41 (39.8%) | 41 | 41 | 41 / 46 / 0 | 64.06% | 41 |
| front-082-water-tower-full-noon | Independent grids with unrestricted footprints | 103 | 103 | 2 | 3 | 56 | 56 | 43 (41.7%) | 41 | 43 | 41 / 46 / 2 | 63.08% | 41 |
| front-082-water-tower-full-noon | Independent grids with nearby support | 103 | 103 | 2 | 3 | 56 | 56 | 43 (41.7%) | 41 | 43 | 41 / 46 / 2 | 63.08% | 41 |
| front-082-water-tower-full-noon | Independent grids with atlas-verified footprints | 103 | 103 | 2 | 3 | 53 | 53 | 41 (39.8%) | 41 | 41 | 41 / 46 / 0 | 64.06% | 41 |
| front-082-water-tower-full-noon | Folded-pixel grid bank | 103 | 103 | 2 | 3 | 56 | 56 | 43 (41.7%) | 41 | 43 | 41 / 46 / 2 | 63.08% | 41 |
| front-082-water-tower-full-noon | Local texture correspondences | 103 | 103 | 2 | 3 | 3 | 3 | 3 (2.9%) | 3 | 3 | 3 / 84 / 0 | 6.67% | 3 |
| front-083-windmill-full-noon | Expanded Split-Border | 337 | 321 | 8 | 67 | 67 | 67 | 63 (18.7%) | 36 | 152 | 73 / 218 / 79 | 32.96% | 16 |
| front-083-windmill-full-noon | Independent grids with photographed appearance | 337 | 321 | 8 | 67 | 112 | 112 | 108 (32.0%) | 108 | 108 | 108 / 183 / 0 | 54.14% | 108 |
| front-083-windmill-full-noon | Independent grids with unrestricted footprints | 337 | 321 | 8 | 67 | 127 | 127 | 123 (36.5%) | 108 | 172 | 108 / 183 / 64 | 46.65% | 108 |
| front-083-windmill-full-noon | Independent grids with nearby support | 337 | 321 | 8 | 67 | 120 | 120 | 116 (34.4%) | 108 | 130 | 108 / 183 / 22 | 51.31% | 108 |
| front-083-windmill-full-noon | Independent grids with atlas-verified footprints | 337 | 321 | 8 | 67 | 112 | 112 | 108 (32.0%) | 108 | 108 | 108 / 183 / 0 | 54.14% | 108 |
| front-083-windmill-full-noon | Folded-pixel grid bank | 337 | 321 | 8 | 67 | 127 | 127 | 123 (36.5%) | 108 | 172 | 108 / 183 / 64 | 46.65% | 108 |
| front-083-windmill-full-noon | Local texture correspondences | 337 | 321 | 8 | 67 | 67 | 67 | 63 (18.7%) | 36 | 152 | 73 / 218 / 79 | 32.96% | 16 |
| front-084-vault-full-noon | Expanded Split-Border | 2,633 | 2,490 | 0 | 225 | 225 | 225 | 164 (6.2%) | 33 | 1,061 | 547 / 3,107 / 514 | 23.20% | 75 |
| front-084-vault-full-noon | Independent grids with photographed appearance | 2,633 | 2,490 | 0 | 225 | 424 | 424 | 424 (16.1%) | 260 | 547 | 411 / 3,243 / 136 | 19.57% | 219 |
| front-084-vault-full-noon | Independent grids with unrestricted footprints | 2,633 | 2,490 | 0 | 225 | 597 | 597 | 597 (22.7%) | 260 | 1,086 | 641 / 3,013 / 445 | 27.05% | 252 |
| front-084-vault-full-noon | Independent grids with nearby support | 2,633 | 2,490 | 0 | 225 | 378 | 378 | 378 (14.4%) | 260 | 416 | 364 / 3,290 / 52 | 17.89% | 236 |
| front-084-vault-full-noon | Independent grids with atlas-verified footprints | 2,633 | 2,490 | 0 | 225 | 268 | 268 | 268 (10.2%) | 260 | 294 | 262 / 3,392 / 32 | 13.27% | 236 |
| front-084-vault-full-noon | Folded-pixel grid bank | 2,633 | 2,490 | 0 | 225 | 597 | 597 | 597 (22.7%) | 260 | 1,086 | 641 / 3,013 / 445 | 27.05% | 252 |
| front-084-vault-full-noon | Local texture correspondences | 2,633 | 2,490 | 0 | 225 | 746 | 746 | 516 (19.6%) | 278 | 1,067 | 621 / 3,033 / 446 | 26.31% | 280 |
| front-085-arcade-full-noon | Expanded Split-Border | 194 | 193 | 39 | 62 | 62 | 32 | 32 (16.5%) | 15 | 77 | 49 / 133 / 28 | 37.84% | 19 |
| front-085-arcade-full-noon | Independent grids with photographed appearance | 194 | 193 | 39 | 62 | 98 | 68 | 68 (35.1%) | 68 | 68 | 68 / 114 / 0 | 54.40% | 68 |
| front-085-arcade-full-noon | Independent grids with unrestricted footprints | 194 | 193 | 39 | 62 | 98 | 68 | 68 (35.1%) | 68 | 68 | 68 / 114 / 0 | 54.40% | 68 |
| front-085-arcade-full-noon | Independent grids with nearby support | 194 | 193 | 39 | 62 | 98 | 68 | 68 (35.1%) | 68 | 68 | 68 / 114 / 0 | 54.40% | 68 |
| front-085-arcade-full-noon | Independent grids with atlas-verified footprints | 194 | 193 | 39 | 62 | 98 | 68 | 68 (35.1%) | 68 | 68 | 68 / 114 / 0 | 54.40% | 68 |
| front-085-arcade-full-noon | Folded-pixel grid bank | 194 | 193 | 39 | 62 | 98 | 68 | 68 (35.1%) | 68 | 68 | 68 / 114 / 0 | 54.40% | 68 |
| front-085-arcade-full-noon | Local texture correspondences | 194 | 193 | 39 | 62 | 62 | 32 | 32 (16.5%) | 15 | 77 | 49 / 133 / 28 | 37.84% | 19 |
| front-086-sawtooth-full-noon | Expanded Split-Border | 373 | 365 | 18 | 72 | 72 | 72 | 46 (12.3%) | 14 | 137 | 108 / 238 / 29 | 44.72% | 33 |
| front-086-sawtooth-full-noon | Independent grids with photographed appearance | 373 | 365 | 18 | 72 | 272 | 272 | 134 (35.9%) | 119 | 134 | 134 / 212 / 0 | 55.83% | 119 |
| front-086-sawtooth-full-noon | Independent grids with unrestricted footprints | 373 | 365 | 18 | 72 | 275 | 275 | 134 (35.9%) | 119 | 139 | 134 / 212 / 5 | 55.26% | 119 |
| front-086-sawtooth-full-noon | Independent grids with nearby support | 373 | 365 | 18 | 72 | 275 | 275 | 134 (35.9%) | 119 | 139 | 134 / 212 / 5 | 55.26% | 119 |
| front-086-sawtooth-full-noon | Independent grids with atlas-verified footprints | 373 | 365 | 18 | 72 | 271 | 271 | 134 (35.9%) | 119 | 134 | 134 / 212 / 0 | 55.83% | 119 |
| front-086-sawtooth-full-noon | Folded-pixel grid bank | 373 | 365 | 18 | 72 | 275 | 275 | 134 (35.9%) | 119 | 139 | 134 / 212 / 5 | 55.26% | 119 |
| front-086-sawtooth-full-noon | Local texture correspondences | 373 | 365 | 18 | 72 | 274 | 274 | 134 (35.9%) | 119 | 139 | 134 / 212 / 5 | 55.26% | 119 |
| front-087-skybridge-full-noon | Expanded Split-Border | 3,372 | 3,182 | 11 | 0 | 0 | 0 | 0 (0.0%) | 0 | 52 | 52 / 3,747 / 0 | 2.70% | 0 |
| front-087-skybridge-full-noon | Independent grids with photographed appearance | 3,372 | 3,182 | 11 | 0 | 752 | 752 | 752 (22.3%) | 730 | 752 | 752 / 3,047 / 0 | 33.05% | 730 |
| front-087-skybridge-full-noon | Independent grids with unrestricted footprints | 3,372 | 3,182 | 11 | 0 | 849 | 849 | 849 (25.2%) | 730 | 1,138 | 756 / 3,043 / 382 | 30.63% | 730 |
| front-087-skybridge-full-noon | Independent grids with nearby support | 3,372 | 3,182 | 11 | 0 | 756 | 756 | 756 (22.4%) | 730 | 793 | 756 / 3,043 / 37 | 32.93% | 730 |
| front-087-skybridge-full-noon | Independent grids with atlas-verified footprints | 3,372 | 3,182 | 11 | 0 | 730 | 730 | 730 (21.6%) | 730 | 730 | 730 / 3,069 / 0 | 32.24% | 730 |
| front-087-skybridge-full-noon | Folded-pixel grid bank | 3,372 | 3,182 | 11 | 0 | 849 | 849 | 849 (25.2%) | 730 | 1,138 | 756 / 3,043 / 382 | 30.63% | 730 |
| front-087-skybridge-full-noon | Local texture correspondences | 3,372 | 3,182 | 11 | 0 | 850 | 850 | 850 (25.2%) | 710 | 1,140 | 756 / 3,043 / 384 | 30.61% | 710 |
| front-088-terrace-full-noon | Expanded Split-Border | 155 | 149 | 21 | 72 | 72 | 72 | 35 (22.6%) | 11 | 72 | 53 / 114 / 19 | 44.35% | 18 |
| front-088-terrace-full-noon | Independent grids with photographed appearance | 155 | 149 | 21 | 72 | 108 | 108 | 72 (46.5%) | 72 | 72 | 72 / 95 / 0 | 60.25% | 72 |
| front-088-terrace-full-noon | Independent grids with unrestricted footprints | 155 | 149 | 21 | 72 | 111 | 111 | 75 (48.4%) | 72 | 75 | 75 / 92 / 0 | 61.98% | 72 |
| front-088-terrace-full-noon | Independent grids with nearby support | 155 | 149 | 21 | 72 | 111 | 111 | 75 (48.4%) | 72 | 75 | 75 / 92 / 0 | 61.98% | 72 |
| front-088-terrace-full-noon | Independent grids with atlas-verified footprints | 155 | 149 | 21 | 72 | 108 | 108 | 72 (46.5%) | 72 | 72 | 72 / 95 / 0 | 60.25% | 72 |
| front-088-terrace-full-noon | Folded-pixel grid bank | 155 | 149 | 21 | 72 | 111 | 111 | 75 (48.4%) | 72 | 75 | 75 / 92 / 0 | 61.98% | 72 |
| front-088-terrace-full-noon | Local texture correspondences | 155 | 149 | 21 | 72 | 37 | 37 | 0 (0.0%) | 0 | 267 | 68 / 99 / 199 | 31.34% | 0 |
| front-089-portico-full-noon | Expanded Split-Border | 1,022 | 981 | 68 | 274 | 274 | 274 | 0 (0.0%) | 0 | 746 | 225 / 777 / 521 | 25.74% | 10 |
| front-089-portico-full-noon | Independent grids with photographed appearance | 1,022 | 981 | 68 | 274 | 364 | 364 | 0 (0.0%) | 0 | 746 | 225 / 777 / 521 | 25.74% | 10 |
| front-089-portico-full-noon | Independent grids with unrestricted footprints | 1,022 | 981 | 68 | 274 | 410 | 410 | 0 (0.0%) | 0 | 746 | 225 / 777 / 521 | 25.74% | 10 |
| front-089-portico-full-noon | Independent grids with nearby support | 1,022 | 981 | 68 | 274 | 407 | 407 | 0 (0.0%) | 0 | 746 | 225 / 777 / 521 | 25.74% | 10 |
| front-089-portico-full-noon | Independent grids with atlas-verified footprints | 1,022 | 981 | 68 | 274 | 362 | 362 | 0 (0.0%) | 0 | 746 | 225 / 777 / 521 | 25.74% | 10 |
| front-089-portico-full-noon | Folded-pixel grid bank | 1,022 | 981 | 68 | 274 | 410 | 410 | 0 (0.0%) | 0 | 746 | 225 / 777 / 521 | 25.74% | 10 |
| front-089-portico-full-noon | Local texture correspondences | 1,022 | 981 | 68 | 274 | 274 | 274 | 0 (0.0%) | 0 | 746 | 225 / 777 / 521 | 25.74% | 10 |
| front-090-bell-tower-full-noon | Expanded Split-Border | 3,081 | 2,999 | 2 | 122 | 122 | 122 | 122 (4.0%) | 21 | 498 | 464 / 2,733 / 34 | 25.12% | 48 |
| front-090-bell-tower-full-noon | Independent grids with photographed appearance | 3,081 | 2,999 | 2 | 122 | 1,695 | 1,695 | 1,212 (39.3%) | 871 | 1,216 | 1,209 / 1,988 / 7 | 54.79% | 871 |
| front-090-bell-tower-full-noon | Independent grids with unrestricted footprints | 3,081 | 2,999 | 2 | 122 | 1,892 | 1,892 | 1,401 (45.5%) | 871 | 1,748 | 1,295 / 1,902 / 453 | 52.38% | 699 |
| front-090-bell-tower-full-noon | Independent grids with nearby support | 3,081 | 2,999 | 2 | 122 | 1,569 | 1,569 | 1,081 (35.1%) | 871 | 1,128 | 1,058 / 2,139 / 70 | 48.92% | 699 |
| front-090-bell-tower-full-noon | Independent grids with atlas-verified footprints | 3,081 | 2,999 | 2 | 122 | 1,418 | 1,418 | 938 (30.4%) | 871 | 938 | 938 / 2,259 / 0 | 45.37% | 871 |
| front-090-bell-tower-full-noon | Folded-pixel grid bank | 3,081 | 2,999 | 2 | 122 | 491 | 491 | 491 (15.9%) | 466 | 528 | 487 / 2,710 / 41 | 26.15% | 378 |
| front-090-bell-tower-full-noon | Local texture correspondences | 3,081 | 2,999 | 2 | 122 | 1,890 | 1,890 | 1,401 (45.5%) | 871 | 1,748 | 1,295 / 1,902 / 453 | 52.38% | 699 |
| front-091-viaduct-full-noon | Expanded Split-Border | 158 | 154 | 53 | 109 | 109 | 109 | 80 (50.6%) | 49 | 80 | 80 / 79 / 0 | 66.95% | 49 |
| front-091-viaduct-full-noon | Independent grids with photographed appearance | 158 | 154 | 53 | 109 | 109 | 109 | 80 (50.6%) | 49 | 80 | 80 / 79 / 0 | 66.95% | 49 |
| front-091-viaduct-full-noon | Independent grids with unrestricted footprints | 158 | 154 | 53 | 109 | 109 | 109 | 80 (50.6%) | 49 | 80 | 80 / 79 / 0 | 66.95% | 49 |
| front-091-viaduct-full-noon | Independent grids with nearby support | 158 | 154 | 53 | 109 | 109 | 109 | 80 (50.6%) | 49 | 80 | 80 / 79 / 0 | 66.95% | 49 |
| front-091-viaduct-full-noon | Independent grids with atlas-verified footprints | 158 | 154 | 53 | 109 | 109 | 109 | 80 (50.6%) | 49 | 80 | 80 / 79 / 0 | 66.95% | 49 |
| front-091-viaduct-full-noon | Folded-pixel grid bank | 158 | 154 | 53 | 109 | 109 | 109 | 80 (50.6%) | 49 | 80 | 80 / 79 / 0 | 66.95% | 49 |
| front-091-viaduct-full-noon | Local texture correspondences | 158 | 154 | 53 | 109 | 109 | 109 | 80 (50.6%) | 49 | 80 | 80 / 79 / 0 | 66.95% | 49 |
| front-092-observatory-full-noon | Expanded Split-Border | 617 | 581 | 51 | 167 | 167 | 167 | 0 (0.0%) | 0 | 377 | 126 / 503 / 251 | 25.05% | 6 |
| front-092-observatory-full-noon | Independent grids with photographed appearance | 617 | 581 | 51 | 167 | 263 | 263 | 0 (0.0%) | 0 | 377 | 126 / 503 / 251 | 25.05% | 6 |
| front-092-observatory-full-noon | Independent grids with unrestricted footprints | 617 | 581 | 51 | 167 | 263 | 263 | 0 (0.0%) | 0 | 377 | 126 / 503 / 251 | 25.05% | 6 |
| front-092-observatory-full-noon | Independent grids with nearby support | 617 | 581 | 51 | 167 | 263 | 263 | 0 (0.0%) | 0 | 377 | 126 / 503 / 251 | 25.05% | 6 |
| front-092-observatory-full-noon | Independent grids with atlas-verified footprints | 617 | 581 | 51 | 167 | 260 | 260 | 0 (0.0%) | 0 | 377 | 126 / 503 / 251 | 25.05% | 6 |
| front-092-observatory-full-noon | Folded-pixel grid bank | 617 | 581 | 51 | 167 | 263 | 263 | 0 (0.0%) | 0 | 377 | 126 / 503 / 251 | 25.05% | 6 |
| front-092-observatory-full-noon | Local texture correspondences | 617 | 581 | 51 | 167 | 257 | 257 | 0 (0.0%) | 0 | 377 | 126 / 503 / 251 | 25.05% | 6 |
| front-093-gatehouse-full-noon | Expanded Split-Border | 4,129 | 4,026 | 0 | 487 | 487 | 487 | 487 (11.8%) | 120 | 2,436 | 1,103 / 3,510 / 1,333 | 31.30% | 228 |
| front-093-gatehouse-full-noon | Independent grids with photographed appearance | 4,129 | 4,026 | 0 | 487 | 915 | 915 | 915 (22.2%) | 878 | 943 | 879 / 3,734 / 64 | 31.64% | 875 |
| front-093-gatehouse-full-noon | Independent grids with unrestricted footprints | 4,129 | 4,026 | 0 | 487 | 1,125 | 1,125 | 1,125 (27.2%) | 878 | 1,763 | 899 / 3,714 / 864 | 28.20% | 875 |
| front-093-gatehouse-full-noon | Independent grids with nearby support | 4,129 | 4,026 | 0 | 487 | 914 | 914 | 914 (22.1%) | 878 | 990 | 898 / 3,715 / 92 | 32.05% | 875 |
| front-093-gatehouse-full-noon | Independent grids with atlas-verified footprints | 4,129 | 4,026 | 0 | 487 | 878 | 878 | 878 (21.3%) | 878 | 881 | 875 / 3,738 / 6 | 31.85% | 875 |
| front-093-gatehouse-full-noon | Folded-pixel grid bank | 4,129 | 4,026 | 0 | 487 | 487 | 487 | 487 (11.8%) | 120 | 2,436 | 1,103 / 3,510 / 1,333 | 31.30% | 228 |
| front-093-gatehouse-full-noon | Local texture correspondences | 4,129 | 4,026 | 0 | 487 | 1,802 | 1,802 | 1,125 (27.2%) | 878 | 1,763 | 899 / 3,714 / 864 | 28.20% | 875 |
| front-094-gabled-hall-full-noon | Expanded Split-Border | 80 | 77 | 0 | 22 | 22 | 22 | 0 (0.0%) | 0 | 1,752 | 26 / 38 / 1,726 | 2.86% | 6 |
| front-094-gabled-hall-full-noon | Independent grids with photographed appearance | 80 | 77 | 0 | 22 | 32 | 32 | 0 (0.0%) | 0 | 628 | 26 / 38 / 602 | 7.51% | 4 |
| front-094-gabled-hall-full-noon | Independent grids with unrestricted footprints | 80 | 77 | 0 | 22 | 33 | 33 | 0 (0.0%) | 0 | 628 | 26 / 38 / 602 | 7.51% | 4 |
| front-094-gabled-hall-full-noon | Independent grids with nearby support | 80 | 77 | 0 | 22 | 33 | 33 | 0 (0.0%) | 0 | 628 | 26 / 38 / 602 | 7.51% | 4 |
| front-094-gabled-hall-full-noon | Independent grids with atlas-verified footprints | 80 | 77 | 0 | 22 | 32 | 32 | 0 (0.0%) | 0 | 628 | 26 / 38 / 602 | 7.51% | 4 |
| front-094-gabled-hall-full-noon | Folded-pixel grid bank | 80 | 77 | 0 | 22 | 33 | 33 | 0 (0.0%) | 0 | 628 | 26 / 38 / 602 | 7.51% | 4 |
| front-094-gabled-hall-full-noon | Local texture correspondences | 80 | 77 | 0 | 22 | 22 | 22 | 0 (0.0%) | 0 | 1,752 | 26 / 38 / 1,726 | 2.86% | 6 |
| front-095-crane-full-noon | Expanded Split-Border | 296 | 284 | 12 | 84 | 84 | 84 | 59 (19.9%) | 46 | 145 | 92 / 241 / 53 | 38.49% | 60 |
| front-095-crane-full-noon | Independent grids with photographed appearance | 296 | 284 | 12 | 84 | 182 | 182 | 138 (46.6%) | 138 | 138 | 138 / 195 / 0 | 58.60% | 138 |
| front-095-crane-full-noon | Independent grids with unrestricted footprints | 296 | 284 | 12 | 84 | 182 | 182 | 138 (46.6%) | 138 | 138 | 138 / 195 / 0 | 58.60% | 138 |
| front-095-crane-full-noon | Independent grids with nearby support | 296 | 284 | 12 | 84 | 182 | 182 | 138 (46.6%) | 138 | 138 | 138 / 195 / 0 | 58.60% | 138 |
| front-095-crane-full-noon | Independent grids with atlas-verified footprints | 296 | 284 | 12 | 84 | 182 | 182 | 138 (46.6%) | 138 | 138 | 138 / 195 / 0 | 58.60% | 138 |
| front-095-crane-full-noon | Folded-pixel grid bank | 296 | 284 | 12 | 84 | 182 | 182 | 138 (46.6%) | 138 | 138 | 138 / 195 / 0 | 58.60% | 138 |
| front-095-crane-full-noon | Local texture correspondences | 296 | 284 | 12 | 84 | 103 | 103 | 59 (19.9%) | 46 | 145 | 92 / 241 / 53 | 38.49% | 60 |
| front-096-water-tower-full-noon | Expanded Split-Border | 1,961 | 1,914 | 5 | 378 | 378 | 378 | 378 (19.3%) | 175 | 2,083 | 932 / 972 / 1,151 | 46.75% | 206 |
| front-096-water-tower-full-noon | Independent grids with photographed appearance | 1,961 | 1,914 | 5 | 378 | 1,024 | 1,024 | 1,024 (52.2%) | 971 | 1,029 | 1,012 / 892 / 17 | 69.01% | 969 |
| front-096-water-tower-full-noon | Independent grids with unrestricted footprints | 1,961 | 1,914 | 5 | 378 | 1,133 | 1,133 | 1,133 (57.8%) | 971 | 1,389 | 1,023 / 881 / 366 | 62.13% | 969 |
| front-096-water-tower-full-noon | Independent grids with nearby support | 1,961 | 1,914 | 5 | 378 | 1,038 | 1,038 | 1,038 (52.9%) | 971 | 1,121 | 1,020 / 884 / 101 | 67.44% | 969 |
| front-096-water-tower-full-noon | Independent grids with atlas-verified footprints | 1,961 | 1,914 | 5 | 378 | 974 | 974 | 974 (49.7%) | 971 | 978 | 969 / 935 / 9 | 67.24% | 969 |
| front-096-water-tower-full-noon | Folded-pixel grid bank | 1,961 | 1,914 | 5 | 378 | 378 | 378 | 378 (19.3%) | 175 | 2,083 | 932 / 972 / 1,151 | 46.75% | 206 |
| front-096-water-tower-full-noon | Local texture correspondences | 1,961 | 1,914 | 5 | 378 | 1,133 | 1,133 | 1,133 (57.8%) | 971 | 1,389 | 1,023 / 881 / 366 | 62.13% | 969 |
| front-097-windmill-full-noon | Expanded Split-Border | 63 | 63 | 4 | 3 | 3 | 3 | 0 (0.0%) | 0 | 114 | 38 / 20 / 76 | 44.19% | 5 |
| front-097-windmill-full-noon | Independent grids with photographed appearance | 63 | 63 | 4 | 3 | 41 | 41 | 38 (60.3%) | 38 | 38 | 38 / 20 / 0 | 79.17% | 38 |
| front-097-windmill-full-noon | Independent grids with unrestricted footprints | 63 | 63 | 4 | 3 | 41 | 41 | 38 (60.3%) | 38 | 38 | 38 / 20 / 0 | 79.17% | 38 |
| front-097-windmill-full-noon | Independent grids with nearby support | 63 | 63 | 4 | 3 | 41 | 41 | 38 (60.3%) | 38 | 38 | 38 / 20 / 0 | 79.17% | 38 |
| front-097-windmill-full-noon | Independent grids with atlas-verified footprints | 63 | 63 | 4 | 3 | 41 | 41 | 38 (60.3%) | 38 | 38 | 38 / 20 / 0 | 79.17% | 38 |
| front-097-windmill-full-noon | Folded-pixel grid bank | 63 | 63 | 4 | 3 | 41 | 41 | 38 (60.3%) | 38 | 38 | 38 / 20 / 0 | 79.17% | 38 |
| front-097-windmill-full-noon | Local texture correspondences | 63 | 63 | 4 | 3 | 3 | 3 | 0 (0.0%) | 0 | 114 | 38 / 20 / 76 | 44.19% | 5 |
| front-098-vault-full-noon | Expanded Split-Border | 314 | 305 | 2 | 8 | 8 | 8 | 0 (0.0%) | 0 | 165 | 46 / 322 / 119 | 17.26% | 0 |
| front-098-vault-full-noon | Independent grids with photographed appearance | 314 | 305 | 2 | 8 | 14 | 14 | 0 (0.0%) | 0 | 67 | 22 / 346 / 45 | 10.11% | 0 |
| front-098-vault-full-noon | Independent grids with unrestricted footprints | 314 | 305 | 2 | 8 | 19 | 19 | 0 (0.0%) | 0 | 233 | 48 / 320 / 185 | 15.97% | 0 |
| front-098-vault-full-noon | Independent grids with nearby support | 314 | 305 | 2 | 8 | 15 | 15 | 0 (0.0%) | 0 | 67 | 26 / 342 / 41 | 11.95% | 0 |
| front-098-vault-full-noon | Independent grids with atlas-verified footprints | 314 | 305 | 2 | 8 | 14 | 14 | 0 (0.0%) | 0 | 55 | 21 / 347 / 34 | 9.93% | 0 |
| front-098-vault-full-noon | Folded-pixel grid bank | 314 | 305 | 2 | 8 | 19 | 19 | 0 (0.0%) | 0 | 233 | 48 / 320 / 185 | 15.97% | 0 |
| front-098-vault-full-noon | Local texture correspondences | 314 | 305 | 2 | 8 | 8 | 8 | 0 (0.0%) | 0 | 165 | 46 / 322 / 119 | 17.26% | 0 |
| front-099-arcade-full-noon | Expanded Split-Border | 5,183 | 4,982 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-099-arcade-full-noon | Independent grids with photographed appearance | 5,183 | 4,982 | 0 | 0 | 1,915 | 1,915 | 1,915 (36.9%) | 1,759 | 1,919 | 1,915 / 3,229 / 4 | 54.23% | 1,759 |
| front-099-arcade-full-noon | Independent grids with unrestricted footprints | 5,183 | 4,982 | 0 | 0 | 1,966 | 1,966 | 1,966 (37.9%) | 1,759 | 2,193 | 1,943 / 3,201 / 250 | 52.96% | 1,759 |
| front-099-arcade-full-noon | Independent grids with nearby support | 5,183 | 4,982 | 0 | 0 | 1,951 | 1,951 | 1,951 (37.6%) | 1,759 | 2,005 | 1,943 / 3,201 / 62 | 54.36% | 1,759 |
| front-099-arcade-full-noon | Independent grids with atlas-verified footprints | 5,183 | 4,982 | 0 | 0 | 1,812 | 1,812 | 1,812 (35.0%) | 1,759 | 1,815 | 1,812 / 3,332 / 3 | 52.08% | 1,759 |
| front-099-arcade-full-noon | Folded-pixel grid bank | 5,183 | 4,982 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-099-arcade-full-noon | Local texture correspondences | 5,183 | 4,982 | 0 | 0 | 1,966 | 1,966 | 1,966 (37.9%) | 1,759 | 2,193 | 1,943 / 3,201 / 250 | 52.96% | 1,759 |
| front-100-sawtooth-full-noon | Expanded Split-Border | 75 | 75 | 0 | 16 | 16 | 16 | 0 (0.0%) | 0 | 4,883 | 25 / 44 / 4,858 | 1.01% | 0 |
| front-100-sawtooth-full-noon | Independent grids with photographed appearance | 75 | 75 | 0 | 16 | 23 | 23 | 0 (0.0%) | 0 | 25 | 13 / 56 / 12 | 27.66% | 0 |
| front-100-sawtooth-full-noon | Independent grids with unrestricted footprints | 75 | 75 | 0 | 16 | 23 | 23 | 0 (0.0%) | 0 | 90 | 25 / 44 / 65 | 31.45% | 0 |
| front-100-sawtooth-full-noon | Independent grids with nearby support | 75 | 75 | 0 | 16 | 23 | 23 | 0 (0.0%) | 0 | 31 | 16 / 53 / 15 | 32.00% | 0 |
| front-100-sawtooth-full-noon | Independent grids with atlas-verified footprints | 75 | 75 | 0 | 16 | 23 | 23 | 0 (0.0%) | 0 | 24 | 13 / 56 / 11 | 27.96% | 0 |
| front-100-sawtooth-full-noon | Folded-pixel grid bank | 75 | 75 | 0 | 16 | 23 | 23 | 0 (0.0%) | 0 | 90 | 25 / 44 / 65 | 31.45% | 0 |
| front-100-sawtooth-full-noon | Local texture correspondences | 75 | 75 | 0 | 16 | 16 | 16 | 0 (0.0%) | 0 | 308 | 25 / 44 / 283 | 13.26% | 0 |
