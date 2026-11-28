# Fixed Front 100 morning, harmonic grids and size check

Measured 100 screenshots. Fixture SHA-256 `4b2c380a5aecbf1c38ebf9a336a94a89af7d0c0795ef3abc8dd939e00a716481`. [Measurement definitions](stage-dropoff.md)

## Pooled results

| Role | Run | Disposition | Visible | Masked | Seed | Expanded | Split eligible | Oriented wall | Visible wall faces matched | Matched face IDs | Packed blocks | Strict correct / missed / extra | Strict placement F1 | Facade placement F1 | Strict XYZ + ID F1 | Facade XYZ + ID F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Baseline | Expanded Split-Border | Current default | 135,897 | 129,237 | 2,595 | 19,119 | 19,119 | 18,806 | 13,925 (10.2%) | 4,692 | 97,621 | 27,941 / 113,631 / 69,680 | 23.36% | 24.35% | 4.54% | 4.74% |
| Challenger | Orientation-only | Retained challenger | 135,897 | 129,237 | 2,595 | 19,119 | 20,707 | 20,394 | 15,260 (11.2%) | 5,316 | 62,733 | 27,661 / 113,911 / 35,072 | 27.08% | 28.44% | 5.84% | 6.14% |
| Challenger | Full-grid ownership | Retained challenger | 135,897 | 129,237 | 2,595 | 19,119 | 20,707 | 20,394 | 15,320 (11.3%) | 5,362 | 59,928 | 27,579 / 113,993 / 32,349 | 27.37% | 28.77% | 5.97% | 6.28% |
| Experiment | Source-only size check | Experimental | 135,897 | 129,237 | 2,595 | 19,119 | 20,707 | 20,394 | 15,320 (11.3%) | 5,362 | 59,928 | 27,579 / 113,993 / 32,349 | 27.37% | 28.77% | 5.97% | 6.28% |

## Each screenshot and run

| Build and view | Run | Visible | Masked | Seed | Expanded | Split eligible | Oriented wall | Visible wall faces matched | Matched face IDs | Packed blocks | Strict correct / missed / extra | Strict placement F1 | Strict exact IDs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| front-001-arcade-full-morning | Expanded Split-Border | 252 | 249 | 5 | 4 | 4 | 4 | 0 (0.0%) | 0 | 1,190 | 109 / 161 / 1,081 | 14.93% | 0 |
| front-001-arcade-full-morning | Orientation-only | 252 | 249 | 5 | 4 | 115 | 115 | 111 (44.0%) | 93 | 111 | 111 / 159 / 0 | 58.27% | 93 |
| front-001-arcade-full-morning | Full-grid ownership | 252 | 249 | 5 | 4 | 115 | 115 | 111 (44.0%) | 93 | 111 | 111 / 159 / 0 | 58.27% | 93 |
| front-001-arcade-full-morning | Source-only size check | 252 | 249 | 5 | 4 | 115 | 115 | 111 (44.0%) | 93 | 111 | 111 / 159 / 0 | 58.27% | 93 |
| front-002-sawtooth-full-morning | Expanded Split-Border | 889 | 851 | 21 | 161 | 161 | 161 | 134 (15.1%) | 54 | 299 | 155 / 705 / 144 | 26.75% | 37 |
| front-002-sawtooth-full-morning | Orientation-only | 889 | 851 | 21 | 161 | 161 | 161 | 134 (15.1%) | 54 | 299 | 155 / 705 / 144 | 26.75% | 37 |
| front-002-sawtooth-full-morning | Full-grid ownership | 889 | 851 | 21 | 161 | 161 | 161 | 134 (15.1%) | 54 | 299 | 155 / 705 / 144 | 26.75% | 37 |
| front-002-sawtooth-full-morning | Source-only size check | 889 | 851 | 21 | 161 | 161 | 161 | 134 (15.1%) | 54 | 299 | 155 / 705 / 144 | 26.75% | 37 |
| front-003-skybridge-full-morning | Expanded Split-Border | 2,832 | 2,727 | 21 | 302 | 302 | 302 | 302 (10.7%) | 72 | 735 | 711 / 2,142 / 24 | 39.63% | 89 |
| front-003-skybridge-full-morning | Orientation-only | 2,832 | 2,727 | 21 | 302 | 302 | 302 | 302 (10.7%) | 72 | 735 | 711 / 2,142 / 24 | 39.63% | 89 |
| front-003-skybridge-full-morning | Full-grid ownership | 2,832 | 2,727 | 21 | 302 | 302 | 302 | 302 (10.7%) | 72 | 735 | 711 / 2,142 / 24 | 39.63% | 89 |
| front-003-skybridge-full-morning | Source-only size check | 2,832 | 2,727 | 21 | 302 | 302 | 302 | 302 (10.7%) | 72 | 735 | 711 / 2,142 / 24 | 39.63% | 89 |
| front-004-terrace-full-morning | Expanded Split-Border | 99 | 94 | 0 | 8 | 8 | 8 | 0 (0.0%) | 0 | 1,292 | 59 / 64 / 1,233 | 8.34% | 3 |
| front-004-terrace-full-morning | Orientation-only | 99 | 94 | 0 | 8 | 58 | 58 | 50 (50.5%) | 20 | 50 | 50 / 73 / 0 | 57.80% | 20 |
| front-004-terrace-full-morning | Full-grid ownership | 99 | 94 | 0 | 8 | 58 | 58 | 50 (50.5%) | 20 | 50 | 50 / 73 / 0 | 57.80% | 20 |
| front-004-terrace-full-morning | Source-only size check | 99 | 94 | 0 | 8 | 58 | 58 | 50 (50.5%) | 20 | 50 | 50 / 73 / 0 | 57.80% | 20 |
| front-005-portico-full-morning | Expanded Split-Border | 467 | 458 | 54 | 158 | 158 | 94 | 12 (2.6%) | 5 | 62 | 38 / 385 / 24 | 15.67% | 10 |
| front-005-portico-full-morning | Orientation-only | 467 | 458 | 54 | 158 | 158 | 94 | 12 (2.6%) | 5 | 62 | 38 / 385 / 24 | 15.67% | 10 |
| front-005-portico-full-morning | Full-grid ownership | 467 | 458 | 54 | 158 | 158 | 94 | 12 (2.6%) | 5 | 62 | 38 / 385 / 24 | 15.67% | 10 |
| front-005-portico-full-morning | Source-only size check | 467 | 458 | 54 | 158 | 158 | 94 | 12 (2.6%) | 5 | 62 | 38 / 385 / 24 | 15.67% | 10 |
| front-006-bell-tower-full-morning | Expanded Split-Border | 2,541 | 2,519 | 30 | 700 | 700 | 700 | 700 (27.5%) | 162 | 2,724 | 1,115 / 1,390 / 1,609 | 42.65% | 271 |
| front-006-bell-tower-full-morning | Orientation-only | 2,541 | 2,519 | 30 | 700 | 700 | 700 | 700 (27.5%) | 162 | 2,724 | 1,115 / 1,390 / 1,609 | 42.65% | 271 |
| front-006-bell-tower-full-morning | Full-grid ownership | 2,541 | 2,519 | 30 | 700 | 700 | 700 | 700 (27.5%) | 162 | 2,724 | 1,115 / 1,390 / 1,609 | 42.65% | 271 |
| front-006-bell-tower-full-morning | Source-only size check | 2,541 | 2,519 | 30 | 700 | 700 | 700 | 700 (27.5%) | 162 | 2,724 | 1,115 / 1,390 / 1,609 | 42.65% | 271 |
| front-007-viaduct-full-morning | Expanded Split-Border | 173 | 170 | 19 | 44 | 44 | 44 | 0 (0.0%) | 0 | 1,418 | 58 / 102 / 1,360 | 7.35% | 1 |
| front-007-viaduct-full-morning | Orientation-only | 173 | 170 | 19 | 44 | 44 | 44 | 0 (0.0%) | 0 | 1,418 | 58 / 102 / 1,360 | 7.35% | 1 |
| front-007-viaduct-full-morning | Full-grid ownership | 173 | 170 | 19 | 44 | 44 | 44 | 0 (0.0%) | 0 | 1,418 | 58 / 102 / 1,360 | 7.35% | 1 |
| front-007-viaduct-full-morning | Source-only size check | 173 | 170 | 19 | 44 | 44 | 44 | 0 (0.0%) | 0 | 1,418 | 58 / 102 / 1,360 | 7.35% | 1 |
| front-008-observatory-full-morning | Expanded Split-Border | 676 | 647 | 46 | 63 | 63 | 63 | 0 (0.0%) | 0 | 2,752 | 374 / 345 / 2,378 | 21.55% | 1 |
| front-008-observatory-full-morning | Orientation-only | 676 | 647 | 46 | 63 | 465 | 465 | 402 (59.5%) | 121 | 438 | 380 / 339 / 58 | 65.69% | 121 |
| front-008-observatory-full-morning | Full-grid ownership | 676 | 647 | 46 | 63 | 465 | 465 | 402 (59.5%) | 121 | 438 | 380 / 339 / 58 | 65.69% | 121 |
| front-008-observatory-full-morning | Source-only size check | 676 | 647 | 46 | 63 | 465 | 465 | 402 (59.5%) | 121 | 438 | 380 / 339 / 58 | 65.69% | 121 |
| front-009-gatehouse-full-morning | Expanded Split-Border | 4,392 | 4,216 | 6 | 631 | 631 | 631 | 294 (6.7%) | 56 | 1,286 | 962 / 3,897 / 324 | 31.31% | 164 |
| front-009-gatehouse-full-morning | Orientation-only | 4,392 | 4,216 | 6 | 631 | 631 | 631 | 294 (6.7%) | 56 | 1,286 | 962 / 3,897 / 324 | 31.31% | 164 |
| front-009-gatehouse-full-morning | Full-grid ownership | 4,392 | 4,216 | 6 | 631 | 631 | 631 | 294 (6.7%) | 56 | 1,286 | 962 / 3,897 / 324 | 31.31% | 164 |
| front-009-gatehouse-full-morning | Source-only size check | 4,392 | 4,216 | 6 | 631 | 631 | 631 | 294 (6.7%) | 56 | 1,286 | 962 / 3,897 / 324 | 31.31% | 164 |
| front-010-gabled-hall-full-morning | Expanded Split-Border | 159 | 157 | 12 | 57 | 57 | 52 | 28 (17.6%) | 20 | 36 | 36 / 100 / 0 | 41.86% | 22 |
| front-010-gabled-hall-full-morning | Orientation-only | 159 | 157 | 12 | 57 | 57 | 52 | 28 (17.6%) | 20 | 36 | 36 / 100 / 0 | 41.86% | 22 |
| front-010-gabled-hall-full-morning | Full-grid ownership | 159 | 157 | 12 | 57 | 57 | 52 | 28 (17.6%) | 20 | 36 | 36 / 100 / 0 | 41.86% | 22 |
| front-010-gabled-hall-full-morning | Source-only size check | 159 | 157 | 12 | 57 | 57 | 52 | 28 (17.6%) | 20 | 36 | 36 / 100 / 0 | 41.86% | 22 |
| front-011-crane-full-morning | Expanded Split-Border | 241 | 241 | 21 | 58 | 58 | 58 | 12 (5.0%) | 5 | 84 | 54 / 202 / 30 | 31.76% | 11 |
| front-011-crane-full-morning | Orientation-only | 241 | 241 | 21 | 58 | 58 | 58 | 12 (5.0%) | 5 | 84 | 54 / 202 / 30 | 31.76% | 11 |
| front-011-crane-full-morning | Full-grid ownership | 241 | 241 | 21 | 58 | 58 | 58 | 12 (5.0%) | 5 | 84 | 54 / 202 / 30 | 31.76% | 11 |
| front-011-crane-full-morning | Source-only size check | 241 | 241 | 21 | 58 | 58 | 58 | 12 (5.0%) | 5 | 84 | 54 / 202 / 30 | 31.76% | 11 |
| front-012-water-tower-full-morning | Expanded Split-Border | 2,237 | 2,109 | 234 | 617 | 617 | 617 | 1 (0.0%) | 0 | 779 | 528 / 1,663 / 251 | 35.56% | 24 |
| front-012-water-tower-full-morning | Orientation-only | 2,237 | 2,109 | 234 | 617 | 617 | 617 | 1 (0.0%) | 0 | 779 | 528 / 1,663 / 251 | 35.56% | 24 |
| front-012-water-tower-full-morning | Full-grid ownership | 2,237 | 2,109 | 234 | 617 | 617 | 617 | 1 (0.0%) | 0 | 779 | 528 / 1,663 / 251 | 35.56% | 24 |
| front-012-water-tower-full-morning | Source-only size check | 2,237 | 2,109 | 234 | 617 | 617 | 617 | 1 (0.0%) | 0 | 779 | 528 / 1,663 / 251 | 35.56% | 24 |
| front-013-windmill-full-morning | Expanded Split-Border | 92 | 92 | 14 | 54 | 54 | 54 | 46 (50.0%) | 21 | 53 | 40 / 37 / 13 | 61.54% | 21 |
| front-013-windmill-full-morning | Orientation-only | 92 | 92 | 14 | 54 | 54 | 54 | 46 (50.0%) | 21 | 53 | 40 / 37 / 13 | 61.54% | 21 |
| front-013-windmill-full-morning | Full-grid ownership | 92 | 92 | 14 | 54 | 54 | 54 | 46 (50.0%) | 21 | 53 | 40 / 37 / 13 | 61.54% | 21 |
| front-013-windmill-full-morning | Source-only size check | 92 | 92 | 14 | 54 | 54 | 54 | 46 (50.0%) | 21 | 53 | 40 / 37 / 13 | 61.54% | 21 |
| front-014-vault-full-morning | Expanded Split-Border | 200 | 192 | 6 | 22 | 22 | 22 | 0 (0.0%) | 0 | 141 | 41 / 181 / 100 | 22.59% | 1 |
| front-014-vault-full-morning | Orientation-only | 200 | 192 | 6 | 22 | 22 | 22 | 0 (0.0%) | 0 | 141 | 41 / 181 / 100 | 22.59% | 1 |
| front-014-vault-full-morning | Full-grid ownership | 200 | 192 | 6 | 22 | 22 | 22 | 0 (0.0%) | 0 | 141 | 41 / 181 / 100 | 22.59% | 1 |
| front-014-vault-full-morning | Source-only size check | 200 | 192 | 6 | 22 | 22 | 22 | 0 (0.0%) | 0 | 141 | 41 / 181 / 100 | 22.59% | 1 |
| front-015-arcade-full-morning | Expanded Split-Border | 4,443 | 4,205 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 4,470 / 0 | 0.00% | 0 |
| front-015-arcade-full-morning | Orientation-only | 4,443 | 4,205 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 4,470 / 0 | 0.00% | 0 |
| front-015-arcade-full-morning | Full-grid ownership | 4,443 | 4,205 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 4,470 / 0 | 0.00% | 0 |
| front-015-arcade-full-morning | Source-only size check | 4,443 | 4,205 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 4,470 / 0 | 0.00% | 0 |
| front-016-sawtooth-full-morning | Expanded Split-Border | 181 | 175 | 1 | 36 | 36 | 36 | 25 (13.8%) | 19 | 25 | 25 / 129 / 0 | 27.93% | 19 |
| front-016-sawtooth-full-morning | Orientation-only | 181 | 175 | 1 | 36 | 36 | 36 | 25 (13.8%) | 19 | 25 | 25 / 129 / 0 | 27.93% | 19 |
| front-016-sawtooth-full-morning | Full-grid ownership | 181 | 175 | 1 | 36 | 36 | 36 | 25 (13.8%) | 19 | 25 | 25 / 129 / 0 | 27.93% | 19 |
| front-016-sawtooth-full-morning | Source-only size check | 181 | 175 | 1 | 36 | 36 | 36 | 25 (13.8%) | 19 | 25 | 25 / 129 / 0 | 27.93% | 19 |
| front-017-skybridge-full-morning | Expanded Split-Border | 775 | 746 | 0 | 54 | 54 | 54 | 0 (0.0%) | 0 | 3,871 | 320 / 475 / 3,551 | 13.72% | 8 |
| front-017-skybridge-full-morning | Orientation-only | 775 | 746 | 0 | 54 | 202 | 202 | 54 (7.0%) | 8 | 271 | 120 / 675 / 151 | 22.51% | 55 |
| front-017-skybridge-full-morning | Full-grid ownership | 775 | 746 | 0 | 54 | 202 | 202 | 54 (7.0%) | 8 | 271 | 120 / 675 / 151 | 22.51% | 55 |
| front-017-skybridge-full-morning | Source-only size check | 775 | 746 | 0 | 54 | 202 | 202 | 54 (7.0%) | 8 | 271 | 120 / 675 / 151 | 22.51% | 55 |
| front-018-terrace-full-morning | Expanded Split-Border | 3,709 | 2,932 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 12 | 12 / 4,048 / 0 | 0.59% | 0 |
| front-018-terrace-full-morning | Orientation-only | 3,709 | 2,932 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 12 | 12 / 4,048 / 0 | 0.59% | 0 |
| front-018-terrace-full-morning | Full-grid ownership | 3,709 | 2,932 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 12 | 12 / 4,048 / 0 | 0.59% | 0 |
| front-018-terrace-full-morning | Source-only size check | 3,709 | 2,932 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 12 | 12 / 4,048 / 0 | 0.59% | 0 |
| front-019-portico-full-morning | Expanded Split-Border | 104 | 99 | 10 | 18 | 18 | 18 | 0 (0.0%) | 0 | 2,048 | 41 / 62 / 2,007 | 3.81% | 0 |
| front-019-portico-full-morning | Orientation-only | 104 | 99 | 10 | 18 | 37 | 37 | 0 (0.0%) | 0 | 699 | 41 / 62 / 658 | 10.22% | 0 |
| front-019-portico-full-morning | Full-grid ownership | 104 | 99 | 10 | 18 | 37 | 37 | 14 (13.5%) | 4 | 14 | 14 / 89 / 0 | 23.93% | 4 |
| front-019-portico-full-morning | Source-only size check | 104 | 99 | 10 | 18 | 37 | 37 | 14 (13.5%) | 4 | 14 | 14 / 89 / 0 | 23.93% | 4 |
| front-020-bell-tower-full-morning | Expanded Split-Border | 587 | 571 | 0 | 21 | 21 | 21 | 21 (3.6%) | 1 | 2,763 | 255 / 394 / 2,508 | 14.95% | 1 |
| front-020-bell-tower-full-morning | Orientation-only | 587 | 571 | 0 | 21 | 21 | 21 | 21 (3.6%) | 1 | 2,763 | 255 / 394 / 2,508 | 14.95% | 1 |
| front-020-bell-tower-full-morning | Full-grid ownership | 587 | 571 | 0 | 21 | 21 | 21 | 21 (3.6%) | 1 | 2,763 | 255 / 394 / 2,508 | 14.95% | 1 |
| front-020-bell-tower-full-morning | Source-only size check | 587 | 571 | 0 | 21 | 21 | 21 | 21 (3.6%) | 1 | 2,763 | 255 / 394 / 2,508 | 14.95% | 1 |
| front-021-viaduct-full-morning | Expanded Split-Border | 4,994 | 4,652 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-021-viaduct-full-morning | Orientation-only | 4,994 | 4,652 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-021-viaduct-full-morning | Full-grid ownership | 4,994 | 4,652 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-021-viaduct-full-morning | Source-only size check | 4,994 | 4,652 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-022-observatory-full-morning | Expanded Split-Border | 73 | 72 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 3,410 | 25 / 49 / 3,385 | 1.44% | 0 |
| front-022-observatory-full-morning | Orientation-only | 73 | 72 | 0 | 0 | 33 | 33 | 0 (0.0%) | 0 | 341 | 25 / 49 / 316 | 12.05% | 0 |
| front-022-observatory-full-morning | Full-grid ownership | 73 | 72 | 0 | 0 | 33 | 33 | 25 (34.2%) | 24 | 25 | 25 / 49 / 0 | 50.51% | 24 |
| front-022-observatory-full-morning | Source-only size check | 73 | 72 | 0 | 0 | 33 | 33 | 25 (34.2%) | 24 | 25 | 25 / 49 / 0 | 50.51% | 24 |
| front-023-gatehouse-full-morning | Expanded Split-Border | 419 | 403 | 42 | 51 | 51 | 51 | 0 (0.0%) | 0 | 2,076 | 120 / 246 / 1,956 | 9.83% | 1 |
| front-023-gatehouse-full-morning | Orientation-only | 419 | 403 | 42 | 51 | 182 | 182 | 131 (31.3%) | 96 | 156 | 120 / 246 / 36 | 45.98% | 96 |
| front-023-gatehouse-full-morning | Full-grid ownership | 419 | 403 | 42 | 51 | 182 | 182 | 131 (31.3%) | 96 | 156 | 120 / 246 / 36 | 45.98% | 96 |
| front-023-gatehouse-full-morning | Source-only size check | 419 | 403 | 42 | 51 | 182 | 182 | 131 (31.3%) | 96 | 156 | 120 / 246 / 36 | 45.98% | 96 |
| front-024-gabled-hall-full-morning | Expanded Split-Border | 3,218 | 3,121 | 4 | 253 | 253 | 253 | 253 (7.9%) | 0 | 1,847 | 1,043 / 2,188 / 804 | 41.08% | 1 |
| front-024-gabled-hall-full-morning | Orientation-only | 3,218 | 3,121 | 4 | 253 | 253 | 253 | 253 (7.9%) | 0 | 1,847 | 1,043 / 2,188 / 804 | 41.08% | 1 |
| front-024-gabled-hall-full-morning | Full-grid ownership | 3,218 | 3,121 | 4 | 253 | 253 | 253 | 253 (7.9%) | 0 | 1,847 | 1,043 / 2,188 / 804 | 41.08% | 1 |
| front-024-gabled-hall-full-morning | Source-only size check | 3,218 | 3,121 | 4 | 253 | 253 | 253 | 253 (7.9%) | 0 | 1,847 | 1,043 / 2,188 / 804 | 41.08% | 1 |
| front-025-crane-full-morning | Expanded Split-Border | 64 | 64 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 208 | 28 / 23 / 180 | 21.62% | 0 |
| front-025-crane-full-morning | Orientation-only | 64 | 64 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 208 | 28 / 23 / 180 | 21.62% | 0 |
| front-025-crane-full-morning | Full-grid ownership | 64 | 64 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 208 | 28 / 23 / 180 | 21.62% | 0 |
| front-025-crane-full-morning | Source-only size check | 64 | 64 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 208 | 28 / 23 / 180 | 21.62% | 0 |
| front-026-water-tower-full-morning | Expanded Split-Border | 542 | 510 | 33 | 179 | 179 | 162 | 145 (26.8%) | 80 | 336 | 200 / 318 / 136 | 46.84% | 106 |
| front-026-water-tower-full-morning | Orientation-only | 542 | 510 | 33 | 179 | 179 | 162 | 145 (26.8%) | 80 | 336 | 200 / 318 / 136 | 46.84% | 106 |
| front-026-water-tower-full-morning | Full-grid ownership | 542 | 510 | 33 | 179 | 179 | 162 | 145 (26.8%) | 80 | 336 | 200 / 318 / 136 | 46.84% | 106 |
| front-026-water-tower-full-morning | Source-only size check | 542 | 510 | 33 | 179 | 179 | 162 | 145 (26.8%) | 80 | 336 | 200 / 318 / 136 | 46.84% | 106 |
| front-027-windmill-full-morning | Expanded Split-Border | 2,152 | 1,975 | 0 | 484 | 484 | 484 | 484 (22.5%) | 79 | 2,007 | 1,118 / 924 / 889 | 55.22% | 77 |
| front-027-windmill-full-morning | Orientation-only | 2,152 | 1,975 | 0 | 484 | 484 | 484 | 484 (22.5%) | 79 | 2,007 | 1,118 / 924 / 889 | 55.22% | 77 |
| front-027-windmill-full-morning | Full-grid ownership | 2,152 | 1,975 | 0 | 484 | 484 | 484 | 484 (22.5%) | 79 | 2,007 | 1,118 / 924 / 889 | 55.22% | 77 |
| front-027-windmill-full-morning | Source-only size check | 2,152 | 1,975 | 0 | 484 | 484 | 484 | 484 (22.5%) | 79 | 2,007 | 1,118 / 924 / 889 | 55.22% | 77 |
| front-028-vault-full-morning | Expanded Split-Border | 142 | 140 | 3 | 12 | 12 | 12 | 0 (0.0%) | 0 | 295 | 29 / 130 / 266 | 12.78% | 0 |
| front-028-vault-full-morning | Orientation-only | 142 | 140 | 3 | 12 | 12 | 12 | 0 (0.0%) | 0 | 295 | 29 / 130 / 266 | 12.78% | 0 |
| front-028-vault-full-morning | Full-grid ownership | 142 | 140 | 3 | 12 | 12 | 12 | 0 (0.0%) | 0 | 295 | 29 / 130 / 266 | 12.78% | 0 |
| front-028-vault-full-morning | Source-only size check | 142 | 140 | 3 | 12 | 12 | 12 | 0 (0.0%) | 0 | 295 | 29 / 130 / 266 | 12.78% | 0 |
| front-029-arcade-full-morning | Expanded Split-Border | 714 | 674 | 106 | 198 | 198 | 198 | 0 (0.0%) | 0 | 376 | 96 / 553 / 280 | 18.73% | 0 |
| front-029-arcade-full-morning | Orientation-only | 714 | 674 | 106 | 198 | 198 | 198 | 0 (0.0%) | 0 | 376 | 96 / 553 / 280 | 18.73% | 0 |
| front-029-arcade-full-morning | Full-grid ownership | 714 | 674 | 106 | 198 | 198 | 198 | 0 (0.0%) | 0 | 376 | 96 / 553 / 280 | 18.73% | 0 |
| front-029-arcade-full-morning | Source-only size check | 714 | 674 | 106 | 198 | 198 | 198 | 0 (0.0%) | 0 | 376 | 96 / 553 / 280 | 18.73% | 0 |
| front-030-sawtooth-full-morning | Expanded Split-Border | 3,797 | 3,726 | 12 | 629 | 629 | 629 | 414 (10.9%) | 78 | 1,265 | 734 / 3,001 / 531 | 29.36% | 91 |
| front-030-sawtooth-full-morning | Orientation-only | 3,797 | 3,726 | 12 | 629 | 629 | 629 | 414 (10.9%) | 78 | 1,265 | 734 / 3,001 / 531 | 29.36% | 91 |
| front-030-sawtooth-full-morning | Full-grid ownership | 3,797 | 3,726 | 12 | 629 | 629 | 629 | 414 (10.9%) | 78 | 1,265 | 734 / 3,001 / 531 | 29.36% | 91 |
| front-030-sawtooth-full-morning | Source-only size check | 3,797 | 3,726 | 12 | 629 | 629 | 629 | 414 (10.9%) | 78 | 1,265 | 734 / 3,001 / 531 | 29.36% | 91 |
| front-031-skybridge-full-morning | Expanded Split-Border | 112 | 112 | 4 | 18 | 18 | 18 | 0 (0.0%) | 0 | 835 | 44 / 60 / 791 | 9.37% | 2 |
| front-031-skybridge-full-morning | Orientation-only | 112 | 112 | 4 | 18 | 18 | 18 | 0 (0.0%) | 0 | 835 | 44 / 60 / 791 | 9.37% | 2 |
| front-031-skybridge-full-morning | Full-grid ownership | 112 | 112 | 4 | 18 | 18 | 18 | 0 (0.0%) | 0 | 835 | 44 / 60 / 791 | 9.37% | 2 |
| front-031-skybridge-full-morning | Source-only size check | 112 | 112 | 4 | 18 | 18 | 18 | 0 (0.0%) | 0 | 835 | 44 / 60 / 791 | 9.37% | 2 |
| front-032-terrace-full-morning | Expanded Split-Border | 356 | 348 | 15 | 133 | 133 | 133 | 99 (27.8%) | 64 | 196 | 119 / 286 / 77 | 39.60% | 49 |
| front-032-terrace-full-morning | Orientation-only | 356 | 348 | 15 | 133 | 133 | 133 | 99 (27.8%) | 64 | 196 | 119 / 286 / 77 | 39.60% | 49 |
| front-032-terrace-full-morning | Full-grid ownership | 356 | 348 | 15 | 133 | 133 | 133 | 99 (27.8%) | 64 | 196 | 119 / 286 / 77 | 39.60% | 49 |
| front-032-terrace-full-morning | Source-only size check | 356 | 348 | 15 | 133 | 133 | 133 | 99 (27.8%) | 64 | 196 | 119 / 286 / 77 | 39.60% | 49 |
| front-033-portico-full-morning | Expanded Split-Border | 5,738 | 5,702 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 419 | 341 / 5,342 / 78 | 11.18% | 7 |
| front-033-portico-full-morning | Orientation-only | 5,738 | 5,702 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 419 | 341 / 5,342 / 78 | 11.18% | 7 |
| front-033-portico-full-morning | Full-grid ownership | 5,738 | 5,702 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 419 | 341 / 5,342 / 78 | 11.18% | 7 |
| front-033-portico-full-morning | Source-only size check | 5,738 | 5,702 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 419 | 341 / 5,342 / 78 | 11.18% | 7 |
| front-034-bell-tower-full-morning | Expanded Split-Border | 63 | 63 | 9 | 43 | 43 | 37 | 18 (28.6%) | 10 | 18 | 18 / 58 / 0 | 38.30% | 10 |
| front-034-bell-tower-full-morning | Orientation-only | 63 | 63 | 9 | 43 | 43 | 37 | 18 (28.6%) | 10 | 18 | 18 / 58 / 0 | 38.30% | 10 |
| front-034-bell-tower-full-morning | Full-grid ownership | 63 | 63 | 9 | 43 | 43 | 37 | 18 (28.6%) | 10 | 18 | 18 / 58 / 0 | 38.30% | 10 |
| front-034-bell-tower-full-morning | Source-only size check | 63 | 63 | 9 | 43 | 43 | 37 | 18 (28.6%) | 10 | 18 | 18 / 58 / 0 | 38.30% | 10 |
| front-035-viaduct-full-morning | Expanded Split-Border | 366 | 364 | 50 | 150 | 150 | 150 | 95 (26.0%) | 17 | 144 | 119 / 255 / 25 | 45.95% | 21 |
| front-035-viaduct-full-morning | Orientation-only | 366 | 364 | 50 | 150 | 150 | 150 | 95 (26.0%) | 17 | 144 | 119 / 255 / 25 | 45.95% | 21 |
| front-035-viaduct-full-morning | Full-grid ownership | 366 | 364 | 50 | 150 | 150 | 150 | 95 (26.0%) | 17 | 144 | 119 / 255 / 25 | 45.95% | 21 |
| front-035-viaduct-full-morning | Source-only size check | 366 | 364 | 50 | 150 | 150 | 150 | 95 (26.0%) | 17 | 144 | 119 / 255 / 25 | 45.95% | 21 |
| front-036-observatory-full-morning | Expanded Split-Border | 3,303 | 3,267 | 133 | 941 | 941 | 941 | 941 (28.5%) | 369 | 3,005 | 1,127 / 2,568 / 1,878 | 33.64% | 354 |
| front-036-observatory-full-morning | Orientation-only | 3,303 | 3,267 | 133 | 941 | 941 | 941 | 941 (28.5%) | 369 | 3,005 | 1,127 / 2,568 / 1,878 | 33.64% | 354 |
| front-036-observatory-full-morning | Full-grid ownership | 3,303 | 3,267 | 133 | 941 | 941 | 941 | 941 (28.5%) | 369 | 3,005 | 1,127 / 2,568 / 1,878 | 33.64% | 354 |
| front-036-observatory-full-morning | Source-only size check | 3,303 | 3,267 | 133 | 941 | 941 | 941 | 941 (28.5%) | 369 | 3,005 | 1,127 / 2,568 / 1,878 | 33.64% | 354 |
| front-037-gatehouse-full-morning | Expanded Split-Border | 148 | 145 | 4 | 32 | 32 | 32 | 0 (0.0%) | 0 | 2,160 | 43 / 85 / 2,117 | 3.76% | 10 |
| front-037-gatehouse-full-morning | Orientation-only | 148 | 145 | 4 | 32 | 55 | 55 | 0 (0.0%) | 0 | 470 | 43 / 85 / 427 | 14.38% | 5 |
| front-037-gatehouse-full-morning | Full-grid ownership | 148 | 145 | 4 | 32 | 55 | 55 | 0 (0.0%) | 0 | 34 | 22 / 106 / 12 | 27.16% | 0 |
| front-037-gatehouse-full-morning | Source-only size check | 148 | 145 | 4 | 32 | 55 | 55 | 0 (0.0%) | 0 | 34 | 22 / 106 / 12 | 27.16% | 0 |
| front-038-gabled-hall-full-morning | Expanded Split-Border | 749 | 734 | 7 | 216 | 216 | 216 | 196 (26.2%) | 45 | 516 | 203 / 497 / 313 | 33.39% | 20 |
| front-038-gabled-hall-full-morning | Orientation-only | 749 | 734 | 7 | 216 | 216 | 216 | 196 (26.2%) | 45 | 516 | 203 / 497 / 313 | 33.39% | 20 |
| front-038-gabled-hall-full-morning | Full-grid ownership | 749 | 734 | 7 | 216 | 216 | 216 | 196 (26.2%) | 45 | 516 | 203 / 497 / 313 | 33.39% | 20 |
| front-038-gabled-hall-full-morning | Source-only size check | 749 | 734 | 7 | 216 | 216 | 216 | 196 (26.2%) | 45 | 516 | 203 / 497 / 313 | 33.39% | 20 |
| front-039-crane-full-morning | Expanded Split-Border | 1,508 | 1,478 | 6 | 293 | 293 | 293 | 210 (13.9%) | 3 | 807 | 668 / 942 / 139 | 55.28% | 3 |
| front-039-crane-full-morning | Orientation-only | 1,508 | 1,478 | 6 | 293 | 293 | 293 | 210 (13.9%) | 3 | 807 | 668 / 942 / 139 | 55.28% | 3 |
| front-039-crane-full-morning | Full-grid ownership | 1,508 | 1,478 | 6 | 293 | 293 | 293 | 210 (13.9%) | 3 | 807 | 668 / 942 / 139 | 55.28% | 3 |
| front-039-crane-full-morning | Source-only size check | 1,508 | 1,478 | 6 | 293 | 293 | 293 | 210 (13.9%) | 3 | 807 | 668 / 942 / 139 | 55.28% | 3 |
| front-040-water-tower-full-morning | Expanded Split-Border | 87 | 85 | 6 | 7 | 7 | 7 | 0 (0.0%) | 0 | 229 | 51 / 35 / 178 | 32.38% | 0 |
| front-040-water-tower-full-morning | Orientation-only | 87 | 85 | 6 | 7 | 7 | 7 | 0 (0.0%) | 0 | 229 | 51 / 35 / 178 | 32.38% | 0 |
| front-040-water-tower-full-morning | Full-grid ownership | 87 | 85 | 6 | 7 | 7 | 7 | 0 (0.0%) | 0 | 229 | 51 / 35 / 178 | 32.38% | 0 |
| front-040-water-tower-full-morning | Source-only size check | 87 | 85 | 6 | 7 | 7 | 7 | 0 (0.0%) | 0 | 229 | 51 / 35 / 178 | 32.38% | 0 |
| front-041-windmill-full-morning | Expanded Split-Border | 543 | 528 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 1,231 | 223 / 254 / 1,008 | 26.11% | 7 |
| front-041-windmill-full-morning | Orientation-only | 543 | 528 | 0 | 0 | 194 | 194 | 194 (35.7%) | 98 | 329 | 178 / 299 / 151 | 44.17% | 5 |
| front-041-windmill-full-morning | Full-grid ownership | 543 | 528 | 0 | 0 | 194 | 194 | 194 (35.7%) | 98 | 329 | 178 / 299 / 151 | 44.17% | 5 |
| front-041-windmill-full-morning | Source-only size check | 543 | 528 | 0 | 0 | 194 | 194 | 194 (35.7%) | 98 | 329 | 178 / 299 / 151 | 44.17% | 5 |
| front-042-vault-full-morning | Expanded Split-Border | 2,132 | 1,852 | 9 | 136 | 136 | 136 | 81 (3.8%) | 27 | 372 | 211 / 2,785 / 161 | 12.53% | 20 |
| front-042-vault-full-morning | Orientation-only | 2,132 | 1,852 | 9 | 136 | 136 | 136 | 81 (3.8%) | 27 | 372 | 211 / 2,785 / 161 | 12.53% | 20 |
| front-042-vault-full-morning | Full-grid ownership | 2,132 | 1,852 | 9 | 136 | 136 | 136 | 81 (3.8%) | 27 | 372 | 211 / 2,785 / 161 | 12.53% | 20 |
| front-042-vault-full-morning | Source-only size check | 2,132 | 1,852 | 9 | 136 | 136 | 136 | 81 (3.8%) | 27 | 372 | 211 / 2,785 / 161 | 12.53% | 20 |
| front-043-arcade-full-morning | Expanded Split-Border | 71 | 70 | 4 | 23 | 23 | 23 | 23 (32.4%) | 17 | 27 | 23 / 45 / 4 | 48.42% | 17 |
| front-043-arcade-full-morning | Orientation-only | 71 | 70 | 4 | 23 | 23 | 23 | 23 (32.4%) | 17 | 27 | 23 / 45 / 4 | 48.42% | 17 |
| front-043-arcade-full-morning | Full-grid ownership | 71 | 70 | 4 | 23 | 23 | 23 | 23 (32.4%) | 17 | 27 | 23 / 45 / 4 | 48.42% | 17 |
| front-043-arcade-full-morning | Source-only size check | 71 | 70 | 4 | 23 | 23 | 23 | 23 (32.4%) | 17 | 27 | 23 / 45 / 4 | 48.42% | 17 |
| front-044-sawtooth-full-morning | Expanded Split-Border | 907 | 878 | 37 | 278 | 278 | 278 | 245 (27.0%) | 99 | 624 | 311 / 584 / 313 | 40.95% | 90 |
| front-044-sawtooth-full-morning | Orientation-only | 907 | 878 | 37 | 278 | 278 | 278 | 245 (27.0%) | 99 | 624 | 311 / 584 / 313 | 40.95% | 90 |
| front-044-sawtooth-full-morning | Full-grid ownership | 907 | 878 | 37 | 278 | 278 | 278 | 245 (27.0%) | 99 | 624 | 311 / 584 / 313 | 40.95% | 90 |
| front-044-sawtooth-full-morning | Source-only size check | 907 | 878 | 37 | 278 | 278 | 278 | 245 (27.0%) | 99 | 624 | 311 / 584 / 313 | 40.95% | 90 |
| front-045-skybridge-full-morning | Expanded Split-Border | 3,366 | 3,290 | 21 | 16 | 16 | 16 | 16 (0.5%) | 0 | 31 | 31 / 3,675 / 0 | 1.66% | 0 |
| front-045-skybridge-full-morning | Orientation-only | 3,366 | 3,290 | 21 | 16 | 16 | 16 | 16 (0.5%) | 0 | 31 | 31 / 3,675 / 0 | 1.66% | 0 |
| front-045-skybridge-full-morning | Full-grid ownership | 3,366 | 3,290 | 21 | 16 | 16 | 16 | 16 (0.5%) | 0 | 31 | 31 / 3,675 / 0 | 1.66% | 0 |
| front-045-skybridge-full-morning | Source-only size check | 3,366 | 3,290 | 21 | 16 | 16 | 16 | 16 (0.5%) | 0 | 31 | 31 / 3,675 / 0 | 1.66% | 0 |
| front-046-terrace-full-morning | Expanded Split-Border | 147 | 145 | 5 | 31 | 31 | 31 | 0 (0.0%) | 0 | 1,467 | 77 / 104 / 1,390 | 9.34% | 0 |
| front-046-terrace-full-morning | Orientation-only | 147 | 145 | 5 | 31 | 32 | 32 | 0 (0.0%) | 0 | 68 | 40 / 141 / 28 | 32.13% | 0 |
| front-046-terrace-full-morning | Full-grid ownership | 147 | 145 | 5 | 31 | 32 | 32 | 0 (0.0%) | 0 | 68 | 40 / 141 / 28 | 32.13% | 0 |
| front-046-terrace-full-morning | Source-only size check | 147 | 145 | 5 | 31 | 32 | 32 | 0 (0.0%) | 0 | 68 | 40 / 141 / 28 | 32.13% | 0 |
| front-047-portico-full-morning | Expanded Split-Border | 1,208 | 1,164 | 28 | 328 | 328 | 328 | 221 (18.3%) | 103 | 567 | 381 / 806 / 186 | 43.44% | 145 |
| front-047-portico-full-morning | Orientation-only | 1,208 | 1,164 | 28 | 328 | 328 | 328 | 221 (18.3%) | 103 | 567 | 381 / 806 / 186 | 43.44% | 145 |
| front-047-portico-full-morning | Full-grid ownership | 1,208 | 1,164 | 28 | 328 | 328 | 328 | 221 (18.3%) | 103 | 567 | 381 / 806 / 186 | 43.44% | 145 |
| front-047-portico-full-morning | Source-only size check | 1,208 | 1,164 | 28 | 328 | 328 | 328 | 221 (18.3%) | 103 | 567 | 381 / 806 / 186 | 43.44% | 145 |
| front-048-bell-tower-full-morning | Expanded Split-Border | 2,627 | 2,606 | 21 | 755 | 755 | 755 | 755 (28.7%) | 336 | 2,718 | 1,214 / 1,444 / 1,504 | 45.16% | 379 |
| front-048-bell-tower-full-morning | Orientation-only | 2,627 | 2,606 | 21 | 755 | 755 | 755 | 755 (28.7%) | 336 | 2,718 | 1,214 / 1,444 / 1,504 | 45.16% | 379 |
| front-048-bell-tower-full-morning | Full-grid ownership | 2,627 | 2,606 | 21 | 755 | 755 | 755 | 755 (28.7%) | 336 | 2,718 | 1,214 / 1,444 / 1,504 | 45.16% | 379 |
| front-048-bell-tower-full-morning | Source-only size check | 2,627 | 2,606 | 21 | 755 | 755 | 755 | 755 (28.7%) | 336 | 2,718 | 1,214 / 1,444 / 1,504 | 45.16% | 379 |
| front-049-viaduct-full-morning | Expanded Split-Border | 115 | 115 | 36 | 35 | 35 | 2 | 0 (0.0%) | 0 | 1,841 | 40 / 72 / 1,801 | 4.10% | 2 |
| front-049-viaduct-full-morning | Orientation-only | 115 | 115 | 36 | 35 | 35 | 2 | 0 (0.0%) | 0 | 1,841 | 40 / 72 / 1,801 | 4.10% | 2 |
| front-049-viaduct-full-morning | Full-grid ownership | 115 | 115 | 36 | 35 | 35 | 2 | 0 (0.0%) | 0 | 1,841 | 40 / 72 / 1,801 | 4.10% | 2 |
| front-049-viaduct-full-morning | Source-only size check | 115 | 115 | 36 | 35 | 35 | 2 | 0 (0.0%) | 0 | 1,841 | 40 / 72 / 1,801 | 4.10% | 2 |
| front-050-observatory-full-morning | Expanded Split-Border | 833 | 797 | 90 | 168 | 168 | 168 | 63 (7.6%) | 17 | 536 | 208 / 667 / 328 | 29.48% | 8 |
| front-050-observatory-full-morning | Orientation-only | 833 | 797 | 90 | 168 | 168 | 168 | 63 (7.6%) | 17 | 536 | 208 / 667 / 328 | 29.48% | 8 |
| front-050-observatory-full-morning | Full-grid ownership | 833 | 797 | 90 | 168 | 168 | 168 | 63 (7.6%) | 17 | 536 | 208 / 667 / 328 | 29.48% | 8 |
| front-050-observatory-full-morning | Source-only size check | 833 | 797 | 90 | 168 | 168 | 168 | 63 (7.6%) | 17 | 536 | 208 / 667 / 328 | 29.48% | 8 |
| front-051-gatehouse-full-morning | Expanded Split-Border | 3,416 | 3,335 | 8 | 504 | 504 | 504 | 505 (14.8%) | 4 | 1,918 | 819 / 2,954 / 1,099 | 28.78% | 4 |
| front-051-gatehouse-full-morning | Orientation-only | 3,416 | 3,335 | 8 | 504 | 504 | 504 | 505 (14.8%) | 4 | 1,918 | 819 / 2,954 / 1,099 | 28.78% | 4 |
| front-051-gatehouse-full-morning | Full-grid ownership | 3,416 | 3,335 | 8 | 504 | 504 | 504 | 505 (14.8%) | 4 | 1,918 | 819 / 2,954 / 1,099 | 28.78% | 4 |
| front-051-gatehouse-full-morning | Source-only size check | 3,416 | 3,335 | 8 | 504 | 504 | 504 | 505 (14.8%) | 4 | 1,918 | 819 / 2,954 / 1,099 | 28.78% | 4 |
| front-052-gabled-hall-full-morning | Expanded Split-Border | 238 | 232 | 31 | 101 | 101 | 101 | 47 (19.7%) | 22 | 71 | 41 / 164 / 30 | 29.71% | 16 |
| front-052-gabled-hall-full-morning | Orientation-only | 238 | 232 | 31 | 101 | 101 | 101 | 47 (19.7%) | 22 | 71 | 41 / 164 / 30 | 29.71% | 16 |
| front-052-gabled-hall-full-morning | Full-grid ownership | 238 | 232 | 31 | 101 | 101 | 101 | 47 (19.7%) | 22 | 71 | 41 / 164 / 30 | 29.71% | 16 |
| front-052-gabled-hall-full-morning | Source-only size check | 238 | 232 | 31 | 101 | 101 | 101 | 47 (19.7%) | 22 | 71 | 41 / 164 / 30 | 29.71% | 16 |
| front-053-crane-full-morning | Expanded Split-Border | 403 | 397 | 28 | 142 | 142 | 142 | 101 (25.1%) | 59 | 203 | 158 / 269 / 45 | 50.16% | 76 |
| front-053-crane-full-morning | Orientation-only | 403 | 397 | 28 | 142 | 142 | 142 | 101 (25.1%) | 59 | 203 | 158 / 269 / 45 | 50.16% | 76 |
| front-053-crane-full-morning | Full-grid ownership | 403 | 397 | 28 | 142 | 142 | 142 | 101 (25.1%) | 59 | 203 | 158 / 269 / 45 | 50.16% | 76 |
| front-053-crane-full-morning | Source-only size check | 403 | 397 | 28 | 142 | 142 | 142 | 101 (25.1%) | 59 | 203 | 158 / 269 / 45 | 50.16% | 76 |
| front-054-water-tower-full-morning | Expanded Split-Border | 3,057 | 2,604 | 265 | 1,455 | 1,455 | 1,455 | 1,455 (47.6%) | 776 | 1,897 | 1,176 / 1,959 / 721 | 46.74% | 740 |
| front-054-water-tower-full-morning | Orientation-only | 3,057 | 2,604 | 265 | 1,455 | 1,455 | 1,455 | 1,455 (47.6%) | 776 | 1,897 | 1,176 / 1,959 / 721 | 46.74% | 740 |
| front-054-water-tower-full-morning | Full-grid ownership | 3,057 | 2,604 | 265 | 1,455 | 1,455 | 1,455 | 1,455 (47.6%) | 776 | 1,897 | 1,176 / 1,959 / 721 | 46.74% | 740 |
| front-054-water-tower-full-morning | Source-only size check | 3,057 | 2,604 | 265 | 1,455 | 1,455 | 1,455 | 1,455 (47.6%) | 776 | 1,897 | 1,176 / 1,959 / 721 | 46.74% | 740 |
| front-055-windmill-full-morning | Expanded Split-Border | 113 | 111 | 26 | 61 | 61 | 61 | 29 (25.7%) | 21 | 30 | 21 / 78 / 9 | 32.56% | 19 |
| front-055-windmill-full-morning | Orientation-only | 113 | 111 | 26 | 61 | 61 | 61 | 29 (25.7%) | 21 | 30 | 21 / 78 / 9 | 32.56% | 19 |
| front-055-windmill-full-morning | Full-grid ownership | 113 | 111 | 26 | 61 | 61 | 61 | 29 (25.7%) | 21 | 30 | 21 / 78 / 9 | 32.56% | 19 |
| front-055-windmill-full-morning | Source-only size check | 113 | 111 | 26 | 61 | 61 | 61 | 29 (25.7%) | 21 | 30 | 21 / 78 / 9 | 32.56% | 19 |
| front-056-vault-full-morning | Expanded Split-Border | 555 | 530 | 25 | 136 | 136 | 136 | 55 (9.9%) | 22 | 155 | 115 / 679 / 40 | 24.24% | 22 |
| front-056-vault-full-morning | Orientation-only | 555 | 530 | 25 | 136 | 136 | 136 | 55 (9.9%) | 22 | 155 | 115 / 679 / 40 | 24.24% | 22 |
| front-056-vault-full-morning | Full-grid ownership | 555 | 530 | 25 | 136 | 136 | 136 | 55 (9.9%) | 22 | 155 | 115 / 679 / 40 | 24.24% | 22 |
| front-056-vault-full-morning | Source-only size check | 555 | 530 | 25 | 136 | 136 | 136 | 55 (9.9%) | 22 | 155 | 115 / 679 / 40 | 24.24% | 22 |
| front-057-arcade-full-morning | Expanded Split-Border | 5,883 | 5,347 | 0 | 10 | 10 | 10 | 10 (0.2%) | 0 | 150 | 104 / 5,995 / 46 | 3.33% | 0 |
| front-057-arcade-full-morning | Orientation-only | 5,883 | 5,347 | 0 | 10 | 10 | 10 | 10 (0.2%) | 0 | 150 | 104 / 5,995 / 46 | 3.33% | 0 |
| front-057-arcade-full-morning | Full-grid ownership | 5,883 | 5,347 | 0 | 10 | 10 | 10 | 10 (0.2%) | 0 | 150 | 104 / 5,995 / 46 | 3.33% | 0 |
| front-057-arcade-full-morning | Source-only size check | 5,883 | 5,347 | 0 | 10 | 10 | 10 | 10 (0.2%) | 0 | 150 | 104 / 5,995 / 46 | 3.33% | 0 |
| front-058-sawtooth-full-morning | Expanded Split-Border | 163 | 161 | 38 | 91 | 91 | 66 | 0 (0.0%) | 0 | 3,516 | 61 / 88 / 3,455 | 3.33% | 0 |
| front-058-sawtooth-full-morning | Orientation-only | 163 | 161 | 38 | 91 | 123 | 98 | 33 (20.2%) | 29 | 35 | 35 / 114 / 0 | 38.04% | 26 |
| front-058-sawtooth-full-morning | Full-grid ownership | 163 | 161 | 38 | 91 | 123 | 98 | 32 (19.6%) | 30 | 32 | 31 / 118 / 1 | 34.25% | 30 |
| front-058-sawtooth-full-morning | Source-only size check | 163 | 161 | 38 | 91 | 123 | 98 | 32 (19.6%) | 30 | 32 | 31 / 118 / 1 | 34.25% | 30 |
| front-059-skybridge-full-morning | Expanded Split-Border | 612 | 606 | 51 | 170 | 170 | 170 | 47 (7.7%) | 28 | 135 | 96 / 528 / 39 | 25.30% | 50 |
| front-059-skybridge-full-morning | Orientation-only | 612 | 606 | 51 | 170 | 170 | 170 | 47 (7.7%) | 28 | 135 | 96 / 528 / 39 | 25.30% | 50 |
| front-059-skybridge-full-morning | Full-grid ownership | 612 | 606 | 51 | 170 | 170 | 170 | 47 (7.7%) | 28 | 135 | 96 / 528 / 39 | 25.30% | 50 |
| front-059-skybridge-full-morning | Source-only size check | 612 | 606 | 51 | 170 | 170 | 170 | 47 (7.7%) | 28 | 135 | 96 / 528 / 39 | 25.30% | 50 |
| front-060-terrace-full-morning | Expanded Split-Border | 3,207 | 3,126 | 13 | 623 | 623 | 623 | 623 (19.4%) | 146 | 2,324 | 947 / 2,517 / 1,377 | 32.72% | 158 |
| front-060-terrace-full-morning | Orientation-only | 3,207 | 3,126 | 13 | 623 | 623 | 623 | 623 (19.4%) | 146 | 2,324 | 947 / 2,517 / 1,377 | 32.72% | 158 |
| front-060-terrace-full-morning | Full-grid ownership | 3,207 | 3,126 | 13 | 623 | 623 | 623 | 623 (19.4%) | 146 | 2,324 | 947 / 2,517 / 1,377 | 32.72% | 158 |
| front-060-terrace-full-morning | Source-only size check | 3,207 | 3,126 | 13 | 623 | 623 | 623 | 623 (19.4%) | 146 | 2,324 | 947 / 2,517 / 1,377 | 32.72% | 158 |
| front-061-portico-full-morning | Expanded Split-Border | 198 | 191 | 13 | 32 | 32 | 32 | 0 (0.0%) | 0 | 1,503 | 66 / 123 / 1,437 | 7.80% | 1 |
| front-061-portico-full-morning | Orientation-only | 198 | 191 | 13 | 32 | 57 | 57 | 0 (0.0%) | 0 | 1,503 | 66 / 123 / 1,437 | 7.80% | 1 |
| front-061-portico-full-morning | Full-grid ownership | 198 | 191 | 13 | 32 | 57 | 57 | 0 (0.0%) | 0 | 1,503 | 66 / 123 / 1,437 | 7.80% | 1 |
| front-061-portico-full-morning | Source-only size check | 198 | 191 | 13 | 32 | 57 | 57 | 0 (0.0%) | 0 | 1,503 | 66 / 123 / 1,437 | 7.80% | 1 |
| front-062-bell-tower-full-morning | Expanded Split-Border | 328 | 317 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 1,957 | 130 / 199 / 1,827 | 11.37% | 2 |
| front-062-bell-tower-full-morning | Orientation-only | 328 | 317 | 0 | 0 | 138 | 138 | 138 (42.1%) | 39 | 198 | 130 / 199 / 68 | 49.34% | 39 |
| front-062-bell-tower-full-morning | Full-grid ownership | 328 | 317 | 0 | 0 | 138 | 138 | 138 (42.1%) | 39 | 198 | 130 / 199 / 68 | 49.34% | 39 |
| front-062-bell-tower-full-morning | Source-only size check | 328 | 317 | 0 | 0 | 138 | 138 | 138 (42.1%) | 39 | 198 | 130 / 199 / 68 | 49.34% | 39 |
| front-063-viaduct-full-morning | Expanded Split-Border | 4,512 | 4,219 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 4,567 / 0 | 0.00% | 0 |
| front-063-viaduct-full-morning | Orientation-only | 4,512 | 4,219 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 4,567 / 0 | 0.00% | 0 |
| front-063-viaduct-full-morning | Full-grid ownership | 4,512 | 4,219 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 4,567 / 0 | 0.00% | 0 |
| front-063-viaduct-full-morning | Source-only size check | 4,512 | 4,219 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 4,567 / 0 | 0.00% | 0 |
| front-064-observatory-full-morning | Expanded Split-Border | 72 | 69 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 4,125 | 28 / 38 / 4,097 | 1.34% | 0 |
| front-064-observatory-full-morning | Orientation-only | 72 | 69 | 0 | 0 | 41 | 41 | 31 (43.1%) | 23 | 32 | 28 / 38 / 4 | 57.14% | 23 |
| front-064-observatory-full-morning | Full-grid ownership | 72 | 69 | 0 | 0 | 41 | 41 | 31 (43.1%) | 23 | 32 | 28 / 38 / 4 | 57.14% | 23 |
| front-064-observatory-full-morning | Source-only size check | 72 | 69 | 0 | 0 | 41 | 41 | 31 (43.1%) | 23 | 32 | 28 / 38 / 4 | 57.14% | 23 |
| front-065-gatehouse-full-morning | Expanded Split-Border | 1,061 | 1,000 | 29 | 339 | 339 | 339 | 182 (17.2%) | 59 | 388 | 182 / 828 / 206 | 26.04% | 38 |
| front-065-gatehouse-full-morning | Orientation-only | 1,061 | 1,000 | 29 | 339 | 339 | 339 | 182 (17.2%) | 59 | 388 | 182 / 828 / 206 | 26.04% | 38 |
| front-065-gatehouse-full-morning | Full-grid ownership | 1,061 | 1,000 | 29 | 339 | 339 | 339 | 182 (17.2%) | 59 | 388 | 182 / 828 / 206 | 26.04% | 38 |
| front-065-gatehouse-full-morning | Source-only size check | 1,061 | 1,000 | 29 | 339 | 339 | 339 | 182 (17.2%) | 59 | 388 | 182 / 828 / 206 | 26.04% | 38 |
| front-066-gabled-hall-full-morning | Expanded Split-Border | 3,603 | 3,458 | 2 | 272 | 272 | 272 | 162 (4.5%) | 3 | 1,133 | 427 / 3,123 / 706 | 18.24% | 9 |
| front-066-gabled-hall-full-morning | Orientation-only | 3,603 | 3,458 | 2 | 272 | 272 | 272 | 162 (4.5%) | 3 | 1,133 | 427 / 3,123 / 706 | 18.24% | 9 |
| front-066-gabled-hall-full-morning | Full-grid ownership | 3,603 | 3,458 | 2 | 272 | 272 | 272 | 162 (4.5%) | 3 | 1,133 | 427 / 3,123 / 706 | 18.24% | 9 |
| front-066-gabled-hall-full-morning | Source-only size check | 3,603 | 3,458 | 2 | 272 | 272 | 272 | 162 (4.5%) | 3 | 1,133 | 427 / 3,123 / 706 | 18.24% | 9 |
| front-067-crane-full-morning | Expanded Split-Border | 56 | 56 | 6 | 19 | 19 | 19 | 12 (21.4%) | 11 | 12 | 12 / 39 / 0 | 38.10% | 11 |
| front-067-crane-full-morning | Orientation-only | 56 | 56 | 6 | 19 | 19 | 19 | 12 (21.4%) | 11 | 12 | 12 / 39 / 0 | 38.10% | 11 |
| front-067-crane-full-morning | Full-grid ownership | 56 | 56 | 6 | 19 | 19 | 19 | 12 (21.4%) | 11 | 12 | 12 / 39 / 0 | 38.10% | 11 |
| front-067-crane-full-morning | Source-only size check | 56 | 56 | 6 | 19 | 19 | 19 | 12 (21.4%) | 11 | 12 | 12 / 39 / 0 | 38.10% | 11 |
| front-068-water-tower-full-morning | Expanded Split-Border | 585 | 580 | 0 | 74 | 74 | 74 | 74 (12.6%) | 21 | 270 | 222 / 388 / 48 | 50.45% | 36 |
| front-068-water-tower-full-morning | Orientation-only | 585 | 580 | 0 | 74 | 74 | 74 | 74 (12.6%) | 21 | 270 | 222 / 388 / 48 | 50.45% | 36 |
| front-068-water-tower-full-morning | Full-grid ownership | 585 | 580 | 0 | 74 | 74 | 74 | 74 (12.6%) | 21 | 270 | 222 / 388 / 48 | 50.45% | 36 |
| front-068-water-tower-full-morning | Source-only size check | 585 | 580 | 0 | 74 | 74 | 74 | 74 (12.6%) | 21 | 270 | 222 / 388 / 48 | 50.45% | 36 |
| front-069-windmill-full-morning | Expanded Split-Border | 1,762 | 1,716 | 0 | 298 | 298 | 298 | 298 (16.9%) | 28 | 1,345 | 934 / 727 / 411 | 62.14% | 56 |
| front-069-windmill-full-morning | Orientation-only | 1,762 | 1,716 | 0 | 298 | 298 | 298 | 298 (16.9%) | 28 | 1,345 | 934 / 727 / 411 | 62.14% | 56 |
| front-069-windmill-full-morning | Full-grid ownership | 1,762 | 1,716 | 0 | 298 | 298 | 298 | 298 (16.9%) | 28 | 1,345 | 934 / 727 / 411 | 62.14% | 56 |
| front-069-windmill-full-morning | Source-only size check | 1,762 | 1,716 | 0 | 298 | 298 | 298 | 298 (16.9%) | 28 | 1,345 | 934 / 727 / 411 | 62.14% | 56 |
| front-070-vault-full-morning | Expanded Split-Border | 127 | 127 | 24 | 57 | 57 | 44 | 0 (0.0%) | 0 | 912 | 28 / 110 / 884 | 5.33% | 1 |
| front-070-vault-full-morning | Orientation-only | 127 | 127 | 24 | 57 | 57 | 44 | 0 (0.0%) | 0 | 912 | 28 / 110 / 884 | 5.33% | 1 |
| front-070-vault-full-morning | Full-grid ownership | 127 | 127 | 24 | 57 | 57 | 44 | 0 (0.0%) | 0 | 912 | 28 / 110 / 884 | 5.33% | 1 |
| front-070-vault-full-morning | Source-only size check | 127 | 127 | 24 | 57 | 57 | 44 | 0 (0.0%) | 0 | 912 | 28 / 110 / 884 | 5.33% | 1 |
| front-071-arcade-full-morning | Expanded Split-Border | 505 | 498 | 246 | 330 | 330 | 320 | 295 (58.4%) | 265 | 300 | 215 / 249 / 85 | 56.28% | 186 |
| front-071-arcade-full-morning | Orientation-only | 505 | 498 | 246 | 330 | 330 | 320 | 295 (58.4%) | 265 | 300 | 215 / 249 / 85 | 56.28% | 186 |
| front-071-arcade-full-morning | Full-grid ownership | 505 | 498 | 246 | 330 | 330 | 320 | 295 (58.4%) | 265 | 300 | 215 / 249 / 85 | 56.28% | 186 |
| front-071-arcade-full-morning | Source-only size check | 505 | 498 | 246 | 330 | 330 | 320 | 295 (58.4%) | 265 | 300 | 215 / 249 / 85 | 56.28% | 186 |
| front-072-sawtooth-full-morning | Expanded Split-Border | 4,107 | 3,448 | 3 | 419 | 419 | 419 | 419 (10.2%) | 42 | 3,291 | 1,254 / 2,784 / 2,037 | 34.22% | 55 |
| front-072-sawtooth-full-morning | Orientation-only | 4,107 | 3,448 | 3 | 419 | 419 | 419 | 419 (10.2%) | 42 | 3,291 | 1,254 / 2,784 / 2,037 | 34.22% | 55 |
| front-072-sawtooth-full-morning | Full-grid ownership | 4,107 | 3,448 | 3 | 419 | 419 | 419 | 419 (10.2%) | 42 | 3,291 | 1,254 / 2,784 / 2,037 | 34.22% | 55 |
| front-072-sawtooth-full-morning | Source-only size check | 4,107 | 3,448 | 3 | 419 | 419 | 419 | 419 (10.2%) | 42 | 3,291 | 1,254 / 2,784 / 2,037 | 34.22% | 55 |
| front-073-skybridge-full-morning | Expanded Split-Border | 102 | 102 | 25 | 38 | 38 | 38 | 0 (0.0%) | 0 | 103 | 28 / 69 / 75 | 28.00% | 0 |
| front-073-skybridge-full-morning | Orientation-only | 102 | 102 | 25 | 38 | 38 | 38 | 0 (0.0%) | 0 | 103 | 28 / 69 / 75 | 28.00% | 0 |
| front-073-skybridge-full-morning | Full-grid ownership | 102 | 102 | 25 | 38 | 38 | 38 | 0 (0.0%) | 0 | 103 | 28 / 69 / 75 | 28.00% | 0 |
| front-073-skybridge-full-morning | Source-only size check | 102 | 102 | 25 | 38 | 38 | 38 | 0 (0.0%) | 0 | 103 | 28 / 69 / 75 | 28.00% | 0 |
| front-074-terrace-full-morning | Expanded Split-Border | 412 | 394 | 11 | 102 | 102 | 102 | 102 (24.8%) | 27 | 321 | 139 / 302 / 182 | 36.48% | 29 |
| front-074-terrace-full-morning | Orientation-only | 412 | 394 | 11 | 102 | 102 | 102 | 102 (24.8%) | 27 | 321 | 139 / 302 / 182 | 36.48% | 29 |
| front-074-terrace-full-morning | Full-grid ownership | 412 | 394 | 11 | 102 | 102 | 102 | 102 (24.8%) | 27 | 321 | 139 / 302 / 182 | 36.48% | 29 |
| front-074-terrace-full-morning | Source-only size check | 412 | 394 | 11 | 102 | 102 | 102 | 102 (24.8%) | 27 | 321 | 139 / 302 / 182 | 36.48% | 29 |
| front-075-portico-full-morning | Expanded Split-Border | 4,820 | 4,743 | 72 | 1,079 | 1,079 | 1,029 | 422 (8.8%) | 232 | 1,575 | 986 / 3,987 / 589 | 30.12% | 401 |
| front-075-portico-full-morning | Orientation-only | 4,820 | 4,743 | 72 | 1,079 | 1,079 | 1,029 | 422 (8.8%) | 232 | 1,575 | 986 / 3,987 / 589 | 30.12% | 401 |
| front-075-portico-full-morning | Full-grid ownership | 4,820 | 4,743 | 72 | 1,079 | 1,079 | 1,029 | 422 (8.8%) | 232 | 1,575 | 986 / 3,987 / 589 | 30.12% | 401 |
| front-075-portico-full-morning | Source-only size check | 4,820 | 4,743 | 72 | 1,079 | 1,079 | 1,029 | 422 (8.8%) | 232 | 1,575 | 986 / 3,987 / 589 | 30.12% | 401 |
| front-076-bell-tower-full-morning | Expanded Split-Border | 117 | 117 | 18 | 54 | 54 | 49 | 0 (0.0%) | 0 | 2,148 | 54 / 88 / 2,094 | 4.72% | 4 |
| front-076-bell-tower-full-morning | Orientation-only | 117 | 117 | 18 | 54 | 72 | 67 | 0 (0.0%) | 0 | 248 | 54 / 88 / 194 | 27.69% | 0 |
| front-076-bell-tower-full-morning | Full-grid ownership | 117 | 117 | 18 | 54 | 72 | 67 | 0 (0.0%) | 0 | 248 | 54 / 88 / 194 | 27.69% | 0 |
| front-076-bell-tower-full-morning | Source-only size check | 117 | 117 | 18 | 54 | 72 | 67 | 0 (0.0%) | 0 | 248 | 54 / 88 / 194 | 27.69% | 0 |
| front-077-viaduct-full-morning | Expanded Split-Border | 520 | 512 | 47 | 135 | 135 | 60 | 60 (11.5%) | 3 | 150 | 115 / 341 / 35 | 37.95% | 3 |
| front-077-viaduct-full-morning | Orientation-only | 520 | 512 | 47 | 135 | 135 | 60 | 60 (11.5%) | 3 | 150 | 115 / 341 / 35 | 37.95% | 3 |
| front-077-viaduct-full-morning | Full-grid ownership | 520 | 512 | 47 | 135 | 135 | 60 | 60 (11.5%) | 3 | 150 | 115 / 341 / 35 | 37.95% | 3 |
| front-077-viaduct-full-morning | Source-only size check | 520 | 512 | 47 | 135 | 135 | 60 | 60 (11.5%) | 3 | 150 | 115 / 341 / 35 | 37.95% | 3 |
| front-078-observatory-full-morning | Expanded Split-Border | 2,746 | 2,670 | 3 | 576 | 576 | 576 | 576 (21.0%) | 222 | 2,071 | 999 / 1,960 / 1,072 | 39.72% | 374 |
| front-078-observatory-full-morning | Orientation-only | 2,746 | 2,670 | 3 | 576 | 576 | 576 | 576 (21.0%) | 222 | 2,071 | 999 / 1,960 / 1,072 | 39.72% | 374 |
| front-078-observatory-full-morning | Full-grid ownership | 2,746 | 2,670 | 3 | 576 | 576 | 576 | 576 (21.0%) | 222 | 2,071 | 999 / 1,960 / 1,072 | 39.72% | 374 |
| front-078-observatory-full-morning | Source-only size check | 2,746 | 2,670 | 3 | 576 | 576 | 576 | 576 (21.0%) | 222 | 2,071 | 999 / 1,960 / 1,072 | 39.72% | 374 |
| front-079-gatehouse-full-morning | Expanded Split-Border | 145 | 142 | 11 | 13 | 13 | 13 | 0 (0.0%) | 0 | 1,209 | 26 / 99 / 1,183 | 3.90% | 0 |
| front-079-gatehouse-full-morning | Orientation-only | 145 | 142 | 11 | 13 | 35 | 35 | 0 (0.0%) | 0 | 906 | 26 / 99 / 880 | 5.04% | 0 |
| front-079-gatehouse-full-morning | Full-grid ownership | 145 | 142 | 11 | 13 | 35 | 35 | 11 (7.6%) | 11 | 11 | 11 / 114 / 0 | 16.18% | 11 |
| front-079-gatehouse-full-morning | Source-only size check | 145 | 142 | 11 | 13 | 35 | 35 | 11 (7.6%) | 11 | 11 | 11 / 114 / 0 | 16.18% | 11 |
| front-080-gabled-hall-full-morning | Expanded Split-Border | 962 | 932 | 24 | 224 | 224 | 224 | 143 (14.9%) | 54 | 492 | 212 / 687 / 280 | 30.48% | 29 |
| front-080-gabled-hall-full-morning | Orientation-only | 962 | 932 | 24 | 224 | 224 | 224 | 143 (14.9%) | 54 | 492 | 212 / 687 / 280 | 30.48% | 29 |
| front-080-gabled-hall-full-morning | Full-grid ownership | 962 | 932 | 24 | 224 | 224 | 224 | 143 (14.9%) | 54 | 492 | 212 / 687 / 280 | 30.48% | 29 |
| front-080-gabled-hall-full-morning | Source-only size check | 962 | 932 | 24 | 224 | 224 | 224 | 143 (14.9%) | 54 | 492 | 212 / 687 / 280 | 30.48% | 29 |
| front-081-crane-full-morning | Expanded Split-Border | 1,821 | 1,756 | 30 | 499 | 499 | 499 | 348 (19.1%) | 86 | 913 | 739 / 1,344 / 174 | 49.33% | 124 |
| front-081-crane-full-morning | Orientation-only | 1,821 | 1,756 | 30 | 499 | 602 | 602 | 348 (19.1%) | 86 | 913 | 739 / 1,344 / 174 | 49.33% | 124 |
| front-081-crane-full-morning | Full-grid ownership | 1,821 | 1,756 | 30 | 499 | 602 | 602 | 348 (19.1%) | 86 | 913 | 739 / 1,344 / 174 | 49.33% | 124 |
| front-081-crane-full-morning | Source-only size check | 1,821 | 1,756 | 30 | 499 | 602 | 602 | 348 (19.1%) | 86 | 913 | 739 / 1,344 / 174 | 49.33% | 124 |
| front-082-water-tower-full-morning | Expanded Split-Border | 103 | 102 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 578 | 36 / 51 / 542 | 10.83% | 0 |
| front-082-water-tower-full-morning | Orientation-only | 103 | 102 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 578 | 36 / 51 / 542 | 10.83% | 0 |
| front-082-water-tower-full-morning | Full-grid ownership | 103 | 102 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 578 | 36 / 51 / 542 | 10.83% | 0 |
| front-082-water-tower-full-morning | Source-only size check | 103 | 102 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 578 | 36 / 51 / 542 | 10.83% | 0 |
| front-083-windmill-full-morning | Expanded Split-Border | 337 | 327 | 11 | 64 | 64 | 64 | 55 (16.3%) | 34 | 232 | 88 / 203 / 144 | 33.65% | 40 |
| front-083-windmill-full-morning | Orientation-only | 337 | 327 | 11 | 64 | 64 | 64 | 55 (16.3%) | 34 | 232 | 88 / 203 / 144 | 33.65% | 40 |
| front-083-windmill-full-morning | Full-grid ownership | 337 | 327 | 11 | 64 | 64 | 64 | 55 (16.3%) | 34 | 232 | 88 / 203 / 144 | 33.65% | 40 |
| front-083-windmill-full-morning | Source-only size check | 337 | 327 | 11 | 64 | 64 | 64 | 55 (16.3%) | 34 | 232 | 88 / 203 / 144 | 33.65% | 40 |
| front-084-vault-full-morning | Expanded Split-Border | 2,633 | 2,486 | 142 | 793 | 793 | 793 | 793 (30.1%) | 414 | 1,374 | 766 / 2,888 / 608 | 30.47% | 405 |
| front-084-vault-full-morning | Orientation-only | 2,633 | 2,486 | 142 | 793 | 793 | 793 | 793 (30.1%) | 414 | 1,374 | 766 / 2,888 / 608 | 30.47% | 405 |
| front-084-vault-full-morning | Full-grid ownership | 2,633 | 2,486 | 142 | 793 | 793 | 793 | 793 (30.1%) | 414 | 1,374 | 766 / 2,888 / 608 | 30.47% | 405 |
| front-084-vault-full-morning | Source-only size check | 2,633 | 2,486 | 142 | 793 | 793 | 793 | 793 (30.1%) | 414 | 1,374 | 766 / 2,888 / 608 | 30.47% | 405 |
| front-085-arcade-full-morning | Expanded Split-Border | 194 | 191 | 9 | 57 | 57 | 47 | 47 (24.2%) | 20 | 57 | 51 / 131 / 6 | 42.68% | 20 |
| front-085-arcade-full-morning | Orientation-only | 194 | 191 | 9 | 57 | 57 | 47 | 47 (24.2%) | 20 | 57 | 51 / 131 / 6 | 42.68% | 20 |
| front-085-arcade-full-morning | Full-grid ownership | 194 | 191 | 9 | 57 | 57 | 47 | 47 (24.2%) | 20 | 57 | 51 / 131 / 6 | 42.68% | 20 |
| front-085-arcade-full-morning | Source-only size check | 194 | 191 | 9 | 57 | 57 | 47 | 47 (24.2%) | 20 | 57 | 51 / 131 / 6 | 42.68% | 20 |
| front-086-sawtooth-full-morning | Expanded Split-Border | 373 | 370 | 25 | 116 | 116 | 116 | 47 (12.6%) | 21 | 165 | 112 / 234 / 53 | 43.84% | 33 |
| front-086-sawtooth-full-morning | Orientation-only | 373 | 370 | 25 | 116 | 116 | 116 | 47 (12.6%) | 21 | 165 | 112 / 234 / 53 | 43.84% | 33 |
| front-086-sawtooth-full-morning | Full-grid ownership | 373 | 370 | 25 | 116 | 116 | 116 | 47 (12.6%) | 21 | 165 | 112 / 234 / 53 | 43.84% | 33 |
| front-086-sawtooth-full-morning | Source-only size check | 373 | 370 | 25 | 116 | 116 | 116 | 47 (12.6%) | 21 | 165 | 112 / 234 / 53 | 43.84% | 33 |
| front-087-skybridge-full-morning | Expanded Split-Border | 3,372 | 3,173 | 11 | 312 | 312 | 312 | 312 (9.3%) | 76 | 1,237 | 784 / 3,015 / 453 | 31.14% | 97 |
| front-087-skybridge-full-morning | Orientation-only | 3,372 | 3,173 | 11 | 312 | 312 | 312 | 312 (9.3%) | 76 | 1,237 | 784 / 3,015 / 453 | 31.14% | 97 |
| front-087-skybridge-full-morning | Full-grid ownership | 3,372 | 3,173 | 11 | 312 | 312 | 312 | 312 (9.3%) | 76 | 1,237 | 784 / 3,015 / 453 | 31.14% | 97 |
| front-087-skybridge-full-morning | Source-only size check | 3,372 | 3,173 | 11 | 312 | 312 | 312 | 312 (9.3%) | 76 | 1,237 | 784 / 3,015 / 453 | 31.14% | 97 |
| front-088-terrace-full-morning | Expanded Split-Border | 155 | 150 | 0 | 68 | 68 | 68 | 35 (22.6%) | 4 | 64 | 63 / 104 / 1 | 54.55% | 5 |
| front-088-terrace-full-morning | Orientation-only | 155 | 150 | 0 | 68 | 68 | 68 | 35 (22.6%) | 4 | 64 | 63 / 104 / 1 | 54.55% | 5 |
| front-088-terrace-full-morning | Full-grid ownership | 155 | 150 | 0 | 68 | 68 | 68 | 35 (22.6%) | 4 | 64 | 63 / 104 / 1 | 54.55% | 5 |
| front-088-terrace-full-morning | Source-only size check | 155 | 150 | 0 | 68 | 68 | 68 | 35 (22.6%) | 4 | 64 | 63 / 104 / 1 | 54.55% | 5 |
| front-089-portico-full-morning | Expanded Split-Border | 1,022 | 992 | 57 | 376 | 376 | 376 | 235 (23.0%) | 133 | 253 | 206 / 796 / 47 | 32.83% | 130 |
| front-089-portico-full-morning | Orientation-only | 1,022 | 992 | 57 | 376 | 376 | 376 | 235 (23.0%) | 133 | 253 | 206 / 796 / 47 | 32.83% | 130 |
| front-089-portico-full-morning | Full-grid ownership | 1,022 | 992 | 57 | 376 | 376 | 376 | 235 (23.0%) | 133 | 253 | 206 / 796 / 47 | 32.83% | 130 |
| front-089-portico-full-morning | Source-only size check | 1,022 | 992 | 57 | 376 | 376 | 376 | 235 (23.0%) | 133 | 253 | 206 / 796 / 47 | 32.83% | 130 |
| front-090-bell-tower-full-morning | Expanded Split-Border | 3,081 | 3,020 | 11 | 223 | 223 | 223 | 223 (7.2%) | 73 | 586 | 542 / 2,655 / 44 | 28.65% | 119 |
| front-090-bell-tower-full-morning | Orientation-only | 3,081 | 3,020 | 11 | 223 | 223 | 223 | 223 (7.2%) | 73 | 586 | 542 / 2,655 / 44 | 28.65% | 119 |
| front-090-bell-tower-full-morning | Full-grid ownership | 3,081 | 3,020 | 11 | 223 | 223 | 223 | 223 (7.2%) | 73 | 586 | 542 / 2,655 / 44 | 28.65% | 119 |
| front-090-bell-tower-full-morning | Source-only size check | 3,081 | 3,020 | 11 | 223 | 223 | 223 | 223 (7.2%) | 73 | 586 | 542 / 2,655 / 44 | 28.65% | 119 |
| front-091-viaduct-full-morning | Expanded Split-Border | 158 | 155 | 3 | 32 | 32 | 32 | 31 (19.6%) | 13 | 55 | 44 / 115 / 11 | 41.12% | 14 |
| front-091-viaduct-full-morning | Orientation-only | 158 | 155 | 3 | 32 | 32 | 32 | 31 (19.6%) | 13 | 55 | 44 / 115 / 11 | 41.12% | 14 |
| front-091-viaduct-full-morning | Full-grid ownership | 158 | 155 | 3 | 32 | 32 | 32 | 31 (19.6%) | 13 | 55 | 44 / 115 / 11 | 41.12% | 14 |
| front-091-viaduct-full-morning | Source-only size check | 158 | 155 | 3 | 32 | 32 | 32 | 31 (19.6%) | 13 | 55 | 44 / 115 / 11 | 41.12% | 14 |
| front-092-observatory-full-morning | Expanded Split-Border | 617 | 585 | 44 | 308 | 308 | 308 | 0 (0.0%) | 0 | 249 | 142 / 487 / 107 | 32.35% | 2 |
| front-092-observatory-full-morning | Orientation-only | 617 | 585 | 44 | 308 | 350 | 350 | 168 (27.2%) | 84 | 173 | 173 / 456 / 0 | 43.14% | 84 |
| front-092-observatory-full-morning | Full-grid ownership | 617 | 585 | 44 | 308 | 350 | 350 | 168 (27.2%) | 84 | 173 | 173 / 456 / 0 | 43.14% | 84 |
| front-092-observatory-full-morning | Source-only size check | 617 | 585 | 44 | 308 | 350 | 350 | 168 (27.2%) | 84 | 173 | 173 / 456 / 0 | 43.14% | 84 |
| front-093-gatehouse-full-morning | Expanded Split-Border | 4,129 | 4,032 | 1 | 348 | 348 | 348 | 322 (7.8%) | 5 | 1,553 | 799 / 3,814 / 754 | 25.92% | 6 |
| front-093-gatehouse-full-morning | Orientation-only | 4,129 | 4,032 | 1 | 348 | 348 | 348 | 322 (7.8%) | 5 | 1,553 | 799 / 3,814 / 754 | 25.92% | 6 |
| front-093-gatehouse-full-morning | Full-grid ownership | 4,129 | 4,032 | 1 | 348 | 348 | 348 | 322 (7.8%) | 5 | 1,553 | 799 / 3,814 / 754 | 25.92% | 6 |
| front-093-gatehouse-full-morning | Source-only size check | 4,129 | 4,032 | 1 | 348 | 348 | 348 | 322 (7.8%) | 5 | 1,553 | 799 / 3,814 / 754 | 25.92% | 6 |
| front-094-gabled-hall-full-morning | Expanded Split-Border | 80 | 75 | 0 | 26 | 26 | 26 | 0 (0.0%) | 0 | 1,937 | 26 / 38 / 1,911 | 2.60% | 5 |
| front-094-gabled-hall-full-morning | Orientation-only | 80 | 75 | 0 | 26 | 37 | 37 | 0 (0.0%) | 0 | 481 | 26 / 38 / 455 | 9.54% | 1 |
| front-094-gabled-hall-full-morning | Full-grid ownership | 80 | 75 | 0 | 26 | 37 | 37 | 11 (13.8%) | 6 | 11 | 11 / 53 / 0 | 29.33% | 6 |
| front-094-gabled-hall-full-morning | Source-only size check | 80 | 75 | 0 | 26 | 37 | 37 | 11 (13.8%) | 6 | 11 | 11 / 53 / 0 | 29.33% | 6 |
| front-095-crane-full-morning | Expanded Split-Border | 296 | 286 | 5 | 53 | 53 | 53 | 0 (0.0%) | 0 | 166 | 77 / 256 / 89 | 30.86% | 0 |
| front-095-crane-full-morning | Orientation-only | 296 | 286 | 5 | 53 | 53 | 53 | 0 (0.0%) | 0 | 166 | 77 / 256 / 89 | 30.86% | 0 |
| front-095-crane-full-morning | Full-grid ownership | 296 | 286 | 5 | 53 | 53 | 53 | 0 (0.0%) | 0 | 166 | 77 / 256 / 89 | 30.86% | 0 |
| front-095-crane-full-morning | Source-only size check | 296 | 286 | 5 | 53 | 53 | 53 | 0 (0.0%) | 0 | 166 | 77 / 256 / 89 | 30.86% | 0 |
| front-096-water-tower-full-morning | Expanded Split-Border | 1,961 | 1,918 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 1,904 / 0 | 0.00% | 0 |
| front-096-water-tower-full-morning | Orientation-only | 1,961 | 1,918 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 1,904 / 0 | 0.00% | 0 |
| front-096-water-tower-full-morning | Full-grid ownership | 1,961 | 1,918 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 1,904 / 0 | 0.00% | 0 |
| front-096-water-tower-full-morning | Source-only size check | 1,961 | 1,918 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 1,904 / 0 | 0.00% | 0 |
| front-097-windmill-full-morning | Expanded Split-Border | 63 | 63 | 35 | 38 | 38 | 38 | 0 (0.0%) | 0 | 43 | 28 / 30 / 15 | 55.45% | 0 |
| front-097-windmill-full-morning | Orientation-only | 63 | 63 | 35 | 38 | 38 | 38 | 0 (0.0%) | 0 | 43 | 28 / 30 / 15 | 55.45% | 0 |
| front-097-windmill-full-morning | Full-grid ownership | 63 | 63 | 35 | 38 | 38 | 38 | 0 (0.0%) | 0 | 43 | 28 / 30 / 15 | 55.45% | 0 |
| front-097-windmill-full-morning | Source-only size check | 63 | 63 | 35 | 38 | 38 | 38 | 0 (0.0%) | 0 | 43 | 28 / 30 / 15 | 55.45% | 0 |
| front-098-vault-full-morning | Expanded Split-Border | 314 | 305 | 7 | 35 | 35 | 35 | 26 (8.3%) | 9 | 43 | 40 / 328 / 3 | 19.46% | 9 |
| front-098-vault-full-morning | Orientation-only | 314 | 305 | 7 | 35 | 35 | 35 | 26 (8.3%) | 9 | 43 | 40 / 328 / 3 | 19.46% | 9 |
| front-098-vault-full-morning | Full-grid ownership | 314 | 305 | 7 | 35 | 35 | 35 | 26 (8.3%) | 9 | 43 | 40 / 328 / 3 | 19.46% | 9 |
| front-098-vault-full-morning | Source-only size check | 314 | 305 | 7 | 35 | 35 | 35 | 26 (8.3%) | 9 | 43 | 40 / 328 / 3 | 19.46% | 9 |
| front-099-arcade-full-morning | Expanded Split-Border | 5,183 | 4,907 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-099-arcade-full-morning | Orientation-only | 5,183 | 4,907 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-099-arcade-full-morning | Full-grid ownership | 5,183 | 4,907 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-099-arcade-full-morning | Source-only size check | 5,183 | 4,907 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-100-sawtooth-full-morning | Expanded Split-Border | 75 | 74 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 3,279 | 25 / 44 / 3,254 | 1.49% | 0 |
| front-100-sawtooth-full-morning | Orientation-only | 75 | 74 | 0 | 0 | 44 | 44 | 23 (30.7%) | 13 | 23 | 23 / 46 / 0 | 50.00% | 13 |
| front-100-sawtooth-full-morning | Full-grid ownership | 75 | 74 | 0 | 0 | 44 | 44 | 23 (30.7%) | 13 | 23 | 23 / 46 / 0 | 50.00% | 13 |
| front-100-sawtooth-full-morning | Source-only size check | 75 | 74 | 0 | 0 | 44 | 44 | 23 (30.7%) | 13 | 23 | 23 / 46 / 0 | 50.00% | 13 |
