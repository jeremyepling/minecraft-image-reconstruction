# Fixed Front 100 afternoon, independent grids

Measured 100 screenshots. Fixture SHA-256 `22cc9eb18097c7973b21ed7ec8d758efb92cf591bddc4d63f06b968174af20e8`. [Measurement definitions](stage-dropoff.md)

## Pooled results

| Role | Run | Disposition | Visible | Masked | Seed | Expanded | Split eligible | Oriented wall | Visible wall faces matched | Matched face IDs | Packed blocks | Strict correct / missed / extra | Strict placement F1 | Facade placement F1 | Strict XYZ + ID F1 | Facade XYZ + ID F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Baseline | Expanded Split-Border | Current default | 135,897 | 128,345 | 2,157 | 17,827 | 17,827 | 17,038 | 11,928 (8.8%) | 4,037 | 94,142 | 29,200 / 112,372 / 64,942 | 24.78% | 25.84% | 4.82% | 5.03% |
| Challenger | Independent grids with photographed appearance | New challenger | 135,897 | 128,345 | 2,157 | 17,827 | 45,856 | 45,067 | 33,276 (24.5%) | 24,023 | 57,094 | 35,719 / 105,853 / 21,375 | 35.96% | 37.85% | 23.66% | 24.91% |
| Experiment | Independent grids with unrestricted footprints | Experimental | 135,897 | 128,345 | 2,157 | 17,827 | 51,234 | 50,445 | 38,347 (28.2%) | 24,717 | 72,099 | 37,937 / 103,635 / 34,162 | 35.51% | 37.23% | 21.78% | 22.85% |
| Experiment | Folded-pixel grid bank | Experimental | 135,897 | 128,345 | 2,157 | 17,827 | 34,326 | 33,537 | 24,510 (18.0%) | 14,514 | 66,460 | 31,546 / 110,026 / 34,914 | 30.33% | 31.83% | 13.82% | 14.52% |
| Experiment | Local texture correspondences | Experimental | 135,897 | 128,345 | 2,157 | 17,827 | 54,408 | 53,583 | 40,185 (29.6%) | 24,942 | 99,326 | 41,717 / 99,855 / 57,609 | 34.63% | 36.11% | 18.92% | 19.73% |

## Each screenshot and run

| Build and view | Run | Visible | Masked | Seed | Expanded | Split eligible | Oriented wall | Visible wall faces matched | Matched face IDs | Packed blocks | Strict correct / missed / extra | Strict placement F1 | Strict exact IDs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| front-001-arcade-full-afternoon | Expanded Split-Border | 252 | 245 | 11 | 74 | 74 | 74 | 66 (26.2%) | 21 | 108 | 86 / 184 / 22 | 45.50% | 22 |
| front-001-arcade-full-afternoon | Independent grids with photographed appearance | 252 | 245 | 11 | 74 | 146 | 146 | 132 (52.4%) | 132 | 132 | 132 / 138 / 0 | 65.67% | 132 |
| front-001-arcade-full-afternoon | Independent grids with unrestricted footprints | 252 | 245 | 11 | 74 | 152 | 152 | 138 (54.8%) | 132 | 138 | 138 / 132 / 0 | 67.65% | 132 |
| front-001-arcade-full-afternoon | Folded-pixel grid bank | 252 | 245 | 11 | 74 | 152 | 152 | 138 (54.8%) | 132 | 138 | 138 / 132 / 0 | 67.65% | 132 |
| front-001-arcade-full-afternoon | Local texture correspondences | 252 | 245 | 11 | 74 | 107 | 107 | 66 (26.2%) | 21 | 108 | 86 / 184 / 22 | 45.50% | 22 |
| front-002-sawtooth-full-afternoon | Expanded Split-Border | 889 | 847 | 7 | 85 | 85 | 85 | 65 (7.3%) | 31 | 422 | 186 / 674 / 236 | 29.02% | 30 |
| front-002-sawtooth-full-afternoon | Independent grids with photographed appearance | 889 | 847 | 7 | 85 | 286 | 286 | 187 (21.0%) | 170 | 190 | 186 / 674 / 4 | 35.43% | 169 |
| front-002-sawtooth-full-afternoon | Independent grids with unrestricted footprints | 889 | 847 | 7 | 85 | 316 | 316 | 217 (24.4%) | 170 | 331 | 202 / 658 / 129 | 33.92% | 169 |
| front-002-sawtooth-full-afternoon | Folded-pixel grid bank | 889 | 847 | 7 | 85 | 316 | 316 | 217 (24.4%) | 170 | 331 | 202 / 658 / 129 | 33.92% | 169 |
| front-002-sawtooth-full-afternoon | Local texture correspondences | 889 | 847 | 7 | 85 | 315 | 315 | 216 (24.3%) | 170 | 331 | 202 / 658 / 129 | 33.92% | 169 |
| front-003-skybridge-full-afternoon | Expanded Split-Border | 2,832 | 2,690 | 13 | 609 | 609 | 609 | 0 (0.0%) | 0 | 2,438 | 817 / 2,036 / 1,621 | 30.88% | 33 |
| front-003-skybridge-full-afternoon | Independent grids with photographed appearance | 2,832 | 2,690 | 13 | 609 | 1,785 | 1,785 | 710 (25.1%) | 428 | 710 | 710 / 2,143 / 0 | 39.85% | 428 |
| front-003-skybridge-full-afternoon | Independent grids with unrestricted footprints | 2,832 | 2,690 | 13 | 609 | 1,957 | 1,957 | 749 (26.4%) | 428 | 773 | 749 / 2,104 / 24 | 41.31% | 428 |
| front-003-skybridge-full-afternoon | Folded-pixel grid bank | 2,832 | 2,690 | 13 | 609 | 1,517 | 1,517 | 750 (26.5%) | 361 | 774 | 750 / 2,103 / 24 | 41.36% | 361 |
| front-003-skybridge-full-afternoon | Local texture correspondences | 2,832 | 2,690 | 13 | 609 | 1,957 | 1,957 | 749 (26.4%) | 428 | 773 | 749 / 2,104 / 24 | 41.31% | 428 |
| front-004-terrace-full-afternoon | Expanded Split-Border | 99 | 93 | 3 | 45 | 45 | 45 | 0 (0.0%) | 0 | 2,390 | 59 / 64 / 2,331 | 4.70% | 0 |
| front-004-terrace-full-afternoon | Independent grids with photographed appearance | 99 | 93 | 3 | 45 | 50 | 50 | 0 (0.0%) | 0 | 2,390 | 59 / 64 / 2,331 | 4.70% | 0 |
| front-004-terrace-full-afternoon | Independent grids with unrestricted footprints | 99 | 93 | 3 | 45 | 50 | 50 | 0 (0.0%) | 0 | 2,390 | 59 / 64 / 2,331 | 4.70% | 0 |
| front-004-terrace-full-afternoon | Folded-pixel grid bank | 99 | 93 | 3 | 45 | 50 | 50 | 0 (0.0%) | 0 | 2,390 | 59 / 64 / 2,331 | 4.70% | 0 |
| front-004-terrace-full-afternoon | Local texture correspondences | 99 | 93 | 3 | 45 | 45 | 45 | 0 (0.0%) | 0 | 2,390 | 59 / 64 / 2,331 | 4.70% | 0 |
| front-005-portico-full-afternoon | Expanded Split-Border | 467 | 452 | 133 | 198 | 198 | 105 | 21 (4.5%) | 10 | 43 | 33 / 390 / 10 | 14.16% | 14 |
| front-005-portico-full-afternoon | Independent grids with photographed appearance | 467 | 452 | 133 | 198 | 211 | 118 | 37 (7.9%) | 33 | 42 | 34 / 389 / 8 | 14.62% | 32 |
| front-005-portico-full-afternoon | Independent grids with unrestricted footprints | 467 | 452 | 133 | 198 | 211 | 118 | 37 (7.9%) | 33 | 42 | 34 / 389 / 8 | 14.62% | 32 |
| front-005-portico-full-afternoon | Folded-pixel grid bank | 467 | 452 | 133 | 198 | 211 | 118 | 37 (7.9%) | 33 | 42 | 34 / 389 / 8 | 14.62% | 32 |
| front-005-portico-full-afternoon | Local texture correspondences | 467 | 452 | 133 | 198 | 198 | 105 | 21 (4.5%) | 10 | 43 | 33 / 390 / 10 | 14.16% | 14 |
| front-006-bell-tower-full-afternoon | Expanded Split-Border | 2,541 | 2,501 | 29 | 656 | 656 | 656 | 656 (25.8%) | 251 | 2,565 | 1,071 / 1,434 / 1,494 | 42.25% | 257 |
| front-006-bell-tower-full-afternoon | Independent grids with photographed appearance | 2,541 | 2,501 | 29 | 656 | 1,138 | 1,138 | 1,138 (44.8%) | 1,081 | 1,267 | 1,102 / 1,403 / 165 | 58.43% | 1,076 |
| front-006-bell-tower-full-afternoon | Independent grids with unrestricted footprints | 2,541 | 2,501 | 29 | 656 | 1,429 | 1,429 | 1,429 (56.2%) | 1,081 | 2,132 | 1,129 / 1,376 / 1,003 | 48.70% | 1,076 |
| front-006-bell-tower-full-afternoon | Folded-pixel grid bank | 2,541 | 2,501 | 29 | 656 | 656 | 656 | 656 (25.8%) | 251 | 2,565 | 1,071 / 1,434 / 1,494 | 42.25% | 257 |
| front-006-bell-tower-full-afternoon | Local texture correspondences | 2,541 | 2,501 | 29 | 656 | 1,429 | 1,429 | 1,429 (56.2%) | 1,081 | 2,132 | 1,129 / 1,376 / 1,003 | 48.70% | 1,076 |
| front-007-viaduct-full-afternoon | Expanded Split-Border | 173 | 170 | 0 | 41 | 41 | 41 | 0 (0.0%) | 0 | 616 | 58 / 102 / 558 | 14.95% | 9 |
| front-007-viaduct-full-afternoon | Independent grids with photographed appearance | 173 | 170 | 0 | 41 | 74 | 74 | 0 (0.0%) | 0 | 616 | 58 / 102 / 558 | 14.95% | 9 |
| front-007-viaduct-full-afternoon | Independent grids with unrestricted footprints | 173 | 170 | 0 | 41 | 77 | 77 | 0 (0.0%) | 0 | 616 | 58 / 102 / 558 | 14.95% | 9 |
| front-007-viaduct-full-afternoon | Folded-pixel grid bank | 173 | 170 | 0 | 41 | 77 | 77 | 0 (0.0%) | 0 | 616 | 58 / 102 / 558 | 14.95% | 9 |
| front-007-viaduct-full-afternoon | Local texture correspondences | 173 | 170 | 0 | 41 | 41 | 41 | 0 (0.0%) | 0 | 616 | 58 / 102 / 558 | 14.95% | 9 |
| front-008-observatory-full-afternoon | Expanded Split-Border | 676 | 645 | 45 | 63 | 63 | 63 | 0 (0.0%) | 0 | 4,981 | 380 / 339 / 4,601 | 13.33% | 2 |
| front-008-observatory-full-afternoon | Independent grids with photographed appearance | 676 | 645 | 45 | 63 | 444 | 444 | 381 (56.4%) | 174 | 381 | 380 / 339 / 1 | 69.09% | 173 |
| front-008-observatory-full-afternoon | Independent grids with unrestricted footprints | 676 | 645 | 45 | 63 | 470 | 470 | 407 (60.2%) | 174 | 433 | 380 / 339 / 53 | 65.97% | 173 |
| front-008-observatory-full-afternoon | Folded-pixel grid bank | 676 | 645 | 45 | 63 | 470 | 470 | 407 (60.2%) | 174 | 433 | 380 / 339 / 53 | 65.97% | 173 |
| front-008-observatory-full-afternoon | Local texture correspondences | 676 | 645 | 45 | 63 | 468 | 468 | 405 (59.9%) | 141 | 432 | 380 / 339 / 52 | 66.03% | 141 |
| front-009-gatehouse-full-afternoon | Expanded Split-Border | 4,392 | 4,195 | 15 | 660 | 660 | 660 | 297 (6.8%) | 67 | 1,219 | 941 / 3,918 / 278 | 30.96% | 189 |
| front-009-gatehouse-full-afternoon | Independent grids with photographed appearance | 4,392 | 4,195 | 15 | 660 | 1,917 | 1,917 | 959 (21.8%) | 532 | 959 | 955 / 3,904 / 4 | 32.83% | 532 |
| front-009-gatehouse-full-afternoon | Independent grids with unrestricted footprints | 4,392 | 4,195 | 15 | 660 | 2,033 | 2,033 | 997 (22.7%) | 852 | 1,084 | 996 / 3,863 / 88 | 33.52% | 852 |
| front-009-gatehouse-full-afternoon | Folded-pixel grid bank | 4,392 | 4,195 | 15 | 660 | 2,030 | 2,030 | 995 (22.7%) | 412 | 1,092 | 992 / 3,867 / 100 | 33.34% | 412 |
| front-009-gatehouse-full-afternoon | Local texture correspondences | 4,392 | 4,195 | 15 | 660 | 2,033 | 2,033 | 997 (22.7%) | 852 | 1,084 | 996 / 3,863 / 88 | 33.52% | 852 |
| front-010-gabled-hall-full-afternoon | Expanded Split-Border | 159 | 158 | 14 | 28 | 28 | 23 | 0 (0.0%) | 0 | 532 | 56 / 80 / 476 | 16.77% | 1 |
| front-010-gabled-hall-full-afternoon | Independent grids with photographed appearance | 159 | 158 | 14 | 28 | 86 | 81 | 0 (0.0%) | 0 | 532 | 56 / 80 / 476 | 16.77% | 1 |
| front-010-gabled-hall-full-afternoon | Independent grids with unrestricted footprints | 159 | 158 | 14 | 28 | 86 | 81 | 0 (0.0%) | 0 | 532 | 56 / 80 / 476 | 16.77% | 1 |
| front-010-gabled-hall-full-afternoon | Folded-pixel grid bank | 159 | 158 | 14 | 28 | 86 | 81 | 0 (0.0%) | 0 | 532 | 56 / 80 / 476 | 16.77% | 1 |
| front-010-gabled-hall-full-afternoon | Local texture correspondences | 159 | 158 | 14 | 28 | 28 | 23 | 0 (0.0%) | 0 | 532 | 56 / 80 / 476 | 16.77% | 1 |
| front-011-crane-full-afternoon | Expanded Split-Border | 241 | 238 | 25 | 68 | 68 | 68 | 32 (13.3%) | 11 | 111 | 70 / 186 / 41 | 38.15% | 17 |
| front-011-crane-full-afternoon | Independent grids with photographed appearance | 241 | 238 | 25 | 68 | 176 | 176 | 164 (68.0%) | 164 | 176 | 176 / 80 / 0 | 81.48% | 171 |
| front-011-crane-full-afternoon | Independent grids with unrestricted footprints | 241 | 238 | 25 | 68 | 176 | 176 | 164 (68.0%) | 164 | 176 | 176 / 80 / 0 | 81.48% | 171 |
| front-011-crane-full-afternoon | Folded-pixel grid bank | 241 | 238 | 25 | 68 | 176 | 176 | 164 (68.0%) | 164 | 176 | 176 / 80 / 0 | 81.48% | 171 |
| front-011-crane-full-afternoon | Local texture correspondences | 241 | 238 | 25 | 68 | 68 | 68 | 32 (13.3%) | 11 | 111 | 70 / 186 / 41 | 38.15% | 17 |
| front-012-water-tower-full-afternoon | Expanded Split-Border | 2,237 | 2,078 | 4 | 299 | 299 | 299 | 79 (3.5%) | 10 | 599 | 413 / 1,778 / 186 | 29.61% | 9 |
| front-012-water-tower-full-afternoon | Independent grids with photographed appearance | 2,237 | 2,078 | 4 | 299 | 600 | 600 | 79 (3.5%) | 10 | 599 | 413 / 1,778 / 186 | 29.61% | 9 |
| front-012-water-tower-full-afternoon | Independent grids with unrestricted footprints | 2,237 | 2,078 | 4 | 299 | 604 | 604 | 79 (3.5%) | 10 | 599 | 413 / 1,778 / 186 | 29.61% | 9 |
| front-012-water-tower-full-afternoon | Folded-pixel grid bank | 2,237 | 2,078 | 4 | 299 | 605 | 605 | 79 (3.5%) | 10 | 599 | 413 / 1,778 / 186 | 29.61% | 9 |
| front-012-water-tower-full-afternoon | Local texture correspondences | 2,237 | 2,078 | 4 | 299 | 604 | 604 | 79 (3.5%) | 10 | 599 | 413 / 1,778 / 186 | 29.61% | 9 |
| front-013-windmill-full-afternoon | Expanded Split-Border | 92 | 90 | 8 | 24 | 24 | 24 | 16 (17.4%) | 5 | 37 | 31 / 46 / 6 | 54.39% | 14 |
| front-013-windmill-full-afternoon | Independent grids with photographed appearance | 92 | 90 | 8 | 24 | 50 | 50 | 42 (45.7%) | 42 | 42 | 42 / 35 / 0 | 70.59% | 42 |
| front-013-windmill-full-afternoon | Independent grids with unrestricted footprints | 92 | 90 | 8 | 24 | 50 | 50 | 42 (45.7%) | 42 | 45 | 42 / 35 / 3 | 68.85% | 42 |
| front-013-windmill-full-afternoon | Folded-pixel grid bank | 92 | 90 | 8 | 24 | 50 | 50 | 42 (45.7%) | 42 | 45 | 42 / 35 / 3 | 68.85% | 42 |
| front-013-windmill-full-afternoon | Local texture correspondences | 92 | 90 | 8 | 24 | 8 | 8 | 0 (0.0%) | 0 | 708 | 50 / 27 / 658 | 12.74% | 0 |
| front-014-vault-full-afternoon | Expanded Split-Border | 200 | 189 | 7 | 16 | 16 | 16 | 0 (0.0%) | 0 | 117 | 41 / 181 / 76 | 24.19% | 0 |
| front-014-vault-full-afternoon | Independent grids with photographed appearance | 200 | 189 | 7 | 16 | 49 | 49 | 26 (13.0%) | 25 | 26 | 26 / 196 / 0 | 20.97% | 25 |
| front-014-vault-full-afternoon | Independent grids with unrestricted footprints | 200 | 189 | 7 | 16 | 61 | 61 | 31 (15.5%) | 25 | 31 | 31 / 191 / 0 | 24.51% | 25 |
| front-014-vault-full-afternoon | Folded-pixel grid bank | 200 | 189 | 7 | 16 | 61 | 61 | 31 (15.5%) | 25 | 31 | 31 / 191 / 0 | 24.51% | 25 |
| front-014-vault-full-afternoon | Local texture correspondences | 200 | 189 | 7 | 16 | 16 | 16 | 0 (0.0%) | 0 | 691 | 51 / 171 / 640 | 11.17% | 0 |
| front-015-arcade-full-afternoon | Expanded Split-Border | 4,443 | 4,197 | 55 | 1,217 | 1,217 | 1,217 | 1,217 (27.4%) | 239 | 1,653 | 1,527 / 2,943 / 126 | 49.88% | 292 |
| front-015-arcade-full-afternoon | Independent grids with photographed appearance | 4,443 | 4,197 | 55 | 1,217 | 1,459 | 1,459 | 1,459 (32.8%) | 673 | 1,459 | 1,459 / 3,011 / 0 | 49.22% | 673 |
| front-015-arcade-full-afternoon | Independent grids with unrestricted footprints | 4,443 | 4,197 | 55 | 1,217 | 1,539 | 1,539 | 1,539 (34.6%) | 673 | 1,658 | 1,533 / 2,937 / 125 | 50.03% | 673 |
| front-015-arcade-full-afternoon | Folded-pixel grid bank | 4,443 | 4,197 | 55 | 1,217 | 1,541 | 1,541 | 1,541 (34.7%) | 458 | 1,661 | 1,536 / 2,934 / 125 | 50.11% | 458 |
| front-015-arcade-full-afternoon | Local texture correspondences | 4,443 | 4,197 | 55 | 1,217 | 1,539 | 1,539 | 1,539 (34.6%) | 673 | 1,658 | 1,533 / 2,937 / 125 | 50.03% | 673 |
| front-016-sawtooth-full-afternoon | Expanded Split-Border | 181 | 174 | 15 | 26 | 26 | 16 | 16 (8.8%) | 6 | 16 | 16 / 138 / 0 | 18.82% | 6 |
| front-016-sawtooth-full-afternoon | Independent grids with photographed appearance | 181 | 174 | 15 | 26 | 74 | 64 | 25 (13.8%) | 25 | 25 | 25 / 129 / 0 | 27.93% | 25 |
| front-016-sawtooth-full-afternoon | Independent grids with unrestricted footprints | 181 | 174 | 15 | 26 | 74 | 64 | 25 (13.8%) | 25 | 25 | 25 / 129 / 0 | 27.93% | 25 |
| front-016-sawtooth-full-afternoon | Folded-pixel grid bank | 181 | 174 | 15 | 26 | 74 | 64 | 25 (13.8%) | 25 | 25 | 25 / 129 / 0 | 27.93% | 25 |
| front-016-sawtooth-full-afternoon | Local texture correspondences | 181 | 174 | 15 | 26 | 26 | 16 | 16 (8.8%) | 6 | 16 | 16 / 138 / 0 | 18.82% | 6 |
| front-017-skybridge-full-afternoon | Expanded Split-Border | 775 | 716 | 19 | 107 | 107 | 107 | 41 (5.3%) | 24 | 199 | 86 / 709 / 113 | 17.30% | 46 |
| front-017-skybridge-full-afternoon | Independent grids with photographed appearance | 775 | 716 | 19 | 107 | 327 | 327 | 174 (22.5%) | 174 | 174 | 174 / 621 / 0 | 35.91% | 174 |
| front-017-skybridge-full-afternoon | Independent grids with unrestricted footprints | 775 | 716 | 19 | 107 | 369 | 369 | 213 (27.5%) | 174 | 268 | 174 / 621 / 94 | 32.74% | 174 |
| front-017-skybridge-full-afternoon | Folded-pixel grid bank | 775 | 716 | 19 | 107 | 369 | 369 | 213 (27.5%) | 174 | 268 | 174 / 621 / 94 | 32.74% | 174 |
| front-017-skybridge-full-afternoon | Local texture correspondences | 775 | 716 | 19 | 107 | 366 | 366 | 210 (27.1%) | 174 | 269 | 174 / 621 / 95 | 32.71% | 174 |
| front-018-terrace-full-afternoon | Expanded Split-Border | 3,709 | 2,903 | 4 | 0 | 0 | 0 | 0 (0.0%) | 0 | 117 | 115 / 3,945 / 2 | 5.51% | 13 |
| front-018-terrace-full-afternoon | Independent grids with photographed appearance | 3,709 | 2,903 | 4 | 0 | 0 | 0 | 0 (0.0%) | 0 | 117 | 115 / 3,945 / 2 | 5.51% | 13 |
| front-018-terrace-full-afternoon | Independent grids with unrestricted footprints | 3,709 | 2,903 | 4 | 0 | 0 | 0 | 0 (0.0%) | 0 | 117 | 115 / 3,945 / 2 | 5.51% | 13 |
| front-018-terrace-full-afternoon | Folded-pixel grid bank | 3,709 | 2,903 | 4 | 0 | 0 | 0 | 0 (0.0%) | 0 | 117 | 115 / 3,945 / 2 | 5.51% | 13 |
| front-018-terrace-full-afternoon | Local texture correspondences | 3,709 | 2,903 | 4 | 0 | 0 | 0 | 0 (0.0%) | 0 | 117 | 115 / 3,945 / 2 | 5.51% | 13 |
| front-019-portico-full-afternoon | Expanded Split-Border | 104 | 96 | 10 | 27 | 27 | 27 | 0 (0.0%) | 0 | 1,133 | 41 / 62 / 1,092 | 6.63% | 1 |
| front-019-portico-full-afternoon | Independent grids with photographed appearance | 104 | 96 | 10 | 27 | 39 | 39 | 0 (0.0%) | 0 | 139 | 40 / 63 / 99 | 33.06% | 1 |
| front-019-portico-full-afternoon | Independent grids with unrestricted footprints | 104 | 96 | 10 | 27 | 39 | 39 | 0 (0.0%) | 0 | 139 | 40 / 63 / 99 | 33.06% | 1 |
| front-019-portico-full-afternoon | Folded-pixel grid bank | 104 | 96 | 10 | 27 | 39 | 39 | 0 (0.0%) | 0 | 139 | 40 / 63 / 99 | 33.06% | 1 |
| front-019-portico-full-afternoon | Local texture correspondences | 104 | 96 | 10 | 27 | 27 | 27 | 0 (0.0%) | 0 | 1,133 | 41 / 62 / 1,092 | 6.63% | 1 |
| front-020-bell-tower-full-afternoon | Expanded Split-Border | 587 | 567 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 649 / 0 | 0.00% | 0 |
| front-020-bell-tower-full-afternoon | Independent grids with photographed appearance | 587 | 567 | 0 | 0 | 224 | 224 | 224 (38.2%) | 201 | 238 | 221 / 428 / 17 | 49.83% | 201 |
| front-020-bell-tower-full-afternoon | Independent grids with unrestricted footprints | 587 | 567 | 0 | 0 | 245 | 245 | 245 (41.7%) | 201 | 428 | 221 / 428 / 207 | 41.04% | 201 |
| front-020-bell-tower-full-afternoon | Folded-pixel grid bank | 587 | 567 | 0 | 0 | 245 | 245 | 245 (41.7%) | 201 | 428 | 221 / 428 / 207 | 41.04% | 201 |
| front-020-bell-tower-full-afternoon | Local texture correspondences | 587 | 567 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 649 / 0 | 0.00% | 0 |
| front-021-viaduct-full-afternoon | Expanded Split-Border | 4,994 | 4,583 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-021-viaduct-full-afternoon | Independent grids with photographed appearance | 4,994 | 4,583 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-021-viaduct-full-afternoon | Independent grids with unrestricted footprints | 4,994 | 4,583 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-021-viaduct-full-afternoon | Folded-pixel grid bank | 4,994 | 4,583 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-021-viaduct-full-afternoon | Local texture correspondences | 4,994 | 4,583 | 0 | 0 | 2,078 | 2,078 | 2,078 (41.6%) | 1,521 | 2,228 | 2,061 / 3,102 / 167 | 55.77% | 1,521 |
| front-022-observatory-full-afternoon | Expanded Split-Border | 73 | 70 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 4,115 | 25 / 49 / 4,090 | 1.19% | 0 |
| front-022-observatory-full-afternoon | Independent grids with photographed appearance | 73 | 70 | 0 | 0 | 25 | 25 | 0 (0.0%) | 0 | 528 | 25 / 49 / 503 | 8.31% | 0 |
| front-022-observatory-full-afternoon | Independent grids with unrestricted footprints | 73 | 70 | 0 | 0 | 25 | 25 | 0 (0.0%) | 0 | 528 | 25 / 49 / 503 | 8.31% | 0 |
| front-022-observatory-full-afternoon | Folded-pixel grid bank | 73 | 70 | 0 | 0 | 25 | 25 | 0 (0.0%) | 0 | 528 | 25 / 49 / 503 | 8.31% | 0 |
| front-022-observatory-full-afternoon | Local texture correspondences | 73 | 70 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 4,115 | 25 / 49 / 4,090 | 1.19% | 0 |
| front-023-gatehouse-full-afternoon | Expanded Split-Border | 419 | 403 | 35 | 99 | 99 | 99 | 0 (0.0%) | 0 | 2,447 | 125 / 241 / 2,322 | 8.89% | 5 |
| front-023-gatehouse-full-afternoon | Independent grids with photographed appearance | 419 | 403 | 35 | 99 | 101 | 101 | 0 (0.0%) | 0 | 2,447 | 125 / 241 / 2,322 | 8.89% | 5 |
| front-023-gatehouse-full-afternoon | Independent grids with unrestricted footprints | 419 | 403 | 35 | 99 | 101 | 101 | 0 (0.0%) | 0 | 2,447 | 125 / 241 / 2,322 | 8.89% | 5 |
| front-023-gatehouse-full-afternoon | Folded-pixel grid bank | 419 | 403 | 35 | 99 | 101 | 101 | 0 (0.0%) | 0 | 2,447 | 125 / 241 / 2,322 | 8.89% | 5 |
| front-023-gatehouse-full-afternoon | Local texture correspondences | 419 | 403 | 35 | 99 | 101 | 101 | 0 (0.0%) | 0 | 2,447 | 125 / 241 / 2,322 | 8.89% | 5 |
| front-024-gabled-hall-full-afternoon | Expanded Split-Border | 3,218 | 3,088 | 0 | 201 | 201 | 201 | 201 (6.2%) | 11 | 1,047 | 917 / 2,314 / 130 | 42.87% | 42 |
| front-024-gabled-hall-full-afternoon | Independent grids with photographed appearance | 3,218 | 3,088 | 0 | 201 | 1,998 | 1,998 | 1,037 (32.2%) | 694 | 1,037 | 1,037 / 2,194 / 0 | 48.59% | 694 |
| front-024-gabled-hall-full-afternoon | Independent grids with unrestricted footprints | 3,218 | 3,088 | 0 | 201 | 2,129 | 2,129 | 1,141 (35.5%) | 694 | 1,167 | 1,082 / 2,149 / 85 | 49.20% | 694 |
| front-024-gabled-hall-full-afternoon | Folded-pixel grid bank | 3,218 | 3,088 | 0 | 201 | 2,131 | 2,131 | 1,143 (35.5%) | 686 | 1,166 | 1,081 / 2,150 / 85 | 49.17% | 686 |
| front-024-gabled-hall-full-afternoon | Local texture correspondences | 3,218 | 3,088 | 0 | 201 | 2,129 | 2,129 | 1,141 (35.5%) | 694 | 1,167 | 1,082 / 2,149 / 85 | 49.20% | 694 |
| front-025-crane-full-afternoon | Expanded Split-Border | 64 | 64 | 3 | 5 | 5 | 5 | 5 (7.8%) | 5 | 5 | 5 / 46 / 0 | 17.86% | 3 |
| front-025-crane-full-afternoon | Independent grids with photographed appearance | 64 | 64 | 3 | 5 | 5 | 5 | 5 (7.8%) | 5 | 5 | 5 / 46 / 0 | 17.86% | 3 |
| front-025-crane-full-afternoon | Independent grids with unrestricted footprints | 64 | 64 | 3 | 5 | 5 | 5 | 5 (7.8%) | 5 | 5 | 5 / 46 / 0 | 17.86% | 3 |
| front-025-crane-full-afternoon | Folded-pixel grid bank | 64 | 64 | 3 | 5 | 5 | 5 | 5 (7.8%) | 5 | 5 | 5 / 46 / 0 | 17.86% | 3 |
| front-025-crane-full-afternoon | Local texture correspondences | 64 | 64 | 3 | 5 | 5 | 5 | 5 (7.8%) | 5 | 5 | 5 / 46 / 0 | 17.86% | 3 |
| front-026-water-tower-full-afternoon | Expanded Split-Border | 542 | 510 | 29 | 168 | 168 | 168 | 150 (27.7%) | 73 | 333 | 200 / 318 / 133 | 47.00% | 87 |
| front-026-water-tower-full-afternoon | Independent grids with photographed appearance | 542 | 510 | 29 | 168 | 241 | 241 | 223 (41.1%) | 199 | 223 | 223 / 295 / 0 | 60.19% | 199 |
| front-026-water-tower-full-afternoon | Independent grids with unrestricted footprints | 542 | 510 | 29 | 168 | 258 | 258 | 240 (44.3%) | 199 | 299 | 223 / 295 / 76 | 54.59% | 199 |
| front-026-water-tower-full-afternoon | Folded-pixel grid bank | 542 | 510 | 29 | 168 | 259 | 259 | 241 (44.5%) | 199 | 299 | 223 / 295 / 76 | 54.59% | 199 |
| front-026-water-tower-full-afternoon | Local texture correspondences | 542 | 510 | 29 | 168 | 258 | 258 | 240 (44.3%) | 199 | 299 | 223 / 295 / 76 | 54.59% | 199 |
| front-027-windmill-full-afternoon | Expanded Split-Border | 2,152 | 1,978 | 47 | 633 | 633 | 633 | 633 (29.4%) | 130 | 1,460 | 1,038 / 1,004 / 422 | 59.28% | 115 |
| front-027-windmill-full-afternoon | Independent grids with photographed appearance | 2,152 | 1,978 | 47 | 633 | 633 | 633 | 633 (29.4%) | 130 | 1,460 | 1,038 / 1,004 / 422 | 59.28% | 115 |
| front-027-windmill-full-afternoon | Independent grids with unrestricted footprints | 2,152 | 1,978 | 47 | 633 | 633 | 633 | 633 (29.4%) | 130 | 1,460 | 1,038 / 1,004 / 422 | 59.28% | 115 |
| front-027-windmill-full-afternoon | Folded-pixel grid bank | 2,152 | 1,978 | 47 | 633 | 633 | 633 | 633 (29.4%) | 130 | 1,460 | 1,038 / 1,004 / 422 | 59.28% | 115 |
| front-027-windmill-full-afternoon | Local texture correspondences | 2,152 | 1,978 | 47 | 633 | 633 | 633 | 633 (29.4%) | 130 | 1,460 | 1,038 / 1,004 / 422 | 59.28% | 115 |
| front-028-vault-full-afternoon | Expanded Split-Border | 142 | 139 | 2 | 10 | 10 | 10 | 0 (0.0%) | 0 | 224 | 29 / 130 / 195 | 15.14% | 0 |
| front-028-vault-full-afternoon | Independent grids with photographed appearance | 142 | 139 | 2 | 10 | 25 | 25 | 0 (0.0%) | 0 | 224 | 29 / 130 / 195 | 15.14% | 0 |
| front-028-vault-full-afternoon | Independent grids with unrestricted footprints | 142 | 139 | 2 | 10 | 26 | 26 | 0 (0.0%) | 0 | 224 | 29 / 130 / 195 | 15.14% | 0 |
| front-028-vault-full-afternoon | Folded-pixel grid bank | 142 | 139 | 2 | 10 | 26 | 26 | 0 (0.0%) | 0 | 224 | 29 / 130 / 195 | 15.14% | 0 |
| front-028-vault-full-afternoon | Local texture correspondences | 142 | 139 | 2 | 10 | 10 | 10 | 0 (0.0%) | 0 | 224 | 29 / 130 / 195 | 15.14% | 0 |
| front-029-arcade-full-afternoon | Expanded Split-Border | 714 | 678 | 45 | 258 | 258 | 258 | 136 (19.0%) | 56 | 278 | 175 / 474 / 103 | 37.76% | 53 |
| front-029-arcade-full-afternoon | Independent grids with photographed appearance | 714 | 678 | 45 | 258 | 370 | 370 | 261 (36.6%) | 261 | 261 | 261 / 388 / 0 | 57.36% | 261 |
| front-029-arcade-full-afternoon | Independent grids with unrestricted footprints | 714 | 678 | 45 | 258 | 370 | 370 | 261 (36.6%) | 261 | 269 | 261 / 388 / 8 | 56.86% | 261 |
| front-029-arcade-full-afternoon | Folded-pixel grid bank | 714 | 678 | 45 | 258 | 370 | 370 | 261 (36.6%) | 261 | 269 | 261 / 388 / 8 | 56.86% | 261 |
| front-029-arcade-full-afternoon | Local texture correspondences | 714 | 678 | 45 | 258 | 370 | 370 | 270 (37.8%) | 265 | 278 | 269 / 380 / 9 | 58.04% | 265 |
| front-030-sawtooth-full-afternoon | Expanded Split-Border | 3,797 | 3,696 | 12 | 500 | 500 | 500 | 73 (1.9%) | 8 | 1,599 | 594 / 3,141 / 1,005 | 22.27% | 39 |
| front-030-sawtooth-full-afternoon | Independent grids with photographed appearance | 3,797 | 3,696 | 12 | 500 | 827 | 827 | 73 (1.9%) | 8 | 1,599 | 594 / 3,141 / 1,005 | 22.27% | 39 |
| front-030-sawtooth-full-afternoon | Independent grids with unrestricted footprints | 3,797 | 3,696 | 12 | 500 | 986 | 986 | 73 (1.9%) | 8 | 1,599 | 594 / 3,141 / 1,005 | 22.27% | 39 |
| front-030-sawtooth-full-afternoon | Folded-pixel grid bank | 3,797 | 3,696 | 12 | 500 | 500 | 500 | 73 (1.9%) | 8 | 1,599 | 594 / 3,141 / 1,005 | 22.27% | 39 |
| front-030-sawtooth-full-afternoon | Local texture correspondences | 3,797 | 3,696 | 12 | 500 | 1,364 | 1,364 | 886 (23.3%) | 502 | 1,248 | 768 / 2,967 / 480 | 30.82% | 461 |
| front-031-skybridge-full-afternoon | Expanded Split-Border | 112 | 112 | 19 | 39 | 39 | 39 | 0 (0.0%) | 0 | 40 | 16 / 88 / 24 | 22.22% | 3 |
| front-031-skybridge-full-afternoon | Independent grids with photographed appearance | 112 | 112 | 19 | 39 | 41 | 41 | 0 (0.0%) | 0 | 49 | 17 / 87 / 32 | 22.22% | 0 |
| front-031-skybridge-full-afternoon | Independent grids with unrestricted footprints | 112 | 112 | 19 | 39 | 46 | 46 | 0 (0.0%) | 0 | 88 | 20 / 84 / 68 | 20.83% | 0 |
| front-031-skybridge-full-afternoon | Folded-pixel grid bank | 112 | 112 | 19 | 39 | 46 | 46 | 0 (0.0%) | 0 | 88 | 20 / 84 / 68 | 20.83% | 0 |
| front-031-skybridge-full-afternoon | Local texture correspondences | 112 | 112 | 19 | 39 | 24 | 24 | 0 (0.0%) | 0 | 179 | 32 / 72 / 147 | 22.61% | 0 |
| front-032-terrace-full-afternoon | Expanded Split-Border | 356 | 347 | 24 | 153 | 153 | 146 | 90 (25.3%) | 47 | 194 | 117 / 288 / 77 | 39.07% | 54 |
| front-032-terrace-full-afternoon | Independent grids with photographed appearance | 356 | 347 | 24 | 153 | 184 | 177 | 121 (34.0%) | 115 | 123 | 120 / 285 / 3 | 45.45% | 114 |
| front-032-terrace-full-afternoon | Independent grids with unrestricted footprints | 356 | 347 | 24 | 153 | 190 | 183 | 127 (35.7%) | 115 | 176 | 120 / 285 / 56 | 41.31% | 114 |
| front-032-terrace-full-afternoon | Folded-pixel grid bank | 356 | 347 | 24 | 153 | 190 | 183 | 127 (35.7%) | 115 | 176 | 120 / 285 / 56 | 41.31% | 114 |
| front-032-terrace-full-afternoon | Local texture correspondences | 356 | 347 | 24 | 153 | 153 | 146 | 90 (25.3%) | 47 | 194 | 117 / 288 / 77 | 39.07% | 54 |
| front-033-portico-full-afternoon | Expanded Split-Border | 5,738 | 5,682 | 31 | 737 | 737 | 737 | 737 (12.8%) | 308 | 2,354 | 1,806 / 3,877 / 548 | 44.94% | 651 |
| front-033-portico-full-afternoon | Independent grids with photographed appearance | 5,738 | 5,682 | 31 | 737 | 2,084 | 2,084 | 1,676 (29.2%) | 1,624 | 1,686 | 1,672 / 4,011 / 14 | 45.38% | 1,624 |
| front-033-portico-full-afternoon | Independent grids with unrestricted footprints | 5,738 | 5,682 | 31 | 737 | 2,434 | 2,434 | 1,922 (33.5%) | 1,624 | 2,227 | 1,842 / 3,841 / 385 | 46.57% | 1,624 |
| front-033-portico-full-afternoon | Folded-pixel grid bank | 5,738 | 5,682 | 31 | 737 | 519 | 519 | 519 (9.0%) | 339 | 635 | 549 / 5,134 / 86 | 17.38% | 320 |
| front-033-portico-full-afternoon | Local texture correspondences | 5,738 | 5,682 | 31 | 737 | 2,997 | 2,997 | 1,922 (33.5%) | 1,624 | 2,227 | 1,842 / 3,841 / 385 | 46.57% | 1,624 |
| front-034-bell-tower-full-afternoon | Expanded Split-Border | 63 | 62 | 4 | 23 | 23 | 19 | 0 (0.0%) | 0 | 1,874 | 24 / 52 / 1,850 | 2.46% | 2 |
| front-034-bell-tower-full-afternoon | Independent grids with photographed appearance | 63 | 62 | 4 | 23 | 23 | 19 | 0 (0.0%) | 0 | 1,874 | 24 / 52 / 1,850 | 2.46% | 2 |
| front-034-bell-tower-full-afternoon | Independent grids with unrestricted footprints | 63 | 62 | 4 | 23 | 23 | 19 | 0 (0.0%) | 0 | 1,874 | 24 / 52 / 1,850 | 2.46% | 2 |
| front-034-bell-tower-full-afternoon | Folded-pixel grid bank | 63 | 62 | 4 | 23 | 23 | 19 | 0 (0.0%) | 0 | 1,874 | 24 / 52 / 1,850 | 2.46% | 2 |
| front-034-bell-tower-full-afternoon | Local texture correspondences | 63 | 62 | 4 | 23 | 23 | 19 | 0 (0.0%) | 0 | 1,874 | 24 / 52 / 1,850 | 2.46% | 2 |
| front-035-viaduct-full-afternoon | Expanded Split-Border | 366 | 360 | 72 | 70 | 70 | 70 | 0 (0.0%) | 0 | 990 | 125 / 249 / 865 | 18.33% | 2 |
| front-035-viaduct-full-afternoon | Independent grids with photographed appearance | 366 | 360 | 72 | 70 | 219 | 219 | 169 (46.2%) | 107 | 169 | 149 / 225 / 20 | 54.88% | 89 |
| front-035-viaduct-full-afternoon | Independent grids with unrestricted footprints | 366 | 360 | 72 | 70 | 219 | 219 | 169 (46.2%) | 107 | 169 | 149 / 225 / 20 | 54.88% | 89 |
| front-035-viaduct-full-afternoon | Folded-pixel grid bank | 366 | 360 | 72 | 70 | 219 | 219 | 169 (46.2%) | 107 | 169 | 149 / 225 / 20 | 54.88% | 89 |
| front-035-viaduct-full-afternoon | Local texture correspondences | 366 | 360 | 72 | 70 | 70 | 70 | 0 (0.0%) | 0 | 1,788 | 148 / 226 / 1,640 | 13.69% | 0 |
| front-036-observatory-full-afternoon | Expanded Split-Border | 3,303 | 3,268 | 234 | 1,506 | 1,506 | 1,506 | 1,506 (45.6%) | 859 | 2,897 | 1,108 / 2,587 / 1,789 | 33.62% | 372 |
| front-036-observatory-full-afternoon | Independent grids with photographed appearance | 3,303 | 3,268 | 234 | 1,506 | 1,506 | 1,506 | 1,506 (45.6%) | 859 | 2,897 | 1,108 / 2,587 / 1,789 | 33.62% | 372 |
| front-036-observatory-full-afternoon | Independent grids with unrestricted footprints | 3,303 | 3,268 | 234 | 1,506 | 1,506 | 1,506 | 1,506 (45.6%) | 859 | 2,897 | 1,108 / 2,587 / 1,789 | 33.62% | 372 |
| front-036-observatory-full-afternoon | Folded-pixel grid bank | 3,303 | 3,268 | 234 | 1,506 | 1,506 | 1,506 | 1,506 (45.6%) | 859 | 2,897 | 1,108 / 2,587 / 1,789 | 33.62% | 372 |
| front-036-observatory-full-afternoon | Local texture correspondences | 3,303 | 3,268 | 234 | 1,506 | 1,470 | 1,470 | 1,470 (44.5%) | 696 | 2,847 | 1,107 / 2,588 / 1,740 | 33.84% | 107 |
| front-037-gatehouse-full-afternoon | Expanded Split-Border | 148 | 145 | 7 | 74 | 74 | 74 | 36 (24.3%) | 18 | 36 | 36 / 92 / 0 | 43.90% | 18 |
| front-037-gatehouse-full-afternoon | Independent grids with photographed appearance | 148 | 145 | 7 | 74 | 75 | 75 | 36 (24.3%) | 18 | 36 | 36 / 92 / 0 | 43.90% | 18 |
| front-037-gatehouse-full-afternoon | Independent grids with unrestricted footprints | 148 | 145 | 7 | 74 | 75 | 75 | 36 (24.3%) | 18 | 36 | 36 / 92 / 0 | 43.90% | 18 |
| front-037-gatehouse-full-afternoon | Folded-pixel grid bank | 148 | 145 | 7 | 74 | 75 | 75 | 36 (24.3%) | 18 | 36 | 36 / 92 / 0 | 43.90% | 18 |
| front-037-gatehouse-full-afternoon | Local texture correspondences | 148 | 145 | 7 | 74 | 74 | 74 | 36 (24.3%) | 18 | 36 | 36 / 92 / 0 | 43.90% | 18 |
| front-038-gabled-hall-full-afternoon | Expanded Split-Border | 749 | 730 | 0 | 4 | 4 | 4 | 4 (0.5%) | 0 | 1,362 | 228 / 472 / 1,134 | 22.11% | 14 |
| front-038-gabled-hall-full-afternoon | Independent grids with photographed appearance | 749 | 730 | 0 | 4 | 22 | 22 | 0 (0.0%) | 0 | 354 | 110 / 590 / 244 | 20.87% | 0 |
| front-038-gabled-hall-full-afternoon | Independent grids with unrestricted footprints | 749 | 730 | 0 | 4 | 22 | 22 | 0 (0.0%) | 0 | 1,596 | 231 / 469 / 1,365 | 20.12% | 0 |
| front-038-gabled-hall-full-afternoon | Folded-pixel grid bank | 749 | 730 | 0 | 4 | 26 | 26 | 4 (0.5%) | 0 | 1,362 | 228 / 472 / 1,134 | 22.11% | 14 |
| front-038-gabled-hall-full-afternoon | Local texture correspondences | 749 | 730 | 0 | 4 | 0 | 0 | 0 (0.0%) | 0 | 1,596 | 231 / 469 / 1,365 | 20.12% | 0 |
| front-039-crane-full-afternoon | Expanded Split-Border | 1,508 | 1,470 | 5 | 239 | 239 | 239 | 239 (15.8%) | 27 | 1,165 | 750 / 860 / 415 | 54.05% | 74 |
| front-039-crane-full-afternoon | Independent grids with photographed appearance | 1,508 | 1,470 | 5 | 239 | 741 | 741 | 741 (49.1%) | 110 | 750 | 733 / 877 / 17 | 62.12% | 110 |
| front-039-crane-full-afternoon | Independent grids with unrestricted footprints | 1,508 | 1,470 | 5 | 239 | 788 | 788 | 788 (52.3%) | 110 | 862 | 751 / 859 / 111 | 60.76% | 110 |
| front-039-crane-full-afternoon | Folded-pixel grid bank | 1,508 | 1,470 | 5 | 239 | 788 | 788 | 788 (52.3%) | 110 | 862 | 751 / 859 / 111 | 60.76% | 110 |
| front-039-crane-full-afternoon | Local texture correspondences | 1,508 | 1,470 | 5 | 239 | 788 | 788 | 788 (52.3%) | 114 | 862 | 751 / 859 / 111 | 60.76% | 114 |
| front-040-water-tower-full-afternoon | Expanded Split-Border | 87 | 87 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 37 | 11 / 75 / 26 | 17.89% | 0 |
| front-040-water-tower-full-afternoon | Independent grids with photographed appearance | 87 | 87 | 0 | 0 | 47 | 47 | 47 (54.0%) | 23 | 47 | 47 / 39 / 0 | 70.68% | 23 |
| front-040-water-tower-full-afternoon | Independent grids with unrestricted footprints | 87 | 87 | 0 | 0 | 47 | 47 | 47 (54.0%) | 23 | 47 | 47 / 39 / 0 | 70.68% | 23 |
| front-040-water-tower-full-afternoon | Folded-pixel grid bank | 87 | 87 | 0 | 0 | 47 | 47 | 47 (54.0%) | 23 | 47 | 47 / 39 / 0 | 70.68% | 23 |
| front-040-water-tower-full-afternoon | Local texture correspondences | 87 | 87 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 100 | 51 / 35 / 49 | 54.84% | 0 |
| front-041-windmill-full-afternoon | Expanded Split-Border | 543 | 518 | 0 | 11 | 11 | 11 | 11 (2.0%) | 0 | 1,116 | 224 / 253 / 892 | 28.12% | 9 |
| front-041-windmill-full-afternoon | Independent grids with photographed appearance | 543 | 518 | 0 | 11 | 155 | 155 | 155 (28.5%) | 137 | 155 | 155 / 322 / 0 | 49.05% | 137 |
| front-041-windmill-full-afternoon | Independent grids with unrestricted footprints | 543 | 518 | 0 | 11 | 194 | 194 | 194 (35.7%) | 137 | 320 | 172 / 305 / 148 | 43.16% | 4 |
| front-041-windmill-full-afternoon | Folded-pixel grid bank | 543 | 518 | 0 | 11 | 194 | 194 | 194 (35.7%) | 137 | 320 | 172 / 305 / 148 | 43.16% | 4 |
| front-041-windmill-full-afternoon | Local texture correspondences | 543 | 518 | 0 | 11 | 195 | 195 | 195 (35.9%) | 127 | 321 | 173 / 304 / 148 | 43.36% | 6 |
| front-042-vault-full-afternoon | Expanded Split-Border | 2,132 | 1,949 | 10 | 212 | 212 | 212 | 131 (6.1%) | 37 | 600 | 360 / 2,636 / 240 | 20.02% | 41 |
| front-042-vault-full-afternoon | Independent grids with photographed appearance | 2,132 | 1,949 | 10 | 212 | 586 | 586 | 453 (21.2%) | 394 | 464 | 454 / 2,542 / 10 | 26.24% | 396 |
| front-042-vault-full-afternoon | Independent grids with unrestricted footprints | 2,132 | 1,949 | 10 | 212 | 631 | 631 | 470 (22.0%) | 394 | 639 | 471 / 2,525 / 168 | 25.91% | 396 |
| front-042-vault-full-afternoon | Folded-pixel grid bank | 2,132 | 1,949 | 10 | 212 | 295 | 295 | 131 (6.1%) | 37 | 600 | 360 / 2,636 / 240 | 20.02% | 41 |
| front-042-vault-full-afternoon | Local texture correspondences | 2,132 | 1,949 | 10 | 212 | 631 | 631 | 470 (22.0%) | 394 | 639 | 471 / 2,525 / 168 | 25.91% | 396 |
| front-043-arcade-full-afternoon | Expanded Split-Border | 71 | 69 | 0 | 5 | 5 | 5 | 5 (7.0%) | 4 | 34 | 24 / 44 / 10 | 47.06% | 18 |
| front-043-arcade-full-afternoon | Independent grids with photographed appearance | 71 | 69 | 0 | 5 | 32 | 32 | 32 (45.1%) | 32 | 32 | 32 / 36 / 0 | 64.00% | 32 |
| front-043-arcade-full-afternoon | Independent grids with unrestricted footprints | 71 | 69 | 0 | 5 | 32 | 32 | 32 (45.1%) | 32 | 32 | 32 / 36 / 0 | 64.00% | 32 |
| front-043-arcade-full-afternoon | Folded-pixel grid bank | 71 | 69 | 0 | 5 | 32 | 32 | 32 (45.1%) | 32 | 32 | 32 / 36 / 0 | 64.00% | 32 |
| front-043-arcade-full-afternoon | Local texture correspondences | 71 | 69 | 0 | 5 | 0 | 0 | 0 (0.0%) | 0 | 517 | 32 / 36 / 485 | 10.94% | 0 |
| front-044-sawtooth-full-afternoon | Expanded Split-Border | 907 | 866 | 0 | 179 | 179 | 179 | 178 (19.6%) | 59 | 617 | 293 / 602 / 324 | 38.76% | 87 |
| front-044-sawtooth-full-afternoon | Independent grids with photographed appearance | 907 | 866 | 0 | 179 | 347 | 347 | 346 (38.1%) | 343 | 359 | 338 / 557 / 21 | 53.91% | 338 |
| front-044-sawtooth-full-afternoon | Independent grids with unrestricted footprints | 907 | 866 | 0 | 179 | 416 | 416 | 415 (45.8%) | 343 | 596 | 367 / 528 / 229 | 49.23% | 338 |
| front-044-sawtooth-full-afternoon | Folded-pixel grid bank | 907 | 866 | 0 | 179 | 416 | 416 | 415 (45.8%) | 343 | 596 | 367 / 528 / 229 | 49.23% | 338 |
| front-044-sawtooth-full-afternoon | Local texture correspondences | 907 | 866 | 0 | 179 | 416 | 416 | 415 (45.8%) | 342 | 597 | 367 / 528 / 230 | 49.20% | 338 |
| front-045-skybridge-full-afternoon | Expanded Split-Border | 3,366 | 3,273 | 4 | 0 | 0 | 0 | 0 (0.0%) | 0 | 169 | 165 / 3,541 / 4 | 8.52% | 3 |
| front-045-skybridge-full-afternoon | Independent grids with photographed appearance | 3,366 | 3,273 | 4 | 0 | 862 | 862 | 862 (25.6%) | 837 | 863 | 859 / 2,847 / 4 | 37.60% | 837 |
| front-045-skybridge-full-afternoon | Independent grids with unrestricted footprints | 3,366 | 3,273 | 4 | 0 | 1,136 | 1,136 | 1,136 (33.7%) | 837 | 1,577 | 880 / 2,826 / 697 | 33.31% | 837 |
| front-045-skybridge-full-afternoon | Folded-pixel grid bank | 3,366 | 3,273 | 4 | 0 | 0 | 0 | 0 (0.0%) | 0 | 169 | 165 / 3,541 / 4 | 8.52% | 3 |
| front-045-skybridge-full-afternoon | Local texture correspondences | 3,366 | 3,273 | 4 | 0 | 1,136 | 1,136 | 1,136 (33.7%) | 837 | 1,577 | 880 / 2,826 / 697 | 33.31% | 837 |
| front-046-terrace-full-afternoon | Expanded Split-Border | 147 | 145 | 9 | 49 | 49 | 49 | 0 (0.0%) | 0 | 4,343 | 77 / 104 / 4,266 | 3.40% | 1 |
| front-046-terrace-full-afternoon | Independent grids with photographed appearance | 147 | 145 | 9 | 49 | 49 | 49 | 0 (0.0%) | 0 | 4,343 | 77 / 104 / 4,266 | 3.40% | 1 |
| front-046-terrace-full-afternoon | Independent grids with unrestricted footprints | 147 | 145 | 9 | 49 | 49 | 49 | 0 (0.0%) | 0 | 4,343 | 77 / 104 / 4,266 | 3.40% | 1 |
| front-046-terrace-full-afternoon | Folded-pixel grid bank | 147 | 145 | 9 | 49 | 49 | 49 | 0 (0.0%) | 0 | 4,343 | 77 / 104 / 4,266 | 3.40% | 1 |
| front-046-terrace-full-afternoon | Local texture correspondences | 147 | 145 | 9 | 49 | 49 | 49 | 0 (0.0%) | 0 | 4,343 | 77 / 104 / 4,266 | 3.40% | 1 |
| front-047-portico-full-afternoon | Expanded Split-Border | 1,208 | 1,160 | 24 | 270 | 270 | 270 | 171 (14.2%) | 55 | 704 | 385 / 802 / 319 | 40.72% | 53 |
| front-047-portico-full-afternoon | Independent grids with photographed appearance | 1,208 | 1,160 | 24 | 270 | 592 | 592 | 406 (33.6%) | 401 | 407 | 404 / 783 / 3 | 50.69% | 401 |
| front-047-portico-full-afternoon | Independent grids with unrestricted footprints | 1,208 | 1,160 | 24 | 270 | 643 | 643 | 445 (36.8%) | 401 | 506 | 406 / 781 / 100 | 47.96% | 401 |
| front-047-portico-full-afternoon | Folded-pixel grid bank | 1,208 | 1,160 | 24 | 270 | 644 | 644 | 445 (36.8%) | 401 | 506 | 406 / 781 / 100 | 47.96% | 401 |
| front-047-portico-full-afternoon | Local texture correspondences | 1,208 | 1,160 | 24 | 270 | 369 | 369 | 171 (14.2%) | 55 | 704 | 385 / 802 / 319 | 40.72% | 53 |
| front-048-bell-tower-full-afternoon | Expanded Split-Border | 2,627 | 2,584 | 11 | 662 | 662 | 662 | 662 (25.2%) | 273 | 2,485 | 1,170 / 1,488 / 1,315 | 45.50% | 265 |
| front-048-bell-tower-full-afternoon | Independent grids with photographed appearance | 2,627 | 2,584 | 11 | 662 | 1,250 | 1,250 | 1,250 (47.6%) | 1,193 | 1,265 | 1,233 / 1,425 / 32 | 62.86% | 1,192 |
| front-048-bell-tower-full-afternoon | Independent grids with unrestricted footprints | 2,627 | 2,584 | 11 | 662 | 1,506 | 1,506 | 1,506 (57.3%) | 1,193 | 2,135 | 1,233 / 1,425 / 902 | 51.45% | 1,192 |
| front-048-bell-tower-full-afternoon | Folded-pixel grid bank | 2,627 | 2,584 | 11 | 662 | 662 | 662 | 662 (25.2%) | 273 | 2,485 | 1,170 / 1,488 / 1,315 | 45.50% | 265 |
| front-048-bell-tower-full-afternoon | Local texture correspondences | 2,627 | 2,584 | 11 | 662 | 1,506 | 1,506 | 1,506 (57.3%) | 1,193 | 2,135 | 1,233 / 1,425 / 902 | 51.45% | 1,192 |
| front-049-viaduct-full-afternoon | Expanded Split-Border | 115 | 115 | 32 | 54 | 54 | 25 | 0 (0.0%) | 0 | 360 | 26 / 86 / 334 | 11.02% | 0 |
| front-049-viaduct-full-afternoon | Independent grids with photographed appearance | 115 | 115 | 32 | 54 | 58 | 29 | 0 (0.0%) | 0 | 360 | 26 / 86 / 334 | 11.02% | 0 |
| front-049-viaduct-full-afternoon | Independent grids with unrestricted footprints | 115 | 115 | 32 | 54 | 58 | 29 | 0 (0.0%) | 0 | 360 | 26 / 86 / 334 | 11.02% | 0 |
| front-049-viaduct-full-afternoon | Folded-pixel grid bank | 115 | 115 | 32 | 54 | 58 | 29 | 0 (0.0%) | 0 | 360 | 26 / 86 / 334 | 11.02% | 0 |
| front-049-viaduct-full-afternoon | Local texture correspondences | 115 | 115 | 32 | 54 | 54 | 25 | 0 (0.0%) | 0 | 360 | 26 / 86 / 334 | 11.02% | 0 |
| front-050-observatory-full-afternoon | Expanded Split-Border | 833 | 793 | 98 | 198 | 198 | 198 | 60 (7.2%) | 33 | 521 | 206 / 669 / 315 | 29.51% | 28 |
| front-050-observatory-full-afternoon | Independent grids with photographed appearance | 833 | 793 | 98 | 198 | 347 | 347 | 206 (24.7%) | 206 | 206 | 206 / 669 / 0 | 38.11% | 206 |
| front-050-observatory-full-afternoon | Independent grids with unrestricted footprints | 833 | 793 | 98 | 198 | 389 | 389 | 248 (29.8%) | 206 | 296 | 206 / 669 / 90 | 35.18% | 206 |
| front-050-observatory-full-afternoon | Folded-pixel grid bank | 833 | 793 | 98 | 198 | 385 | 385 | 244 (29.3%) | 195 | 294 | 206 / 669 / 88 | 35.24% | 195 |
| front-050-observatory-full-afternoon | Local texture correspondences | 833 | 793 | 98 | 198 | 389 | 389 | 248 (29.8%) | 206 | 296 | 206 / 669 / 90 | 35.18% | 206 |
| front-051-gatehouse-full-afternoon | Expanded Split-Border | 3,416 | 3,319 | 9 | 405 | 405 | 405 | 375 (11.0%) | 39 | 1,808 | 784 / 2,989 / 1,024 | 28.10% | 19 |
| front-051-gatehouse-full-afternoon | Independent grids with photographed appearance | 3,416 | 3,319 | 9 | 405 | 636 | 636 | 30 (0.9%) | 0 | 723 | 620 / 3,153 / 103 | 27.58% | 20 |
| front-051-gatehouse-full-afternoon | Independent grids with unrestricted footprints | 3,416 | 3,319 | 9 | 405 | 821 | 821 | 791 (23.2%) | 374 | 1,435 | 771 / 3,002 / 664 | 29.61% | 47 |
| front-051-gatehouse-full-afternoon | Folded-pixel grid bank | 3,416 | 3,319 | 9 | 405 | 805 | 805 | 775 (22.7%) | 419 | 1,443 | 769 / 3,004 / 674 | 29.49% | 50 |
| front-051-gatehouse-full-afternoon | Local texture correspondences | 3,416 | 3,319 | 9 | 405 | 1,457 | 1,457 | 791 (23.2%) | 374 | 1,435 | 771 / 3,002 / 664 | 29.61% | 47 |
| front-052-gabled-hall-full-afternoon | Expanded Split-Border | 238 | 231 | 23 | 52 | 52 | 52 | 9 (3.8%) | 3 | 144 | 57 / 148 / 87 | 32.66% | 4 |
| front-052-gabled-hall-full-afternoon | Independent grids with photographed appearance | 238 | 231 | 23 | 52 | 86 | 86 | 43 (18.1%) | 43 | 44 | 43 / 162 / 1 | 34.54% | 43 |
| front-052-gabled-hall-full-afternoon | Independent grids with unrestricted footprints | 238 | 231 | 23 | 52 | 100 | 100 | 57 (23.9%) | 43 | 70 | 48 / 157 / 22 | 34.91% | 43 |
| front-052-gabled-hall-full-afternoon | Folded-pixel grid bank | 238 | 231 | 23 | 52 | 100 | 100 | 57 (23.9%) | 43 | 70 | 48 / 157 / 22 | 34.91% | 43 |
| front-052-gabled-hall-full-afternoon | Local texture correspondences | 238 | 231 | 23 | 52 | 52 | 52 | 9 (3.8%) | 3 | 144 | 57 / 148 / 87 | 32.66% | 4 |
| front-053-crane-full-afternoon | Expanded Split-Border | 403 | 396 | 78 | 249 | 249 | 249 | 226 (56.1%) | 104 | 262 | 226 / 201 / 36 | 65.60% | 104 |
| front-053-crane-full-afternoon | Independent grids with photographed appearance | 403 | 396 | 78 | 249 | 249 | 249 | 226 (56.1%) | 104 | 262 | 226 / 201 / 36 | 65.60% | 104 |
| front-053-crane-full-afternoon | Independent grids with unrestricted footprints | 403 | 396 | 78 | 249 | 249 | 249 | 226 (56.1%) | 104 | 262 | 226 / 201 / 36 | 65.60% | 104 |
| front-053-crane-full-afternoon | Folded-pixel grid bank | 403 | 396 | 78 | 249 | 249 | 249 | 226 (56.1%) | 104 | 262 | 226 / 201 / 36 | 65.60% | 104 |
| front-053-crane-full-afternoon | Local texture correspondences | 403 | 396 | 78 | 249 | 249 | 249 | 226 (56.1%) | 177 | 261 | 226 / 201 / 35 | 65.70% | 177 |
| front-054-water-tower-full-afternoon | Expanded Split-Border | 3,057 | 2,626 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 3,135 / 0 | 0.00% | 0 |
| front-054-water-tower-full-afternoon | Independent grids with photographed appearance | 3,057 | 2,626 | 0 | 0 | 881 | 881 | 881 (28.8%) | 264 | 904 | 858 / 2,277 / 46 | 42.49% | 260 |
| front-054-water-tower-full-afternoon | Independent grids with unrestricted footprints | 3,057 | 2,626 | 0 | 0 | 1,477 | 1,477 | 1,477 (48.3%) | 264 | 1,911 | 1,234 / 1,901 / 677 | 48.91% | 260 |
| front-054-water-tower-full-afternoon | Folded-pixel grid bank | 3,057 | 2,626 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 3,135 / 0 | 0.00% | 0 |
| front-054-water-tower-full-afternoon | Local texture correspondences | 3,057 | 2,626 | 0 | 0 | 1,477 | 1,477 | 1,477 (48.3%) | 264 | 1,911 | 1,234 / 1,901 / 677 | 48.91% | 260 |
| front-055-windmill-full-afternoon | Expanded Split-Border | 113 | 111 | 42 | 61 | 61 | 61 | 27 (23.9%) | 23 | 64 | 38 / 61 / 26 | 46.63% | 2 |
| front-055-windmill-full-afternoon | Independent grids with photographed appearance | 113 | 111 | 42 | 61 | 66 | 66 | 32 (28.3%) | 32 | 32 | 32 / 67 / 0 | 48.85% | 32 |
| front-055-windmill-full-afternoon | Independent grids with unrestricted footprints | 113 | 111 | 42 | 61 | 68 | 68 | 34 (30.1%) | 32 | 41 | 32 / 67 / 9 | 45.71% | 32 |
| front-055-windmill-full-afternoon | Folded-pixel grid bank | 113 | 111 | 42 | 61 | 68 | 68 | 34 (30.1%) | 32 | 41 | 32 / 67 / 9 | 45.71% | 32 |
| front-055-windmill-full-afternoon | Local texture correspondences | 113 | 111 | 42 | 61 | 61 | 61 | 27 (23.9%) | 23 | 64 | 38 / 61 / 26 | 46.63% | 2 |
| front-056-vault-full-afternoon | Expanded Split-Border | 555 | 531 | 17 | 100 | 100 | 100 | 59 (10.6%) | 21 | 176 | 113 / 681 / 63 | 23.30% | 16 |
| front-056-vault-full-afternoon | Independent grids with photographed appearance | 555 | 531 | 17 | 100 | 203 | 203 | 162 (29.2%) | 160 | 162 | 161 / 633 / 1 | 33.68% | 159 |
| front-056-vault-full-afternoon | Independent grids with unrestricted footprints | 555 | 531 | 17 | 100 | 223 | 223 | 182 (32.8%) | 160 | 202 | 166 / 628 / 36 | 33.33% | 159 |
| front-056-vault-full-afternoon | Folded-pixel grid bank | 555 | 531 | 17 | 100 | 223 | 223 | 182 (32.8%) | 160 | 202 | 166 / 628 / 36 | 33.33% | 159 |
| front-056-vault-full-afternoon | Local texture correspondences | 555 | 531 | 17 | 100 | 100 | 100 | 59 (10.6%) | 21 | 176 | 113 / 681 / 63 | 23.30% | 16 |
| front-057-arcade-full-afternoon | Expanded Split-Border | 5,883 | 5,049 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 6,099 / 0 | 0.00% | 0 |
| front-057-arcade-full-afternoon | Independent grids with photographed appearance | 5,883 | 5,049 | 0 | 0 | 2,113 | 2,113 | 2,113 (35.9%) | 502 | 2,113 | 2,113 / 3,986 / 0 | 51.46% | 502 |
| front-057-arcade-full-afternoon | Independent grids with unrestricted footprints | 5,883 | 5,049 | 0 | 0 | 2,284 | 2,284 | 2,284 (38.8%) | 502 | 2,333 | 2,275 / 3,824 / 58 | 53.96% | 502 |
| front-057-arcade-full-afternoon | Folded-pixel grid bank | 5,883 | 5,049 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 6,099 / 0 | 0.00% | 0 |
| front-057-arcade-full-afternoon | Local texture correspondences | 5,883 | 5,049 | 0 | 0 | 2,284 | 2,284 | 2,284 (38.8%) | 502 | 2,333 | 2,275 / 3,824 / 58 | 53.96% | 502 |
| front-058-sawtooth-full-afternoon | Expanded Split-Border | 163 | 161 | 20 | 25 | 25 | 0 | 0 (0.0%) | 0 | 1,526 | 61 / 88 / 1,465 | 7.28% | 0 |
| front-058-sawtooth-full-afternoon | Independent grids with photographed appearance | 163 | 161 | 20 | 25 | 88 | 63 | 0 (0.0%) | 0 | 1,526 | 61 / 88 / 1,465 | 7.28% | 0 |
| front-058-sawtooth-full-afternoon | Independent grids with unrestricted footprints | 163 | 161 | 20 | 25 | 89 | 64 | 0 (0.0%) | 0 | 1,526 | 61 / 88 / 1,465 | 7.28% | 0 |
| front-058-sawtooth-full-afternoon | Folded-pixel grid bank | 163 | 161 | 20 | 25 | 89 | 64 | 0 (0.0%) | 0 | 1,526 | 61 / 88 / 1,465 | 7.28% | 0 |
| front-058-sawtooth-full-afternoon | Local texture correspondences | 163 | 161 | 20 | 25 | 25 | 0 | 0 (0.0%) | 0 | 1,526 | 61 / 88 / 1,465 | 7.28% | 0 |
| front-059-skybridge-full-afternoon | Expanded Split-Border | 612 | 602 | 48 | 178 | 178 | 178 | 51 (8.3%) | 24 | 177 | 104 / 520 / 73 | 25.97% | 10 |
| front-059-skybridge-full-afternoon | Independent grids with photographed appearance | 612 | 602 | 48 | 178 | 269 | 269 | 109 (17.8%) | 102 | 109 | 109 / 515 / 0 | 29.74% | 102 |
| front-059-skybridge-full-afternoon | Independent grids with unrestricted footprints | 612 | 602 | 48 | 178 | 271 | 271 | 110 (18.0%) | 102 | 120 | 109 / 515 / 11 | 29.30% | 102 |
| front-059-skybridge-full-afternoon | Folded-pixel grid bank | 612 | 602 | 48 | 178 | 271 | 271 | 110 (18.0%) | 102 | 120 | 109 / 515 / 11 | 29.30% | 102 |
| front-059-skybridge-full-afternoon | Local texture correspondences | 612 | 602 | 48 | 178 | 271 | 271 | 110 (18.0%) | 102 | 120 | 109 / 515 / 11 | 29.30% | 102 |
| front-060-terrace-full-afternoon | Expanded Split-Border | 3,207 | 3,116 | 0 | 341 | 341 | 341 | 341 (10.6%) | 71 | 2,133 | 876 / 2,588 / 1,257 | 31.30% | 138 |
| front-060-terrace-full-afternoon | Independent grids with photographed appearance | 3,207 | 3,116 | 0 | 341 | 0 | 0 | 0 (0.0%) | 0 | 294 | 247 / 3,217 / 47 | 13.15% | 0 |
| front-060-terrace-full-afternoon | Independent grids with unrestricted footprints | 3,207 | 3,116 | 0 | 341 | 0 | 0 | 0 (0.0%) | 0 | 625 | 483 / 2,981 / 142 | 23.62% | 0 |
| front-060-terrace-full-afternoon | Folded-pixel grid bank | 3,207 | 3,116 | 0 | 341 | 0 | 0 | 0 (0.0%) | 0 | 625 | 483 / 2,981 / 142 | 23.62% | 0 |
| front-060-terrace-full-afternoon | Local texture correspondences | 3,207 | 3,116 | 0 | 341 | 1,333 | 1,333 | 1,333 (41.6%) | 771 | 2,537 | 1,055 / 2,409 / 1,482 | 35.16% | 110 |
| front-061-portico-full-afternoon | Expanded Split-Border | 198 | 190 | 13 | 53 | 53 | 53 | 0 (0.0%) | 0 | 972 | 52 / 137 / 920 | 8.96% | 0 |
| front-061-portico-full-afternoon | Independent grids with photographed appearance | 198 | 190 | 13 | 53 | 65 | 65 | 0 (0.0%) | 0 | 972 | 52 / 137 / 920 | 8.96% | 0 |
| front-061-portico-full-afternoon | Independent grids with unrestricted footprints | 198 | 190 | 13 | 53 | 67 | 67 | 0 (0.0%) | 0 | 972 | 52 / 137 / 920 | 8.96% | 0 |
| front-061-portico-full-afternoon | Folded-pixel grid bank | 198 | 190 | 13 | 53 | 67 | 67 | 0 (0.0%) | 0 | 972 | 52 / 137 / 920 | 8.96% | 0 |
| front-061-portico-full-afternoon | Local texture correspondences | 198 | 190 | 13 | 53 | 53 | 53 | 0 (0.0%) | 0 | 972 | 52 / 137 / 920 | 8.96% | 0 |
| front-062-bell-tower-full-afternoon | Expanded Split-Border | 328 | 315 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 3,073 | 130 / 199 / 2,943 | 7.64% | 1 |
| front-062-bell-tower-full-afternoon | Independent grids with photographed appearance | 328 | 315 | 0 | 0 | 130 | 130 | 130 (39.6%) | 39 | 139 | 130 / 199 / 9 | 55.56% | 39 |
| front-062-bell-tower-full-afternoon | Independent grids with unrestricted footprints | 328 | 315 | 0 | 0 | 138 | 138 | 138 (42.1%) | 39 | 196 | 130 / 199 / 66 | 49.52% | 39 |
| front-062-bell-tower-full-afternoon | Folded-pixel grid bank | 328 | 315 | 0 | 0 | 138 | 138 | 138 (42.1%) | 39 | 196 | 130 / 199 / 66 | 49.52% | 39 |
| front-062-bell-tower-full-afternoon | Local texture correspondences | 328 | 315 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 3,073 | 130 / 199 / 2,943 | 7.64% | 1 |
| front-063-viaduct-full-afternoon | Expanded Split-Border | 4,512 | 4,247 | 5 | 264 | 264 | 0 | 0 (0.0%) | 0 | 0 | 0 / 4,567 / 0 | 0.00% | 0 |
| front-063-viaduct-full-afternoon | Independent grids with photographed appearance | 4,512 | 4,247 | 5 | 264 | 1,801 | 1,537 | 1,537 (34.1%) | 1,418 | 1,537 | 1,537 / 3,030 / 0 | 50.36% | 1,418 |
| front-063-viaduct-full-afternoon | Independent grids with unrestricted footprints | 4,512 | 4,247 | 5 | 264 | 1,814 | 1,550 | 1,550 (34.4%) | 1,418 | 1,614 | 1,543 / 3,024 / 71 | 49.93% | 1,418 |
| front-063-viaduct-full-afternoon | Folded-pixel grid bank | 4,512 | 4,247 | 5 | 264 | 1,724 | 1,460 | 1,460 (32.4%) | 768 | 1,553 | 1,487 / 3,080 / 66 | 48.59% | 768 |
| front-063-viaduct-full-afternoon | Local texture correspondences | 4,512 | 4,247 | 5 | 264 | 1,814 | 1,550 | 1,550 (34.4%) | 1,418 | 1,614 | 1,543 / 3,024 / 71 | 49.93% | 1,418 |
| front-064-observatory-full-afternoon | Expanded Split-Border | 72 | 68 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 3,796 | 28 / 38 / 3,768 | 1.45% | 0 |
| front-064-observatory-full-afternoon | Independent grids with photographed appearance | 72 | 68 | 0 | 0 | 32 | 32 | 28 (38.9%) | 23 | 28 | 28 / 38 / 0 | 59.57% | 23 |
| front-064-observatory-full-afternoon | Independent grids with unrestricted footprints | 72 | 68 | 0 | 0 | 41 | 41 | 31 (43.1%) | 23 | 31 | 28 / 38 / 3 | 57.73% | 23 |
| front-064-observatory-full-afternoon | Folded-pixel grid bank | 72 | 68 | 0 | 0 | 41 | 41 | 31 (43.1%) | 23 | 31 | 28 / 38 / 3 | 57.73% | 23 |
| front-064-observatory-full-afternoon | Local texture correspondences | 72 | 68 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 3,796 | 28 / 38 / 3,768 | 1.45% | 0 |
| front-065-gatehouse-full-afternoon | Expanded Split-Border | 1,061 | 999 | 25 | 138 | 138 | 138 | 0 (0.0%) | 0 | 978 | 210 / 800 / 768 | 21.13% | 11 |
| front-065-gatehouse-full-afternoon | Independent grids with photographed appearance | 1,061 | 999 | 25 | 138 | 591 | 591 | 360 (33.9%) | 350 | 363 | 357 / 653 / 6 | 52.00% | 350 |
| front-065-gatehouse-full-afternoon | Independent grids with unrestricted footprints | 1,061 | 999 | 25 | 138 | 617 | 617 | 378 (35.6%) | 350 | 394 | 364 / 646 / 30 | 51.85% | 350 |
| front-065-gatehouse-full-afternoon | Folded-pixel grid bank | 1,061 | 999 | 25 | 138 | 617 | 617 | 378 (35.6%) | 349 | 394 | 364 / 646 / 30 | 51.85% | 349 |
| front-065-gatehouse-full-afternoon | Local texture correspondences | 1,061 | 999 | 25 | 138 | 618 | 618 | 379 (35.7%) | 351 | 394 | 364 / 646 / 30 | 51.85% | 351 |
| front-066-gabled-hall-full-afternoon | Expanded Split-Border | 3,603 | 3,434 | 8 | 382 | 382 | 382 | 106 (2.9%) | 13 | 1,486 | 597 / 2,953 / 889 | 23.71% | 34 |
| front-066-gabled-hall-full-afternoon | Independent grids with photographed appearance | 3,603 | 3,434 | 8 | 382 | 1,094 | 1,094 | 394 (10.9%) | 96 | 439 | 364 / 3,186 / 75 | 18.25% | 92 |
| front-066-gabled-hall-full-afternoon | Independent grids with unrestricted footprints | 3,603 | 3,434 | 8 | 382 | 1,353 | 1,353 | 507 (14.1%) | 96 | 992 | 445 / 3,105 / 547 | 19.59% | 7 |
| front-066-gabled-hall-full-afternoon | Folded-pixel grid bank | 3,603 | 3,434 | 8 | 382 | 957 | 957 | 113 (3.1%) | 11 | 855 | 411 / 3,139 / 444 | 18.66% | 62 |
| front-066-gabled-hall-full-afternoon | Local texture correspondences | 3,603 | 3,434 | 8 | 382 | 1,354 | 1,354 | 507 (14.1%) | 96 | 992 | 445 / 3,105 / 547 | 19.59% | 7 |
| front-067-crane-full-afternoon | Expanded Split-Border | 56 | 56 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 51 / 0 | 0.00% | 0 |
| front-067-crane-full-afternoon | Independent grids with photographed appearance | 56 | 56 | 0 | 0 | 34 | 34 | 34 (60.7%) | 34 | 34 | 34 / 17 / 0 | 80.00% | 34 |
| front-067-crane-full-afternoon | Independent grids with unrestricted footprints | 56 | 56 | 0 | 0 | 34 | 34 | 34 (60.7%) | 34 | 34 | 34 / 17 / 0 | 80.00% | 34 |
| front-067-crane-full-afternoon | Folded-pixel grid bank | 56 | 56 | 0 | 0 | 34 | 34 | 34 (60.7%) | 34 | 34 | 34 / 17 / 0 | 80.00% | 34 |
| front-067-crane-full-afternoon | Local texture correspondences | 56 | 56 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 51 / 0 | 0.00% | 0 |
| front-068-water-tower-full-afternoon | Expanded Split-Border | 585 | 576 | 38 | 172 | 172 | 172 | 125 (21.4%) | 74 | 432 | 259 / 351 / 173 | 49.71% | 88 |
| front-068-water-tower-full-afternoon | Independent grids with photographed appearance | 585 | 576 | 38 | 172 | 317 | 317 | 270 (46.2%) | 270 | 270 | 270 / 340 / 0 | 61.36% | 270 |
| front-068-water-tower-full-afternoon | Independent grids with unrestricted footprints | 585 | 576 | 38 | 172 | 324 | 324 | 277 (47.4%) | 270 | 340 | 270 / 340 / 70 | 56.84% | 270 |
| front-068-water-tower-full-afternoon | Folded-pixel grid bank | 585 | 576 | 38 | 172 | 324 | 324 | 277 (47.4%) | 270 | 340 | 270 / 340 / 70 | 56.84% | 270 |
| front-068-water-tower-full-afternoon | Local texture correspondences | 585 | 576 | 38 | 172 | 324 | 324 | 277 (47.4%) | 270 | 340 | 270 / 340 / 70 | 56.84% | 270 |
| front-069-windmill-full-afternoon | Expanded Split-Border | 1,762 | 1,678 | 0 | 285 | 285 | 285 | 285 (16.2%) | 65 | 1,769 | 998 / 663 / 771 | 58.19% | 92 |
| front-069-windmill-full-afternoon | Independent grids with photographed appearance | 1,762 | 1,678 | 0 | 285 | 893 | 893 | 893 (50.7%) | 730 | 944 | 871 / 790 / 73 | 66.87% | 715 |
| front-069-windmill-full-afternoon | Independent grids with unrestricted footprints | 1,762 | 1,678 | 0 | 285 | 1,007 | 1,007 | 1,007 (57.2%) | 730 | 1,422 | 1,011 / 650 / 411 | 65.59% | 715 |
| front-069-windmill-full-afternoon | Folded-pixel grid bank | 1,762 | 1,678 | 0 | 285 | 285 | 285 | 285 (16.2%) | 65 | 1,769 | 998 / 663 / 771 | 58.19% | 92 |
| front-069-windmill-full-afternoon | Local texture correspondences | 1,762 | 1,678 | 0 | 285 | 1,007 | 1,007 | 1,007 (57.2%) | 730 | 1,422 | 1,011 / 650 / 411 | 65.59% | 715 |
| front-070-vault-full-afternoon | Expanded Split-Border | 127 | 127 | 32 | 62 | 62 | 49 | 0 (0.0%) | 0 | 829 | 28 / 110 / 801 | 5.79% | 3 |
| front-070-vault-full-afternoon | Independent grids with photographed appearance | 127 | 127 | 32 | 62 | 62 | 49 | 0 (0.0%) | 0 | 192 | 26 / 112 / 166 | 15.76% | 0 |
| front-070-vault-full-afternoon | Independent grids with unrestricted footprints | 127 | 127 | 32 | 62 | 62 | 49 | 0 (0.0%) | 0 | 192 | 26 / 112 / 166 | 15.76% | 0 |
| front-070-vault-full-afternoon | Folded-pixel grid bank | 127 | 127 | 32 | 62 | 62 | 49 | 0 (0.0%) | 0 | 192 | 26 / 112 / 166 | 15.76% | 0 |
| front-070-vault-full-afternoon | Local texture correspondences | 127 | 127 | 32 | 62 | 62 | 49 | 0 (0.0%) | 0 | 829 | 28 / 110 / 801 | 5.79% | 3 |
| front-071-arcade-full-afternoon | Expanded Split-Border | 505 | 495 | 51 | 179 | 179 | 167 | 114 (22.6%) | 53 | 187 | 127 / 337 / 60 | 39.02% | 56 |
| front-071-arcade-full-afternoon | Independent grids with photographed appearance | 505 | 495 | 51 | 179 | 251 | 239 | 214 (42.4%) | 211 | 214 | 214 / 250 / 0 | 63.13% | 211 |
| front-071-arcade-full-afternoon | Independent grids with unrestricted footprints | 505 | 495 | 51 | 179 | 252 | 240 | 215 (42.6%) | 211 | 218 | 214 / 250 / 4 | 62.76% | 211 |
| front-071-arcade-full-afternoon | Folded-pixel grid bank | 505 | 495 | 51 | 179 | 252 | 240 | 215 (42.6%) | 211 | 218 | 214 / 250 / 4 | 62.76% | 211 |
| front-071-arcade-full-afternoon | Local texture correspondences | 505 | 495 | 51 | 179 | 187 | 175 | 114 (22.6%) | 53 | 187 | 127 / 337 / 60 | 39.02% | 56 |
| front-072-sawtooth-full-afternoon | Expanded Split-Border | 4,107 | 3,289 | 6 | 352 | 352 | 352 | 352 (8.6%) | 116 | 3,100 | 1,164 / 2,874 / 1,936 | 32.61% | 111 |
| front-072-sawtooth-full-afternoon | Independent grids with photographed appearance | 4,107 | 3,289 | 6 | 352 | 1,421 | 1,421 | 810 (19.7%) | 742 | 825 | 803 / 3,235 / 22 | 33.02% | 741 |
| front-072-sawtooth-full-afternoon | Independent grids with unrestricted footprints | 4,107 | 3,289 | 6 | 352 | 1,588 | 1,588 | 948 (23.1%) | 742 | 1,538 | 804 / 3,234 / 734 | 28.84% | 741 |
| front-072-sawtooth-full-afternoon | Folded-pixel grid bank | 4,107 | 3,289 | 6 | 352 | 352 | 352 | 352 (8.6%) | 116 | 3,100 | 1,164 / 2,874 / 1,936 | 32.61% | 111 |
| front-072-sawtooth-full-afternoon | Local texture correspondences | 4,107 | 3,289 | 6 | 352 | 1,588 | 1,588 | 948 (23.1%) | 742 | 1,538 | 804 / 3,234 / 734 | 28.84% | 741 |
| front-073-skybridge-full-afternoon | Expanded Split-Border | 102 | 101 | 20 | 31 | 31 | 31 | 0 (0.0%) | 0 | 103 | 28 / 69 / 75 | 28.00% | 0 |
| front-073-skybridge-full-afternoon | Independent grids with photographed appearance | 102 | 101 | 20 | 31 | 51 | 51 | 0 (0.0%) | 0 | 68 | 17 / 80 / 51 | 20.61% | 0 |
| front-073-skybridge-full-afternoon | Independent grids with unrestricted footprints | 102 | 101 | 20 | 31 | 51 | 51 | 0 (0.0%) | 0 | 138 | 36 / 61 / 102 | 30.64% | 0 |
| front-073-skybridge-full-afternoon | Folded-pixel grid bank | 102 | 101 | 20 | 31 | 51 | 51 | 0 (0.0%) | 0 | 138 | 36 / 61 / 102 | 30.64% | 0 |
| front-073-skybridge-full-afternoon | Local texture correspondences | 102 | 101 | 20 | 31 | 31 | 31 | 0 (0.0%) | 0 | 88 | 20 / 77 / 68 | 21.62% | 1 |
| front-074-terrace-full-afternoon | Expanded Split-Border | 412 | 390 | 15 | 110 | 110 | 110 | 110 (26.7%) | 41 | 362 | 160 / 281 / 202 | 39.85% | 25 |
| front-074-terrace-full-afternoon | Independent grids with photographed appearance | 412 | 390 | 15 | 110 | 148 | 148 | 148 (35.9%) | 147 | 157 | 146 / 295 / 11 | 48.83% | 146 |
| front-074-terrace-full-afternoon | Independent grids with unrestricted footprints | 412 | 390 | 15 | 110 | 170 | 170 | 170 (41.3%) | 147 | 297 | 146 / 295 / 151 | 39.57% | 146 |
| front-074-terrace-full-afternoon | Folded-pixel grid bank | 412 | 390 | 15 | 110 | 170 | 170 | 170 (41.3%) | 147 | 297 | 146 / 295 / 151 | 39.57% | 146 |
| front-074-terrace-full-afternoon | Local texture correspondences | 412 | 390 | 15 | 110 | 110 | 110 | 110 (26.7%) | 41 | 362 | 160 / 281 / 202 | 39.85% | 25 |
| front-075-portico-full-afternoon | Expanded Split-Border | 4,820 | 4,687 | 77 | 984 | 984 | 800 | 331 (6.9%) | 159 | 1,523 | 968 / 4,005 / 555 | 29.80% | 368 |
| front-075-portico-full-afternoon | Independent grids with photographed appearance | 4,820 | 4,687 | 77 | 984 | 2,065 | 1,881 | 969 (20.1%) | 886 | 969 | 964 / 4,009 / 5 | 32.45% | 885 |
| front-075-portico-full-afternoon | Independent grids with unrestricted footprints | 4,820 | 4,687 | 77 | 984 | 2,226 | 2,042 | 1,070 (22.2%) | 886 | 1,222 | 996 / 3,977 / 226 | 32.15% | 885 |
| front-075-portico-full-afternoon | Folded-pixel grid bank | 4,820 | 4,687 | 77 | 984 | 1,720 | 1,536 | 1,067 (22.1%) | 892 | 1,220 | 995 / 3,978 / 225 | 32.13% | 892 |
| front-075-portico-full-afternoon | Local texture correspondences | 4,820 | 4,687 | 77 | 984 | 2,226 | 2,042 | 1,070 (22.2%) | 886 | 1,222 | 996 / 3,977 / 226 | 32.15% | 885 |
| front-076-bell-tower-full-afternoon | Expanded Split-Border | 117 | 115 | 0 | 59 | 59 | 59 | 16 (13.7%) | 5 | 31 | 31 / 111 / 0 | 35.84% | 11 |
| front-076-bell-tower-full-afternoon | Independent grids with photographed appearance | 117 | 115 | 0 | 59 | 76 | 76 | 37 (31.6%) | 37 | 37 | 37 / 105 / 0 | 41.34% | 37 |
| front-076-bell-tower-full-afternoon | Independent grids with unrestricted footprints | 117 | 115 | 0 | 59 | 80 | 80 | 37 (31.6%) | 37 | 37 | 37 / 105 / 0 | 41.34% | 37 |
| front-076-bell-tower-full-afternoon | Folded-pixel grid bank | 117 | 115 | 0 | 59 | 80 | 80 | 37 (31.6%) | 37 | 37 | 37 / 105 / 0 | 41.34% | 37 |
| front-076-bell-tower-full-afternoon | Local texture correspondences | 117 | 115 | 0 | 59 | 43 | 43 | 0 (0.0%) | 0 | 576 | 54 / 88 / 522 | 15.04% | 2 |
| front-077-viaduct-full-afternoon | Expanded Split-Border | 520 | 511 | 113 | 173 | 173 | 39 | 36 (6.9%) | 3 | 135 | 100 / 356 / 35 | 33.84% | 9 |
| front-077-viaduct-full-afternoon | Independent grids with photographed appearance | 520 | 511 | 113 | 173 | 321 | 187 | 184 (35.4%) | 107 | 184 | 184 / 272 / 0 | 57.50% | 107 |
| front-077-viaduct-full-afternoon | Independent grids with unrestricted footprints | 520 | 511 | 113 | 173 | 322 | 188 | 185 (35.6%) | 107 | 188 | 184 / 272 / 4 | 57.14% | 107 |
| front-077-viaduct-full-afternoon | Folded-pixel grid bank | 520 | 511 | 113 | 173 | 322 | 188 | 185 (35.6%) | 107 | 188 | 184 / 272 / 4 | 57.14% | 107 |
| front-077-viaduct-full-afternoon | Local texture correspondences | 520 | 511 | 113 | 173 | 209 | 39 | 36 (6.9%) | 3 | 135 | 100 / 356 / 35 | 33.84% | 9 |
| front-078-observatory-full-afternoon | Expanded Split-Border | 2,746 | 2,665 | 29 | 241 | 241 | 241 | 241 (8.8%) | 126 | 2,187 | 1,090 / 1,869 / 1,097 | 42.36% | 892 |
| front-078-observatory-full-afternoon | Independent grids with photographed appearance | 2,746 | 2,665 | 29 | 241 | 1,198 | 1,198 | 1,198 (43.6%) | 1,104 | 1,247 | 1,105 / 1,854 / 142 | 52.54% | 1,069 |
| front-078-observatory-full-afternoon | Independent grids with unrestricted footprints | 2,746 | 2,665 | 29 | 241 | 1,448 | 1,448 | 1,448 (52.7%) | 1,104 | 2,162 | 1,126 / 1,833 / 1,036 | 43.98% | 948 |
| front-078-observatory-full-afternoon | Folded-pixel grid bank | 2,746 | 2,665 | 29 | 241 | 241 | 241 | 241 (8.8%) | 126 | 2,187 | 1,090 / 1,869 / 1,097 | 42.36% | 892 |
| front-078-observatory-full-afternoon | Local texture correspondences | 2,746 | 2,665 | 29 | 241 | 1,448 | 1,448 | 1,448 (52.7%) | 1,104 | 2,162 | 1,126 / 1,833 / 1,036 | 43.98% | 948 |
| front-079-gatehouse-full-afternoon | Expanded Split-Border | 145 | 142 | 13 | 18 | 18 | 18 | 0 (0.0%) | 0 | 1,568 | 26 / 99 / 1,542 | 3.07% | 0 |
| front-079-gatehouse-full-afternoon | Independent grids with photographed appearance | 145 | 142 | 13 | 18 | 40 | 40 | 0 (0.0%) | 0 | 168 | 42 / 83 / 126 | 28.67% | 4 |
| front-079-gatehouse-full-afternoon | Independent grids with unrestricted footprints | 145 | 142 | 13 | 18 | 40 | 40 | 0 (0.0%) | 0 | 168 | 42 / 83 / 126 | 28.67% | 4 |
| front-079-gatehouse-full-afternoon | Folded-pixel grid bank | 145 | 142 | 13 | 18 | 40 | 40 | 0 (0.0%) | 0 | 168 | 42 / 83 / 126 | 28.67% | 4 |
| front-079-gatehouse-full-afternoon | Local texture correspondences | 145 | 142 | 13 | 18 | 18 | 18 | 0 (0.0%) | 0 | 1,568 | 26 / 99 / 1,542 | 3.07% | 0 |
| front-080-gabled-hall-full-afternoon | Expanded Split-Border | 962 | 928 | 19 | 220 | 220 | 220 | 129 (13.4%) | 41 | 311 | 158 / 741 / 153 | 26.12% | 9 |
| front-080-gabled-hall-full-afternoon | Independent grids with photographed appearance | 962 | 928 | 19 | 220 | 408 | 408 | 211 (21.9%) | 167 | 211 | 175 / 724 / 36 | 31.53% | 147 |
| front-080-gabled-hall-full-afternoon | Independent grids with unrestricted footprints | 962 | 928 | 19 | 220 | 543 | 543 | 339 (35.2%) | 167 | 364 | 190 / 709 / 174 | 30.09% | 98 |
| front-080-gabled-hall-full-afternoon | Folded-pixel grid bank | 962 | 928 | 19 | 220 | 333 | 333 | 129 (13.4%) | 41 | 311 | 158 / 741 / 153 | 26.12% | 9 |
| front-080-gabled-hall-full-afternoon | Local texture correspondences | 962 | 928 | 19 | 220 | 531 | 531 | 339 (35.2%) | 167 | 364 | 190 / 709 / 174 | 30.09% | 98 |
| front-081-crane-full-afternoon | Expanded Split-Border | 1,821 | 1,747 | 1 | 280 | 280 | 280 | 220 (12.1%) | 41 | 897 | 737 / 1,346 / 160 | 49.46% | 85 |
| front-081-crane-full-afternoon | Independent grids with photographed appearance | 1,821 | 1,747 | 1 | 280 | 1,011 | 1,011 | 935 (51.3%) | 737 | 937 | 934 / 1,149 / 3 | 61.85% | 737 |
| front-081-crane-full-afternoon | Independent grids with unrestricted footprints | 1,821 | 1,747 | 1 | 280 | 1,107 | 1,107 | 1,005 (55.2%) | 737 | 1,071 | 998 / 1,085 / 73 | 63.28% | 737 |
| front-081-crane-full-afternoon | Folded-pixel grid bank | 1,821 | 1,747 | 1 | 280 | 322 | 322 | 220 (12.1%) | 41 | 897 | 737 / 1,346 / 160 | 49.46% | 85 |
| front-081-crane-full-afternoon | Local texture correspondences | 1,821 | 1,747 | 1 | 280 | 1,107 | 1,107 | 1,005 (55.2%) | 737 | 1,071 | 998 / 1,085 / 73 | 63.28% | 737 |
| front-082-water-tower-full-afternoon | Expanded Split-Border | 103 | 103 | 5 | 6 | 6 | 6 | 3 (2.9%) | 3 | 5 | 5 / 82 / 0 | 10.87% | 1 |
| front-082-water-tower-full-afternoon | Independent grids with photographed appearance | 103 | 103 | 5 | 6 | 35 | 35 | 29 (28.2%) | 21 | 29 | 28 / 59 / 1 | 48.28% | 21 |
| front-082-water-tower-full-afternoon | Independent grids with unrestricted footprints | 103 | 103 | 5 | 6 | 43 | 43 | 37 (35.9%) | 21 | 37 | 35 / 52 / 2 | 56.45% | 21 |
| front-082-water-tower-full-afternoon | Folded-pixel grid bank | 103 | 103 | 5 | 6 | 43 | 43 | 37 (35.9%) | 21 | 37 | 35 / 52 / 2 | 56.45% | 21 |
| front-082-water-tower-full-afternoon | Local texture correspondences | 103 | 103 | 5 | 6 | 6 | 6 | 3 (2.9%) | 3 | 5 | 5 / 82 / 0 | 10.87% | 1 |
| front-083-windmill-full-afternoon | Expanded Split-Border | 337 | 321 | 4 | 45 | 45 | 45 | 41 (12.2%) | 22 | 182 | 79 / 212 / 103 | 33.40% | 14 |
| front-083-windmill-full-afternoon | Independent grids with photographed appearance | 337 | 321 | 4 | 45 | 112 | 112 | 108 (32.0%) | 108 | 108 | 108 / 183 / 0 | 54.14% | 108 |
| front-083-windmill-full-afternoon | Independent grids with unrestricted footprints | 337 | 321 | 4 | 45 | 130 | 130 | 126 (37.4%) | 108 | 173 | 108 / 183 / 65 | 46.55% | 108 |
| front-083-windmill-full-afternoon | Folded-pixel grid bank | 337 | 321 | 4 | 45 | 129 | 129 | 125 (37.1%) | 106 | 172 | 108 / 183 / 64 | 46.65% | 106 |
| front-083-windmill-full-afternoon | Local texture correspondences | 337 | 321 | 4 | 45 | 130 | 130 | 126 (37.4%) | 108 | 173 | 108 / 183 / 65 | 46.55% | 108 |
| front-084-vault-full-afternoon | Expanded Split-Border | 2,633 | 2,488 | 2 | 51 | 51 | 51 | 51 (1.9%) | 8 | 581 | 289 / 3,365 / 292 | 13.65% | 17 |
| front-084-vault-full-afternoon | Independent grids with photographed appearance | 2,633 | 2,488 | 2 | 51 | 568 | 568 | 568 (21.6%) | 494 | 675 | 565 / 3,089 / 110 | 26.10% | 495 |
| front-084-vault-full-afternoon | Independent grids with unrestricted footprints | 2,633 | 2,488 | 2 | 51 | 678 | 678 | 678 (25.8%) | 494 | 1,117 | 645 / 3,009 / 472 | 27.04% | 495 |
| front-084-vault-full-afternoon | Folded-pixel grid bank | 2,633 | 2,488 | 2 | 51 | 678 | 678 | 678 (25.8%) | 494 | 1,117 | 645 / 3,009 / 472 | 27.04% | 495 |
| front-084-vault-full-afternoon | Local texture correspondences | 2,633 | 2,488 | 2 | 51 | 760 | 760 | 529 (20.1%) | 315 | 1,081 | 619 / 3,035 / 462 | 26.15% | 289 |
| front-085-arcade-full-afternoon | Expanded Split-Border | 194 | 191 | 15 | 57 | 57 | 48 | 48 (24.7%) | 32 | 59 | 52 / 130 / 7 | 43.15% | 33 |
| front-085-arcade-full-afternoon | Independent grids with photographed appearance | 194 | 191 | 15 | 57 | 77 | 68 | 68 (35.1%) | 68 | 68 | 68 / 114 / 0 | 54.40% | 68 |
| front-085-arcade-full-afternoon | Independent grids with unrestricted footprints | 194 | 191 | 15 | 57 | 77 | 68 | 68 (35.1%) | 68 | 68 | 68 / 114 / 0 | 54.40% | 68 |
| front-085-arcade-full-afternoon | Folded-pixel grid bank | 194 | 191 | 15 | 57 | 77 | 68 | 68 (35.1%) | 68 | 68 | 68 / 114 / 0 | 54.40% | 68 |
| front-085-arcade-full-afternoon | Local texture correspondences | 194 | 191 | 15 | 57 | 57 | 48 | 48 (24.7%) | 32 | 59 | 52 / 130 / 7 | 43.15% | 33 |
| front-086-sawtooth-full-afternoon | Expanded Split-Border | 373 | 368 | 19 | 68 | 68 | 68 | 41 (11.0%) | 21 | 137 | 106 / 240 / 31 | 43.89% | 41 |
| front-086-sawtooth-full-afternoon | Independent grids with photographed appearance | 373 | 368 | 19 | 68 | 272 | 272 | 134 (35.9%) | 119 | 134 | 134 / 212 / 0 | 55.83% | 119 |
| front-086-sawtooth-full-afternoon | Independent grids with unrestricted footprints | 373 | 368 | 19 | 68 | 274 | 274 | 134 (35.9%) | 119 | 139 | 134 / 212 / 5 | 55.26% | 119 |
| front-086-sawtooth-full-afternoon | Folded-pixel grid bank | 373 | 368 | 19 | 68 | 274 | 274 | 134 (35.9%) | 119 | 139 | 134 / 212 / 5 | 55.26% | 119 |
| front-086-sawtooth-full-afternoon | Local texture correspondences | 373 | 368 | 19 | 68 | 264 | 264 | 134 (35.9%) | 119 | 139 | 134 / 212 / 5 | 55.26% | 119 |
| front-087-skybridge-full-afternoon | Expanded Split-Border | 3,372 | 3,167 | 12 | 288 | 288 | 288 | 288 (8.5%) | 60 | 1,238 | 778 / 3,021 / 460 | 30.89% | 98 |
| front-087-skybridge-full-afternoon | Independent grids with photographed appearance | 3,372 | 3,167 | 12 | 288 | 742 | 742 | 742 (22.0%) | 714 | 742 | 742 / 3,057 / 0 | 32.68% | 714 |
| front-087-skybridge-full-afternoon | Independent grids with unrestricted footprints | 3,372 | 3,167 | 12 | 288 | 853 | 853 | 853 (25.3%) | 714 | 1,153 | 756 / 3,043 / 397 | 30.53% | 714 |
| front-087-skybridge-full-afternoon | Folded-pixel grid bank | 3,372 | 3,167 | 12 | 288 | 853 | 853 | 853 (25.3%) | 714 | 1,153 | 756 / 3,043 / 397 | 30.53% | 714 |
| front-087-skybridge-full-afternoon | Local texture correspondences | 3,372 | 3,167 | 12 | 288 | 856 | 856 | 856 (25.4%) | 697 | 1,153 | 756 / 3,043 / 397 | 30.53% | 697 |
| front-088-terrace-full-afternoon | Expanded Split-Border | 155 | 149 | 7 | 83 | 83 | 83 | 58 (37.4%) | 24 | 66 | 66 / 101 / 0 | 56.65% | 25 |
| front-088-terrace-full-afternoon | Independent grids with photographed appearance | 155 | 149 | 7 | 83 | 90 | 90 | 65 (41.9%) | 35 | 65 | 65 / 102 / 0 | 56.03% | 35 |
| front-088-terrace-full-afternoon | Independent grids with unrestricted footprints | 155 | 149 | 7 | 83 | 107 | 107 | 68 (43.9%) | 35 | 68 | 68 / 99 / 0 | 57.87% | 35 |
| front-088-terrace-full-afternoon | Folded-pixel grid bank | 155 | 149 | 7 | 83 | 107 | 107 | 68 (43.9%) | 35 | 68 | 68 / 99 / 0 | 57.87% | 35 |
| front-088-terrace-full-afternoon | Local texture correspondences | 155 | 149 | 7 | 83 | 83 | 83 | 58 (37.4%) | 24 | 66 | 66 / 101 / 0 | 56.65% | 25 |
| front-089-portico-full-afternoon | Expanded Split-Border | 1,022 | 986 | 70 | 280 | 280 | 280 | 91 (8.9%) | 56 | 204 | 157 / 845 / 47 | 26.04% | 91 |
| front-089-portico-full-afternoon | Independent grids with photographed appearance | 1,022 | 986 | 70 | 280 | 410 | 410 | 191 (18.7%) | 187 | 193 | 187 / 815 / 6 | 31.30% | 187 |
| front-089-portico-full-afternoon | Independent grids with unrestricted footprints | 1,022 | 986 | 70 | 280 | 462 | 462 | 239 (23.4%) | 187 | 256 | 206 / 796 / 50 | 32.75% | 187 |
| front-089-portico-full-afternoon | Folded-pixel grid bank | 1,022 | 986 | 70 | 280 | 462 | 462 | 239 (23.4%) | 187 | 256 | 206 / 796 / 50 | 32.75% | 187 |
| front-089-portico-full-afternoon | Local texture correspondences | 1,022 | 986 | 70 | 280 | 280 | 280 | 91 (8.9%) | 56 | 204 | 157 / 845 / 47 | 26.04% | 91 |
| front-090-bell-tower-full-afternoon | Expanded Split-Border | 3,081 | 2,994 | 0 | 67 | 67 | 67 | 67 (2.2%) | 24 | 595 | 553 / 2,644 / 42 | 29.17% | 101 |
| front-090-bell-tower-full-afternoon | Independent grids with photographed appearance | 3,081 | 2,994 | 0 | 67 | 1,703 | 1,703 | 1,214 (39.4%) | 948 | 1,219 | 1,212 / 1,985 / 7 | 54.89% | 948 |
| front-090-bell-tower-full-afternoon | Independent grids with unrestricted footprints | 3,081 | 2,994 | 0 | 67 | 1,873 | 1,873 | 1,382 (44.9%) | 948 | 1,750 | 1,296 / 1,901 / 454 | 52.40% | 757 |
| front-090-bell-tower-full-afternoon | Folded-pixel grid bank | 3,081 | 2,994 | 0 | 67 | 489 | 489 | 489 (15.9%) | 469 | 532 | 489 / 2,708 / 43 | 26.23% | 381 |
| front-090-bell-tower-full-afternoon | Local texture correspondences | 3,081 | 2,994 | 0 | 67 | 1,873 | 1,873 | 1,382 (44.9%) | 948 | 1,750 | 1,296 / 1,901 / 454 | 52.40% | 757 |
| front-091-viaduct-full-afternoon | Expanded Split-Border | 158 | 155 | 13 | 87 | 87 | 87 | 55 (34.8%) | 42 | 55 | 55 / 104 / 0 | 51.40% | 42 |
| front-091-viaduct-full-afternoon | Independent grids with photographed appearance | 158 | 155 | 13 | 87 | 80 | 80 | 76 (48.1%) | 61 | 76 | 75 / 84 / 1 | 63.83% | 61 |
| front-091-viaduct-full-afternoon | Independent grids with unrestricted footprints | 158 | 155 | 13 | 87 | 87 | 87 | 82 (51.9%) | 61 | 86 | 80 / 79 / 6 | 65.31% | 61 |
| front-091-viaduct-full-afternoon | Folded-pixel grid bank | 158 | 155 | 13 | 87 | 87 | 87 | 82 (51.9%) | 61 | 86 | 80 / 79 / 6 | 65.31% | 61 |
| front-091-viaduct-full-afternoon | Local texture correspondences | 158 | 155 | 13 | 87 | 87 | 87 | 55 (34.8%) | 42 | 55 | 55 / 104 / 0 | 51.40% | 42 |
| front-092-observatory-full-afternoon | Expanded Split-Border | 617 | 582 | 108 | 202 | 202 | 202 | 0 (0.0%) | 0 | 370 | 121 / 508 / 249 | 24.22% | 5 |
| front-092-observatory-full-afternoon | Independent grids with photographed appearance | 617 | 582 | 108 | 202 | 296 | 296 | 0 (0.0%) | 0 | 370 | 121 / 508 / 249 | 24.22% | 5 |
| front-092-observatory-full-afternoon | Independent grids with unrestricted footprints | 617 | 582 | 108 | 202 | 296 | 296 | 0 (0.0%) | 0 | 370 | 121 / 508 / 249 | 24.22% | 5 |
| front-092-observatory-full-afternoon | Folded-pixel grid bank | 617 | 582 | 108 | 202 | 296 | 296 | 0 (0.0%) | 0 | 370 | 121 / 508 / 249 | 24.22% | 5 |
| front-092-observatory-full-afternoon | Local texture correspondences | 617 | 582 | 108 | 202 | 296 | 296 | 0 (0.0%) | 0 | 271 | 125 / 504 / 146 | 27.78% | 0 |
| front-093-gatehouse-full-afternoon | Expanded Split-Border | 4,129 | 4,023 | 0 | 458 | 458 | 458 | 458 (11.1%) | 30 | 2,547 | 1,147 / 3,466 / 1,400 | 32.04% | 87 |
| front-093-gatehouse-full-afternoon | Independent grids with photographed appearance | 4,129 | 4,023 | 0 | 458 | 926 | 926 | 926 (22.4%) | 254 | 966 | 880 / 3,733 / 86 | 31.55% | 253 |
| front-093-gatehouse-full-afternoon | Independent grids with unrestricted footprints | 4,129 | 4,023 | 0 | 458 | 1,119 | 1,119 | 1,119 (27.1%) | 254 | 1,757 | 899 / 3,714 / 858 | 28.23% | 253 |
| front-093-gatehouse-full-afternoon | Folded-pixel grid bank | 4,129 | 4,023 | 0 | 458 | 458 | 458 | 458 (11.1%) | 30 | 2,547 | 1,147 / 3,466 / 1,400 | 32.04% | 87 |
| front-093-gatehouse-full-afternoon | Local texture correspondences | 4,129 | 4,023 | 0 | 458 | 1,797 | 1,797 | 1,119 (27.1%) | 254 | 1,757 | 899 / 3,714 / 858 | 28.23% | 253 |
| front-094-gabled-hall-full-afternoon | Expanded Split-Border | 80 | 75 | 0 | 22 | 22 | 22 | 0 (0.0%) | 0 | 1,584 | 26 / 38 / 1,558 | 3.16% | 4 |
| front-094-gabled-hall-full-afternoon | Independent grids with photographed appearance | 80 | 75 | 0 | 22 | 32 | 32 | 0 (0.0%) | 0 | 485 | 26 / 38 / 459 | 9.47% | 1 |
| front-094-gabled-hall-full-afternoon | Independent grids with unrestricted footprints | 80 | 75 | 0 | 22 | 33 | 33 | 0 (0.0%) | 0 | 485 | 26 / 38 / 459 | 9.47% | 1 |
| front-094-gabled-hall-full-afternoon | Folded-pixel grid bank | 80 | 75 | 0 | 22 | 33 | 33 | 0 (0.0%) | 0 | 485 | 26 / 38 / 459 | 9.47% | 1 |
| front-094-gabled-hall-full-afternoon | Local texture correspondences | 80 | 75 | 0 | 22 | 22 | 22 | 0 (0.0%) | 0 | 1,584 | 26 / 38 / 1,558 | 3.16% | 4 |
| front-095-crane-full-afternoon | Expanded Split-Border | 296 | 287 | 3 | 52 | 52 | 52 | 40 (13.5%) | 15 | 115 | 84 / 249 / 31 | 37.50% | 26 |
| front-095-crane-full-afternoon | Independent grids with photographed appearance | 296 | 287 | 3 | 52 | 178 | 178 | 150 (50.7%) | 150 | 150 | 150 / 183 / 0 | 62.11% | 150 |
| front-095-crane-full-afternoon | Independent grids with unrestricted footprints | 296 | 287 | 3 | 52 | 178 | 178 | 150 (50.7%) | 150 | 150 | 150 / 183 / 0 | 62.11% | 150 |
| front-095-crane-full-afternoon | Folded-pixel grid bank | 296 | 287 | 3 | 52 | 178 | 178 | 150 (50.7%) | 150 | 150 | 150 / 183 / 0 | 62.11% | 150 |
| front-095-crane-full-afternoon | Local texture correspondences | 296 | 287 | 3 | 52 | 67 | 67 | 40 (13.5%) | 15 | 115 | 84 / 249 / 31 | 37.50% | 26 |
| front-096-water-tower-full-afternoon | Expanded Split-Border | 1,961 | 1,925 | 13 | 0 | 0 | 0 | 0 (0.0%) | 0 | 158 | 158 / 1,746 / 0 | 15.32% | 12 |
| front-096-water-tower-full-afternoon | Independent grids with photographed appearance | 1,961 | 1,925 | 13 | 0 | 1,021 | 1,021 | 1,021 (52.1%) | 948 | 1,030 | 1,010 / 894 / 20 | 68.85% | 946 |
| front-096-water-tower-full-afternoon | Independent grids with unrestricted footprints | 1,961 | 1,925 | 13 | 0 | 1,144 | 1,144 | 1,144 (58.3%) | 948 | 1,401 | 1,025 / 879 / 376 | 62.03% | 946 |
| front-096-water-tower-full-afternoon | Folded-pixel grid bank | 1,961 | 1,925 | 13 | 0 | 1,137 | 1,137 | 1,137 (58.0%) | 962 | 1,401 | 1,021 / 883 / 380 | 61.79% | 960 |
| front-096-water-tower-full-afternoon | Local texture correspondences | 1,961 | 1,925 | 13 | 0 | 1,144 | 1,144 | 1,144 (58.3%) | 948 | 1,401 | 1,025 / 879 / 376 | 62.03% | 946 |
| front-097-windmill-full-afternoon | Expanded Split-Border | 63 | 63 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 96 | 36 / 22 / 60 | 46.75% | 1 |
| front-097-windmill-full-afternoon | Independent grids with photographed appearance | 63 | 63 | 0 | 0 | 38 | 38 | 38 (60.3%) | 38 | 38 | 38 / 20 / 0 | 79.17% | 38 |
| front-097-windmill-full-afternoon | Independent grids with unrestricted footprints | 63 | 63 | 0 | 0 | 38 | 38 | 38 (60.3%) | 38 | 38 | 38 / 20 / 0 | 79.17% | 38 |
| front-097-windmill-full-afternoon | Folded-pixel grid bank | 63 | 63 | 0 | 0 | 38 | 38 | 38 (60.3%) | 38 | 38 | 38 / 20 / 0 | 79.17% | 38 |
| front-097-windmill-full-afternoon | Local texture correspondences | 63 | 63 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 470 | 38 / 20 / 432 | 14.39% | 0 |
| front-098-vault-full-afternoon | Expanded Split-Border | 314 | 305 | 10 | 45 | 45 | 45 | 0 (0.0%) | 0 | 182 | 27 / 341 / 155 | 9.82% | 0 |
| front-098-vault-full-afternoon | Independent grids with photographed appearance | 314 | 305 | 10 | 45 | 52 | 52 | 0 (0.0%) | 0 | 182 | 27 / 341 / 155 | 9.82% | 0 |
| front-098-vault-full-afternoon | Independent grids with unrestricted footprints | 314 | 305 | 10 | 45 | 57 | 57 | 0 (0.0%) | 0 | 182 | 27 / 341 / 155 | 9.82% | 0 |
| front-098-vault-full-afternoon | Folded-pixel grid bank | 314 | 305 | 10 | 45 | 57 | 57 | 0 (0.0%) | 0 | 182 | 27 / 341 / 155 | 9.82% | 0 |
| front-098-vault-full-afternoon | Local texture correspondences | 314 | 305 | 10 | 45 | 45 | 45 | 0 (0.0%) | 0 | 182 | 27 / 341 / 155 | 9.82% | 0 |
| front-099-arcade-full-afternoon | Expanded Split-Border | 5,183 | 4,998 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-099-arcade-full-afternoon | Independent grids with photographed appearance | 5,183 | 4,998 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-099-arcade-full-afternoon | Independent grids with unrestricted footprints | 5,183 | 4,998 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-099-arcade-full-afternoon | Folded-pixel grid bank | 5,183 | 4,998 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-099-arcade-full-afternoon | Local texture correspondences | 5,183 | 4,998 | 0 | 0 | 35 | 35 | 35 (0.7%) | 0 | 2,006 | 1,784 / 3,360 / 222 | 49.90% | 90 |
| front-100-sawtooth-full-afternoon | Expanded Split-Border | 75 | 75 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 3,237 | 25 / 44 / 3,212 | 1.51% | 0 |
| front-100-sawtooth-full-afternoon | Independent grids with photographed appearance | 75 | 75 | 0 | 0 | 44 | 44 | 23 (30.7%) | 13 | 23 | 23 / 46 / 0 | 50.00% | 13 |
| front-100-sawtooth-full-afternoon | Independent grids with unrestricted footprints | 75 | 75 | 0 | 0 | 44 | 44 | 23 (30.7%) | 13 | 23 | 23 / 46 / 0 | 50.00% | 13 |
| front-100-sawtooth-full-afternoon | Folded-pixel grid bank | 75 | 75 | 0 | 0 | 44 | 44 | 23 (30.7%) | 13 | 23 | 23 / 46 / 0 | 50.00% | 13 |
| front-100-sawtooth-full-afternoon | Local texture correspondences | 75 | 75 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 3,237 | 25 / 44 / 3,212 | 1.51% | 0 |
