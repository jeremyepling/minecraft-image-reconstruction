# Fixed Front 100 morning, independent grids

Measured 100 screenshots. Fixture SHA-256 `4b2c380a5aecbf1c38ebf9a336a94a89af7d0c0795ef3abc8dd939e00a716481`. [Measurement definitions](stage-dropoff.md)

## Pooled results

| Role | Run | Disposition | Visible | Masked | Seed | Expanded | Split eligible | Oriented wall | Visible wall faces matched | Matched face IDs | Packed blocks | Strict correct / missed / extra | Strict placement F1 | Facade placement F1 | Strict XYZ + ID F1 | Facade XYZ + ID F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Baseline | Expanded Split-Border | Current default | 135,897 | 129,237 | 2,595 | 19,119 | 19,119 | 18,806 | 13,925 (10.2%) | 4,692 | 97,621 | 27,941 / 113,631 / 69,680 | 23.36% | 24.35% | 4.54% | 4.74% |
| Challenger | Independent grids with photographed appearance | New challenger | 135,897 | 129,237 | 2,595 | 19,119 | 41,218 | 40,891 | 31,246 (23.0%) | 18,321 | 62,459 | 34,614 / 106,958 / 27,845 | 33.93% | 35.66% | 17.79% | 18.70% |
| Experiment | Independent grids with unrestricted footprints | Experimental | 135,897 | 129,237 | 2,595 | 19,119 | 45,828 | 45,483 | 35,042 (25.8%) | 18,314 | 74,564 | 36,354 / 105,218 / 38,210 | 33.64% | 35.25% | 15.73% | 16.50% |
| Experiment | Folded-pixel grid bank | Experimental | 135,897 | 129,237 | 2,595 | 19,119 | 29,515 | 29,170 | 21,369 (15.7%) | 10,764 | 66,041 | 27,891 / 113,681 / 38,150 | 26.87% | 28.20% | 10.24% | 10.76% |
| Experiment | Local texture correspondences | Experimental | 135,897 | 129,237 | 2,595 | 19,119 | 43,201 | 42,863 | 31,981 (23.5%) | 16,050 | 98,533 | 35,334 / 106,238 / 63,199 | 29.43% | 30.69% | 12.29% | 12.82% |

## Each screenshot and run

| Build and view | Run | Visible | Masked | Seed | Expanded | Split eligible | Oriented wall | Visible wall faces matched | Matched face IDs | Packed blocks | Strict correct / missed / extra | Strict placement F1 | Strict exact IDs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| front-001-arcade-full-morning | Expanded Split-Border | 252 | 249 | 5 | 4 | 4 | 4 | 0 (0.0%) | 0 | 1,190 | 109 / 161 / 1,081 | 14.93% | 0 |
| front-001-arcade-full-morning | Independent grids with photographed appearance | 252 | 249 | 5 | 4 | 139 | 139 | 129 (51.2%) | 118 | 129 | 129 / 141 / 0 | 64.66% | 118 |
| front-001-arcade-full-morning | Independent grids with unrestricted footprints | 252 | 249 | 5 | 4 | 146 | 146 | 136 (54.0%) | 118 | 136 | 136 / 134 / 0 | 67.00% | 118 |
| front-001-arcade-full-morning | Folded-pixel grid bank | 252 | 249 | 5 | 4 | 146 | 146 | 136 (54.0%) | 118 | 136 | 136 / 134 / 0 | 67.00% | 118 |
| front-001-arcade-full-morning | Local texture correspondences | 252 | 249 | 5 | 4 | 15 | 15 | 0 (0.0%) | 0 | 1,190 | 109 / 161 / 1,081 | 14.93% | 0 |
| front-002-sawtooth-full-morning | Expanded Split-Border | 889 | 851 | 21 | 161 | 161 | 161 | 134 (15.1%) | 54 | 299 | 155 / 705 / 144 | 26.75% | 37 |
| front-002-sawtooth-full-morning | Independent grids with photographed appearance | 889 | 851 | 21 | 161 | 286 | 286 | 187 (21.0%) | 170 | 190 | 186 / 674 / 4 | 35.43% | 169 |
| front-002-sawtooth-full-morning | Independent grids with unrestricted footprints | 889 | 851 | 21 | 161 | 316 | 316 | 217 (24.4%) | 170 | 338 | 202 / 658 / 136 | 33.72% | 169 |
| front-002-sawtooth-full-morning | Folded-pixel grid bank | 889 | 851 | 21 | 161 | 316 | 316 | 217 (24.4%) | 170 | 338 | 202 / 658 / 136 | 33.72% | 169 |
| front-002-sawtooth-full-morning | Local texture correspondences | 889 | 851 | 21 | 161 | 318 | 318 | 219 (24.6%) | 170 | 338 | 202 / 658 / 136 | 33.72% | 169 |
| front-003-skybridge-full-morning | Expanded Split-Border | 2,832 | 2,727 | 21 | 302 | 302 | 302 | 302 (10.7%) | 72 | 735 | 711 / 2,142 / 24 | 39.63% | 89 |
| front-003-skybridge-full-morning | Independent grids with photographed appearance | 2,832 | 2,727 | 21 | 302 | 1,676 | 1,676 | 690 (24.4%) | 392 | 690 | 690 / 2,163 / 0 | 38.95% | 392 |
| front-003-skybridge-full-morning | Independent grids with unrestricted footprints | 2,832 | 2,727 | 21 | 302 | 1,989 | 1,989 | 770 (27.2%) | 392 | 794 | 770 / 2,083 / 24 | 42.23% | 392 |
| front-003-skybridge-full-morning | Folded-pixel grid bank | 2,832 | 2,727 | 21 | 302 | 1,072 | 1,072 | 770 (27.2%) | 392 | 794 | 770 / 2,083 / 24 | 42.23% | 392 |
| front-003-skybridge-full-morning | Local texture correspondences | 2,832 | 2,727 | 21 | 302 | 1,219 | 1,219 | 629 (22.2%) | 219 | 660 | 639 / 2,214 / 21 | 36.38% | 77 |
| front-004-terrace-full-morning | Expanded Split-Border | 99 | 94 | 0 | 8 | 8 | 8 | 0 (0.0%) | 0 | 1,292 | 59 / 64 / 1,233 | 8.34% | 3 |
| front-004-terrace-full-morning | Independent grids with photographed appearance | 99 | 94 | 0 | 8 | 58 | 58 | 50 (50.5%) | 19 | 50 | 50 / 73 / 0 | 57.80% | 19 |
| front-004-terrace-full-morning | Independent grids with unrestricted footprints | 99 | 94 | 0 | 8 | 58 | 58 | 50 (50.5%) | 19 | 50 | 50 / 73 / 0 | 57.80% | 19 |
| front-004-terrace-full-morning | Folded-pixel grid bank | 99 | 94 | 0 | 8 | 58 | 58 | 50 (50.5%) | 19 | 50 | 50 / 73 / 0 | 57.80% | 19 |
| front-004-terrace-full-morning | Local texture correspondences | 99 | 94 | 0 | 8 | 8 | 8 | 0 (0.0%) | 0 | 309 | 59 / 64 / 250 | 27.31% | 0 |
| front-005-portico-full-morning | Expanded Split-Border | 467 | 458 | 54 | 158 | 158 | 94 | 12 (2.6%) | 5 | 62 | 38 / 385 / 24 | 15.67% | 10 |
| front-005-portico-full-morning | Independent grids with photographed appearance | 467 | 458 | 54 | 158 | 187 | 123 | 34 (7.3%) | 34 | 34 | 34 / 389 / 0 | 14.88% | 34 |
| front-005-portico-full-morning | Independent grids with unrestricted footprints | 467 | 458 | 54 | 158 | 205 | 141 | 33 (7.1%) | 23 | 49 | 33 / 390 / 16 | 13.98% | 22 |
| front-005-portico-full-morning | Folded-pixel grid bank | 467 | 458 | 54 | 158 | 205 | 141 | 33 (7.1%) | 23 | 49 | 33 / 390 / 16 | 13.98% | 22 |
| front-005-portico-full-morning | Local texture correspondences | 467 | 458 | 54 | 158 | 158 | 94 | 12 (2.6%) | 5 | 62 | 38 / 385 / 24 | 15.67% | 10 |
| front-006-bell-tower-full-morning | Expanded Split-Border | 2,541 | 2,519 | 30 | 700 | 700 | 700 | 700 (27.5%) | 162 | 2,724 | 1,115 / 1,390 / 1,609 | 42.65% | 271 |
| front-006-bell-tower-full-morning | Independent grids with photographed appearance | 2,541 | 2,519 | 30 | 700 | 1,130 | 1,130 | 1,130 (44.5%) | 1,066 | 1,224 | 1,098 / 1,407 / 126 | 58.89% | 1,059 |
| front-006-bell-tower-full-morning | Independent grids with unrestricted footprints | 2,541 | 2,519 | 30 | 700 | 1,424 | 1,424 | 1,424 (56.0%) | 1,066 | 2,142 | 1,129 / 1,376 / 1,013 | 48.59% | 1,059 |
| front-006-bell-tower-full-morning | Folded-pixel grid bank | 2,541 | 2,519 | 30 | 700 | 0 | 0 | 0 (0.0%) | 0 | 518 | 400 / 2,105 / 118 | 26.46% | 0 |
| front-006-bell-tower-full-morning | Local texture correspondences | 2,541 | 2,519 | 30 | 700 | 1,424 | 1,424 | 1,424 (56.0%) | 1,066 | 2,142 | 1,129 / 1,376 / 1,013 | 48.59% | 1,059 |
| front-007-viaduct-full-morning | Expanded Split-Border | 173 | 170 | 19 | 44 | 44 | 44 | 0 (0.0%) | 0 | 1,418 | 58 / 102 / 1,360 | 7.35% | 1 |
| front-007-viaduct-full-morning | Independent grids with photographed appearance | 173 | 170 | 19 | 44 | 53 | 53 | 0 (0.0%) | 0 | 1,418 | 58 / 102 / 1,360 | 7.35% | 1 |
| front-007-viaduct-full-morning | Independent grids with unrestricted footprints | 173 | 170 | 19 | 44 | 55 | 55 | 0 (0.0%) | 0 | 1,418 | 58 / 102 / 1,360 | 7.35% | 1 |
| front-007-viaduct-full-morning | Folded-pixel grid bank | 173 | 170 | 19 | 44 | 55 | 55 | 0 (0.0%) | 0 | 1,418 | 58 / 102 / 1,360 | 7.35% | 1 |
| front-007-viaduct-full-morning | Local texture correspondences | 173 | 170 | 19 | 44 | 44 | 44 | 0 (0.0%) | 0 | 1,418 | 58 / 102 / 1,360 | 7.35% | 1 |
| front-008-observatory-full-morning | Expanded Split-Border | 676 | 647 | 46 | 63 | 63 | 63 | 0 (0.0%) | 0 | 2,752 | 374 / 345 / 2,378 | 21.55% | 1 |
| front-008-observatory-full-morning | Independent grids with photographed appearance | 676 | 647 | 46 | 63 | 443 | 443 | 380 (56.2%) | 127 | 380 | 380 / 339 / 0 | 69.15% | 127 |
| front-008-observatory-full-morning | Independent grids with unrestricted footprints | 676 | 647 | 46 | 63 | 468 | 468 | 405 (59.9%) | 127 | 433 | 380 / 339 / 53 | 65.97% | 127 |
| front-008-observatory-full-morning | Folded-pixel grid bank | 676 | 647 | 46 | 63 | 468 | 468 | 405 (59.9%) | 127 | 433 | 380 / 339 / 53 | 65.97% | 127 |
| front-008-observatory-full-morning | Local texture correspondences | 676 | 647 | 46 | 63 | 467 | 467 | 404 (59.8%) | 125 | 434 | 380 / 339 / 54 | 65.92% | 125 |
| front-009-gatehouse-full-morning | Expanded Split-Border | 4,392 | 4,216 | 6 | 631 | 631 | 631 | 294 (6.7%) | 56 | 1,286 | 962 / 3,897 / 324 | 31.31% | 164 |
| front-009-gatehouse-full-morning | Independent grids with photographed appearance | 4,392 | 4,216 | 6 | 631 | 1,823 | 1,823 | 970 (22.1%) | 836 | 970 | 970 / 3,889 / 0 | 33.28% | 836 |
| front-009-gatehouse-full-morning | Independent grids with unrestricted footprints | 4,392 | 4,216 | 6 | 631 | 2,025 | 2,025 | 992 (22.6%) | 836 | 1,087 | 991 / 3,868 / 96 | 33.33% | 836 |
| front-009-gatehouse-full-morning | Folded-pixel grid bank | 4,392 | 4,216 | 6 | 631 | 1,205 | 1,205 | 337 (7.7%) | 86 | 1,202 | 982 / 3,877 / 220 | 32.40% | 156 |
| front-009-gatehouse-full-morning | Local texture correspondences | 4,392 | 4,216 | 6 | 631 | 2,025 | 2,025 | 992 (22.6%) | 836 | 1,087 | 991 / 3,868 / 96 | 33.33% | 836 |
| front-010-gabled-hall-full-morning | Expanded Split-Border | 159 | 157 | 12 | 57 | 57 | 52 | 28 (17.6%) | 20 | 36 | 36 / 100 / 0 | 41.86% | 22 |
| front-010-gabled-hall-full-morning | Independent grids with photographed appearance | 159 | 157 | 12 | 57 | 86 | 81 | 44 (27.7%) | 41 | 44 | 44 / 92 / 0 | 48.89% | 41 |
| front-010-gabled-hall-full-morning | Independent grids with unrestricted footprints | 159 | 157 | 12 | 57 | 86 | 81 | 44 (27.7%) | 41 | 44 | 44 / 92 / 0 | 48.89% | 41 |
| front-010-gabled-hall-full-morning | Folded-pixel grid bank | 159 | 157 | 12 | 57 | 86 | 81 | 44 (27.7%) | 41 | 44 | 44 / 92 / 0 | 48.89% | 41 |
| front-010-gabled-hall-full-morning | Local texture correspondences | 159 | 157 | 12 | 57 | 57 | 52 | 28 (17.6%) | 20 | 36 | 36 / 100 / 0 | 41.86% | 22 |
| front-011-crane-full-morning | Expanded Split-Border | 241 | 241 | 21 | 58 | 58 | 58 | 12 (5.0%) | 5 | 84 | 54 / 202 / 30 | 31.76% | 11 |
| front-011-crane-full-morning | Independent grids with photographed appearance | 241 | 241 | 21 | 58 | 181 | 181 | 164 (68.0%) | 164 | 176 | 176 / 80 / 0 | 81.48% | 172 |
| front-011-crane-full-morning | Independent grids with unrestricted footprints | 241 | 241 | 21 | 58 | 181 | 181 | 164 (68.0%) | 164 | 176 | 176 / 80 / 0 | 81.48% | 172 |
| front-011-crane-full-morning | Folded-pixel grid bank | 241 | 241 | 21 | 58 | 181 | 181 | 164 (68.0%) | 164 | 176 | 176 / 80 / 0 | 81.48% | 172 |
| front-011-crane-full-morning | Local texture correspondences | 241 | 241 | 21 | 58 | 78 | 78 | 12 (5.0%) | 5 | 84 | 54 / 202 / 30 | 31.76% | 11 |
| front-012-water-tower-full-morning | Expanded Split-Border | 2,237 | 2,109 | 234 | 617 | 617 | 617 | 1 (0.0%) | 0 | 779 | 528 / 1,663 / 251 | 35.56% | 24 |
| front-012-water-tower-full-morning | Independent grids with photographed appearance | 2,237 | 2,109 | 234 | 617 | 608 | 608 | 124 (5.5%) | 0 | 610 | 436 / 1,755 / 174 | 31.13% | 3 |
| front-012-water-tower-full-morning | Independent grids with unrestricted footprints | 2,237 | 2,109 | 234 | 617 | 617 | 617 | 124 (5.5%) | 0 | 610 | 436 / 1,755 / 174 | 31.13% | 3 |
| front-012-water-tower-full-morning | Folded-pixel grid bank | 2,237 | 2,109 | 234 | 617 | 616 | 616 | 124 (5.5%) | 0 | 610 | 436 / 1,755 / 174 | 31.13% | 3 |
| front-012-water-tower-full-morning | Local texture correspondences | 2,237 | 2,109 | 234 | 617 | 618 | 618 | 1 (0.0%) | 0 | 779 | 528 / 1,663 / 251 | 35.56% | 24 |
| front-013-windmill-full-morning | Expanded Split-Border | 92 | 92 | 14 | 54 | 54 | 54 | 46 (50.0%) | 21 | 53 | 40 / 37 / 13 | 61.54% | 21 |
| front-013-windmill-full-morning | Independent grids with photographed appearance | 92 | 92 | 14 | 54 | 54 | 54 | 46 (50.0%) | 21 | 53 | 40 / 37 / 13 | 61.54% | 21 |
| front-013-windmill-full-morning | Independent grids with unrestricted footprints | 92 | 92 | 14 | 54 | 54 | 54 | 46 (50.0%) | 21 | 53 | 40 / 37 / 13 | 61.54% | 21 |
| front-013-windmill-full-morning | Folded-pixel grid bank | 92 | 92 | 14 | 54 | 54 | 54 | 46 (50.0%) | 21 | 53 | 40 / 37 / 13 | 61.54% | 21 |
| front-013-windmill-full-morning | Local texture correspondences | 92 | 92 | 14 | 54 | 54 | 54 | 46 (50.0%) | 21 | 53 | 40 / 37 / 13 | 61.54% | 21 |
| front-014-vault-full-morning | Expanded Split-Border | 200 | 192 | 6 | 22 | 22 | 22 | 0 (0.0%) | 0 | 141 | 41 / 181 / 100 | 22.59% | 1 |
| front-014-vault-full-morning | Independent grids with photographed appearance | 200 | 192 | 6 | 22 | 51 | 51 | 30 (15.0%) | 12 | 30 | 30 / 192 / 0 | 23.81% | 12 |
| front-014-vault-full-morning | Independent grids with unrestricted footprints | 200 | 192 | 6 | 22 | 57 | 57 | 31 (15.5%) | 12 | 31 | 31 / 191 / 0 | 24.51% | 12 |
| front-014-vault-full-morning | Folded-pixel grid bank | 200 | 192 | 6 | 22 | 57 | 57 | 31 (15.5%) | 12 | 31 | 31 / 191 / 0 | 24.51% | 12 |
| front-014-vault-full-morning | Local texture correspondences | 200 | 192 | 6 | 22 | 22 | 22 | 0 (0.0%) | 0 | 141 | 41 / 181 / 100 | 22.59% | 1 |
| front-015-arcade-full-morning | Expanded Split-Border | 4,443 | 4,205 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 4,470 / 0 | 0.00% | 0 |
| front-015-arcade-full-morning | Independent grids with photographed appearance | 4,443 | 4,205 | 0 | 0 | 1,345 | 1,345 | 1,345 (30.3%) | 346 | 1,345 | 1,345 / 3,125 / 0 | 46.26% | 346 |
| front-015-arcade-full-morning | Independent grids with unrestricted footprints | 4,443 | 4,205 | 0 | 0 | 1,345 | 1,345 | 1,345 (30.3%) | 346 | 1,345 | 1,345 / 3,125 / 0 | 46.26% | 346 |
| front-015-arcade-full-morning | Folded-pixel grid bank | 4,443 | 4,205 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 4,470 / 0 | 0.00% | 0 |
| front-015-arcade-full-morning | Local texture correspondences | 4,443 | 4,205 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 4,470 / 0 | 0.00% | 0 |
| front-016-sawtooth-full-morning | Expanded Split-Border | 181 | 175 | 1 | 36 | 36 | 36 | 25 (13.8%) | 19 | 25 | 25 / 129 / 0 | 27.93% | 19 |
| front-016-sawtooth-full-morning | Independent grids with photographed appearance | 181 | 175 | 1 | 36 | 67 | 67 | 25 (13.8%) | 25 | 25 | 25 / 129 / 0 | 27.93% | 25 |
| front-016-sawtooth-full-morning | Independent grids with unrestricted footprints | 181 | 175 | 1 | 36 | 67 | 67 | 25 (13.8%) | 25 | 25 | 25 / 129 / 0 | 27.93% | 25 |
| front-016-sawtooth-full-morning | Folded-pixel grid bank | 181 | 175 | 1 | 36 | 67 | 67 | 25 (13.8%) | 25 | 25 | 25 / 129 / 0 | 27.93% | 25 |
| front-016-sawtooth-full-morning | Local texture correspondences | 181 | 175 | 1 | 36 | 36 | 36 | 25 (13.8%) | 19 | 25 | 25 / 129 / 0 | 27.93% | 19 |
| front-017-skybridge-full-morning | Expanded Split-Border | 775 | 746 | 0 | 54 | 54 | 54 | 0 (0.0%) | 0 | 3,871 | 320 / 475 / 3,551 | 13.72% | 8 |
| front-017-skybridge-full-morning | Independent grids with photographed appearance | 775 | 746 | 0 | 54 | 318 | 318 | 173 (22.3%) | 173 | 173 | 173 / 622 / 0 | 35.74% | 173 |
| front-017-skybridge-full-morning | Independent grids with unrestricted footprints | 775 | 746 | 0 | 54 | 353 | 353 | 205 (26.5%) | 173 | 278 | 173 / 622 / 105 | 32.25% | 173 |
| front-017-skybridge-full-morning | Folded-pixel grid bank | 775 | 746 | 0 | 54 | 362 | 362 | 214 (27.6%) | 173 | 277 | 173 / 622 / 104 | 32.28% | 173 |
| front-017-skybridge-full-morning | Local texture correspondences | 775 | 746 | 0 | 54 | 205 | 205 | 0 (0.0%) | 0 | 3,871 | 320 / 475 / 3,551 | 13.72% | 8 |
| front-018-terrace-full-morning | Expanded Split-Border | 3,709 | 2,932 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 12 | 12 / 4,048 / 0 | 0.59% | 0 |
| front-018-terrace-full-morning | Independent grids with photographed appearance | 3,709 | 2,932 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 12 | 12 / 4,048 / 0 | 0.59% | 0 |
| front-018-terrace-full-morning | Independent grids with unrestricted footprints | 3,709 | 2,932 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 12 | 12 / 4,048 / 0 | 0.59% | 0 |
| front-018-terrace-full-morning | Folded-pixel grid bank | 3,709 | 2,932 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 12 | 12 / 4,048 / 0 | 0.59% | 0 |
| front-018-terrace-full-morning | Local texture correspondences | 3,709 | 2,932 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 12 | 12 / 4,048 / 0 | 0.59% | 0 |
| front-019-portico-full-morning | Expanded Split-Border | 104 | 99 | 10 | 18 | 18 | 18 | 0 (0.0%) | 0 | 2,048 | 41 / 62 / 2,007 | 3.81% | 0 |
| front-019-portico-full-morning | Independent grids with photographed appearance | 104 | 99 | 10 | 18 | 32 | 32 | 0 (0.0%) | 0 | 1,281 | 41 / 62 / 1,240 | 5.92% | 0 |
| front-019-portico-full-morning | Independent grids with unrestricted footprints | 104 | 99 | 10 | 18 | 32 | 32 | 0 (0.0%) | 0 | 1,281 | 41 / 62 / 1,240 | 5.92% | 0 |
| front-019-portico-full-morning | Folded-pixel grid bank | 104 | 99 | 10 | 18 | 32 | 32 | 0 (0.0%) | 0 | 1,281 | 41 / 62 / 1,240 | 5.92% | 0 |
| front-019-portico-full-morning | Local texture correspondences | 104 | 99 | 10 | 18 | 18 | 18 | 0 (0.0%) | 0 | 2,048 | 41 / 62 / 2,007 | 3.81% | 0 |
| front-020-bell-tower-full-morning | Expanded Split-Border | 587 | 571 | 0 | 21 | 21 | 21 | 21 (3.6%) | 1 | 2,763 | 255 / 394 / 2,508 | 14.95% | 1 |
| front-020-bell-tower-full-morning | Independent grids with photographed appearance | 587 | 571 | 0 | 21 | 227 | 227 | 227 (38.7%) | 75 | 238 | 221 / 428 / 17 | 49.83% | 75 |
| front-020-bell-tower-full-morning | Independent grids with unrestricted footprints | 587 | 571 | 0 | 21 | 246 | 246 | 246 (41.9%) | 75 | 437 | 221 / 428 / 216 | 40.70% | 75 |
| front-020-bell-tower-full-morning | Folded-pixel grid bank | 587 | 571 | 0 | 21 | 246 | 246 | 246 (41.9%) | 75 | 437 | 221 / 428 / 216 | 40.70% | 75 |
| front-020-bell-tower-full-morning | Local texture correspondences | 587 | 571 | 0 | 21 | 0 | 0 | 0 (0.0%) | 0 | 2,928 | 255 / 394 / 2,673 | 14.26% | 0 |
| front-021-viaduct-full-morning | Expanded Split-Border | 4,994 | 4,652 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-021-viaduct-full-morning | Independent grids with photographed appearance | 4,994 | 4,652 | 0 | 0 | 1,811 | 1,811 | 1,811 (36.3%) | 1,152 | 1,819 | 1,811 / 3,352 / 8 | 51.88% | 1,152 |
| front-021-viaduct-full-morning | Independent grids with unrestricted footprints | 4,994 | 4,652 | 0 | 0 | 1,941 | 1,941 | 1,941 (38.9%) | 1,152 | 2,086 | 1,922 / 3,241 / 164 | 53.03% | 1,152 |
| front-021-viaduct-full-morning | Folded-pixel grid bank | 4,994 | 4,652 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-021-viaduct-full-morning | Local texture correspondences | 4,994 | 4,652 | 0 | 0 | 1,941 | 1,941 | 1,941 (38.9%) | 1,152 | 2,086 | 1,922 / 3,241 / 164 | 53.03% | 1,152 |
| front-022-observatory-full-morning | Expanded Split-Border | 73 | 72 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 3,410 | 25 / 49 / 3,385 | 1.44% | 0 |
| front-022-observatory-full-morning | Independent grids with photographed appearance | 73 | 72 | 0 | 0 | 25 | 25 | 0 (0.0%) | 0 | 1,460 | 25 / 49 / 1,435 | 3.26% | 0 |
| front-022-observatory-full-morning | Independent grids with unrestricted footprints | 73 | 72 | 0 | 0 | 25 | 25 | 0 (0.0%) | 0 | 1,460 | 25 / 49 / 1,435 | 3.26% | 0 |
| front-022-observatory-full-morning | Folded-pixel grid bank | 73 | 72 | 0 | 0 | 25 | 25 | 0 (0.0%) | 0 | 1,460 | 25 / 49 / 1,435 | 3.26% | 0 |
| front-022-observatory-full-morning | Local texture correspondences | 73 | 72 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 3,410 | 25 / 49 / 3,385 | 1.44% | 0 |
| front-023-gatehouse-full-morning | Expanded Split-Border | 419 | 403 | 42 | 51 | 51 | 51 | 0 (0.0%) | 0 | 2,076 | 120 / 246 / 1,956 | 9.83% | 1 |
| front-023-gatehouse-full-morning | Independent grids with photographed appearance | 419 | 403 | 42 | 51 | 154 | 154 | 103 (24.6%) | 96 | 103 | 103 / 263 / 0 | 43.92% | 96 |
| front-023-gatehouse-full-morning | Independent grids with unrestricted footprints | 419 | 403 | 42 | 51 | 182 | 182 | 131 (31.3%) | 96 | 156 | 120 / 246 / 36 | 45.98% | 96 |
| front-023-gatehouse-full-morning | Folded-pixel grid bank | 419 | 403 | 42 | 51 | 182 | 182 | 131 (31.3%) | 96 | 156 | 120 / 246 / 36 | 45.98% | 96 |
| front-023-gatehouse-full-morning | Local texture correspondences | 419 | 403 | 42 | 51 | 51 | 51 | 0 (0.0%) | 0 | 2,076 | 120 / 246 / 1,956 | 9.83% | 1 |
| front-024-gabled-hall-full-morning | Expanded Split-Border | 3,218 | 3,121 | 4 | 253 | 253 | 253 | 253 (7.9%) | 0 | 1,847 | 1,043 / 2,188 / 804 | 41.08% | 1 |
| front-024-gabled-hall-full-morning | Independent grids with photographed appearance | 3,218 | 3,121 | 4 | 253 | 2,074 | 2,074 | 1,049 (32.6%) | 15 | 1,049 | 1,049 / 2,182 / 0 | 49.02% | 15 |
| front-024-gabled-hall-full-morning | Independent grids with unrestricted footprints | 3,218 | 3,121 | 4 | 253 | 2,251 | 2,251 | 1,145 (35.6%) | 0 | 1,174 | 1,083 / 2,148 / 91 | 49.17% | 0 |
| front-024-gabled-hall-full-morning | Folded-pixel grid bank | 3,218 | 3,121 | 4 | 253 | 2,252 | 2,252 | 1,145 (35.6%) | 0 | 1,174 | 1,083 / 2,148 / 91 | 49.17% | 0 |
| front-024-gabled-hall-full-morning | Local texture correspondences | 3,218 | 3,121 | 4 | 253 | 2,251 | 2,251 | 1,145 (35.6%) | 0 | 1,175 | 1,084 / 2,147 / 91 | 49.21% | 0 |
| front-025-crane-full-morning | Expanded Split-Border | 64 | 64 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 208 | 28 / 23 / 180 | 21.62% | 0 |
| front-025-crane-full-morning | Independent grids with photographed appearance | 64 | 64 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 208 | 28 / 23 / 180 | 21.62% | 0 |
| front-025-crane-full-morning | Independent grids with unrestricted footprints | 64 | 64 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 208 | 28 / 23 / 180 | 21.62% | 0 |
| front-025-crane-full-morning | Folded-pixel grid bank | 64 | 64 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 208 | 28 / 23 / 180 | 21.62% | 0 |
| front-025-crane-full-morning | Local texture correspondences | 64 | 64 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 208 | 28 / 23 / 180 | 21.62% | 0 |
| front-026-water-tower-full-morning | Expanded Split-Border | 542 | 510 | 33 | 179 | 179 | 162 | 145 (26.8%) | 80 | 336 | 200 / 318 / 136 | 46.84% | 106 |
| front-026-water-tower-full-morning | Independent grids with photographed appearance | 542 | 510 | 33 | 179 | 181 | 164 | 145 (26.8%) | 80 | 336 | 200 / 318 / 136 | 46.84% | 106 |
| front-026-water-tower-full-morning | Independent grids with unrestricted footprints | 542 | 510 | 33 | 179 | 181 | 164 | 145 (26.8%) | 80 | 336 | 200 / 318 / 136 | 46.84% | 106 |
| front-026-water-tower-full-morning | Folded-pixel grid bank | 542 | 510 | 33 | 179 | 181 | 164 | 145 (26.8%) | 80 | 336 | 200 / 318 / 136 | 46.84% | 106 |
| front-026-water-tower-full-morning | Local texture correspondences | 542 | 510 | 33 | 179 | 276 | 259 | 240 (44.3%) | 199 | 303 | 223 / 295 / 80 | 54.32% | 199 |
| front-027-windmill-full-morning | Expanded Split-Border | 2,152 | 1,975 | 0 | 484 | 484 | 484 | 484 (22.5%) | 79 | 2,007 | 1,118 / 924 / 889 | 55.22% | 77 |
| front-027-windmill-full-morning | Independent grids with photographed appearance | 2,152 | 1,975 | 0 | 484 | 484 | 484 | 484 (22.5%) | 79 | 2,007 | 1,118 / 924 / 889 | 55.22% | 77 |
| front-027-windmill-full-morning | Independent grids with unrestricted footprints | 2,152 | 1,975 | 0 | 484 | 484 | 484 | 484 (22.5%) | 79 | 2,007 | 1,118 / 924 / 889 | 55.22% | 77 |
| front-027-windmill-full-morning | Folded-pixel grid bank | 2,152 | 1,975 | 0 | 484 | 484 | 484 | 484 (22.5%) | 79 | 2,007 | 1,118 / 924 / 889 | 55.22% | 77 |
| front-027-windmill-full-morning | Local texture correspondences | 2,152 | 1,975 | 0 | 484 | 484 | 484 | 484 (22.5%) | 79 | 2,007 | 1,118 / 924 / 889 | 55.22% | 77 |
| front-028-vault-full-morning | Expanded Split-Border | 142 | 140 | 3 | 12 | 12 | 12 | 0 (0.0%) | 0 | 295 | 29 / 130 / 266 | 12.78% | 0 |
| front-028-vault-full-morning | Independent grids with photographed appearance | 142 | 140 | 3 | 12 | 22 | 22 | 0 (0.0%) | 0 | 295 | 29 / 130 / 266 | 12.78% | 0 |
| front-028-vault-full-morning | Independent grids with unrestricted footprints | 142 | 140 | 3 | 12 | 25 | 25 | 0 (0.0%) | 0 | 295 | 29 / 130 / 266 | 12.78% | 0 |
| front-028-vault-full-morning | Folded-pixel grid bank | 142 | 140 | 3 | 12 | 25 | 25 | 0 (0.0%) | 0 | 295 | 29 / 130 / 266 | 12.78% | 0 |
| front-028-vault-full-morning | Local texture correspondences | 142 | 140 | 3 | 12 | 12 | 12 | 0 (0.0%) | 0 | 295 | 29 / 130 / 266 | 12.78% | 0 |
| front-029-arcade-full-morning | Expanded Split-Border | 714 | 674 | 106 | 198 | 198 | 198 | 0 (0.0%) | 0 | 376 | 96 / 553 / 280 | 18.73% | 0 |
| front-029-arcade-full-morning | Independent grids with photographed appearance | 714 | 674 | 106 | 198 | 332 | 332 | 0 (0.0%) | 0 | 376 | 96 / 553 / 280 | 18.73% | 0 |
| front-029-arcade-full-morning | Independent grids with unrestricted footprints | 714 | 674 | 106 | 198 | 332 | 332 | 0 (0.0%) | 0 | 376 | 96 / 553 / 280 | 18.73% | 0 |
| front-029-arcade-full-morning | Folded-pixel grid bank | 714 | 674 | 106 | 198 | 332 | 332 | 0 (0.0%) | 0 | 376 | 96 / 553 / 280 | 18.73% | 0 |
| front-029-arcade-full-morning | Local texture correspondences | 714 | 674 | 106 | 198 | 332 | 332 | 0 (0.0%) | 0 | 376 | 96 / 553 / 280 | 18.73% | 0 |
| front-030-sawtooth-full-morning | Expanded Split-Border | 3,797 | 3,726 | 12 | 629 | 629 | 629 | 414 (10.9%) | 78 | 1,265 | 734 / 3,001 / 531 | 29.36% | 91 |
| front-030-sawtooth-full-morning | Independent grids with photographed appearance | 3,797 | 3,726 | 12 | 629 | 910 | 910 | 695 (18.3%) | 437 | 698 | 688 / 3,047 / 10 | 31.04% | 428 |
| front-030-sawtooth-full-morning | Independent grids with unrestricted footprints | 3,797 | 3,726 | 12 | 629 | 1,100 | 1,100 | 885 (23.3%) | 437 | 1,251 | 765 / 2,970 / 486 | 30.69% | 397 |
| front-030-sawtooth-full-morning | Folded-pixel grid bank | 3,797 | 3,726 | 12 | 629 | 1,100 | 1,100 | 885 (23.3%) | 437 | 1,251 | 765 / 2,970 / 486 | 30.69% | 397 |
| front-030-sawtooth-full-morning | Local texture correspondences | 3,797 | 3,726 | 12 | 629 | 629 | 629 | 414 (10.9%) | 78 | 1,265 | 734 / 3,001 / 531 | 29.36% | 91 |
| front-031-skybridge-full-morning | Expanded Split-Border | 112 | 112 | 4 | 18 | 18 | 18 | 0 (0.0%) | 0 | 835 | 44 / 60 / 791 | 9.37% | 2 |
| front-031-skybridge-full-morning | Independent grids with photographed appearance | 112 | 112 | 4 | 18 | 18 | 18 | 0 (0.0%) | 0 | 835 | 44 / 60 / 791 | 9.37% | 2 |
| front-031-skybridge-full-morning | Independent grids with unrestricted footprints | 112 | 112 | 4 | 18 | 18 | 18 | 0 (0.0%) | 0 | 835 | 44 / 60 / 791 | 9.37% | 2 |
| front-031-skybridge-full-morning | Folded-pixel grid bank | 112 | 112 | 4 | 18 | 18 | 18 | 0 (0.0%) | 0 | 835 | 44 / 60 / 791 | 9.37% | 2 |
| front-031-skybridge-full-morning | Local texture correspondences | 112 | 112 | 4 | 18 | 18 | 18 | 0 (0.0%) | 0 | 835 | 44 / 60 / 791 | 9.37% | 2 |
| front-032-terrace-full-morning | Expanded Split-Border | 356 | 348 | 15 | 133 | 133 | 133 | 99 (27.8%) | 64 | 196 | 119 / 286 / 77 | 39.60% | 49 |
| front-032-terrace-full-morning | Independent grids with photographed appearance | 356 | 348 | 15 | 133 | 177 | 177 | 121 (34.0%) | 115 | 124 | 120 / 285 / 4 | 45.37% | 114 |
| front-032-terrace-full-morning | Independent grids with unrestricted footprints | 356 | 348 | 15 | 133 | 185 | 185 | 129 (36.2%) | 115 | 179 | 120 / 285 / 59 | 41.10% | 114 |
| front-032-terrace-full-morning | Folded-pixel grid bank | 356 | 348 | 15 | 133 | 185 | 185 | 129 (36.2%) | 115 | 179 | 120 / 285 / 59 | 41.10% | 114 |
| front-032-terrace-full-morning | Local texture correspondences | 356 | 348 | 15 | 133 | 133 | 133 | 99 (27.8%) | 64 | 196 | 119 / 286 / 77 | 39.60% | 49 |
| front-033-portico-full-morning | Expanded Split-Border | 5,738 | 5,702 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 419 | 341 / 5,342 / 78 | 11.18% | 7 |
| front-033-portico-full-morning | Independent grids with photographed appearance | 5,738 | 5,702 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 419 | 341 / 5,342 / 78 | 11.18% | 7 |
| front-033-portico-full-morning | Independent grids with unrestricted footprints | 5,738 | 5,702 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 419 | 341 / 5,342 / 78 | 11.18% | 7 |
| front-033-portico-full-morning | Folded-pixel grid bank | 5,738 | 5,702 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 419 | 341 / 5,342 / 78 | 11.18% | 7 |
| front-033-portico-full-morning | Local texture correspondences | 5,738 | 5,702 | 0 | 0 | 632 | 632 | 632 (11.0%) | 246 | 793 | 604 / 5,079 / 189 | 18.65% | 200 |
| front-034-bell-tower-full-morning | Expanded Split-Border | 63 | 63 | 9 | 43 | 43 | 37 | 18 (28.6%) | 10 | 18 | 18 / 58 / 0 | 38.30% | 10 |
| front-034-bell-tower-full-morning | Independent grids with photographed appearance | 63 | 63 | 9 | 43 | 44 | 38 | 19 (30.2%) | 19 | 19 | 19 / 57 / 0 | 40.00% | 19 |
| front-034-bell-tower-full-morning | Independent grids with unrestricted footprints | 63 | 63 | 9 | 43 | 44 | 38 | 19 (30.2%) | 19 | 19 | 19 / 57 / 0 | 40.00% | 19 |
| front-034-bell-tower-full-morning | Folded-pixel grid bank | 63 | 63 | 9 | 43 | 44 | 38 | 19 (30.2%) | 19 | 19 | 19 / 57 / 0 | 40.00% | 19 |
| front-034-bell-tower-full-morning | Local texture correspondences | 63 | 63 | 9 | 43 | 43 | 37 | 18 (28.6%) | 10 | 18 | 18 / 58 / 0 | 38.30% | 10 |
| front-035-viaduct-full-morning | Expanded Split-Border | 366 | 364 | 50 | 150 | 150 | 150 | 95 (26.0%) | 17 | 144 | 119 / 255 / 25 | 45.95% | 21 |
| front-035-viaduct-full-morning | Independent grids with photographed appearance | 366 | 364 | 50 | 150 | 204 | 204 | 197 (53.8%) | 111 | 197 | 180 / 194 / 17 | 63.05% | 98 |
| front-035-viaduct-full-morning | Independent grids with unrestricted footprints | 366 | 364 | 50 | 150 | 204 | 204 | 197 (53.8%) | 111 | 197 | 180 / 194 / 17 | 63.05% | 98 |
| front-035-viaduct-full-morning | Folded-pixel grid bank | 366 | 364 | 50 | 150 | 204 | 204 | 197 (53.8%) | 111 | 197 | 180 / 194 / 17 | 63.05% | 98 |
| front-035-viaduct-full-morning | Local texture correspondences | 366 | 364 | 50 | 150 | 150 | 150 | 95 (26.0%) | 17 | 144 | 119 / 255 / 25 | 45.95% | 21 |
| front-036-observatory-full-morning | Expanded Split-Border | 3,303 | 3,267 | 133 | 941 | 941 | 941 | 941 (28.5%) | 369 | 3,005 | 1,127 / 2,568 / 1,878 | 33.64% | 354 |
| front-036-observatory-full-morning | Independent grids with photographed appearance | 3,303 | 3,267 | 133 | 941 | 941 | 941 | 941 (28.5%) | 369 | 3,005 | 1,127 / 2,568 / 1,878 | 33.64% | 354 |
| front-036-observatory-full-morning | Independent grids with unrestricted footprints | 3,303 | 3,267 | 133 | 941 | 941 | 941 | 941 (28.5%) | 369 | 3,005 | 1,127 / 2,568 / 1,878 | 33.64% | 354 |
| front-036-observatory-full-morning | Folded-pixel grid bank | 3,303 | 3,267 | 133 | 941 | 941 | 941 | 941 (28.5%) | 369 | 3,005 | 1,127 / 2,568 / 1,878 | 33.64% | 354 |
| front-036-observatory-full-morning | Local texture correspondences | 3,303 | 3,267 | 133 | 941 | 941 | 941 | 941 (28.5%) | 369 | 3,005 | 1,127 / 2,568 / 1,878 | 33.64% | 354 |
| front-037-gatehouse-full-morning | Expanded Split-Border | 148 | 145 | 4 | 32 | 32 | 32 | 0 (0.0%) | 0 | 2,160 | 43 / 85 / 2,117 | 3.76% | 10 |
| front-037-gatehouse-full-morning | Independent grids with photographed appearance | 148 | 145 | 4 | 32 | 39 | 39 | 0 (0.0%) | 0 | 2,160 | 43 / 85 / 2,117 | 3.76% | 10 |
| front-037-gatehouse-full-morning | Independent grids with unrestricted footprints | 148 | 145 | 4 | 32 | 39 | 39 | 0 (0.0%) | 0 | 2,160 | 43 / 85 / 2,117 | 3.76% | 10 |
| front-037-gatehouse-full-morning | Folded-pixel grid bank | 148 | 145 | 4 | 32 | 39 | 39 | 0 (0.0%) | 0 | 2,160 | 43 / 85 / 2,117 | 3.76% | 10 |
| front-037-gatehouse-full-morning | Local texture correspondences | 148 | 145 | 4 | 32 | 32 | 32 | 0 (0.0%) | 0 | 2,160 | 43 / 85 / 2,117 | 3.76% | 10 |
| front-038-gabled-hall-full-morning | Expanded Split-Border | 749 | 734 | 7 | 216 | 216 | 216 | 196 (26.2%) | 45 | 516 | 203 / 497 / 313 | 33.39% | 20 |
| front-038-gabled-hall-full-morning | Independent grids with photographed appearance | 749 | 734 | 7 | 216 | 216 | 216 | 196 (26.2%) | 45 | 516 | 203 / 497 / 313 | 33.39% | 20 |
| front-038-gabled-hall-full-morning | Independent grids with unrestricted footprints | 749 | 734 | 7 | 216 | 216 | 216 | 196 (26.2%) | 45 | 516 | 203 / 497 / 313 | 33.39% | 20 |
| front-038-gabled-hall-full-morning | Folded-pixel grid bank | 749 | 734 | 7 | 216 | 216 | 216 | 196 (26.2%) | 45 | 516 | 203 / 497 / 313 | 33.39% | 20 |
| front-038-gabled-hall-full-morning | Local texture correspondences | 749 | 734 | 7 | 216 | 216 | 216 | 196 (26.2%) | 45 | 516 | 203 / 497 / 313 | 33.39% | 20 |
| front-039-crane-full-morning | Expanded Split-Border | 1,508 | 1,478 | 6 | 293 | 293 | 293 | 210 (13.9%) | 3 | 807 | 668 / 942 / 139 | 55.28% | 3 |
| front-039-crane-full-morning | Independent grids with photographed appearance | 1,508 | 1,478 | 6 | 293 | 210 | 210 | 210 (13.9%) | 3 | 807 | 668 / 942 / 139 | 55.28% | 3 |
| front-039-crane-full-morning | Independent grids with unrestricted footprints | 1,508 | 1,478 | 6 | 293 | 210 | 210 | 210 (13.9%) | 3 | 807 | 668 / 942 / 139 | 55.28% | 3 |
| front-039-crane-full-morning | Folded-pixel grid bank | 1,508 | 1,478 | 6 | 293 | 210 | 210 | 210 (13.9%) | 3 | 807 | 668 / 942 / 139 | 55.28% | 3 |
| front-039-crane-full-morning | Local texture correspondences | 1,508 | 1,478 | 6 | 293 | 728 | 728 | 728 (48.3%) | 8 | 966 | 839 / 771 / 127 | 65.14% | 6 |
| front-040-water-tower-full-morning | Expanded Split-Border | 87 | 85 | 6 | 7 | 7 | 7 | 0 (0.0%) | 0 | 229 | 51 / 35 / 178 | 32.38% | 0 |
| front-040-water-tower-full-morning | Independent grids with photographed appearance | 87 | 85 | 6 | 7 | 7 | 7 | 0 (0.0%) | 0 | 229 | 51 / 35 / 178 | 32.38% | 0 |
| front-040-water-tower-full-morning | Independent grids with unrestricted footprints | 87 | 85 | 6 | 7 | 7 | 7 | 0 (0.0%) | 0 | 229 | 51 / 35 / 178 | 32.38% | 0 |
| front-040-water-tower-full-morning | Folded-pixel grid bank | 87 | 85 | 6 | 7 | 7 | 7 | 0 (0.0%) | 0 | 229 | 51 / 35 / 178 | 32.38% | 0 |
| front-040-water-tower-full-morning | Local texture correspondences | 87 | 85 | 6 | 7 | 7 | 7 | 0 (0.0%) | 0 | 229 | 51 / 35 / 178 | 32.38% | 0 |
| front-041-windmill-full-morning | Expanded Split-Border | 543 | 528 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 1,231 | 223 / 254 / 1,008 | 26.11% | 7 |
| front-041-windmill-full-morning | Independent grids with photographed appearance | 543 | 528 | 0 | 0 | 147 | 147 | 147 (27.1%) | 91 | 147 | 147 / 330 / 0 | 47.12% | 91 |
| front-041-windmill-full-morning | Independent grids with unrestricted footprints | 543 | 528 | 0 | 0 | 191 | 191 | 191 (35.2%) | 91 | 327 | 177 / 300 / 150 | 44.03% | 2 |
| front-041-windmill-full-morning | Folded-pixel grid bank | 543 | 528 | 0 | 0 | 191 | 191 | 191 (35.2%) | 91 | 327 | 177 / 300 / 150 | 44.03% | 2 |
| front-041-windmill-full-morning | Local texture correspondences | 543 | 528 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 1,231 | 223 / 254 / 1,008 | 26.11% | 7 |
| front-042-vault-full-morning | Expanded Split-Border | 2,132 | 1,852 | 9 | 136 | 136 | 136 | 81 (3.8%) | 27 | 372 | 211 / 2,785 / 161 | 12.53% | 20 |
| front-042-vault-full-morning | Independent grids with photographed appearance | 2,132 | 1,852 | 9 | 136 | 503 | 503 | 448 (21.0%) | 389 | 460 | 453 / 2,543 / 7 | 26.22% | 392 |
| front-042-vault-full-morning | Independent grids with unrestricted footprints | 2,132 | 1,852 | 9 | 136 | 521 | 521 | 466 (21.9%) | 389 | 624 | 468 / 2,528 / 156 | 25.86% | 392 |
| front-042-vault-full-morning | Folded-pixel grid bank | 2,132 | 1,852 | 9 | 136 | 521 | 521 | 466 (21.9%) | 389 | 624 | 468 / 2,528 / 156 | 25.86% | 392 |
| front-042-vault-full-morning | Local texture correspondences | 2,132 | 1,852 | 9 | 136 | 591 | 591 | 461 (21.6%) | 388 | 624 | 468 / 2,528 / 156 | 25.86% | 390 |
| front-043-arcade-full-morning | Expanded Split-Border | 71 | 70 | 4 | 23 | 23 | 23 | 23 (32.4%) | 17 | 27 | 23 / 45 / 4 | 48.42% | 17 |
| front-043-arcade-full-morning | Independent grids with photographed appearance | 71 | 70 | 4 | 23 | 32 | 32 | 32 (45.1%) | 32 | 32 | 32 / 36 / 0 | 64.00% | 32 |
| front-043-arcade-full-morning | Independent grids with unrestricted footprints | 71 | 70 | 4 | 23 | 32 | 32 | 32 (45.1%) | 32 | 32 | 32 / 36 / 0 | 64.00% | 32 |
| front-043-arcade-full-morning | Folded-pixel grid bank | 71 | 70 | 4 | 23 | 32 | 32 | 32 (45.1%) | 32 | 32 | 32 / 36 / 0 | 64.00% | 32 |
| front-043-arcade-full-morning | Local texture correspondences | 71 | 70 | 4 | 23 | 0 | 0 | 0 (0.0%) | 0 | 484 | 32 / 36 / 452 | 11.59% | 0 |
| front-044-sawtooth-full-morning | Expanded Split-Border | 907 | 878 | 37 | 278 | 278 | 278 | 245 (27.0%) | 99 | 624 | 311 / 584 / 313 | 40.95% | 90 |
| front-044-sawtooth-full-morning | Independent grids with photographed appearance | 907 | 878 | 37 | 278 | 378 | 378 | 365 (40.2%) | 361 | 379 | 358 / 537 / 21 | 56.20% | 357 |
| front-044-sawtooth-full-morning | Independent grids with unrestricted footprints | 907 | 878 | 37 | 278 | 448 | 448 | 435 (48.0%) | 361 | 626 | 387 / 508 / 239 | 50.89% | 357 |
| front-044-sawtooth-full-morning | Folded-pixel grid bank | 907 | 878 | 37 | 278 | 448 | 448 | 435 (48.0%) | 361 | 626 | 387 / 508 / 239 | 50.89% | 357 |
| front-044-sawtooth-full-morning | Local texture correspondences | 907 | 878 | 37 | 278 | 448 | 448 | 435 (48.0%) | 362 | 627 | 387 / 508 / 240 | 50.85% | 357 |
| front-045-skybridge-full-morning | Expanded Split-Border | 3,366 | 3,290 | 21 | 16 | 16 | 16 | 16 (0.5%) | 0 | 31 | 31 / 3,675 / 0 | 1.66% | 0 |
| front-045-skybridge-full-morning | Independent grids with photographed appearance | 3,366 | 3,290 | 21 | 16 | 16 | 16 | 16 (0.5%) | 0 | 31 | 31 / 3,675 / 0 | 1.66% | 0 |
| front-045-skybridge-full-morning | Independent grids with unrestricted footprints | 3,366 | 3,290 | 21 | 16 | 16 | 16 | 16 (0.5%) | 0 | 31 | 31 / 3,675 / 0 | 1.66% | 0 |
| front-045-skybridge-full-morning | Folded-pixel grid bank | 3,366 | 3,290 | 21 | 16 | 16 | 16 | 16 (0.5%) | 0 | 31 | 31 / 3,675 / 0 | 1.66% | 0 |
| front-045-skybridge-full-morning | Local texture correspondences | 3,366 | 3,290 | 21 | 16 | 16 | 16 | 16 (0.5%) | 0 | 31 | 31 / 3,675 / 0 | 1.66% | 0 |
| front-046-terrace-full-morning | Expanded Split-Border | 147 | 145 | 5 | 31 | 31 | 31 | 0 (0.0%) | 0 | 1,467 | 77 / 104 / 1,390 | 9.34% | 0 |
| front-046-terrace-full-morning | Independent grids with photographed appearance | 147 | 145 | 5 | 31 | 45 | 45 | 0 (0.0%) | 0 | 1,467 | 77 / 104 / 1,390 | 9.34% | 0 |
| front-046-terrace-full-morning | Independent grids with unrestricted footprints | 147 | 145 | 5 | 31 | 45 | 45 | 0 (0.0%) | 0 | 1,467 | 77 / 104 / 1,390 | 9.34% | 0 |
| front-046-terrace-full-morning | Folded-pixel grid bank | 147 | 145 | 5 | 31 | 45 | 45 | 0 (0.0%) | 0 | 1,467 | 77 / 104 / 1,390 | 9.34% | 0 |
| front-046-terrace-full-morning | Local texture correspondences | 147 | 145 | 5 | 31 | 31 | 31 | 0 (0.0%) | 0 | 1,467 | 77 / 104 / 1,390 | 9.34% | 0 |
| front-047-portico-full-morning | Expanded Split-Border | 1,208 | 1,164 | 28 | 328 | 328 | 328 | 221 (18.3%) | 103 | 567 | 381 / 806 / 186 | 43.44% | 145 |
| front-047-portico-full-morning | Independent grids with photographed appearance | 1,208 | 1,164 | 28 | 328 | 625 | 625 | 404 (33.4%) | 390 | 404 | 403 / 784 / 1 | 50.66% | 390 |
| front-047-portico-full-morning | Independent grids with unrestricted footprints | 1,208 | 1,164 | 28 | 328 | 676 | 676 | 446 (36.9%) | 390 | 508 | 406 / 781 / 102 | 47.91% | 390 |
| front-047-portico-full-morning | Folded-pixel grid bank | 1,208 | 1,164 | 28 | 328 | 676 | 676 | 446 (36.9%) | 390 | 508 | 406 / 781 / 102 | 47.91% | 390 |
| front-047-portico-full-morning | Local texture correspondences | 1,208 | 1,164 | 28 | 328 | 393 | 393 | 221 (18.3%) | 103 | 567 | 381 / 806 / 186 | 43.44% | 145 |
| front-048-bell-tower-full-morning | Expanded Split-Border | 2,627 | 2,606 | 21 | 755 | 755 | 755 | 755 (28.7%) | 336 | 2,718 | 1,214 / 1,444 / 1,504 | 45.16% | 379 |
| front-048-bell-tower-full-morning | Independent grids with photographed appearance | 2,627 | 2,606 | 21 | 755 | 1,246 | 1,246 | 1,246 (47.4%) | 1,194 | 1,261 | 1,232 / 1,426 / 29 | 62.87% | 1,194 |
| front-048-bell-tower-full-morning | Independent grids with unrestricted footprints | 2,627 | 2,606 | 21 | 755 | 1,497 | 1,497 | 1,497 (57.0%) | 1,194 | 2,150 | 1,232 / 1,426 / 918 | 51.25% | 1,194 |
| front-048-bell-tower-full-morning | Folded-pixel grid bank | 2,627 | 2,606 | 21 | 755 | 755 | 755 | 755 (28.7%) | 336 | 2,718 | 1,214 / 1,444 / 1,504 | 45.16% | 379 |
| front-048-bell-tower-full-morning | Local texture correspondences | 2,627 | 2,606 | 21 | 755 | 1,497 | 1,497 | 1,497 (57.0%) | 1,194 | 2,150 | 1,232 / 1,426 / 918 | 51.25% | 1,194 |
| front-049-viaduct-full-morning | Expanded Split-Border | 115 | 115 | 36 | 35 | 35 | 2 | 0 (0.0%) | 0 | 1,841 | 40 / 72 / 1,801 | 4.10% | 2 |
| front-049-viaduct-full-morning | Independent grids with photographed appearance | 115 | 115 | 36 | 35 | 51 | 18 | 0 (0.0%) | 0 | 1,841 | 40 / 72 / 1,801 | 4.10% | 2 |
| front-049-viaduct-full-morning | Independent grids with unrestricted footprints | 115 | 115 | 36 | 35 | 52 | 19 | 0 (0.0%) | 0 | 1,841 | 40 / 72 / 1,801 | 4.10% | 2 |
| front-049-viaduct-full-morning | Folded-pixel grid bank | 115 | 115 | 36 | 35 | 52 | 19 | 0 (0.0%) | 0 | 1,841 | 40 / 72 / 1,801 | 4.10% | 2 |
| front-049-viaduct-full-morning | Local texture correspondences | 115 | 115 | 36 | 35 | 35 | 2 | 0 (0.0%) | 0 | 1,841 | 40 / 72 / 1,801 | 4.10% | 2 |
| front-050-observatory-full-morning | Expanded Split-Border | 833 | 797 | 90 | 168 | 168 | 168 | 63 (7.6%) | 17 | 536 | 208 / 667 / 328 | 29.48% | 8 |
| front-050-observatory-full-morning | Independent grids with photographed appearance | 833 | 797 | 90 | 168 | 310 | 310 | 205 (24.6%) | 204 | 205 | 205 / 670 / 0 | 37.96% | 204 |
| front-050-observatory-full-morning | Independent grids with unrestricted footprints | 833 | 797 | 90 | 168 | 354 | 354 | 249 (29.9%) | 204 | 297 | 206 / 669 / 91 | 35.15% | 204 |
| front-050-observatory-full-morning | Folded-pixel grid bank | 833 | 797 | 90 | 168 | 356 | 356 | 251 (30.1%) | 182 | 298 | 209 / 666 / 89 | 35.64% | 182 |
| front-050-observatory-full-morning | Local texture correspondences | 833 | 797 | 90 | 168 | 354 | 354 | 249 (29.9%) | 204 | 297 | 206 / 669 / 91 | 35.15% | 204 |
| front-051-gatehouse-full-morning | Expanded Split-Border | 3,416 | 3,335 | 8 | 504 | 504 | 504 | 505 (14.8%) | 4 | 1,918 | 819 / 2,954 / 1,099 | 28.78% | 4 |
| front-051-gatehouse-full-morning | Independent grids with photographed appearance | 3,416 | 3,335 | 8 | 504 | 1,199 | 1,199 | 617 (18.1%) | 1 | 628 | 609 / 3,164 / 19 | 27.68% | 1 |
| front-051-gatehouse-full-morning | Independent grids with unrestricted footprints | 3,416 | 3,335 | 8 | 504 | 1,446 | 1,446 | 782 (22.9%) | 1 | 1,455 | 770 / 3,003 / 685 | 29.46% | 0 |
| front-051-gatehouse-full-morning | Folded-pixel grid bank | 3,416 | 3,335 | 8 | 504 | 785 | 785 | 785 (23.0%) | 8 | 1,455 | 771 / 3,002 / 684 | 29.50% | 0 |
| front-051-gatehouse-full-morning | Local texture correspondences | 3,416 | 3,335 | 8 | 504 | 1,446 | 1,446 | 782 (22.9%) | 1 | 1,455 | 770 / 3,003 / 685 | 29.46% | 0 |
| front-052-gabled-hall-full-morning | Expanded Split-Border | 238 | 232 | 31 | 101 | 101 | 101 | 47 (19.7%) | 22 | 71 | 41 / 164 / 30 | 29.71% | 16 |
| front-052-gabled-hall-full-morning | Independent grids with photographed appearance | 238 | 232 | 31 | 101 | 98 | 98 | 43 (18.1%) | 40 | 45 | 43 / 162 / 2 | 34.40% | 40 |
| front-052-gabled-hall-full-morning | Independent grids with unrestricted footprints | 238 | 232 | 31 | 101 | 111 | 111 | 57 (23.9%) | 44 | 70 | 48 / 157 / 22 | 34.91% | 43 |
| front-052-gabled-hall-full-morning | Folded-pixel grid bank | 238 | 232 | 31 | 101 | 111 | 111 | 57 (23.9%) | 44 | 70 | 48 / 157 / 22 | 34.91% | 43 |
| front-052-gabled-hall-full-morning | Local texture correspondences | 238 | 232 | 31 | 101 | 101 | 101 | 47 (19.7%) | 22 | 71 | 41 / 164 / 30 | 29.71% | 16 |
| front-053-crane-full-morning | Expanded Split-Border | 403 | 397 | 28 | 142 | 142 | 142 | 101 (25.1%) | 59 | 203 | 158 / 269 / 45 | 50.16% | 76 |
| front-053-crane-full-morning | Independent grids with photographed appearance | 403 | 397 | 28 | 142 | 157 | 157 | 101 (25.1%) | 59 | 203 | 158 / 269 / 45 | 50.16% | 76 |
| front-053-crane-full-morning | Independent grids with unrestricted footprints | 403 | 397 | 28 | 142 | 157 | 157 | 101 (25.1%) | 59 | 203 | 158 / 269 / 45 | 50.16% | 76 |
| front-053-crane-full-morning | Folded-pixel grid bank | 403 | 397 | 28 | 142 | 157 | 157 | 101 (25.1%) | 59 | 203 | 158 / 269 / 45 | 50.16% | 76 |
| front-053-crane-full-morning | Local texture correspondences | 403 | 397 | 28 | 142 | 228 | 228 | 187 (46.4%) | 150 | 217 | 187 / 240 / 30 | 58.07% | 150 |
| front-054-water-tower-full-morning | Expanded Split-Border | 3,057 | 2,604 | 265 | 1,455 | 1,455 | 1,455 | 1,455 (47.6%) | 776 | 1,897 | 1,176 / 1,959 / 721 | 46.74% | 740 |
| front-054-water-tower-full-morning | Independent grids with photographed appearance | 3,057 | 2,604 | 265 | 1,455 | 1,455 | 1,455 | 1,455 (47.6%) | 776 | 1,897 | 1,176 / 1,959 / 721 | 46.74% | 740 |
| front-054-water-tower-full-morning | Independent grids with unrestricted footprints | 3,057 | 2,604 | 265 | 1,455 | 1,455 | 1,455 | 1,455 (47.6%) | 776 | 1,897 | 1,176 / 1,959 / 721 | 46.74% | 740 |
| front-054-water-tower-full-morning | Folded-pixel grid bank | 3,057 | 2,604 | 265 | 1,455 | 1,455 | 1,455 | 1,455 (47.6%) | 776 | 1,897 | 1,176 / 1,959 / 721 | 46.74% | 740 |
| front-054-water-tower-full-morning | Local texture correspondences | 3,057 | 2,604 | 265 | 1,455 | 1,455 | 1,455 | 1,455 (47.6%) | 776 | 1,897 | 1,176 / 1,959 / 721 | 46.74% | 740 |
| front-055-windmill-full-morning | Expanded Split-Border | 113 | 111 | 26 | 61 | 61 | 61 | 29 (25.7%) | 21 | 30 | 21 / 78 / 9 | 32.56% | 19 |
| front-055-windmill-full-morning | Independent grids with photographed appearance | 113 | 111 | 26 | 61 | 44 | 44 | 0 (0.0%) | 0 | 39 | 27 / 72 / 12 | 39.13% | 0 |
| front-055-windmill-full-morning | Independent grids with unrestricted footprints | 113 | 111 | 26 | 61 | 44 | 44 | 0 (0.0%) | 0 | 59 | 34 / 65 / 25 | 43.04% | 0 |
| front-055-windmill-full-morning | Folded-pixel grid bank | 113 | 111 | 26 | 61 | 44 | 44 | 0 (0.0%) | 0 | 59 | 34 / 65 / 25 | 43.04% | 0 |
| front-055-windmill-full-morning | Local texture correspondences | 113 | 111 | 26 | 61 | 61 | 61 | 29 (25.7%) | 21 | 30 | 21 / 78 / 9 | 32.56% | 19 |
| front-056-vault-full-morning | Expanded Split-Border | 555 | 530 | 25 | 136 | 136 | 136 | 55 (9.9%) | 22 | 155 | 115 / 679 / 40 | 24.24% | 22 |
| front-056-vault-full-morning | Independent grids with photographed appearance | 555 | 530 | 25 | 136 | 242 | 242 | 161 (29.0%) | 161 | 161 | 160 / 634 / 1 | 33.51% | 160 |
| front-056-vault-full-morning | Independent grids with unrestricted footprints | 555 | 530 | 25 | 136 | 263 | 263 | 182 (32.8%) | 161 | 201 | 166 / 628 / 35 | 33.37% | 160 |
| front-056-vault-full-morning | Folded-pixel grid bank | 555 | 530 | 25 | 136 | 263 | 263 | 182 (32.8%) | 161 | 201 | 166 / 628 / 35 | 33.37% | 160 |
| front-056-vault-full-morning | Local texture correspondences | 555 | 530 | 25 | 136 | 136 | 136 | 55 (9.9%) | 22 | 155 | 115 / 679 / 40 | 24.24% | 22 |
| front-057-arcade-full-morning | Expanded Split-Border | 5,883 | 5,347 | 0 | 10 | 10 | 10 | 10 (0.2%) | 0 | 150 | 104 / 5,995 / 46 | 3.33% | 0 |
| front-057-arcade-full-morning | Independent grids with photographed appearance | 5,883 | 5,347 | 0 | 10 | 2,121 | 2,121 | 2,111 (35.9%) | 0 | 2,111 | 2,111 / 3,988 / 0 | 51.43% | 0 |
| front-057-arcade-full-morning | Independent grids with unrestricted footprints | 5,883 | 5,347 | 0 | 10 | 2,296 | 2,296 | 2,286 (38.9%) | 0 | 2,332 | 2,275 / 3,824 / 57 | 53.97% | 0 |
| front-057-arcade-full-morning | Folded-pixel grid bank | 5,883 | 5,347 | 0 | 10 | 10 | 10 | 10 (0.2%) | 0 | 150 | 104 / 5,995 / 46 | 3.33% | 0 |
| front-057-arcade-full-morning | Local texture correspondences | 5,883 | 5,347 | 0 | 10 | 2,296 | 2,296 | 2,286 (38.9%) | 0 | 2,332 | 2,275 / 3,824 / 57 | 53.97% | 0 |
| front-058-sawtooth-full-morning | Expanded Split-Border | 163 | 161 | 38 | 91 | 91 | 66 | 0 (0.0%) | 0 | 3,516 | 61 / 88 / 3,455 | 3.33% | 0 |
| front-058-sawtooth-full-morning | Independent grids with photographed appearance | 163 | 161 | 38 | 91 | 124 | 99 | 33 (20.2%) | 29 | 35 | 35 / 114 / 0 | 38.04% | 26 |
| front-058-sawtooth-full-morning | Independent grids with unrestricted footprints | 163 | 161 | 38 | 91 | 125 | 100 | 33 (20.2%) | 29 | 35 | 35 / 114 / 0 | 38.04% | 26 |
| front-058-sawtooth-full-morning | Folded-pixel grid bank | 163 | 161 | 38 | 91 | 125 | 100 | 33 (20.2%) | 29 | 35 | 35 / 114 / 0 | 38.04% | 26 |
| front-058-sawtooth-full-morning | Local texture correspondences | 163 | 161 | 38 | 91 | 91 | 66 | 0 (0.0%) | 0 | 3,516 | 61 / 88 / 3,455 | 3.33% | 0 |
| front-059-skybridge-full-morning | Expanded Split-Border | 612 | 606 | 51 | 170 | 170 | 170 | 47 (7.7%) | 28 | 135 | 96 / 528 / 39 | 25.30% | 50 |
| front-059-skybridge-full-morning | Independent grids with photographed appearance | 612 | 606 | 51 | 170 | 203 | 203 | 109 (17.8%) | 102 | 109 | 109 / 515 / 0 | 29.74% | 102 |
| front-059-skybridge-full-morning | Independent grids with unrestricted footprints | 612 | 606 | 51 | 170 | 206 | 206 | 110 (18.0%) | 102 | 120 | 109 / 515 / 11 | 29.30% | 102 |
| front-059-skybridge-full-morning | Folded-pixel grid bank | 612 | 606 | 51 | 170 | 206 | 206 | 110 (18.0%) | 102 | 120 | 109 / 515 / 11 | 29.30% | 102 |
| front-059-skybridge-full-morning | Local texture correspondences | 612 | 606 | 51 | 170 | 261 | 261 | 110 (18.0%) | 102 | 120 | 109 / 515 / 11 | 29.30% | 102 |
| front-060-terrace-full-morning | Expanded Split-Border | 3,207 | 3,126 | 13 | 623 | 623 | 623 | 623 (19.4%) | 146 | 2,324 | 947 / 2,517 / 1,377 | 32.72% | 158 |
| front-060-terrace-full-morning | Independent grids with photographed appearance | 3,207 | 3,126 | 13 | 623 | 927 | 927 | 927 (28.9%) | 806 | 1,213 | 823 / 2,641 / 390 | 35.19% | 775 |
| front-060-terrace-full-morning | Independent grids with unrestricted footprints | 3,207 | 3,126 | 13 | 623 | 1,315 | 1,315 | 1,315 (41.0%) | 806 | 2,583 | 1,076 / 2,388 / 1,507 | 35.59% | 77 |
| front-060-terrace-full-morning | Folded-pixel grid bank | 3,207 | 3,126 | 13 | 623 | 623 | 623 | 623 (19.4%) | 146 | 2,324 | 947 / 2,517 / 1,377 | 32.72% | 158 |
| front-060-terrace-full-morning | Local texture correspondences | 3,207 | 3,126 | 13 | 623 | 1,315 | 1,315 | 1,315 (41.0%) | 806 | 2,583 | 1,076 / 2,388 / 1,507 | 35.59% | 77 |
| front-061-portico-full-morning | Expanded Split-Border | 198 | 191 | 13 | 32 | 32 | 32 | 0 (0.0%) | 0 | 1,503 | 66 / 123 / 1,437 | 7.80% | 1 |
| front-061-portico-full-morning | Independent grids with photographed appearance | 198 | 191 | 13 | 32 | 48 | 48 | 0 (0.0%) | 0 | 1,503 | 66 / 123 / 1,437 | 7.80% | 1 |
| front-061-portico-full-morning | Independent grids with unrestricted footprints | 198 | 191 | 13 | 32 | 48 | 48 | 0 (0.0%) | 0 | 1,503 | 66 / 123 / 1,437 | 7.80% | 1 |
| front-061-portico-full-morning | Folded-pixel grid bank | 198 | 191 | 13 | 32 | 48 | 48 | 0 (0.0%) | 0 | 1,503 | 66 / 123 / 1,437 | 7.80% | 1 |
| front-061-portico-full-morning | Local texture correspondences | 198 | 191 | 13 | 32 | 32 | 32 | 0 (0.0%) | 0 | 1,503 | 66 / 123 / 1,437 | 7.80% | 1 |
| front-062-bell-tower-full-morning | Expanded Split-Border | 328 | 317 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 1,957 | 130 / 199 / 1,827 | 11.37% | 2 |
| front-062-bell-tower-full-morning | Independent grids with photographed appearance | 328 | 317 | 0 | 0 | 130 | 130 | 130 (39.6%) | 39 | 140 | 130 / 199 / 10 | 55.44% | 39 |
| front-062-bell-tower-full-morning | Independent grids with unrestricted footprints | 328 | 317 | 0 | 0 | 138 | 138 | 138 (42.1%) | 39 | 197 | 130 / 199 / 67 | 49.43% | 39 |
| front-062-bell-tower-full-morning | Folded-pixel grid bank | 328 | 317 | 0 | 0 | 138 | 138 | 138 (42.1%) | 39 | 197 | 130 / 199 / 67 | 49.43% | 39 |
| front-062-bell-tower-full-morning | Local texture correspondences | 328 | 317 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 1,957 | 130 / 199 / 1,827 | 11.37% | 2 |
| front-063-viaduct-full-morning | Expanded Split-Border | 4,512 | 4,219 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 4,567 / 0 | 0.00% | 0 |
| front-063-viaduct-full-morning | Independent grids with photographed appearance | 4,512 | 4,219 | 0 | 0 | 1,537 | 1,537 | 1,537 (34.1%) | 1,400 | 1,537 | 1,537 / 3,030 / 0 | 50.36% | 1,400 |
| front-063-viaduct-full-morning | Independent grids with unrestricted footprints | 4,512 | 4,219 | 0 | 0 | 1,553 | 1,553 | 1,553 (34.4%) | 1,400 | 1,615 | 1,547 / 3,020 / 68 | 50.05% | 1,400 |
| front-063-viaduct-full-morning | Folded-pixel grid bank | 4,512 | 4,219 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 4,567 / 0 | 0.00% | 0 |
| front-063-viaduct-full-morning | Local texture correspondences | 4,512 | 4,219 | 0 | 0 | 1,553 | 1,553 | 1,553 (34.4%) | 1,400 | 1,615 | 1,547 / 3,020 / 68 | 50.05% | 1,400 |
| front-064-observatory-full-morning | Expanded Split-Border | 72 | 69 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 4,125 | 28 / 38 / 4,097 | 1.34% | 0 |
| front-064-observatory-full-morning | Independent grids with photographed appearance | 72 | 69 | 0 | 0 | 28 | 28 | 0 (0.0%) | 0 | 2,039 | 28 / 38 / 2,011 | 2.66% | 9 |
| front-064-observatory-full-morning | Independent grids with unrestricted footprints | 72 | 69 | 0 | 0 | 31 | 31 | 0 (0.0%) | 0 | 2,039 | 28 / 38 / 2,011 | 2.66% | 9 |
| front-064-observatory-full-morning | Folded-pixel grid bank | 72 | 69 | 0 | 0 | 31 | 31 | 0 (0.0%) | 0 | 2,039 | 28 / 38 / 2,011 | 2.66% | 9 |
| front-064-observatory-full-morning | Local texture correspondences | 72 | 69 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 4,125 | 28 / 38 / 4,097 | 1.34% | 0 |
| front-065-gatehouse-full-morning | Expanded Split-Border | 1,061 | 1,000 | 29 | 339 | 339 | 339 | 182 (17.2%) | 59 | 388 | 182 / 828 / 206 | 26.04% | 38 |
| front-065-gatehouse-full-morning | Independent grids with photographed appearance | 1,061 | 1,000 | 29 | 339 | 404 | 404 | 182 (17.2%) | 59 | 388 | 182 / 828 / 206 | 26.04% | 38 |
| front-065-gatehouse-full-morning | Independent grids with unrestricted footprints | 1,061 | 1,000 | 29 | 339 | 425 | 425 | 182 (17.2%) | 59 | 388 | 182 / 828 / 206 | 26.04% | 38 |
| front-065-gatehouse-full-morning | Folded-pixel grid bank | 1,061 | 1,000 | 29 | 339 | 425 | 425 | 182 (17.2%) | 59 | 388 | 182 / 828 / 206 | 26.04% | 38 |
| front-065-gatehouse-full-morning | Local texture correspondences | 1,061 | 1,000 | 29 | 339 | 535 | 535 | 290 (27.3%) | 144 | 342 | 202 / 808 / 140 | 29.88% | 144 |
| front-066-gabled-hall-full-morning | Expanded Split-Border | 3,603 | 3,458 | 2 | 272 | 272 | 272 | 162 (4.5%) | 3 | 1,133 | 427 / 3,123 / 706 | 18.24% | 9 |
| front-066-gabled-hall-full-morning | Independent grids with photographed appearance | 3,603 | 3,458 | 2 | 272 | 11 | 11 | 5 (0.1%) | 1 | 289 | 280 / 3,270 / 9 | 14.59% | 1 |
| front-066-gabled-hall-full-morning | Independent grids with unrestricted footprints | 3,603 | 3,458 | 2 | 272 | 104 | 104 | 39 (1.1%) | 1 | 629 | 380 / 3,170 / 249 | 18.19% | 1 |
| front-066-gabled-hall-full-morning | Folded-pixel grid bank | 3,603 | 3,458 | 2 | 272 | 104 | 104 | 39 (1.1%) | 1 | 629 | 380 / 3,170 / 249 | 18.19% | 1 |
| front-066-gabled-hall-full-morning | Local texture correspondences | 3,603 | 3,458 | 2 | 272 | 832 | 832 | 0 (0.0%) | 0 | 757 | 388 / 3,162 / 369 | 18.02% | 0 |
| front-067-crane-full-morning | Expanded Split-Border | 56 | 56 | 6 | 19 | 19 | 19 | 12 (21.4%) | 11 | 12 | 12 / 39 / 0 | 38.10% | 11 |
| front-067-crane-full-morning | Independent grids with photographed appearance | 56 | 56 | 6 | 19 | 41 | 41 | 24 (42.9%) | 24 | 24 | 24 / 27 / 0 | 64.00% | 24 |
| front-067-crane-full-morning | Independent grids with unrestricted footprints | 56 | 56 | 6 | 19 | 41 | 41 | 24 (42.9%) | 24 | 24 | 24 / 27 / 0 | 64.00% | 24 |
| front-067-crane-full-morning | Folded-pixel grid bank | 56 | 56 | 6 | 19 | 41 | 41 | 24 (42.9%) | 24 | 24 | 24 / 27 / 0 | 64.00% | 24 |
| front-067-crane-full-morning | Local texture correspondences | 56 | 56 | 6 | 19 | 19 | 19 | 12 (21.4%) | 11 | 12 | 12 / 39 / 0 | 38.10% | 11 |
| front-068-water-tower-full-morning | Expanded Split-Border | 585 | 580 | 0 | 74 | 74 | 74 | 74 (12.6%) | 21 | 270 | 222 / 388 / 48 | 50.45% | 36 |
| front-068-water-tower-full-morning | Independent grids with photographed appearance | 585 | 580 | 0 | 74 | 318 | 318 | 318 (54.4%) | 318 | 318 | 318 / 292 / 0 | 68.53% | 318 |
| front-068-water-tower-full-morning | Independent grids with unrestricted footprints | 585 | 580 | 0 | 74 | 325 | 325 | 325 (55.6%) | 318 | 388 | 318 / 292 / 70 | 63.73% | 318 |
| front-068-water-tower-full-morning | Folded-pixel grid bank | 585 | 580 | 0 | 74 | 325 | 325 | 325 (55.6%) | 318 | 388 | 318 / 292 / 70 | 63.73% | 318 |
| front-068-water-tower-full-morning | Local texture correspondences | 585 | 580 | 0 | 74 | 325 | 325 | 325 (55.6%) | 318 | 388 | 318 / 292 / 70 | 63.73% | 318 |
| front-069-windmill-full-morning | Expanded Split-Border | 1,762 | 1,716 | 0 | 298 | 298 | 298 | 298 (16.9%) | 28 | 1,345 | 934 / 727 / 411 | 62.14% | 56 |
| front-069-windmill-full-morning | Independent grids with photographed appearance | 1,762 | 1,716 | 0 | 298 | 298 | 298 | 298 (16.9%) | 28 | 1,345 | 934 / 727 / 411 | 62.14% | 56 |
| front-069-windmill-full-morning | Independent grids with unrestricted footprints | 1,762 | 1,716 | 0 | 298 | 298 | 298 | 298 (16.9%) | 28 | 1,345 | 934 / 727 / 411 | 62.14% | 56 |
| front-069-windmill-full-morning | Folded-pixel grid bank | 1,762 | 1,716 | 0 | 298 | 298 | 298 | 298 (16.9%) | 28 | 1,345 | 934 / 727 / 411 | 62.14% | 56 |
| front-069-windmill-full-morning | Local texture correspondences | 1,762 | 1,716 | 0 | 298 | 298 | 298 | 298 (16.9%) | 28 | 1,345 | 934 / 727 / 411 | 62.14% | 56 |
| front-070-vault-full-morning | Expanded Split-Border | 127 | 127 | 24 | 57 | 57 | 44 | 0 (0.0%) | 0 | 912 | 28 / 110 / 884 | 5.33% | 1 |
| front-070-vault-full-morning | Independent grids with photographed appearance | 127 | 127 | 24 | 57 | 57 | 44 | 0 (0.0%) | 0 | 912 | 28 / 110 / 884 | 5.33% | 1 |
| front-070-vault-full-morning | Independent grids with unrestricted footprints | 127 | 127 | 24 | 57 | 57 | 44 | 0 (0.0%) | 0 | 912 | 28 / 110 / 884 | 5.33% | 1 |
| front-070-vault-full-morning | Folded-pixel grid bank | 127 | 127 | 24 | 57 | 57 | 44 | 0 (0.0%) | 0 | 912 | 28 / 110 / 884 | 5.33% | 1 |
| front-070-vault-full-morning | Local texture correspondences | 127 | 127 | 24 | 57 | 57 | 44 | 0 (0.0%) | 0 | 912 | 28 / 110 / 884 | 5.33% | 1 |
| front-071-arcade-full-morning | Expanded Split-Border | 505 | 498 | 246 | 330 | 330 | 320 | 295 (58.4%) | 265 | 300 | 215 / 249 / 85 | 56.28% | 186 |
| front-071-arcade-full-morning | Independent grids with photographed appearance | 505 | 498 | 246 | 330 | 330 | 320 | 295 (58.4%) | 265 | 300 | 215 / 249 / 85 | 56.28% | 186 |
| front-071-arcade-full-morning | Independent grids with unrestricted footprints | 505 | 498 | 246 | 330 | 330 | 320 | 295 (58.4%) | 265 | 300 | 215 / 249 / 85 | 56.28% | 186 |
| front-071-arcade-full-morning | Folded-pixel grid bank | 505 | 498 | 246 | 330 | 330 | 320 | 295 (58.4%) | 265 | 300 | 215 / 249 / 85 | 56.28% | 186 |
| front-071-arcade-full-morning | Local texture correspondences | 505 | 498 | 246 | 330 | 330 | 320 | 295 (58.4%) | 265 | 300 | 215 / 249 / 85 | 56.28% | 186 |
| front-072-sawtooth-full-morning | Expanded Split-Border | 4,107 | 3,448 | 3 | 419 | 419 | 419 | 419 (10.2%) | 42 | 3,291 | 1,254 / 2,784 / 2,037 | 34.22% | 55 |
| front-072-sawtooth-full-morning | Independent grids with photographed appearance | 4,107 | 3,448 | 3 | 419 | 833 | 833 | 833 (20.3%) | 465 | 853 | 828 / 3,210 / 25 | 33.86% | 464 |
| front-072-sawtooth-full-morning | Independent grids with unrestricted footprints | 4,107 | 3,448 | 3 | 419 | 999 | 999 | 999 (24.3%) | 465 | 1,686 | 868 / 3,170 / 818 | 30.33% | 464 |
| front-072-sawtooth-full-morning | Folded-pixel grid bank | 4,107 | 3,448 | 3 | 419 | 419 | 419 | 419 (10.2%) | 42 | 3,291 | 1,254 / 2,784 / 2,037 | 34.22% | 55 |
| front-072-sawtooth-full-morning | Local texture correspondences | 4,107 | 3,448 | 3 | 419 | 999 | 999 | 999 (24.3%) | 465 | 1,686 | 868 / 3,170 / 818 | 30.33% | 464 |
| front-073-skybridge-full-morning | Expanded Split-Border | 102 | 102 | 25 | 38 | 38 | 38 | 0 (0.0%) | 0 | 103 | 28 / 69 / 75 | 28.00% | 0 |
| front-073-skybridge-full-morning | Independent grids with photographed appearance | 102 | 102 | 25 | 38 | 38 | 38 | 0 (0.0%) | 0 | 103 | 28 / 69 / 75 | 28.00% | 0 |
| front-073-skybridge-full-morning | Independent grids with unrestricted footprints | 102 | 102 | 25 | 38 | 38 | 38 | 0 (0.0%) | 0 | 103 | 28 / 69 / 75 | 28.00% | 0 |
| front-073-skybridge-full-morning | Folded-pixel grid bank | 102 | 102 | 25 | 38 | 38 | 38 | 0 (0.0%) | 0 | 103 | 28 / 69 / 75 | 28.00% | 0 |
| front-073-skybridge-full-morning | Local texture correspondences | 102 | 102 | 25 | 38 | 38 | 38 | 0 (0.0%) | 0 | 103 | 28 / 69 / 75 | 28.00% | 0 |
| front-074-terrace-full-morning | Expanded Split-Border | 412 | 394 | 11 | 102 | 102 | 102 | 102 (24.8%) | 27 | 321 | 139 / 302 / 182 | 36.48% | 29 |
| front-074-terrace-full-morning | Independent grids with photographed appearance | 412 | 394 | 11 | 102 | 157 | 157 | 145 (35.2%) | 129 | 154 | 145 / 296 / 9 | 48.74% | 129 |
| front-074-terrace-full-morning | Independent grids with unrestricted footprints | 412 | 394 | 11 | 102 | 176 | 176 | 155 (37.6%) | 129 | 269 | 145 / 296 / 124 | 40.85% | 129 |
| front-074-terrace-full-morning | Folded-pixel grid bank | 412 | 394 | 11 | 102 | 176 | 176 | 155 (37.6%) | 129 | 269 | 145 / 296 / 124 | 40.85% | 129 |
| front-074-terrace-full-morning | Local texture correspondences | 412 | 394 | 11 | 102 | 233 | 233 | 233 (56.6%) | 140 | 301 | 139 / 302 / 162 | 37.47% | 15 |
| front-075-portico-full-morning | Expanded Split-Border | 4,820 | 4,743 | 72 | 1,079 | 1,079 | 1,029 | 422 (8.8%) | 232 | 1,575 | 986 / 3,987 / 589 | 30.12% | 401 |
| front-075-portico-full-morning | Independent grids with photographed appearance | 4,820 | 4,743 | 72 | 1,079 | 1,994 | 1,944 | 967 (20.1%) | 878 | 967 | 967 / 4,006 / 0 | 32.56% | 878 |
| front-075-portico-full-morning | Independent grids with unrestricted footprints | 4,820 | 4,743 | 72 | 1,079 | 2,164 | 2,114 | 1,071 (22.2%) | 878 | 1,233 | 997 / 3,976 / 236 | 32.13% | 878 |
| front-075-portico-full-morning | Folded-pixel grid bank | 4,820 | 4,743 | 72 | 1,079 | 1,911 | 1,861 | 1,071 (22.2%) | 878 | 1,233 | 997 / 3,976 / 236 | 32.13% | 878 |
| front-075-portico-full-morning | Local texture correspondences | 4,820 | 4,743 | 72 | 1,079 | 2,163 | 2,113 | 1,070 (22.2%) | 888 | 1,232 | 997 / 3,976 / 235 | 32.14% | 888 |
| front-076-bell-tower-full-morning | Expanded Split-Border | 117 | 117 | 18 | 54 | 54 | 49 | 0 (0.0%) | 0 | 2,148 | 54 / 88 / 2,094 | 4.72% | 4 |
| front-076-bell-tower-full-morning | Independent grids with photographed appearance | 117 | 117 | 18 | 54 | 66 | 61 | 0 (0.0%) | 0 | 2,148 | 54 / 88 / 2,094 | 4.72% | 4 |
| front-076-bell-tower-full-morning | Independent grids with unrestricted footprints | 117 | 117 | 18 | 54 | 67 | 62 | 0 (0.0%) | 0 | 2,148 | 54 / 88 / 2,094 | 4.72% | 4 |
| front-076-bell-tower-full-morning | Folded-pixel grid bank | 117 | 117 | 18 | 54 | 67 | 62 | 0 (0.0%) | 0 | 2,148 | 54 / 88 / 2,094 | 4.72% | 4 |
| front-076-bell-tower-full-morning | Local texture correspondences | 117 | 117 | 18 | 54 | 54 | 49 | 0 (0.0%) | 0 | 2,148 | 54 / 88 / 2,094 | 4.72% | 4 |
| front-077-viaduct-full-morning | Expanded Split-Border | 520 | 512 | 47 | 135 | 135 | 60 | 60 (11.5%) | 3 | 150 | 115 / 341 / 35 | 37.95% | 3 |
| front-077-viaduct-full-morning | Independent grids with photographed appearance | 520 | 512 | 47 | 135 | 149 | 60 | 60 (11.5%) | 3 | 150 | 115 / 341 / 35 | 37.95% | 3 |
| front-077-viaduct-full-morning | Independent grids with unrestricted footprints | 520 | 512 | 47 | 135 | 167 | 60 | 60 (11.5%) | 3 | 150 | 115 / 341 / 35 | 37.95% | 3 |
| front-077-viaduct-full-morning | Folded-pixel grid bank | 520 | 512 | 47 | 135 | 167 | 60 | 60 (11.5%) | 3 | 150 | 115 / 341 / 35 | 37.95% | 3 |
| front-077-viaduct-full-morning | Local texture correspondences | 520 | 512 | 47 | 135 | 160 | 60 | 60 (11.5%) | 3 | 150 | 115 / 341 / 35 | 37.95% | 3 |
| front-078-observatory-full-morning | Expanded Split-Border | 2,746 | 2,670 | 3 | 576 | 576 | 576 | 576 (21.0%) | 222 | 2,071 | 999 / 1,960 / 1,072 | 39.72% | 374 |
| front-078-observatory-full-morning | Independent grids with photographed appearance | 2,746 | 2,670 | 3 | 576 | 1,204 | 1,204 | 1,204 (43.8%) | 1,099 | 1,270 | 1,100 / 1,859 / 170 | 52.02% | 1,063 |
| front-078-observatory-full-morning | Independent grids with unrestricted footprints | 2,746 | 2,670 | 3 | 576 | 1,459 | 1,459 | 1,459 (53.1%) | 1,099 | 2,189 | 1,125 / 1,834 / 1,064 | 43.71% | 939 |
| front-078-observatory-full-morning | Folded-pixel grid bank | 2,746 | 2,670 | 3 | 576 | 576 | 576 | 576 (21.0%) | 222 | 2,071 | 999 / 1,960 / 1,072 | 39.72% | 374 |
| front-078-observatory-full-morning | Local texture correspondences | 2,746 | 2,670 | 3 | 576 | 1,459 | 1,459 | 1,459 (53.1%) | 1,099 | 2,189 | 1,125 / 1,834 / 1,064 | 43.71% | 939 |
| front-079-gatehouse-full-morning | Expanded Split-Border | 145 | 142 | 11 | 13 | 13 | 13 | 0 (0.0%) | 0 | 1,209 | 26 / 99 / 1,183 | 3.90% | 0 |
| front-079-gatehouse-full-morning | Independent grids with photographed appearance | 145 | 142 | 11 | 13 | 35 | 35 | 0 (0.0%) | 0 | 906 | 26 / 99 / 880 | 5.04% | 0 |
| front-079-gatehouse-full-morning | Independent grids with unrestricted footprints | 145 | 142 | 11 | 13 | 35 | 35 | 0 (0.0%) | 0 | 906 | 26 / 99 / 880 | 5.04% | 0 |
| front-079-gatehouse-full-morning | Folded-pixel grid bank | 145 | 142 | 11 | 13 | 35 | 35 | 0 (0.0%) | 0 | 906 | 26 / 99 / 880 | 5.04% | 0 |
| front-079-gatehouse-full-morning | Local texture correspondences | 145 | 142 | 11 | 13 | 13 | 13 | 0 (0.0%) | 0 | 1,209 | 26 / 99 / 1,183 | 3.90% | 0 |
| front-080-gabled-hall-full-morning | Expanded Split-Border | 962 | 932 | 24 | 224 | 224 | 224 | 143 (14.9%) | 54 | 492 | 212 / 687 / 280 | 30.48% | 29 |
| front-080-gabled-hall-full-morning | Independent grids with photographed appearance | 962 | 932 | 24 | 224 | 388 | 388 | 201 (20.9%) | 179 | 203 | 184 / 715 / 19 | 33.39% | 171 |
| front-080-gabled-hall-full-morning | Independent grids with unrestricted footprints | 962 | 932 | 24 | 224 | 465 | 465 | 273 (28.4%) | 179 | 361 | 196 / 703 / 165 | 31.11% | 109 |
| front-080-gabled-hall-full-morning | Folded-pixel grid bank | 962 | 932 | 24 | 224 | 465 | 465 | 273 (28.4%) | 179 | 361 | 196 / 703 / 165 | 31.11% | 109 |
| front-080-gabled-hall-full-morning | Local texture correspondences | 962 | 932 | 24 | 224 | 490 | 490 | 298 (31.0%) | 165 | 388 | 225 / 674 / 163 | 34.97% | 153 |
| front-081-crane-full-morning | Expanded Split-Border | 1,821 | 1,756 | 30 | 499 | 499 | 499 | 348 (19.1%) | 86 | 913 | 739 / 1,344 / 174 | 49.33% | 124 |
| front-081-crane-full-morning | Independent grids with photographed appearance | 1,821 | 1,756 | 30 | 499 | 845 | 845 | 694 (38.1%) | 290 | 696 | 692 / 1,391 / 4 | 49.80% | 290 |
| front-081-crane-full-morning | Independent grids with unrestricted footprints | 1,821 | 1,756 | 30 | 499 | 967 | 967 | 816 (44.8%) | 290 | 851 | 809 / 1,274 / 42 | 55.15% | 290 |
| front-081-crane-full-morning | Folded-pixel grid bank | 1,821 | 1,756 | 30 | 499 | 967 | 967 | 816 (44.8%) | 290 | 851 | 809 / 1,274 / 42 | 55.15% | 290 |
| front-081-crane-full-morning | Local texture correspondences | 1,821 | 1,756 | 30 | 499 | 639 | 639 | 348 (19.1%) | 86 | 913 | 739 / 1,344 / 174 | 49.33% | 124 |
| front-082-water-tower-full-morning | Expanded Split-Border | 103 | 102 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 578 | 36 / 51 / 542 | 10.83% | 0 |
| front-082-water-tower-full-morning | Independent grids with photographed appearance | 103 | 102 | 0 | 0 | 41 | 41 | 0 (0.0%) | 0 | 578 | 36 / 51 / 542 | 10.83% | 0 |
| front-082-water-tower-full-morning | Independent grids with unrestricted footprints | 103 | 102 | 0 | 0 | 45 | 45 | 0 (0.0%) | 0 | 578 | 36 / 51 / 542 | 10.83% | 0 |
| front-082-water-tower-full-morning | Folded-pixel grid bank | 103 | 102 | 0 | 0 | 45 | 45 | 0 (0.0%) | 0 | 578 | 36 / 51 / 542 | 10.83% | 0 |
| front-082-water-tower-full-morning | Local texture correspondences | 103 | 102 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 578 | 36 / 51 / 542 | 10.83% | 0 |
| front-083-windmill-full-morning | Expanded Split-Border | 337 | 327 | 11 | 64 | 64 | 64 | 55 (16.3%) | 34 | 232 | 88 / 203 / 144 | 33.65% | 40 |
| front-083-windmill-full-morning | Independent grids with photographed appearance | 337 | 327 | 11 | 64 | 117 | 117 | 108 (32.0%) | 107 | 108 | 108 / 183 / 0 | 54.14% | 107 |
| front-083-windmill-full-morning | Independent grids with unrestricted footprints | 337 | 327 | 11 | 64 | 135 | 135 | 126 (37.4%) | 107 | 175 | 108 / 183 / 67 | 46.35% | 107 |
| front-083-windmill-full-morning | Folded-pixel grid bank | 337 | 327 | 11 | 64 | 134 | 134 | 125 (37.1%) | 106 | 175 | 108 / 183 / 67 | 46.35% | 106 |
| front-083-windmill-full-morning | Local texture correspondences | 337 | 327 | 11 | 64 | 135 | 135 | 126 (37.4%) | 107 | 175 | 108 / 183 / 67 | 46.35% | 107 |
| front-084-vault-full-morning | Expanded Split-Border | 2,633 | 2,486 | 142 | 793 | 793 | 793 | 793 (30.1%) | 414 | 1,374 | 766 / 2,888 / 608 | 30.47% | 405 |
| front-084-vault-full-morning | Independent grids with photographed appearance | 2,633 | 2,486 | 142 | 793 | 793 | 793 | 793 (30.1%) | 414 | 1,374 | 766 / 2,888 / 608 | 30.47% | 405 |
| front-084-vault-full-morning | Independent grids with unrestricted footprints | 2,633 | 2,486 | 142 | 793 | 793 | 793 | 793 (30.1%) | 414 | 1,374 | 766 / 2,888 / 608 | 30.47% | 405 |
| front-084-vault-full-morning | Folded-pixel grid bank | 2,633 | 2,486 | 142 | 793 | 793 | 793 | 793 (30.1%) | 414 | 1,374 | 766 / 2,888 / 608 | 30.47% | 405 |
| front-084-vault-full-morning | Local texture correspondences | 2,633 | 2,486 | 142 | 793 | 800 | 800 | 800 (30.4%) | 391 | 1,362 | 761 / 2,893 / 601 | 30.34% | 392 |
| front-085-arcade-full-morning | Expanded Split-Border | 194 | 191 | 9 | 57 | 57 | 47 | 47 (24.2%) | 20 | 57 | 51 / 131 / 6 | 42.68% | 20 |
| front-085-arcade-full-morning | Independent grids with photographed appearance | 194 | 191 | 9 | 57 | 78 | 68 | 68 (35.1%) | 66 | 68 | 68 / 114 / 0 | 54.40% | 66 |
| front-085-arcade-full-morning | Independent grids with unrestricted footprints | 194 | 191 | 9 | 57 | 78 | 68 | 68 (35.1%) | 66 | 68 | 68 / 114 / 0 | 54.40% | 66 |
| front-085-arcade-full-morning | Folded-pixel grid bank | 194 | 191 | 9 | 57 | 78 | 68 | 68 (35.1%) | 66 | 68 | 68 / 114 / 0 | 54.40% | 66 |
| front-085-arcade-full-morning | Local texture correspondences | 194 | 191 | 9 | 57 | 57 | 47 | 47 (24.2%) | 20 | 57 | 51 / 131 / 6 | 42.68% | 20 |
| front-086-sawtooth-full-morning | Expanded Split-Border | 373 | 370 | 25 | 116 | 116 | 116 | 47 (12.6%) | 21 | 165 | 112 / 234 / 53 | 43.84% | 33 |
| front-086-sawtooth-full-morning | Independent grids with photographed appearance | 373 | 370 | 25 | 116 | 273 | 273 | 134 (35.9%) | 119 | 134 | 134 / 212 / 0 | 55.83% | 119 |
| front-086-sawtooth-full-morning | Independent grids with unrestricted footprints | 373 | 370 | 25 | 116 | 277 | 277 | 134 (35.9%) | 119 | 138 | 134 / 212 / 4 | 55.37% | 119 |
| front-086-sawtooth-full-morning | Folded-pixel grid bank | 373 | 370 | 25 | 116 | 277 | 277 | 134 (35.9%) | 119 | 138 | 134 / 212 / 4 | 55.37% | 119 |
| front-086-sawtooth-full-morning | Local texture correspondences | 373 | 370 | 25 | 116 | 266 | 266 | 134 (35.9%) | 119 | 138 | 134 / 212 / 4 | 55.37% | 119 |
| front-087-skybridge-full-morning | Expanded Split-Border | 3,372 | 3,173 | 11 | 312 | 312 | 312 | 312 (9.3%) | 76 | 1,237 | 784 / 3,015 / 453 | 31.14% | 97 |
| front-087-skybridge-full-morning | Independent grids with photographed appearance | 3,372 | 3,173 | 11 | 312 | 743 | 743 | 743 (22.0%) | 700 | 743 | 743 / 3,056 / 0 | 32.72% | 700 |
| front-087-skybridge-full-morning | Independent grids with unrestricted footprints | 3,372 | 3,173 | 11 | 312 | 856 | 856 | 856 (25.4%) | 700 | 1,154 | 756 / 3,043 / 398 | 30.53% | 700 |
| front-087-skybridge-full-morning | Folded-pixel grid bank | 3,372 | 3,173 | 11 | 312 | 856 | 856 | 856 (25.4%) | 700 | 1,154 | 756 / 3,043 / 398 | 30.53% | 700 |
| front-087-skybridge-full-morning | Local texture correspondences | 3,372 | 3,173 | 11 | 312 | 851 | 851 | 851 (25.2%) | 657 | 1,153 | 756 / 3,043 / 397 | 30.53% | 657 |
| front-088-terrace-full-morning | Expanded Split-Border | 155 | 150 | 0 | 68 | 68 | 68 | 35 (22.6%) | 4 | 64 | 63 / 104 / 1 | 54.55% | 5 |
| front-088-terrace-full-morning | Independent grids with photographed appearance | 155 | 150 | 0 | 68 | 98 | 98 | 67 (43.2%) | 27 | 67 | 67 / 100 / 0 | 57.26% | 27 |
| front-088-terrace-full-morning | Independent grids with unrestricted footprints | 155 | 150 | 0 | 68 | 111 | 111 | 76 (49.0%) | 27 | 77 | 76 / 91 / 1 | 62.30% | 27 |
| front-088-terrace-full-morning | Folded-pixel grid bank | 155 | 150 | 0 | 68 | 111 | 111 | 76 (49.0%) | 27 | 77 | 76 / 91 / 1 | 62.30% | 27 |
| front-088-terrace-full-morning | Local texture correspondences | 155 | 150 | 0 | 68 | 0 | 0 | 0 (0.0%) | 0 | 441 | 72 / 95 / 369 | 23.68% | 0 |
| front-089-portico-full-morning | Expanded Split-Border | 1,022 | 992 | 57 | 376 | 376 | 376 | 235 (23.0%) | 133 | 253 | 206 / 796 / 47 | 32.83% | 130 |
| front-089-portico-full-morning | Independent grids with photographed appearance | 1,022 | 992 | 57 | 376 | 395 | 395 | 0 (0.0%) | 0 | 229 | 96 / 906 / 133 | 15.60% | 0 |
| front-089-portico-full-morning | Independent grids with unrestricted footprints | 1,022 | 992 | 57 | 376 | 444 | 444 | 238 (23.3%) | 188 | 255 | 206 / 796 / 49 | 32.78% | 187 |
| front-089-portico-full-morning | Folded-pixel grid bank | 1,022 | 992 | 57 | 376 | 444 | 444 | 238 (23.3%) | 188 | 255 | 206 / 796 / 49 | 32.78% | 187 |
| front-089-portico-full-morning | Local texture correspondences | 1,022 | 992 | 57 | 376 | 376 | 376 | 235 (23.0%) | 133 | 253 | 206 / 796 / 47 | 32.83% | 130 |
| front-090-bell-tower-full-morning | Expanded Split-Border | 3,081 | 3,020 | 11 | 223 | 223 | 223 | 223 (7.2%) | 73 | 586 | 542 / 2,655 / 44 | 28.65% | 119 |
| front-090-bell-tower-full-morning | Independent grids with photographed appearance | 3,081 | 3,020 | 11 | 223 | 1,564 | 1,564 | 1,076 (34.9%) | 627 | 1,086 | 1,069 / 2,128 / 17 | 49.92% | 627 |
| front-090-bell-tower-full-morning | Independent grids with unrestricted footprints | 3,081 | 3,020 | 11 | 223 | 1,925 | 1,925 | 1,432 (46.5%) | 627 | 1,792 | 1,298 / 1,899 / 494 | 52.03% | 499 |
| front-090-bell-tower-full-morning | Folded-pixel grid bank | 3,081 | 3,020 | 11 | 223 | 493 | 493 | 493 (16.0%) | 468 | 537 | 493 / 2,704 / 44 | 26.41% | 334 |
| front-090-bell-tower-full-morning | Local texture correspondences | 3,081 | 3,020 | 11 | 223 | 1,925 | 1,925 | 1,432 (46.5%) | 627 | 1,792 | 1,298 / 1,899 / 494 | 52.03% | 499 |
| front-091-viaduct-full-morning | Expanded Split-Border | 158 | 155 | 3 | 32 | 32 | 32 | 31 (19.6%) | 13 | 55 | 44 / 115 / 11 | 41.12% | 14 |
| front-091-viaduct-full-morning | Independent grids with photographed appearance | 158 | 155 | 3 | 32 | 86 | 86 | 80 (50.6%) | 63 | 80 | 80 / 79 / 0 | 66.95% | 63 |
| front-091-viaduct-full-morning | Independent grids with unrestricted footprints | 158 | 155 | 3 | 32 | 86 | 86 | 80 (50.6%) | 63 | 80 | 80 / 79 / 0 | 66.95% | 63 |
| front-091-viaduct-full-morning | Folded-pixel grid bank | 158 | 155 | 3 | 32 | 86 | 86 | 80 (50.6%) | 63 | 80 | 80 / 79 / 0 | 66.95% | 63 |
| front-091-viaduct-full-morning | Local texture correspondences | 158 | 155 | 3 | 32 | 32 | 32 | 31 (19.6%) | 13 | 55 | 44 / 115 / 11 | 41.12% | 14 |
| front-092-observatory-full-morning | Expanded Split-Border | 617 | 585 | 44 | 308 | 308 | 308 | 0 (0.0%) | 0 | 249 | 142 / 487 / 107 | 32.35% | 2 |
| front-092-observatory-full-morning | Independent grids with photographed appearance | 617 | 585 | 44 | 308 | 315 | 315 | 173 (28.0%) | 173 | 173 | 173 / 456 / 0 | 43.14% | 173 |
| front-092-observatory-full-morning | Independent grids with unrestricted footprints | 617 | 585 | 44 | 308 | 315 | 315 | 0 (0.0%) | 0 | 275 | 125 / 504 / 150 | 27.65% | 1 |
| front-092-observatory-full-morning | Folded-pixel grid bank | 617 | 585 | 44 | 308 | 350 | 350 | 173 (28.0%) | 173 | 173 | 173 / 456 / 0 | 43.14% | 173 |
| front-092-observatory-full-morning | Local texture correspondences | 617 | 585 | 44 | 308 | 105 | 105 | 0 (0.0%) | 0 | 338 | 168 / 461 / 170 | 34.75% | 31 |
| front-093-gatehouse-full-morning | Expanded Split-Border | 4,129 | 4,032 | 1 | 348 | 348 | 348 | 322 (7.8%) | 5 | 1,553 | 799 / 3,814 / 754 | 25.92% | 6 |
| front-093-gatehouse-full-morning | Independent grids with photographed appearance | 4,129 | 4,032 | 1 | 348 | 930 | 930 | 904 (21.9%) | 21 | 918 | 880 / 3,733 / 38 | 31.82% | 21 |
| front-093-gatehouse-full-morning | Independent grids with unrestricted footprints | 4,129 | 4,032 | 1 | 348 | 1,178 | 1,178 | 1,151 (27.9%) | 21 | 1,778 | 899 / 3,714 / 879 | 28.13% | 21 |
| front-093-gatehouse-full-morning | Folded-pixel grid bank | 4,129 | 4,032 | 1 | 348 | 349 | 349 | 322 (7.8%) | 5 | 1,553 | 799 / 3,814 / 754 | 25.92% | 6 |
| front-093-gatehouse-full-morning | Local texture correspondences | 4,129 | 4,032 | 1 | 348 | 1,859 | 1,859 | 1,151 (27.9%) | 21 | 1,778 | 899 / 3,714 / 879 | 28.13% | 21 |
| front-094-gabled-hall-full-morning | Expanded Split-Border | 80 | 75 | 0 | 26 | 26 | 26 | 0 (0.0%) | 0 | 1,937 | 26 / 38 / 1,911 | 2.60% | 5 |
| front-094-gabled-hall-full-morning | Independent grids with photographed appearance | 80 | 75 | 0 | 26 | 26 | 26 | 0 (0.0%) | 0 | 1,937 | 26 / 38 / 1,911 | 2.60% | 5 |
| front-094-gabled-hall-full-morning | Independent grids with unrestricted footprints | 80 | 75 | 0 | 26 | 26 | 26 | 0 (0.0%) | 0 | 1,937 | 26 / 38 / 1,911 | 2.60% | 5 |
| front-094-gabled-hall-full-morning | Folded-pixel grid bank | 80 | 75 | 0 | 26 | 26 | 26 | 0 (0.0%) | 0 | 1,937 | 26 / 38 / 1,911 | 2.60% | 5 |
| front-094-gabled-hall-full-morning | Local texture correspondences | 80 | 75 | 0 | 26 | 26 | 26 | 0 (0.0%) | 0 | 1,937 | 26 / 38 / 1,911 | 2.60% | 5 |
| front-095-crane-full-morning | Expanded Split-Border | 296 | 286 | 5 | 53 | 53 | 53 | 0 (0.0%) | 0 | 166 | 77 / 256 / 89 | 30.86% | 0 |
| front-095-crane-full-morning | Independent grids with photographed appearance | 296 | 286 | 5 | 53 | 171 | 171 | 0 (0.0%) | 0 | 166 | 77 / 256 / 89 | 30.86% | 0 |
| front-095-crane-full-morning | Independent grids with unrestricted footprints | 296 | 286 | 5 | 53 | 171 | 171 | 0 (0.0%) | 0 | 166 | 77 / 256 / 89 | 30.86% | 0 |
| front-095-crane-full-morning | Folded-pixel grid bank | 296 | 286 | 5 | 53 | 171 | 171 | 0 (0.0%) | 0 | 166 | 77 / 256 / 89 | 30.86% | 0 |
| front-095-crane-full-morning | Local texture correspondences | 296 | 286 | 5 | 53 | 70 | 70 | 0 (0.0%) | 0 | 166 | 77 / 256 / 89 | 30.86% | 0 |
| front-096-water-tower-full-morning | Expanded Split-Border | 1,961 | 1,918 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 1,904 / 0 | 0.00% | 0 |
| front-096-water-tower-full-morning | Independent grids with photographed appearance | 1,961 | 1,918 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 1,904 / 0 | 0.00% | 0 |
| front-096-water-tower-full-morning | Independent grids with unrestricted footprints | 1,961 | 1,918 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 1,904 / 0 | 0.00% | 0 |
| front-096-water-tower-full-morning | Folded-pixel grid bank | 1,961 | 1,918 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 1,904 / 0 | 0.00% | 0 |
| front-096-water-tower-full-morning | Local texture correspondences | 1,961 | 1,918 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 1,904 / 0 | 0.00% | 0 |
| front-097-windmill-full-morning | Expanded Split-Border | 63 | 63 | 35 | 38 | 38 | 38 | 0 (0.0%) | 0 | 43 | 28 / 30 / 15 | 55.45% | 0 |
| front-097-windmill-full-morning | Independent grids with photographed appearance | 63 | 63 | 35 | 38 | 38 | 38 | 0 (0.0%) | 0 | 83 | 32 / 26 / 51 | 45.39% | 0 |
| front-097-windmill-full-morning | Independent grids with unrestricted footprints | 63 | 63 | 35 | 38 | 38 | 38 | 0 (0.0%) | 0 | 101 | 38 / 20 / 63 | 47.80% | 0 |
| front-097-windmill-full-morning | Folded-pixel grid bank | 63 | 63 | 35 | 38 | 38 | 38 | 0 (0.0%) | 0 | 101 | 38 / 20 / 63 | 47.80% | 0 |
| front-097-windmill-full-morning | Local texture correspondences | 63 | 63 | 35 | 38 | 38 | 38 | 38 (60.3%) | 37 | 38 | 38 / 20 / 0 | 79.17% | 37 |
| front-098-vault-full-morning | Expanded Split-Border | 314 | 305 | 7 | 35 | 35 | 35 | 26 (8.3%) | 9 | 43 | 40 / 328 / 3 | 19.46% | 9 |
| front-098-vault-full-morning | Independent grids with photographed appearance | 314 | 305 | 7 | 35 | 59 | 59 | 45 (14.3%) | 39 | 45 | 45 / 323 / 0 | 21.79% | 39 |
| front-098-vault-full-morning | Independent grids with unrestricted footprints | 314 | 305 | 7 | 35 | 60 | 60 | 45 (14.3%) | 39 | 45 | 45 / 323 / 0 | 21.79% | 39 |
| front-098-vault-full-morning | Folded-pixel grid bank | 314 | 305 | 7 | 35 | 60 | 60 | 45 (14.3%) | 39 | 45 | 45 / 323 / 0 | 21.79% | 39 |
| front-098-vault-full-morning | Local texture correspondences | 314 | 305 | 7 | 35 | 35 | 35 | 26 (8.3%) | 9 | 43 | 40 / 328 / 3 | 19.46% | 9 |
| front-099-arcade-full-morning | Expanded Split-Border | 5,183 | 4,907 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-099-arcade-full-morning | Independent grids with photographed appearance | 5,183 | 4,907 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-099-arcade-full-morning | Independent grids with unrestricted footprints | 5,183 | 4,907 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-099-arcade-full-morning | Folded-pixel grid bank | 5,183 | 4,907 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-099-arcade-full-morning | Local texture correspondences | 5,183 | 4,907 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-100-sawtooth-full-morning | Expanded Split-Border | 75 | 74 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 3,279 | 25 / 44 / 3,254 | 1.49% | 0 |
| front-100-sawtooth-full-morning | Independent grids with photographed appearance | 75 | 74 | 0 | 0 | 44 | 44 | 23 (30.7%) | 13 | 23 | 23 / 46 / 0 | 50.00% | 13 |
| front-100-sawtooth-full-morning | Independent grids with unrestricted footprints | 75 | 74 | 0 | 0 | 44 | 44 | 23 (30.7%) | 13 | 23 | 23 / 46 / 0 | 50.00% | 13 |
| front-100-sawtooth-full-morning | Folded-pixel grid bank | 75 | 74 | 0 | 0 | 44 | 44 | 23 (30.7%) | 13 | 23 | 23 / 46 / 0 | 50.00% | 13 |
| front-100-sawtooth-full-morning | Local texture correspondences | 75 | 74 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 3,279 | 25 / 44 / 3,254 | 1.49% | 0 |
