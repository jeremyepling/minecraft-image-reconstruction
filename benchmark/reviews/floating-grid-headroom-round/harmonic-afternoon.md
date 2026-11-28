# Fixed Front 100 afternoon, harmonic grids and size check

Measured 100 screenshots. Fixture SHA-256 `22cc9eb18097c7973b21ed7ec8d758efb92cf591bddc4d63f06b968174af20e8`. [Measurement definitions](stage-dropoff.md)

## Pooled results

| Role | Run | Disposition | Visible | Masked | Seed | Expanded | Split eligible | Oriented wall | Visible wall faces matched | Matched face IDs | Packed blocks | Strict correct / missed / extra | Strict placement F1 | Facade placement F1 | Strict XYZ + ID F1 | Facade XYZ + ID F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Baseline | Expanded Split-Border | Current default | 135,897 | 128,345 | 2,157 | 17,827 | 17,827 | 17,038 | 11,928 (8.8%) | 4,037 | 94,142 | 29,200 / 112,372 / 64,942 | 24.78% | 25.84% | 4.82% | 5.03% |
| Challenger | Orientation-only | Retained challenger | 135,897 | 128,345 | 2,157 | 17,827 | 19,603 | 18,814 | 13,558 (10.0%) | 4,899 | 58,973 | 28,679 / 112,893 / 30,294 | 28.60% | 30.07% | 6.39% | 6.72% |
| Challenger | Full-grid ownership | Retained challenger | 135,897 | 128,345 | 2,157 | 17,827 | 19,603 | 18,814 | 13,476 (9.9%) | 4,889 | 57,129 | 28,336 / 113,236 / 28,793 | 28.52% | 30.00% | 6.40% | 6.73% |
| Experiment | Source-only size check | Experimental | 135,897 | 128,345 | 2,157 | 17,827 | 19,603 | 18,814 | 13,654 (10.0%) | 4,980 | 57,604 | 28,587 / 112,985 / 29,017 | 28.71% | 30.19% | 6.51% | 6.85% |

## Each screenshot and run

| Build and view | Run | Visible | Masked | Seed | Expanded | Split eligible | Oriented wall | Visible wall faces matched | Matched face IDs | Packed blocks | Strict correct / missed / extra | Strict placement F1 | Strict exact IDs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| front-001-arcade-full-afternoon | Expanded Split-Border | 252 | 245 | 11 | 74 | 74 | 74 | 66 (26.2%) | 21 | 108 | 86 / 184 / 22 | 45.50% | 22 |
| front-001-arcade-full-afternoon | Orientation-only | 252 | 245 | 11 | 74 | 74 | 74 | 66 (26.2%) | 21 | 108 | 86 / 184 / 22 | 45.50% | 22 |
| front-001-arcade-full-afternoon | Full-grid ownership | 252 | 245 | 11 | 74 | 74 | 74 | 66 (26.2%) | 21 | 108 | 86 / 184 / 22 | 45.50% | 22 |
| front-001-arcade-full-afternoon | Source-only size check | 252 | 245 | 11 | 74 | 74 | 74 | 66 (26.2%) | 21 | 108 | 86 / 184 / 22 | 45.50% | 22 |
| front-002-sawtooth-full-afternoon | Expanded Split-Border | 889 | 847 | 7 | 85 | 85 | 85 | 65 (7.3%) | 31 | 422 | 186 / 674 / 236 | 29.02% | 30 |
| front-002-sawtooth-full-afternoon | Orientation-only | 889 | 847 | 7 | 85 | 85 | 85 | 65 (7.3%) | 31 | 422 | 186 / 674 / 236 | 29.02% | 30 |
| front-002-sawtooth-full-afternoon | Full-grid ownership | 889 | 847 | 7 | 85 | 85 | 85 | 65 (7.3%) | 31 | 422 | 186 / 674 / 236 | 29.02% | 30 |
| front-002-sawtooth-full-afternoon | Source-only size check | 889 | 847 | 7 | 85 | 85 | 85 | 65 (7.3%) | 31 | 422 | 186 / 674 / 236 | 29.02% | 30 |
| front-003-skybridge-full-afternoon | Expanded Split-Border | 2,832 | 2,690 | 13 | 609 | 609 | 609 | 0 (0.0%) | 0 | 2,438 | 817 / 2,036 / 1,621 | 30.88% | 33 |
| front-003-skybridge-full-afternoon | Orientation-only | 2,832 | 2,690 | 13 | 609 | 1,213 | 1,213 | 453 (16.0%) | 141 | 855 | 740 / 2,113 / 115 | 39.91% | 256 |
| front-003-skybridge-full-afternoon | Full-grid ownership | 2,832 | 2,690 | 13 | 609 | 1,213 | 1,213 | 453 (16.0%) | 141 | 855 | 740 / 2,113 / 115 | 39.91% | 256 |
| front-003-skybridge-full-afternoon | Source-only size check | 2,832 | 2,690 | 13 | 609 | 1,213 | 1,213 | 453 (16.0%) | 141 | 855 | 740 / 2,113 / 115 | 39.91% | 256 |
| front-004-terrace-full-afternoon | Expanded Split-Border | 99 | 93 | 3 | 45 | 45 | 45 | 0 (0.0%) | 0 | 2,390 | 59 / 64 / 2,331 | 4.70% | 0 |
| front-004-terrace-full-afternoon | Orientation-only | 99 | 93 | 3 | 45 | 59 | 59 | 45 (45.5%) | 30 | 47 | 47 / 76 / 0 | 55.29% | 31 |
| front-004-terrace-full-afternoon | Full-grid ownership | 99 | 93 | 3 | 45 | 59 | 59 | 45 (45.5%) | 30 | 47 | 47 / 76 / 0 | 55.29% | 31 |
| front-004-terrace-full-afternoon | Source-only size check | 99 | 93 | 3 | 45 | 59 | 59 | 45 (45.5%) | 30 | 47 | 47 / 76 / 0 | 55.29% | 31 |
| front-005-portico-full-afternoon | Expanded Split-Border | 467 | 452 | 133 | 198 | 198 | 105 | 21 (4.5%) | 10 | 43 | 33 / 390 / 10 | 14.16% | 14 |
| front-005-portico-full-afternoon | Orientation-only | 467 | 452 | 133 | 198 | 198 | 105 | 21 (4.5%) | 10 | 43 | 33 / 390 / 10 | 14.16% | 14 |
| front-005-portico-full-afternoon | Full-grid ownership | 467 | 452 | 133 | 198 | 198 | 105 | 21 (4.5%) | 10 | 43 | 33 / 390 / 10 | 14.16% | 14 |
| front-005-portico-full-afternoon | Source-only size check | 467 | 452 | 133 | 198 | 198 | 105 | 21 (4.5%) | 10 | 43 | 33 / 390 / 10 | 14.16% | 14 |
| front-006-bell-tower-full-afternoon | Expanded Split-Border | 2,541 | 2,501 | 29 | 656 | 656 | 656 | 656 (25.8%) | 251 | 2,565 | 1,071 / 1,434 / 1,494 | 42.25% | 257 |
| front-006-bell-tower-full-afternoon | Orientation-only | 2,541 | 2,501 | 29 | 656 | 656 | 656 | 656 (25.8%) | 251 | 2,565 | 1,071 / 1,434 / 1,494 | 42.25% | 257 |
| front-006-bell-tower-full-afternoon | Full-grid ownership | 2,541 | 2,501 | 29 | 656 | 656 | 656 | 656 (25.8%) | 251 | 2,565 | 1,071 / 1,434 / 1,494 | 42.25% | 257 |
| front-006-bell-tower-full-afternoon | Source-only size check | 2,541 | 2,501 | 29 | 656 | 656 | 656 | 656 (25.8%) | 251 | 2,565 | 1,071 / 1,434 / 1,494 | 42.25% | 257 |
| front-007-viaduct-full-afternoon | Expanded Split-Border | 173 | 170 | 0 | 41 | 41 | 41 | 0 (0.0%) | 0 | 616 | 58 / 102 / 558 | 14.95% | 9 |
| front-007-viaduct-full-afternoon | Orientation-only | 173 | 170 | 0 | 41 | 52 | 52 | 0 (0.0%) | 0 | 616 | 58 / 102 / 558 | 14.95% | 9 |
| front-007-viaduct-full-afternoon | Full-grid ownership | 173 | 170 | 0 | 41 | 52 | 52 | 0 (0.0%) | 0 | 616 | 58 / 102 / 558 | 14.95% | 9 |
| front-007-viaduct-full-afternoon | Source-only size check | 173 | 170 | 0 | 41 | 52 | 52 | 0 (0.0%) | 0 | 616 | 58 / 102 / 558 | 14.95% | 9 |
| front-008-observatory-full-afternoon | Expanded Split-Border | 676 | 645 | 45 | 63 | 63 | 63 | 0 (0.0%) | 0 | 4,981 | 380 / 339 / 4,601 | 13.33% | 2 |
| front-008-observatory-full-afternoon | Orientation-only | 676 | 645 | 45 | 63 | 471 | 471 | 408 (60.4%) | 189 | 438 | 380 / 339 / 58 | 65.69% | 189 |
| front-008-observatory-full-afternoon | Full-grid ownership | 676 | 645 | 45 | 63 | 471 | 471 | 408 (60.4%) | 189 | 438 | 380 / 339 / 58 | 65.69% | 189 |
| front-008-observatory-full-afternoon | Source-only size check | 676 | 645 | 45 | 63 | 471 | 471 | 408 (60.4%) | 189 | 438 | 380 / 339 / 58 | 65.69% | 189 |
| front-009-gatehouse-full-afternoon | Expanded Split-Border | 4,392 | 4,195 | 15 | 660 | 660 | 660 | 297 (6.8%) | 67 | 1,219 | 941 / 3,918 / 278 | 30.96% | 189 |
| front-009-gatehouse-full-afternoon | Orientation-only | 4,392 | 4,195 | 15 | 660 | 660 | 660 | 297 (6.8%) | 67 | 1,219 | 941 / 3,918 / 278 | 30.96% | 189 |
| front-009-gatehouse-full-afternoon | Full-grid ownership | 4,392 | 4,195 | 15 | 660 | 660 | 660 | 297 (6.8%) | 67 | 1,219 | 941 / 3,918 / 278 | 30.96% | 189 |
| front-009-gatehouse-full-afternoon | Source-only size check | 4,392 | 4,195 | 15 | 660 | 660 | 660 | 297 (6.8%) | 67 | 1,219 | 941 / 3,918 / 278 | 30.96% | 189 |
| front-010-gabled-hall-full-afternoon | Expanded Split-Border | 159 | 158 | 14 | 28 | 28 | 23 | 0 (0.0%) | 0 | 532 | 56 / 80 / 476 | 16.77% | 1 |
| front-010-gabled-hall-full-afternoon | Orientation-only | 159 | 158 | 14 | 28 | 28 | 23 | 0 (0.0%) | 0 | 532 | 56 / 80 / 476 | 16.77% | 1 |
| front-010-gabled-hall-full-afternoon | Full-grid ownership | 159 | 158 | 14 | 28 | 28 | 23 | 0 (0.0%) | 0 | 532 | 56 / 80 / 476 | 16.77% | 1 |
| front-010-gabled-hall-full-afternoon | Source-only size check | 159 | 158 | 14 | 28 | 28 | 23 | 0 (0.0%) | 0 | 532 | 56 / 80 / 476 | 16.77% | 1 |
| front-011-crane-full-afternoon | Expanded Split-Border | 241 | 238 | 25 | 68 | 68 | 68 | 32 (13.3%) | 11 | 111 | 70 / 186 / 41 | 38.15% | 17 |
| front-011-crane-full-afternoon | Orientation-only | 241 | 238 | 25 | 68 | 68 | 68 | 32 (13.3%) | 11 | 111 | 70 / 186 / 41 | 38.15% | 17 |
| front-011-crane-full-afternoon | Full-grid ownership | 241 | 238 | 25 | 68 | 68 | 68 | 32 (13.3%) | 11 | 111 | 70 / 186 / 41 | 38.15% | 17 |
| front-011-crane-full-afternoon | Source-only size check | 241 | 238 | 25 | 68 | 68 | 68 | 32 (13.3%) | 11 | 111 | 70 / 186 / 41 | 38.15% | 17 |
| front-012-water-tower-full-afternoon | Expanded Split-Border | 2,237 | 2,078 | 4 | 299 | 299 | 299 | 79 (3.5%) | 10 | 599 | 413 / 1,778 / 186 | 29.61% | 9 |
| front-012-water-tower-full-afternoon | Orientation-only | 2,237 | 2,078 | 4 | 299 | 299 | 299 | 79 (3.5%) | 10 | 599 | 413 / 1,778 / 186 | 29.61% | 9 |
| front-012-water-tower-full-afternoon | Full-grid ownership | 2,237 | 2,078 | 4 | 299 | 299 | 299 | 79 (3.5%) | 10 | 599 | 413 / 1,778 / 186 | 29.61% | 9 |
| front-012-water-tower-full-afternoon | Source-only size check | 2,237 | 2,078 | 4 | 299 | 299 | 299 | 79 (3.5%) | 10 | 599 | 413 / 1,778 / 186 | 29.61% | 9 |
| front-013-windmill-full-afternoon | Expanded Split-Border | 92 | 90 | 8 | 24 | 24 | 24 | 16 (17.4%) | 5 | 37 | 31 / 46 / 6 | 54.39% | 14 |
| front-013-windmill-full-afternoon | Orientation-only | 92 | 90 | 8 | 24 | 24 | 24 | 16 (17.4%) | 5 | 37 | 31 / 46 / 6 | 54.39% | 14 |
| front-013-windmill-full-afternoon | Full-grid ownership | 92 | 90 | 8 | 24 | 24 | 24 | 16 (17.4%) | 5 | 37 | 31 / 46 / 6 | 54.39% | 14 |
| front-013-windmill-full-afternoon | Source-only size check | 92 | 90 | 8 | 24 | 24 | 24 | 16 (17.4%) | 5 | 37 | 31 / 46 / 6 | 54.39% | 14 |
| front-014-vault-full-afternoon | Expanded Split-Border | 200 | 189 | 7 | 16 | 16 | 16 | 0 (0.0%) | 0 | 117 | 41 / 181 / 76 | 24.19% | 0 |
| front-014-vault-full-afternoon | Orientation-only | 200 | 189 | 7 | 16 | 16 | 16 | 0 (0.0%) | 0 | 117 | 41 / 181 / 76 | 24.19% | 0 |
| front-014-vault-full-afternoon | Full-grid ownership | 200 | 189 | 7 | 16 | 16 | 16 | 0 (0.0%) | 0 | 117 | 41 / 181 / 76 | 24.19% | 0 |
| front-014-vault-full-afternoon | Source-only size check | 200 | 189 | 7 | 16 | 16 | 16 | 0 (0.0%) | 0 | 117 | 41 / 181 / 76 | 24.19% | 0 |
| front-015-arcade-full-afternoon | Expanded Split-Border | 4,443 | 4,197 | 55 | 1,217 | 1,217 | 1,217 | 1,217 (27.4%) | 239 | 1,653 | 1,527 / 2,943 / 126 | 49.88% | 292 |
| front-015-arcade-full-afternoon | Orientation-only | 4,443 | 4,197 | 55 | 1,217 | 1,217 | 1,217 | 1,217 (27.4%) | 239 | 1,653 | 1,527 / 2,943 / 126 | 49.88% | 292 |
| front-015-arcade-full-afternoon | Full-grid ownership | 4,443 | 4,197 | 55 | 1,217 | 1,217 | 1,217 | 1,217 (27.4%) | 239 | 1,653 | 1,527 / 2,943 / 126 | 49.88% | 292 |
| front-015-arcade-full-afternoon | Source-only size check | 4,443 | 4,197 | 55 | 1,217 | 1,217 | 1,217 | 1,217 (27.4%) | 239 | 1,653 | 1,527 / 2,943 / 126 | 49.88% | 292 |
| front-016-sawtooth-full-afternoon | Expanded Split-Border | 181 | 174 | 15 | 26 | 26 | 16 | 16 (8.8%) | 6 | 16 | 16 / 138 / 0 | 18.82% | 6 |
| front-016-sawtooth-full-afternoon | Orientation-only | 181 | 174 | 15 | 26 | 26 | 16 | 16 (8.8%) | 6 | 16 | 16 / 138 / 0 | 18.82% | 6 |
| front-016-sawtooth-full-afternoon | Full-grid ownership | 181 | 174 | 15 | 26 | 26 | 16 | 16 (8.8%) | 6 | 16 | 16 / 138 / 0 | 18.82% | 6 |
| front-016-sawtooth-full-afternoon | Source-only size check | 181 | 174 | 15 | 26 | 26 | 16 | 16 (8.8%) | 6 | 16 | 16 / 138 / 0 | 18.82% | 6 |
| front-017-skybridge-full-afternoon | Expanded Split-Border | 775 | 716 | 19 | 107 | 107 | 107 | 41 (5.3%) | 24 | 199 | 86 / 709 / 113 | 17.30% | 46 |
| front-017-skybridge-full-afternoon | Orientation-only | 775 | 716 | 19 | 107 | 107 | 107 | 41 (5.3%) | 24 | 199 | 86 / 709 / 113 | 17.30% | 46 |
| front-017-skybridge-full-afternoon | Full-grid ownership | 775 | 716 | 19 | 107 | 107 | 107 | 41 (5.3%) | 24 | 199 | 86 / 709 / 113 | 17.30% | 46 |
| front-017-skybridge-full-afternoon | Source-only size check | 775 | 716 | 19 | 107 | 107 | 107 | 41 (5.3%) | 24 | 199 | 86 / 709 / 113 | 17.30% | 46 |
| front-018-terrace-full-afternoon | Expanded Split-Border | 3,709 | 2,903 | 4 | 0 | 0 | 0 | 0 (0.0%) | 0 | 117 | 115 / 3,945 / 2 | 5.51% | 13 |
| front-018-terrace-full-afternoon | Orientation-only | 3,709 | 2,903 | 4 | 0 | 0 | 0 | 0 (0.0%) | 0 | 117 | 115 / 3,945 / 2 | 5.51% | 13 |
| front-018-terrace-full-afternoon | Full-grid ownership | 3,709 | 2,903 | 4 | 0 | 0 | 0 | 0 (0.0%) | 0 | 117 | 115 / 3,945 / 2 | 5.51% | 13 |
| front-018-terrace-full-afternoon | Source-only size check | 3,709 | 2,903 | 4 | 0 | 0 | 0 | 0 (0.0%) | 0 | 117 | 115 / 3,945 / 2 | 5.51% | 13 |
| front-019-portico-full-afternoon | Expanded Split-Border | 104 | 96 | 10 | 27 | 27 | 27 | 0 (0.0%) | 0 | 1,133 | 41 / 62 / 1,092 | 6.63% | 1 |
| front-019-portico-full-afternoon | Orientation-only | 104 | 96 | 10 | 27 | 38 | 38 | 0 (0.0%) | 0 | 139 | 40 / 63 / 99 | 33.06% | 1 |
| front-019-portico-full-afternoon | Full-grid ownership | 104 | 96 | 10 | 27 | 38 | 38 | 11 (10.6%) | 9 | 11 | 11 / 92 / 0 | 19.30% | 9 |
| front-019-portico-full-afternoon | Source-only size check | 104 | 96 | 10 | 27 | 38 | 38 | 11 (10.6%) | 9 | 11 | 11 / 92 / 0 | 19.30% | 9 |
| front-020-bell-tower-full-afternoon | Expanded Split-Border | 587 | 567 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 649 / 0 | 0.00% | 0 |
| front-020-bell-tower-full-afternoon | Orientation-only | 587 | 567 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 649 / 0 | 0.00% | 0 |
| front-020-bell-tower-full-afternoon | Full-grid ownership | 587 | 567 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 649 / 0 | 0.00% | 0 |
| front-020-bell-tower-full-afternoon | Source-only size check | 587 | 567 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 649 / 0 | 0.00% | 0 |
| front-021-viaduct-full-afternoon | Expanded Split-Border | 4,994 | 4,583 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-021-viaduct-full-afternoon | Orientation-only | 4,994 | 4,583 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-021-viaduct-full-afternoon | Full-grid ownership | 4,994 | 4,583 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-021-viaduct-full-afternoon | Source-only size check | 4,994 | 4,583 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-022-observatory-full-afternoon | Expanded Split-Border | 73 | 70 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 4,115 | 25 / 49 / 4,090 | 1.19% | 0 |
| front-022-observatory-full-afternoon | Orientation-only | 73 | 70 | 0 | 0 | 31 | 31 | 0 (0.0%) | 0 | 442 | 25 / 49 / 417 | 9.69% | 0 |
| front-022-observatory-full-afternoon | Full-grid ownership | 73 | 70 | 0 | 0 | 31 | 31 | 25 (34.2%) | 25 | 25 | 25 / 49 / 0 | 50.51% | 25 |
| front-022-observatory-full-afternoon | Source-only size check | 73 | 70 | 0 | 0 | 31 | 31 | 25 (34.2%) | 25 | 25 | 25 / 49 / 0 | 50.51% | 25 |
| front-023-gatehouse-full-afternoon | Expanded Split-Border | 419 | 403 | 35 | 99 | 99 | 99 | 0 (0.0%) | 0 | 2,447 | 125 / 241 / 2,322 | 8.89% | 5 |
| front-023-gatehouse-full-afternoon | Orientation-only | 419 | 403 | 35 | 99 | 164 | 164 | 0 (0.0%) | 0 | 729 | 111 / 255 / 618 | 20.27% | 8 |
| front-023-gatehouse-full-afternoon | Full-grid ownership | 419 | 403 | 35 | 99 | 164 | 164 | 0 (0.0%) | 0 | 729 | 111 / 255 / 618 | 20.27% | 8 |
| front-023-gatehouse-full-afternoon | Source-only size check | 419 | 403 | 35 | 99 | 164 | 164 | 0 (0.0%) | 0 | 729 | 111 / 255 / 618 | 20.27% | 8 |
| front-024-gabled-hall-full-afternoon | Expanded Split-Border | 3,218 | 3,088 | 0 | 201 | 201 | 201 | 201 (6.2%) | 11 | 1,047 | 917 / 2,314 / 130 | 42.87% | 42 |
| front-024-gabled-hall-full-afternoon | Orientation-only | 3,218 | 3,088 | 0 | 201 | 201 | 201 | 201 (6.2%) | 11 | 1,047 | 917 / 2,314 / 130 | 42.87% | 42 |
| front-024-gabled-hall-full-afternoon | Full-grid ownership | 3,218 | 3,088 | 0 | 201 | 201 | 201 | 201 (6.2%) | 11 | 1,047 | 917 / 2,314 / 130 | 42.87% | 42 |
| front-024-gabled-hall-full-afternoon | Source-only size check | 3,218 | 3,088 | 0 | 201 | 201 | 201 | 201 (6.2%) | 11 | 1,047 | 917 / 2,314 / 130 | 42.87% | 42 |
| front-025-crane-full-afternoon | Expanded Split-Border | 64 | 64 | 3 | 5 | 5 | 5 | 5 (7.8%) | 5 | 5 | 5 / 46 / 0 | 17.86% | 3 |
| front-025-crane-full-afternoon | Orientation-only | 64 | 64 | 3 | 5 | 5 | 5 | 5 (7.8%) | 5 | 5 | 5 / 46 / 0 | 17.86% | 3 |
| front-025-crane-full-afternoon | Full-grid ownership | 64 | 64 | 3 | 5 | 5 | 5 | 5 (7.8%) | 5 | 5 | 5 / 46 / 0 | 17.86% | 3 |
| front-025-crane-full-afternoon | Source-only size check | 64 | 64 | 3 | 5 | 5 | 5 | 5 (7.8%) | 5 | 5 | 5 / 46 / 0 | 17.86% | 3 |
| front-026-water-tower-full-afternoon | Expanded Split-Border | 542 | 510 | 29 | 168 | 168 | 168 | 150 (27.7%) | 73 | 333 | 200 / 318 / 133 | 47.00% | 87 |
| front-026-water-tower-full-afternoon | Orientation-only | 542 | 510 | 29 | 168 | 168 | 168 | 150 (27.7%) | 73 | 333 | 200 / 318 / 133 | 47.00% | 87 |
| front-026-water-tower-full-afternoon | Full-grid ownership | 542 | 510 | 29 | 168 | 168 | 168 | 150 (27.7%) | 73 | 333 | 200 / 318 / 133 | 47.00% | 87 |
| front-026-water-tower-full-afternoon | Source-only size check | 542 | 510 | 29 | 168 | 168 | 168 | 150 (27.7%) | 73 | 333 | 200 / 318 / 133 | 47.00% | 87 |
| front-027-windmill-full-afternoon | Expanded Split-Border | 2,152 | 1,978 | 47 | 633 | 633 | 633 | 633 (29.4%) | 130 | 1,460 | 1,038 / 1,004 / 422 | 59.28% | 115 |
| front-027-windmill-full-afternoon | Orientation-only | 2,152 | 1,978 | 47 | 633 | 633 | 633 | 633 (29.4%) | 130 | 1,460 | 1,038 / 1,004 / 422 | 59.28% | 115 |
| front-027-windmill-full-afternoon | Full-grid ownership | 2,152 | 1,978 | 47 | 633 | 633 | 633 | 633 (29.4%) | 130 | 1,460 | 1,038 / 1,004 / 422 | 59.28% | 115 |
| front-027-windmill-full-afternoon | Source-only size check | 2,152 | 1,978 | 47 | 633 | 633 | 633 | 633 (29.4%) | 130 | 1,460 | 1,038 / 1,004 / 422 | 59.28% | 115 |
| front-028-vault-full-afternoon | Expanded Split-Border | 142 | 139 | 2 | 10 | 10 | 10 | 0 (0.0%) | 0 | 224 | 29 / 130 / 195 | 15.14% | 0 |
| front-028-vault-full-afternoon | Orientation-only | 142 | 139 | 2 | 10 | 10 | 10 | 0 (0.0%) | 0 | 224 | 29 / 130 / 195 | 15.14% | 0 |
| front-028-vault-full-afternoon | Full-grid ownership | 142 | 139 | 2 | 10 | 10 | 10 | 0 (0.0%) | 0 | 224 | 29 / 130 / 195 | 15.14% | 0 |
| front-028-vault-full-afternoon | Source-only size check | 142 | 139 | 2 | 10 | 10 | 10 | 0 (0.0%) | 0 | 224 | 29 / 130 / 195 | 15.14% | 0 |
| front-029-arcade-full-afternoon | Expanded Split-Border | 714 | 678 | 45 | 258 | 258 | 258 | 136 (19.0%) | 56 | 278 | 175 / 474 / 103 | 37.76% | 53 |
| front-029-arcade-full-afternoon | Orientation-only | 714 | 678 | 45 | 258 | 258 | 258 | 136 (19.0%) | 56 | 278 | 175 / 474 / 103 | 37.76% | 53 |
| front-029-arcade-full-afternoon | Full-grid ownership | 714 | 678 | 45 | 258 | 258 | 258 | 136 (19.0%) | 56 | 278 | 175 / 474 / 103 | 37.76% | 53 |
| front-029-arcade-full-afternoon | Source-only size check | 714 | 678 | 45 | 258 | 258 | 258 | 136 (19.0%) | 56 | 278 | 175 / 474 / 103 | 37.76% | 53 |
| front-030-sawtooth-full-afternoon | Expanded Split-Border | 3,797 | 3,696 | 12 | 500 | 500 | 500 | 73 (1.9%) | 8 | 1,599 | 594 / 3,141 / 1,005 | 22.27% | 39 |
| front-030-sawtooth-full-afternoon | Orientation-only | 3,797 | 3,696 | 12 | 500 | 500 | 500 | 73 (1.9%) | 8 | 1,599 | 594 / 3,141 / 1,005 | 22.27% | 39 |
| front-030-sawtooth-full-afternoon | Full-grid ownership | 3,797 | 3,696 | 12 | 500 | 500 | 500 | 73 (1.9%) | 8 | 1,599 | 594 / 3,141 / 1,005 | 22.27% | 39 |
| front-030-sawtooth-full-afternoon | Source-only size check | 3,797 | 3,696 | 12 | 500 | 500 | 500 | 73 (1.9%) | 8 | 1,599 | 594 / 3,141 / 1,005 | 22.27% | 39 |
| front-031-skybridge-full-afternoon | Expanded Split-Border | 112 | 112 | 19 | 39 | 39 | 39 | 0 (0.0%) | 0 | 40 | 16 / 88 / 24 | 22.22% | 3 |
| front-031-skybridge-full-afternoon | Orientation-only | 112 | 112 | 19 | 39 | 39 | 39 | 0 (0.0%) | 0 | 40 | 16 / 88 / 24 | 22.22% | 3 |
| front-031-skybridge-full-afternoon | Full-grid ownership | 112 | 112 | 19 | 39 | 39 | 39 | 0 (0.0%) | 0 | 40 | 16 / 88 / 24 | 22.22% | 3 |
| front-031-skybridge-full-afternoon | Source-only size check | 112 | 112 | 19 | 39 | 39 | 39 | 0 (0.0%) | 0 | 40 | 16 / 88 / 24 | 22.22% | 3 |
| front-032-terrace-full-afternoon | Expanded Split-Border | 356 | 347 | 24 | 153 | 153 | 146 | 90 (25.3%) | 47 | 194 | 117 / 288 / 77 | 39.07% | 54 |
| front-032-terrace-full-afternoon | Orientation-only | 356 | 347 | 24 | 153 | 153 | 146 | 90 (25.3%) | 47 | 194 | 117 / 288 / 77 | 39.07% | 54 |
| front-032-terrace-full-afternoon | Full-grid ownership | 356 | 347 | 24 | 153 | 153 | 146 | 90 (25.3%) | 47 | 194 | 117 / 288 / 77 | 39.07% | 54 |
| front-032-terrace-full-afternoon | Source-only size check | 356 | 347 | 24 | 153 | 153 | 146 | 90 (25.3%) | 47 | 194 | 117 / 288 / 77 | 39.07% | 54 |
| front-033-portico-full-afternoon | Expanded Split-Border | 5,738 | 5,682 | 31 | 737 | 737 | 737 | 737 (12.8%) | 308 | 2,354 | 1,806 / 3,877 / 548 | 44.94% | 651 |
| front-033-portico-full-afternoon | Orientation-only | 5,738 | 5,682 | 31 | 737 | 737 | 737 | 737 (12.8%) | 308 | 2,354 | 1,806 / 3,877 / 548 | 44.94% | 651 |
| front-033-portico-full-afternoon | Full-grid ownership | 5,738 | 5,682 | 31 | 737 | 737 | 737 | 737 (12.8%) | 308 | 2,354 | 1,806 / 3,877 / 548 | 44.94% | 651 |
| front-033-portico-full-afternoon | Source-only size check | 5,738 | 5,682 | 31 | 737 | 737 | 737 | 737 (12.8%) | 308 | 2,354 | 1,806 / 3,877 / 548 | 44.94% | 651 |
| front-034-bell-tower-full-afternoon | Expanded Split-Border | 63 | 62 | 4 | 23 | 23 | 19 | 0 (0.0%) | 0 | 1,874 | 24 / 52 / 1,850 | 2.46% | 2 |
| front-034-bell-tower-full-afternoon | Orientation-only | 63 | 62 | 4 | 23 | 23 | 19 | 0 (0.0%) | 0 | 1,874 | 24 / 52 / 1,850 | 2.46% | 2 |
| front-034-bell-tower-full-afternoon | Full-grid ownership | 63 | 62 | 4 | 23 | 23 | 19 | 0 (0.0%) | 0 | 1,874 | 24 / 52 / 1,850 | 2.46% | 2 |
| front-034-bell-tower-full-afternoon | Source-only size check | 63 | 62 | 4 | 23 | 23 | 19 | 0 (0.0%) | 0 | 1,874 | 24 / 52 / 1,850 | 2.46% | 2 |
| front-035-viaduct-full-afternoon | Expanded Split-Border | 366 | 360 | 72 | 70 | 70 | 70 | 0 (0.0%) | 0 | 990 | 125 / 249 / 865 | 18.33% | 2 |
| front-035-viaduct-full-afternoon | Orientation-only | 366 | 360 | 72 | 70 | 219 | 219 | 169 (46.2%) | 103 | 169 | 149 / 225 / 20 | 54.88% | 85 |
| front-035-viaduct-full-afternoon | Full-grid ownership | 366 | 360 | 72 | 70 | 219 | 219 | 169 (46.2%) | 103 | 169 | 149 / 225 / 20 | 54.88% | 85 |
| front-035-viaduct-full-afternoon | Source-only size check | 366 | 360 | 72 | 70 | 219 | 219 | 169 (46.2%) | 103 | 169 | 149 / 225 / 20 | 54.88% | 85 |
| front-036-observatory-full-afternoon | Expanded Split-Border | 3,303 | 3,268 | 234 | 1,506 | 1,506 | 1,506 | 1,506 (45.6%) | 859 | 2,897 | 1,108 / 2,587 / 1,789 | 33.62% | 372 |
| front-036-observatory-full-afternoon | Orientation-only | 3,303 | 3,268 | 234 | 1,506 | 1,506 | 1,506 | 1,506 (45.6%) | 859 | 2,897 | 1,108 / 2,587 / 1,789 | 33.62% | 372 |
| front-036-observatory-full-afternoon | Full-grid ownership | 3,303 | 3,268 | 234 | 1,506 | 1,506 | 1,506 | 1,506 (45.6%) | 859 | 2,897 | 1,108 / 2,587 / 1,789 | 33.62% | 372 |
| front-036-observatory-full-afternoon | Source-only size check | 3,303 | 3,268 | 234 | 1,506 | 1,506 | 1,506 | 1,506 (45.6%) | 859 | 2,897 | 1,108 / 2,587 / 1,789 | 33.62% | 372 |
| front-037-gatehouse-full-afternoon | Expanded Split-Border | 148 | 145 | 7 | 74 | 74 | 74 | 36 (24.3%) | 18 | 36 | 36 / 92 / 0 | 43.90% | 18 |
| front-037-gatehouse-full-afternoon | Orientation-only | 148 | 145 | 7 | 74 | 74 | 74 | 36 (24.3%) | 18 | 36 | 36 / 92 / 0 | 43.90% | 18 |
| front-037-gatehouse-full-afternoon | Full-grid ownership | 148 | 145 | 7 | 74 | 74 | 74 | 36 (24.3%) | 18 | 36 | 36 / 92 / 0 | 43.90% | 18 |
| front-037-gatehouse-full-afternoon | Source-only size check | 148 | 145 | 7 | 74 | 74 | 74 | 36 (24.3%) | 18 | 36 | 36 / 92 / 0 | 43.90% | 18 |
| front-038-gabled-hall-full-afternoon | Expanded Split-Border | 749 | 730 | 0 | 4 | 4 | 4 | 4 (0.5%) | 0 | 1,362 | 228 / 472 / 1,134 | 22.11% | 14 |
| front-038-gabled-hall-full-afternoon | Orientation-only | 749 | 730 | 0 | 4 | 255 | 255 | 255 (34.0%) | 199 | 410 | 199 / 501 / 211 | 35.86% | 199 |
| front-038-gabled-hall-full-afternoon | Full-grid ownership | 749 | 730 | 0 | 4 | 255 | 255 | 255 (34.0%) | 199 | 410 | 199 / 501 / 211 | 35.86% | 199 |
| front-038-gabled-hall-full-afternoon | Source-only size check | 749 | 730 | 0 | 4 | 255 | 255 | 255 (34.0%) | 199 | 410 | 199 / 501 / 211 | 35.86% | 199 |
| front-039-crane-full-afternoon | Expanded Split-Border | 1,508 | 1,470 | 5 | 239 | 239 | 239 | 239 (15.8%) | 27 | 1,165 | 750 / 860 / 415 | 54.05% | 74 |
| front-039-crane-full-afternoon | Orientation-only | 1,508 | 1,470 | 5 | 239 | 239 | 239 | 239 (15.8%) | 27 | 1,165 | 750 / 860 / 415 | 54.05% | 74 |
| front-039-crane-full-afternoon | Full-grid ownership | 1,508 | 1,470 | 5 | 239 | 239 | 239 | 239 (15.8%) | 27 | 1,165 | 750 / 860 / 415 | 54.05% | 74 |
| front-039-crane-full-afternoon | Source-only size check | 1,508 | 1,470 | 5 | 239 | 239 | 239 | 239 (15.8%) | 27 | 1,165 | 750 / 860 / 415 | 54.05% | 74 |
| front-040-water-tower-full-afternoon | Expanded Split-Border | 87 | 87 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 37 | 11 / 75 / 26 | 17.89% | 0 |
| front-040-water-tower-full-afternoon | Orientation-only | 87 | 87 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 37 | 11 / 75 / 26 | 17.89% | 0 |
| front-040-water-tower-full-afternoon | Full-grid ownership | 87 | 87 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 37 | 11 / 75 / 26 | 17.89% | 0 |
| front-040-water-tower-full-afternoon | Source-only size check | 87 | 87 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 37 | 11 / 75 / 26 | 17.89% | 0 |
| front-041-windmill-full-afternoon | Expanded Split-Border | 543 | 518 | 0 | 11 | 11 | 11 | 11 (2.0%) | 0 | 1,116 | 224 / 253 / 892 | 28.12% | 9 |
| front-041-windmill-full-afternoon | Orientation-only | 543 | 518 | 0 | 11 | 233 | 233 | 233 (42.9%) | 194 | 368 | 224 / 253 / 144 | 53.02% | 192 |
| front-041-windmill-full-afternoon | Full-grid ownership | 543 | 518 | 0 | 11 | 233 | 233 | 233 (42.9%) | 194 | 368 | 224 / 253 / 144 | 53.02% | 192 |
| front-041-windmill-full-afternoon | Source-only size check | 543 | 518 | 0 | 11 | 233 | 233 | 233 (42.9%) | 194 | 368 | 224 / 253 / 144 | 53.02% | 192 |
| front-042-vault-full-afternoon | Expanded Split-Border | 2,132 | 1,949 | 10 | 212 | 212 | 212 | 131 (6.1%) | 37 | 600 | 360 / 2,636 / 240 | 20.02% | 41 |
| front-042-vault-full-afternoon | Orientation-only | 2,132 | 1,949 | 10 | 212 | 212 | 212 | 131 (6.1%) | 37 | 600 | 360 / 2,636 / 240 | 20.02% | 41 |
| front-042-vault-full-afternoon | Full-grid ownership | 2,132 | 1,949 | 10 | 212 | 212 | 212 | 131 (6.1%) | 37 | 600 | 360 / 2,636 / 240 | 20.02% | 41 |
| front-042-vault-full-afternoon | Source-only size check | 2,132 | 1,949 | 10 | 212 | 212 | 212 | 131 (6.1%) | 37 | 600 | 360 / 2,636 / 240 | 20.02% | 41 |
| front-043-arcade-full-afternoon | Expanded Split-Border | 71 | 69 | 0 | 5 | 5 | 5 | 5 (7.0%) | 4 | 34 | 24 / 44 / 10 | 47.06% | 18 |
| front-043-arcade-full-afternoon | Orientation-only | 71 | 69 | 0 | 5 | 5 | 5 | 5 (7.0%) | 4 | 34 | 24 / 44 / 10 | 47.06% | 18 |
| front-043-arcade-full-afternoon | Full-grid ownership | 71 | 69 | 0 | 5 | 5 | 5 | 5 (7.0%) | 4 | 34 | 24 / 44 / 10 | 47.06% | 18 |
| front-043-arcade-full-afternoon | Source-only size check | 71 | 69 | 0 | 5 | 5 | 5 | 5 (7.0%) | 4 | 34 | 24 / 44 / 10 | 47.06% | 18 |
| front-044-sawtooth-full-afternoon | Expanded Split-Border | 907 | 866 | 0 | 179 | 179 | 179 | 178 (19.6%) | 59 | 617 | 293 / 602 / 324 | 38.76% | 87 |
| front-044-sawtooth-full-afternoon | Orientation-only | 907 | 866 | 0 | 179 | 179 | 179 | 178 (19.6%) | 59 | 617 | 293 / 602 / 324 | 38.76% | 87 |
| front-044-sawtooth-full-afternoon | Full-grid ownership | 907 | 866 | 0 | 179 | 179 | 179 | 178 (19.6%) | 59 | 617 | 293 / 602 / 324 | 38.76% | 87 |
| front-044-sawtooth-full-afternoon | Source-only size check | 907 | 866 | 0 | 179 | 179 | 179 | 178 (19.6%) | 59 | 617 | 293 / 602 / 324 | 38.76% | 87 |
| front-045-skybridge-full-afternoon | Expanded Split-Border | 3,366 | 3,273 | 4 | 0 | 0 | 0 | 0 (0.0%) | 0 | 169 | 165 / 3,541 / 4 | 8.52% | 3 |
| front-045-skybridge-full-afternoon | Orientation-only | 3,366 | 3,273 | 4 | 0 | 0 | 0 | 0 (0.0%) | 0 | 169 | 165 / 3,541 / 4 | 8.52% | 3 |
| front-045-skybridge-full-afternoon | Full-grid ownership | 3,366 | 3,273 | 4 | 0 | 0 | 0 | 0 (0.0%) | 0 | 169 | 165 / 3,541 / 4 | 8.52% | 3 |
| front-045-skybridge-full-afternoon | Source-only size check | 3,366 | 3,273 | 4 | 0 | 0 | 0 | 0 (0.0%) | 0 | 169 | 165 / 3,541 / 4 | 8.52% | 3 |
| front-046-terrace-full-afternoon | Expanded Split-Border | 147 | 145 | 9 | 49 | 49 | 49 | 0 (0.0%) | 0 | 4,343 | 77 / 104 / 4,266 | 3.40% | 1 |
| front-046-terrace-full-afternoon | Orientation-only | 147 | 145 | 9 | 49 | 106 | 106 | 0 (0.0%) | 0 | 478 | 73 / 108 / 405 | 22.15% | 0 |
| front-046-terrace-full-afternoon | Full-grid ownership | 147 | 145 | 9 | 49 | 106 | 106 | 0 (0.0%) | 0 | 478 | 73 / 108 / 405 | 22.15% | 0 |
| front-046-terrace-full-afternoon | Source-only size check | 147 | 145 | 9 | 49 | 106 | 106 | 0 (0.0%) | 0 | 478 | 73 / 108 / 405 | 22.15% | 0 |
| front-047-portico-full-afternoon | Expanded Split-Border | 1,208 | 1,160 | 24 | 270 | 270 | 270 | 171 (14.2%) | 55 | 704 | 385 / 802 / 319 | 40.72% | 53 |
| front-047-portico-full-afternoon | Orientation-only | 1,208 | 1,160 | 24 | 270 | 270 | 270 | 171 (14.2%) | 55 | 704 | 385 / 802 / 319 | 40.72% | 53 |
| front-047-portico-full-afternoon | Full-grid ownership | 1,208 | 1,160 | 24 | 270 | 270 | 270 | 171 (14.2%) | 55 | 704 | 385 / 802 / 319 | 40.72% | 53 |
| front-047-portico-full-afternoon | Source-only size check | 1,208 | 1,160 | 24 | 270 | 270 | 270 | 171 (14.2%) | 55 | 704 | 385 / 802 / 319 | 40.72% | 53 |
| front-048-bell-tower-full-afternoon | Expanded Split-Border | 2,627 | 2,584 | 11 | 662 | 662 | 662 | 662 (25.2%) | 273 | 2,485 | 1,170 / 1,488 / 1,315 | 45.50% | 265 |
| front-048-bell-tower-full-afternoon | Orientation-only | 2,627 | 2,584 | 11 | 662 | 662 | 662 | 662 (25.2%) | 273 | 2,485 | 1,170 / 1,488 / 1,315 | 45.50% | 265 |
| front-048-bell-tower-full-afternoon | Full-grid ownership | 2,627 | 2,584 | 11 | 662 | 662 | 662 | 662 (25.2%) | 273 | 2,485 | 1,170 / 1,488 / 1,315 | 45.50% | 265 |
| front-048-bell-tower-full-afternoon | Source-only size check | 2,627 | 2,584 | 11 | 662 | 662 | 662 | 662 (25.2%) | 273 | 2,485 | 1,170 / 1,488 / 1,315 | 45.50% | 265 |
| front-049-viaduct-full-afternoon | Expanded Split-Border | 115 | 115 | 32 | 54 | 54 | 25 | 0 (0.0%) | 0 | 360 | 26 / 86 / 334 | 11.02% | 0 |
| front-049-viaduct-full-afternoon | Orientation-only | 115 | 115 | 32 | 54 | 54 | 25 | 0 (0.0%) | 0 | 360 | 26 / 86 / 334 | 11.02% | 0 |
| front-049-viaduct-full-afternoon | Full-grid ownership | 115 | 115 | 32 | 54 | 54 | 25 | 0 (0.0%) | 0 | 360 | 26 / 86 / 334 | 11.02% | 0 |
| front-049-viaduct-full-afternoon | Source-only size check | 115 | 115 | 32 | 54 | 54 | 25 | 0 (0.0%) | 0 | 360 | 26 / 86 / 334 | 11.02% | 0 |
| front-050-observatory-full-afternoon | Expanded Split-Border | 833 | 793 | 98 | 198 | 198 | 198 | 60 (7.2%) | 33 | 521 | 206 / 669 / 315 | 29.51% | 28 |
| front-050-observatory-full-afternoon | Orientation-only | 833 | 793 | 98 | 198 | 198 | 198 | 60 (7.2%) | 33 | 521 | 206 / 669 / 315 | 29.51% | 28 |
| front-050-observatory-full-afternoon | Full-grid ownership | 833 | 793 | 98 | 198 | 198 | 198 | 60 (7.2%) | 33 | 521 | 206 / 669 / 315 | 29.51% | 28 |
| front-050-observatory-full-afternoon | Source-only size check | 833 | 793 | 98 | 198 | 198 | 198 | 60 (7.2%) | 33 | 521 | 206 / 669 / 315 | 29.51% | 28 |
| front-051-gatehouse-full-afternoon | Expanded Split-Border | 3,416 | 3,319 | 9 | 405 | 405 | 405 | 375 (11.0%) | 39 | 1,808 | 784 / 2,989 / 1,024 | 28.10% | 19 |
| front-051-gatehouse-full-afternoon | Orientation-only | 3,416 | 3,319 | 9 | 405 | 405 | 405 | 375 (11.0%) | 39 | 1,808 | 784 / 2,989 / 1,024 | 28.10% | 19 |
| front-051-gatehouse-full-afternoon | Full-grid ownership | 3,416 | 3,319 | 9 | 405 | 405 | 405 | 375 (11.0%) | 39 | 1,808 | 784 / 2,989 / 1,024 | 28.10% | 19 |
| front-051-gatehouse-full-afternoon | Source-only size check | 3,416 | 3,319 | 9 | 405 | 405 | 405 | 375 (11.0%) | 39 | 1,808 | 784 / 2,989 / 1,024 | 28.10% | 19 |
| front-052-gabled-hall-full-afternoon | Expanded Split-Border | 238 | 231 | 23 | 52 | 52 | 52 | 9 (3.8%) | 3 | 144 | 57 / 148 / 87 | 32.66% | 4 |
| front-052-gabled-hall-full-afternoon | Orientation-only | 238 | 231 | 23 | 52 | 52 | 52 | 9 (3.8%) | 3 | 144 | 57 / 148 / 87 | 32.66% | 4 |
| front-052-gabled-hall-full-afternoon | Full-grid ownership | 238 | 231 | 23 | 52 | 52 | 52 | 9 (3.8%) | 3 | 144 | 57 / 148 / 87 | 32.66% | 4 |
| front-052-gabled-hall-full-afternoon | Source-only size check | 238 | 231 | 23 | 52 | 52 | 52 | 9 (3.8%) | 3 | 144 | 57 / 148 / 87 | 32.66% | 4 |
| front-053-crane-full-afternoon | Expanded Split-Border | 403 | 396 | 78 | 249 | 249 | 249 | 226 (56.1%) | 104 | 262 | 226 / 201 / 36 | 65.60% | 104 |
| front-053-crane-full-afternoon | Orientation-only | 403 | 396 | 78 | 249 | 249 | 249 | 226 (56.1%) | 104 | 262 | 226 / 201 / 36 | 65.60% | 104 |
| front-053-crane-full-afternoon | Full-grid ownership | 403 | 396 | 78 | 249 | 249 | 249 | 226 (56.1%) | 104 | 262 | 226 / 201 / 36 | 65.60% | 104 |
| front-053-crane-full-afternoon | Source-only size check | 403 | 396 | 78 | 249 | 249 | 249 | 226 (56.1%) | 104 | 262 | 226 / 201 / 36 | 65.60% | 104 |
| front-054-water-tower-full-afternoon | Expanded Split-Border | 3,057 | 2,626 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 3,135 / 0 | 0.00% | 0 |
| front-054-water-tower-full-afternoon | Orientation-only | 3,057 | 2,626 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 3,135 / 0 | 0.00% | 0 |
| front-054-water-tower-full-afternoon | Full-grid ownership | 3,057 | 2,626 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 3,135 / 0 | 0.00% | 0 |
| front-054-water-tower-full-afternoon | Source-only size check | 3,057 | 2,626 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 3,135 / 0 | 0.00% | 0 |
| front-055-windmill-full-afternoon | Expanded Split-Border | 113 | 111 | 42 | 61 | 61 | 61 | 27 (23.9%) | 23 | 64 | 38 / 61 / 26 | 46.63% | 2 |
| front-055-windmill-full-afternoon | Orientation-only | 113 | 111 | 42 | 61 | 61 | 61 | 27 (23.9%) | 23 | 64 | 38 / 61 / 26 | 46.63% | 2 |
| front-055-windmill-full-afternoon | Full-grid ownership | 113 | 111 | 42 | 61 | 61 | 61 | 27 (23.9%) | 23 | 64 | 38 / 61 / 26 | 46.63% | 2 |
| front-055-windmill-full-afternoon | Source-only size check | 113 | 111 | 42 | 61 | 61 | 61 | 27 (23.9%) | 23 | 64 | 38 / 61 / 26 | 46.63% | 2 |
| front-056-vault-full-afternoon | Expanded Split-Border | 555 | 531 | 17 | 100 | 100 | 100 | 59 (10.6%) | 21 | 176 | 113 / 681 / 63 | 23.30% | 16 |
| front-056-vault-full-afternoon | Orientation-only | 555 | 531 | 17 | 100 | 100 | 100 | 59 (10.6%) | 21 | 176 | 113 / 681 / 63 | 23.30% | 16 |
| front-056-vault-full-afternoon | Full-grid ownership | 555 | 531 | 17 | 100 | 100 | 100 | 59 (10.6%) | 21 | 176 | 113 / 681 / 63 | 23.30% | 16 |
| front-056-vault-full-afternoon | Source-only size check | 555 | 531 | 17 | 100 | 100 | 100 | 59 (10.6%) | 21 | 176 | 113 / 681 / 63 | 23.30% | 16 |
| front-057-arcade-full-afternoon | Expanded Split-Border | 5,883 | 5,049 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 6,099 / 0 | 0.00% | 0 |
| front-057-arcade-full-afternoon | Orientation-only | 5,883 | 5,049 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 6,099 / 0 | 0.00% | 0 |
| front-057-arcade-full-afternoon | Full-grid ownership | 5,883 | 5,049 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 6,099 / 0 | 0.00% | 0 |
| front-057-arcade-full-afternoon | Source-only size check | 5,883 | 5,049 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 6,099 / 0 | 0.00% | 0 |
| front-058-sawtooth-full-afternoon | Expanded Split-Border | 163 | 161 | 20 | 25 | 25 | 0 | 0 (0.0%) | 0 | 1,526 | 61 / 88 / 1,465 | 7.28% | 0 |
| front-058-sawtooth-full-afternoon | Orientation-only | 163 | 161 | 20 | 25 | 89 | 64 | 0 (0.0%) | 0 | 1,526 | 61 / 88 / 1,465 | 7.28% | 0 |
| front-058-sawtooth-full-afternoon | Full-grid ownership | 163 | 161 | 20 | 25 | 89 | 64 | 0 (0.0%) | 0 | 1,526 | 61 / 88 / 1,465 | 7.28% | 0 |
| front-058-sawtooth-full-afternoon | Source-only size check | 163 | 161 | 20 | 25 | 89 | 64 | 0 (0.0%) | 0 | 1,526 | 61 / 88 / 1,465 | 7.28% | 0 |
| front-059-skybridge-full-afternoon | Expanded Split-Border | 612 | 602 | 48 | 178 | 178 | 178 | 51 (8.3%) | 24 | 177 | 104 / 520 / 73 | 25.97% | 10 |
| front-059-skybridge-full-afternoon | Orientation-only | 612 | 602 | 48 | 178 | 178 | 178 | 51 (8.3%) | 24 | 177 | 104 / 520 / 73 | 25.97% | 10 |
| front-059-skybridge-full-afternoon | Full-grid ownership | 612 | 602 | 48 | 178 | 178 | 178 | 51 (8.3%) | 24 | 177 | 104 / 520 / 73 | 25.97% | 10 |
| front-059-skybridge-full-afternoon | Source-only size check | 612 | 602 | 48 | 178 | 178 | 178 | 51 (8.3%) | 24 | 177 | 104 / 520 / 73 | 25.97% | 10 |
| front-060-terrace-full-afternoon | Expanded Split-Border | 3,207 | 3,116 | 0 | 341 | 341 | 341 | 341 (10.6%) | 71 | 2,133 | 876 / 2,588 / 1,257 | 31.30% | 138 |
| front-060-terrace-full-afternoon | Orientation-only | 3,207 | 3,116 | 0 | 341 | 341 | 341 | 341 (10.6%) | 71 | 2,133 | 876 / 2,588 / 1,257 | 31.30% | 138 |
| front-060-terrace-full-afternoon | Full-grid ownership | 3,207 | 3,116 | 0 | 341 | 341 | 341 | 341 (10.6%) | 71 | 2,133 | 876 / 2,588 / 1,257 | 31.30% | 138 |
| front-060-terrace-full-afternoon | Source-only size check | 3,207 | 3,116 | 0 | 341 | 341 | 341 | 341 (10.6%) | 71 | 2,133 | 876 / 2,588 / 1,257 | 31.30% | 138 |
| front-061-portico-full-afternoon | Expanded Split-Border | 198 | 190 | 13 | 53 | 53 | 53 | 0 (0.0%) | 0 | 972 | 52 / 137 / 920 | 8.96% | 0 |
| front-061-portico-full-afternoon | Orientation-only | 198 | 190 | 13 | 53 | 67 | 67 | 0 (0.0%) | 0 | 972 | 52 / 137 / 920 | 8.96% | 0 |
| front-061-portico-full-afternoon | Full-grid ownership | 198 | 190 | 13 | 53 | 67 | 67 | 0 (0.0%) | 0 | 972 | 52 / 137 / 920 | 8.96% | 0 |
| front-061-portico-full-afternoon | Source-only size check | 198 | 190 | 13 | 53 | 67 | 67 | 0 (0.0%) | 0 | 972 | 52 / 137 / 920 | 8.96% | 0 |
| front-062-bell-tower-full-afternoon | Expanded Split-Border | 328 | 315 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 3,073 | 130 / 199 / 2,943 | 7.64% | 1 |
| front-062-bell-tower-full-afternoon | Orientation-only | 328 | 315 | 0 | 0 | 138 | 138 | 138 (42.1%) | 39 | 197 | 130 / 199 / 67 | 49.43% | 39 |
| front-062-bell-tower-full-afternoon | Full-grid ownership | 328 | 315 | 0 | 0 | 138 | 138 | 138 (42.1%) | 39 | 197 | 130 / 199 / 67 | 49.43% | 39 |
| front-062-bell-tower-full-afternoon | Source-only size check | 328 | 315 | 0 | 0 | 138 | 138 | 138 (42.1%) | 39 | 197 | 130 / 199 / 67 | 49.43% | 39 |
| front-063-viaduct-full-afternoon | Expanded Split-Border | 4,512 | 4,247 | 5 | 264 | 264 | 0 | 0 (0.0%) | 0 | 0 | 0 / 4,567 / 0 | 0.00% | 0 |
| front-063-viaduct-full-afternoon | Orientation-only | 4,512 | 4,247 | 5 | 264 | 264 | 0 | 0 (0.0%) | 0 | 0 | 0 / 4,567 / 0 | 0.00% | 0 |
| front-063-viaduct-full-afternoon | Full-grid ownership | 4,512 | 4,247 | 5 | 264 | 264 | 0 | 0 (0.0%) | 0 | 0 | 0 / 4,567 / 0 | 0.00% | 0 |
| front-063-viaduct-full-afternoon | Source-only size check | 4,512 | 4,247 | 5 | 264 | 264 | 0 | 0 (0.0%) | 0 | 0 | 0 / 4,567 / 0 | 0.00% | 0 |
| front-064-observatory-full-afternoon | Expanded Split-Border | 72 | 68 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 3,796 | 28 / 38 / 3,768 | 1.45% | 0 |
| front-064-observatory-full-afternoon | Orientation-only | 72 | 68 | 0 | 0 | 32 | 32 | 0 (0.0%) | 0 | 40 | 25 / 41 / 15 | 47.17% | 3 |
| front-064-observatory-full-afternoon | Full-grid ownership | 72 | 68 | 0 | 0 | 32 | 32 | 32 (44.4%) | 23 | 33 | 28 / 38 / 5 | 56.57% | 23 |
| front-064-observatory-full-afternoon | Source-only size check | 72 | 68 | 0 | 0 | 32 | 32 | 32 (44.4%) | 23 | 33 | 28 / 38 / 5 | 56.57% | 23 |
| front-065-gatehouse-full-afternoon | Expanded Split-Border | 1,061 | 999 | 25 | 138 | 138 | 138 | 0 (0.0%) | 0 | 978 | 210 / 800 / 768 | 21.13% | 11 |
| front-065-gatehouse-full-afternoon | Orientation-only | 1,061 | 999 | 25 | 138 | 138 | 138 | 0 (0.0%) | 0 | 978 | 210 / 800 / 768 | 21.13% | 11 |
| front-065-gatehouse-full-afternoon | Full-grid ownership | 1,061 | 999 | 25 | 138 | 138 | 138 | 0 (0.0%) | 0 | 978 | 210 / 800 / 768 | 21.13% | 11 |
| front-065-gatehouse-full-afternoon | Source-only size check | 1,061 | 999 | 25 | 138 | 138 | 138 | 0 (0.0%) | 0 | 978 | 210 / 800 / 768 | 21.13% | 11 |
| front-066-gabled-hall-full-afternoon | Expanded Split-Border | 3,603 | 3,434 | 8 | 382 | 382 | 382 | 106 (2.9%) | 13 | 1,486 | 597 / 2,953 / 889 | 23.71% | 34 |
| front-066-gabled-hall-full-afternoon | Orientation-only | 3,603 | 3,434 | 8 | 382 | 382 | 382 | 106 (2.9%) | 13 | 1,486 | 597 / 2,953 / 889 | 23.71% | 34 |
| front-066-gabled-hall-full-afternoon | Full-grid ownership | 3,603 | 3,434 | 8 | 382 | 382 | 382 | 106 (2.9%) | 13 | 1,486 | 597 / 2,953 / 889 | 23.71% | 34 |
| front-066-gabled-hall-full-afternoon | Source-only size check | 3,603 | 3,434 | 8 | 382 | 382 | 382 | 106 (2.9%) | 13 | 1,486 | 597 / 2,953 / 889 | 23.71% | 34 |
| front-067-crane-full-afternoon | Expanded Split-Border | 56 | 56 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 51 / 0 | 0.00% | 0 |
| front-067-crane-full-afternoon | Orientation-only | 56 | 56 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 51 / 0 | 0.00% | 0 |
| front-067-crane-full-afternoon | Full-grid ownership | 56 | 56 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 51 / 0 | 0.00% | 0 |
| front-067-crane-full-afternoon | Source-only size check | 56 | 56 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 51 / 0 | 0.00% | 0 |
| front-068-water-tower-full-afternoon | Expanded Split-Border | 585 | 576 | 38 | 172 | 172 | 172 | 125 (21.4%) | 74 | 432 | 259 / 351 / 173 | 49.71% | 88 |
| front-068-water-tower-full-afternoon | Orientation-only | 585 | 576 | 38 | 172 | 172 | 172 | 125 (21.4%) | 74 | 432 | 259 / 351 / 173 | 49.71% | 88 |
| front-068-water-tower-full-afternoon | Full-grid ownership | 585 | 576 | 38 | 172 | 172 | 172 | 125 (21.4%) | 74 | 432 | 259 / 351 / 173 | 49.71% | 88 |
| front-068-water-tower-full-afternoon | Source-only size check | 585 | 576 | 38 | 172 | 172 | 172 | 125 (21.4%) | 74 | 432 | 259 / 351 / 173 | 49.71% | 88 |
| front-069-windmill-full-afternoon | Expanded Split-Border | 1,762 | 1,678 | 0 | 285 | 285 | 285 | 285 (16.2%) | 65 | 1,769 | 998 / 663 / 771 | 58.19% | 92 |
| front-069-windmill-full-afternoon | Orientation-only | 1,762 | 1,678 | 0 | 285 | 285 | 285 | 285 (16.2%) | 65 | 1,769 | 998 / 663 / 771 | 58.19% | 92 |
| front-069-windmill-full-afternoon | Full-grid ownership | 1,762 | 1,678 | 0 | 285 | 285 | 285 | 285 (16.2%) | 65 | 1,769 | 998 / 663 / 771 | 58.19% | 92 |
| front-069-windmill-full-afternoon | Source-only size check | 1,762 | 1,678 | 0 | 285 | 285 | 285 | 285 (16.2%) | 65 | 1,769 | 998 / 663 / 771 | 58.19% | 92 |
| front-070-vault-full-afternoon | Expanded Split-Border | 127 | 127 | 32 | 62 | 62 | 49 | 0 (0.0%) | 0 | 829 | 28 / 110 / 801 | 5.79% | 3 |
| front-070-vault-full-afternoon | Orientation-only | 127 | 127 | 32 | 62 | 68 | 55 | 0 (0.0%) | 0 | 192 | 26 / 112 / 166 | 15.76% | 0 |
| front-070-vault-full-afternoon | Full-grid ownership | 127 | 127 | 32 | 62 | 68 | 55 | 6 (4.7%) | 6 | 6 | 6 / 132 / 0 | 8.33% | 6 |
| front-070-vault-full-afternoon | Source-only size check | 127 | 127 | 32 | 62 | 68 | 55 | 6 (4.7%) | 6 | 6 | 6 / 132 / 0 | 8.33% | 6 |
| front-071-arcade-full-afternoon | Expanded Split-Border | 505 | 495 | 51 | 179 | 179 | 167 | 114 (22.6%) | 53 | 187 | 127 / 337 / 60 | 39.02% | 56 |
| front-071-arcade-full-afternoon | Orientation-only | 505 | 495 | 51 | 179 | 179 | 167 | 114 (22.6%) | 53 | 187 | 127 / 337 / 60 | 39.02% | 56 |
| front-071-arcade-full-afternoon | Full-grid ownership | 505 | 495 | 51 | 179 | 179 | 167 | 114 (22.6%) | 53 | 187 | 127 / 337 / 60 | 39.02% | 56 |
| front-071-arcade-full-afternoon | Source-only size check | 505 | 495 | 51 | 179 | 179 | 167 | 114 (22.6%) | 53 | 187 | 127 / 337 / 60 | 39.02% | 56 |
| front-072-sawtooth-full-afternoon | Expanded Split-Border | 4,107 | 3,289 | 6 | 352 | 352 | 352 | 352 (8.6%) | 116 | 3,100 | 1,164 / 2,874 / 1,936 | 32.61% | 111 |
| front-072-sawtooth-full-afternoon | Orientation-only | 4,107 | 3,289 | 6 | 352 | 352 | 352 | 352 (8.6%) | 116 | 3,100 | 1,164 / 2,874 / 1,936 | 32.61% | 111 |
| front-072-sawtooth-full-afternoon | Full-grid ownership | 4,107 | 3,289 | 6 | 352 | 352 | 352 | 352 (8.6%) | 116 | 3,100 | 1,164 / 2,874 / 1,936 | 32.61% | 111 |
| front-072-sawtooth-full-afternoon | Source-only size check | 4,107 | 3,289 | 6 | 352 | 352 | 352 | 352 (8.6%) | 116 | 3,100 | 1,164 / 2,874 / 1,936 | 32.61% | 111 |
| front-073-skybridge-full-afternoon | Expanded Split-Border | 102 | 101 | 20 | 31 | 31 | 31 | 0 (0.0%) | 0 | 103 | 28 / 69 / 75 | 28.00% | 0 |
| front-073-skybridge-full-afternoon | Orientation-only | 102 | 101 | 20 | 31 | 31 | 31 | 0 (0.0%) | 0 | 103 | 28 / 69 / 75 | 28.00% | 0 |
| front-073-skybridge-full-afternoon | Full-grid ownership | 102 | 101 | 20 | 31 | 31 | 31 | 0 (0.0%) | 0 | 103 | 28 / 69 / 75 | 28.00% | 0 |
| front-073-skybridge-full-afternoon | Source-only size check | 102 | 101 | 20 | 31 | 31 | 31 | 0 (0.0%) | 0 | 103 | 28 / 69 / 75 | 28.00% | 0 |
| front-074-terrace-full-afternoon | Expanded Split-Border | 412 | 390 | 15 | 110 | 110 | 110 | 110 (26.7%) | 41 | 362 | 160 / 281 / 202 | 39.85% | 25 |
| front-074-terrace-full-afternoon | Orientation-only | 412 | 390 | 15 | 110 | 110 | 110 | 110 (26.7%) | 41 | 362 | 160 / 281 / 202 | 39.85% | 25 |
| front-074-terrace-full-afternoon | Full-grid ownership | 412 | 390 | 15 | 110 | 110 | 110 | 110 (26.7%) | 41 | 362 | 160 / 281 / 202 | 39.85% | 25 |
| front-074-terrace-full-afternoon | Source-only size check | 412 | 390 | 15 | 110 | 110 | 110 | 110 (26.7%) | 41 | 362 | 160 / 281 / 202 | 39.85% | 25 |
| front-075-portico-full-afternoon | Expanded Split-Border | 4,820 | 4,687 | 77 | 984 | 984 | 800 | 331 (6.9%) | 159 | 1,523 | 968 / 4,005 / 555 | 29.80% | 368 |
| front-075-portico-full-afternoon | Orientation-only | 4,820 | 4,687 | 77 | 984 | 530 | 346 | 178 (3.7%) | 91 | 754 | 507 / 4,466 / 247 | 17.71% | 124 |
| front-075-portico-full-afternoon | Full-grid ownership | 4,820 | 4,687 | 77 | 984 | 530 | 346 | 0 (0.0%) | 0 | 279 | 256 / 4,717 / 23 | 9.75% | 0 |
| front-075-portico-full-afternoon | Source-only size check | 4,820 | 4,687 | 77 | 984 | 530 | 346 | 178 (3.7%) | 91 | 754 | 507 / 4,466 / 247 | 17.71% | 124 |
| front-076-bell-tower-full-afternoon | Expanded Split-Border | 117 | 115 | 0 | 59 | 59 | 59 | 16 (13.7%) | 5 | 31 | 31 / 111 / 0 | 35.84% | 11 |
| front-076-bell-tower-full-afternoon | Orientation-only | 117 | 115 | 0 | 59 | 59 | 59 | 16 (13.7%) | 5 | 31 | 31 / 111 / 0 | 35.84% | 11 |
| front-076-bell-tower-full-afternoon | Full-grid ownership | 117 | 115 | 0 | 59 | 59 | 59 | 16 (13.7%) | 5 | 31 | 31 / 111 / 0 | 35.84% | 11 |
| front-076-bell-tower-full-afternoon | Source-only size check | 117 | 115 | 0 | 59 | 59 | 59 | 16 (13.7%) | 5 | 31 | 31 / 111 / 0 | 35.84% | 11 |
| front-077-viaduct-full-afternoon | Expanded Split-Border | 520 | 511 | 113 | 173 | 173 | 39 | 36 (6.9%) | 3 | 135 | 100 / 356 / 35 | 33.84% | 9 |
| front-077-viaduct-full-afternoon | Orientation-only | 520 | 511 | 113 | 173 | 173 | 39 | 36 (6.9%) | 3 | 135 | 100 / 356 / 35 | 33.84% | 9 |
| front-077-viaduct-full-afternoon | Full-grid ownership | 520 | 511 | 113 | 173 | 173 | 39 | 36 (6.9%) | 3 | 135 | 100 / 356 / 35 | 33.84% | 9 |
| front-077-viaduct-full-afternoon | Source-only size check | 520 | 511 | 113 | 173 | 173 | 39 | 36 (6.9%) | 3 | 135 | 100 / 356 / 35 | 33.84% | 9 |
| front-078-observatory-full-afternoon | Expanded Split-Border | 2,746 | 2,665 | 29 | 241 | 241 | 241 | 241 (8.8%) | 126 | 2,187 | 1,090 / 1,869 / 1,097 | 42.36% | 892 |
| front-078-observatory-full-afternoon | Orientation-only | 2,746 | 2,665 | 29 | 241 | 241 | 241 | 241 (8.8%) | 126 | 2,187 | 1,090 / 1,869 / 1,097 | 42.36% | 892 |
| front-078-observatory-full-afternoon | Full-grid ownership | 2,746 | 2,665 | 29 | 241 | 241 | 241 | 241 (8.8%) | 126 | 2,187 | 1,090 / 1,869 / 1,097 | 42.36% | 892 |
| front-078-observatory-full-afternoon | Source-only size check | 2,746 | 2,665 | 29 | 241 | 241 | 241 | 241 (8.8%) | 126 | 2,187 | 1,090 / 1,869 / 1,097 | 42.36% | 892 |
| front-079-gatehouse-full-afternoon | Expanded Split-Border | 145 | 142 | 13 | 18 | 18 | 18 | 0 (0.0%) | 0 | 1,568 | 26 / 99 / 1,542 | 3.07% | 0 |
| front-079-gatehouse-full-afternoon | Orientation-only | 145 | 142 | 13 | 18 | 40 | 40 | 0 (0.0%) | 0 | 168 | 42 / 83 / 126 | 28.67% | 3 |
| front-079-gatehouse-full-afternoon | Full-grid ownership | 145 | 142 | 13 | 18 | 40 | 40 | 11 (7.6%) | 11 | 11 | 11 / 114 / 0 | 16.18% | 11 |
| front-079-gatehouse-full-afternoon | Source-only size check | 145 | 142 | 13 | 18 | 40 | 40 | 11 (7.6%) | 11 | 11 | 11 / 114 / 0 | 16.18% | 11 |
| front-080-gabled-hall-full-afternoon | Expanded Split-Border | 962 | 928 | 19 | 220 | 220 | 220 | 129 (13.4%) | 41 | 311 | 158 / 741 / 153 | 26.12% | 9 |
| front-080-gabled-hall-full-afternoon | Orientation-only | 962 | 928 | 19 | 220 | 220 | 220 | 129 (13.4%) | 41 | 311 | 158 / 741 / 153 | 26.12% | 9 |
| front-080-gabled-hall-full-afternoon | Full-grid ownership | 962 | 928 | 19 | 220 | 220 | 220 | 129 (13.4%) | 41 | 311 | 158 / 741 / 153 | 26.12% | 9 |
| front-080-gabled-hall-full-afternoon | Source-only size check | 962 | 928 | 19 | 220 | 220 | 220 | 129 (13.4%) | 41 | 311 | 158 / 741 / 153 | 26.12% | 9 |
| front-081-crane-full-afternoon | Expanded Split-Border | 1,821 | 1,747 | 1 | 280 | 280 | 280 | 220 (12.1%) | 41 | 897 | 737 / 1,346 / 160 | 49.46% | 85 |
| front-081-crane-full-afternoon | Orientation-only | 1,821 | 1,747 | 1 | 280 | 280 | 280 | 220 (12.1%) | 41 | 897 | 737 / 1,346 / 160 | 49.46% | 85 |
| front-081-crane-full-afternoon | Full-grid ownership | 1,821 | 1,747 | 1 | 280 | 280 | 280 | 220 (12.1%) | 41 | 897 | 737 / 1,346 / 160 | 49.46% | 85 |
| front-081-crane-full-afternoon | Source-only size check | 1,821 | 1,747 | 1 | 280 | 280 | 280 | 220 (12.1%) | 41 | 897 | 737 / 1,346 / 160 | 49.46% | 85 |
| front-082-water-tower-full-afternoon | Expanded Split-Border | 103 | 103 | 5 | 6 | 6 | 6 | 3 (2.9%) | 3 | 5 | 5 / 82 / 0 | 10.87% | 1 |
| front-082-water-tower-full-afternoon | Orientation-only | 103 | 103 | 5 | 6 | 6 | 6 | 3 (2.9%) | 3 | 5 | 5 / 82 / 0 | 10.87% | 1 |
| front-082-water-tower-full-afternoon | Full-grid ownership | 103 | 103 | 5 | 6 | 6 | 6 | 3 (2.9%) | 3 | 5 | 5 / 82 / 0 | 10.87% | 1 |
| front-082-water-tower-full-afternoon | Source-only size check | 103 | 103 | 5 | 6 | 6 | 6 | 3 (2.9%) | 3 | 5 | 5 / 82 / 0 | 10.87% | 1 |
| front-083-windmill-full-afternoon | Expanded Split-Border | 337 | 321 | 4 | 45 | 45 | 45 | 41 (12.2%) | 22 | 182 | 79 / 212 / 103 | 33.40% | 14 |
| front-083-windmill-full-afternoon | Orientation-only | 337 | 321 | 4 | 45 | 45 | 45 | 41 (12.2%) | 22 | 182 | 79 / 212 / 103 | 33.40% | 14 |
| front-083-windmill-full-afternoon | Full-grid ownership | 337 | 321 | 4 | 45 | 45 | 45 | 41 (12.2%) | 22 | 182 | 79 / 212 / 103 | 33.40% | 14 |
| front-083-windmill-full-afternoon | Source-only size check | 337 | 321 | 4 | 45 | 45 | 45 | 41 (12.2%) | 22 | 182 | 79 / 212 / 103 | 33.40% | 14 |
| front-084-vault-full-afternoon | Expanded Split-Border | 2,633 | 2,488 | 2 | 51 | 51 | 51 | 51 (1.9%) | 8 | 581 | 289 / 3,365 / 292 | 13.65% | 17 |
| front-084-vault-full-afternoon | Orientation-only | 2,633 | 2,488 | 2 | 51 | 51 | 51 | 51 (1.9%) | 8 | 581 | 289 / 3,365 / 292 | 13.65% | 17 |
| front-084-vault-full-afternoon | Full-grid ownership | 2,633 | 2,488 | 2 | 51 | 51 | 51 | 51 (1.9%) | 8 | 581 | 289 / 3,365 / 292 | 13.65% | 17 |
| front-084-vault-full-afternoon | Source-only size check | 2,633 | 2,488 | 2 | 51 | 51 | 51 | 51 (1.9%) | 8 | 581 | 289 / 3,365 / 292 | 13.65% | 17 |
| front-085-arcade-full-afternoon | Expanded Split-Border | 194 | 191 | 15 | 57 | 57 | 48 | 48 (24.7%) | 32 | 59 | 52 / 130 / 7 | 43.15% | 33 |
| front-085-arcade-full-afternoon | Orientation-only | 194 | 191 | 15 | 57 | 57 | 48 | 48 (24.7%) | 32 | 59 | 52 / 130 / 7 | 43.15% | 33 |
| front-085-arcade-full-afternoon | Full-grid ownership | 194 | 191 | 15 | 57 | 57 | 48 | 48 (24.7%) | 32 | 59 | 52 / 130 / 7 | 43.15% | 33 |
| front-085-arcade-full-afternoon | Source-only size check | 194 | 191 | 15 | 57 | 57 | 48 | 48 (24.7%) | 32 | 59 | 52 / 130 / 7 | 43.15% | 33 |
| front-086-sawtooth-full-afternoon | Expanded Split-Border | 373 | 368 | 19 | 68 | 68 | 68 | 41 (11.0%) | 21 | 137 | 106 / 240 / 31 | 43.89% | 41 |
| front-086-sawtooth-full-afternoon | Orientation-only | 373 | 368 | 19 | 68 | 68 | 68 | 41 (11.0%) | 21 | 137 | 106 / 240 / 31 | 43.89% | 41 |
| front-086-sawtooth-full-afternoon | Full-grid ownership | 373 | 368 | 19 | 68 | 68 | 68 | 41 (11.0%) | 21 | 137 | 106 / 240 / 31 | 43.89% | 41 |
| front-086-sawtooth-full-afternoon | Source-only size check | 373 | 368 | 19 | 68 | 68 | 68 | 41 (11.0%) | 21 | 137 | 106 / 240 / 31 | 43.89% | 41 |
| front-087-skybridge-full-afternoon | Expanded Split-Border | 3,372 | 3,167 | 12 | 288 | 288 | 288 | 288 (8.5%) | 60 | 1,238 | 778 / 3,021 / 460 | 30.89% | 98 |
| front-087-skybridge-full-afternoon | Orientation-only | 3,372 | 3,167 | 12 | 288 | 288 | 288 | 288 (8.5%) | 60 | 1,238 | 778 / 3,021 / 460 | 30.89% | 98 |
| front-087-skybridge-full-afternoon | Full-grid ownership | 3,372 | 3,167 | 12 | 288 | 288 | 288 | 288 (8.5%) | 60 | 1,238 | 778 / 3,021 / 460 | 30.89% | 98 |
| front-087-skybridge-full-afternoon | Source-only size check | 3,372 | 3,167 | 12 | 288 | 288 | 288 | 288 (8.5%) | 60 | 1,238 | 778 / 3,021 / 460 | 30.89% | 98 |
| front-088-terrace-full-afternoon | Expanded Split-Border | 155 | 149 | 7 | 83 | 83 | 83 | 58 (37.4%) | 24 | 66 | 66 / 101 / 0 | 56.65% | 25 |
| front-088-terrace-full-afternoon | Orientation-only | 155 | 149 | 7 | 83 | 83 | 83 | 58 (37.4%) | 24 | 66 | 66 / 101 / 0 | 56.65% | 25 |
| front-088-terrace-full-afternoon | Full-grid ownership | 155 | 149 | 7 | 83 | 83 | 83 | 58 (37.4%) | 24 | 66 | 66 / 101 / 0 | 56.65% | 25 |
| front-088-terrace-full-afternoon | Source-only size check | 155 | 149 | 7 | 83 | 83 | 83 | 58 (37.4%) | 24 | 66 | 66 / 101 / 0 | 56.65% | 25 |
| front-089-portico-full-afternoon | Expanded Split-Border | 1,022 | 986 | 70 | 280 | 280 | 280 | 91 (8.9%) | 56 | 204 | 157 / 845 / 47 | 26.04% | 91 |
| front-089-portico-full-afternoon | Orientation-only | 1,022 | 986 | 70 | 280 | 280 | 280 | 91 (8.9%) | 56 | 204 | 157 / 845 / 47 | 26.04% | 91 |
| front-089-portico-full-afternoon | Full-grid ownership | 1,022 | 986 | 70 | 280 | 280 | 280 | 91 (8.9%) | 56 | 204 | 157 / 845 / 47 | 26.04% | 91 |
| front-089-portico-full-afternoon | Source-only size check | 1,022 | 986 | 70 | 280 | 280 | 280 | 91 (8.9%) | 56 | 204 | 157 / 845 / 47 | 26.04% | 91 |
| front-090-bell-tower-full-afternoon | Expanded Split-Border | 3,081 | 2,994 | 0 | 67 | 67 | 67 | 67 (2.2%) | 24 | 595 | 553 / 2,644 / 42 | 29.17% | 101 |
| front-090-bell-tower-full-afternoon | Orientation-only | 3,081 | 2,994 | 0 | 67 | 67 | 67 | 67 (2.2%) | 24 | 595 | 553 / 2,644 / 42 | 29.17% | 101 |
| front-090-bell-tower-full-afternoon | Full-grid ownership | 3,081 | 2,994 | 0 | 67 | 67 | 67 | 67 (2.2%) | 24 | 595 | 553 / 2,644 / 42 | 29.17% | 101 |
| front-090-bell-tower-full-afternoon | Source-only size check | 3,081 | 2,994 | 0 | 67 | 67 | 67 | 67 (2.2%) | 24 | 595 | 553 / 2,644 / 42 | 29.17% | 101 |
| front-091-viaduct-full-afternoon | Expanded Split-Border | 158 | 155 | 13 | 87 | 87 | 87 | 55 (34.8%) | 42 | 55 | 55 / 104 / 0 | 51.40% | 42 |
| front-091-viaduct-full-afternoon | Orientation-only | 158 | 155 | 13 | 87 | 87 | 87 | 55 (34.8%) | 42 | 55 | 55 / 104 / 0 | 51.40% | 42 |
| front-091-viaduct-full-afternoon | Full-grid ownership | 158 | 155 | 13 | 87 | 87 | 87 | 55 (34.8%) | 42 | 55 | 55 / 104 / 0 | 51.40% | 42 |
| front-091-viaduct-full-afternoon | Source-only size check | 158 | 155 | 13 | 87 | 87 | 87 | 55 (34.8%) | 42 | 55 | 55 / 104 / 0 | 51.40% | 42 |
| front-092-observatory-full-afternoon | Expanded Split-Border | 617 | 582 | 108 | 202 | 202 | 202 | 0 (0.0%) | 0 | 370 | 121 / 508 / 249 | 24.22% | 5 |
| front-092-observatory-full-afternoon | Orientation-only | 617 | 582 | 108 | 202 | 278 | 278 | 74 (12.0%) | 22 | 192 | 165 / 464 / 27 | 40.19% | 31 |
| front-092-observatory-full-afternoon | Full-grid ownership | 617 | 582 | 108 | 202 | 278 | 278 | 74 (12.0%) | 22 | 192 | 165 / 464 / 27 | 40.19% | 31 |
| front-092-observatory-full-afternoon | Source-only size check | 617 | 582 | 108 | 202 | 278 | 278 | 74 (12.0%) | 22 | 192 | 165 / 464 / 27 | 40.19% | 31 |
| front-093-gatehouse-full-afternoon | Expanded Split-Border | 4,129 | 4,023 | 0 | 458 | 458 | 458 | 458 (11.1%) | 30 | 2,547 | 1,147 / 3,466 / 1,400 | 32.04% | 87 |
| front-093-gatehouse-full-afternoon | Orientation-only | 4,129 | 4,023 | 0 | 458 | 458 | 458 | 458 (11.1%) | 30 | 2,547 | 1,147 / 3,466 / 1,400 | 32.04% | 87 |
| front-093-gatehouse-full-afternoon | Full-grid ownership | 4,129 | 4,023 | 0 | 458 | 458 | 458 | 458 (11.1%) | 30 | 2,547 | 1,147 / 3,466 / 1,400 | 32.04% | 87 |
| front-093-gatehouse-full-afternoon | Source-only size check | 4,129 | 4,023 | 0 | 458 | 458 | 458 | 458 (11.1%) | 30 | 2,547 | 1,147 / 3,466 / 1,400 | 32.04% | 87 |
| front-094-gabled-hall-full-afternoon | Expanded Split-Border | 80 | 75 | 0 | 22 | 22 | 22 | 0 (0.0%) | 0 | 1,584 | 26 / 38 / 1,558 | 3.16% | 4 |
| front-094-gabled-hall-full-afternoon | Orientation-only | 80 | 75 | 0 | 22 | 33 | 33 | 0 (0.0%) | 0 | 485 | 26 / 38 / 459 | 9.47% | 1 |
| front-094-gabled-hall-full-afternoon | Full-grid ownership | 80 | 75 | 0 | 22 | 33 | 33 | 11 (13.8%) | 7 | 11 | 11 / 53 / 0 | 29.33% | 7 |
| front-094-gabled-hall-full-afternoon | Source-only size check | 80 | 75 | 0 | 22 | 33 | 33 | 11 (13.8%) | 7 | 11 | 11 / 53 / 0 | 29.33% | 7 |
| front-095-crane-full-afternoon | Expanded Split-Border | 296 | 287 | 3 | 52 | 52 | 52 | 40 (13.5%) | 15 | 115 | 84 / 249 / 31 | 37.50% | 26 |
| front-095-crane-full-afternoon | Orientation-only | 296 | 287 | 3 | 52 | 52 | 52 | 40 (13.5%) | 15 | 115 | 84 / 249 / 31 | 37.50% | 26 |
| front-095-crane-full-afternoon | Full-grid ownership | 296 | 287 | 3 | 52 | 52 | 52 | 40 (13.5%) | 15 | 115 | 84 / 249 / 31 | 37.50% | 26 |
| front-095-crane-full-afternoon | Source-only size check | 296 | 287 | 3 | 52 | 52 | 52 | 40 (13.5%) | 15 | 115 | 84 / 249 / 31 | 37.50% | 26 |
| front-096-water-tower-full-afternoon | Expanded Split-Border | 1,961 | 1,925 | 13 | 0 | 0 | 0 | 0 (0.0%) | 0 | 158 | 158 / 1,746 / 0 | 15.32% | 12 |
| front-096-water-tower-full-afternoon | Orientation-only | 1,961 | 1,925 | 13 | 0 | 0 | 0 | 0 (0.0%) | 0 | 158 | 158 / 1,746 / 0 | 15.32% | 12 |
| front-096-water-tower-full-afternoon | Full-grid ownership | 1,961 | 1,925 | 13 | 0 | 0 | 0 | 0 (0.0%) | 0 | 158 | 158 / 1,746 / 0 | 15.32% | 12 |
| front-096-water-tower-full-afternoon | Source-only size check | 1,961 | 1,925 | 13 | 0 | 0 | 0 | 0 (0.0%) | 0 | 158 | 158 / 1,746 / 0 | 15.32% | 12 |
| front-097-windmill-full-afternoon | Expanded Split-Border | 63 | 63 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 96 | 36 / 22 / 60 | 46.75% | 1 |
| front-097-windmill-full-afternoon | Orientation-only | 63 | 63 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 96 | 36 / 22 / 60 | 46.75% | 1 |
| front-097-windmill-full-afternoon | Full-grid ownership | 63 | 63 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 96 | 36 / 22 / 60 | 46.75% | 1 |
| front-097-windmill-full-afternoon | Source-only size check | 63 | 63 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 96 | 36 / 22 / 60 | 46.75% | 1 |
| front-098-vault-full-afternoon | Expanded Split-Border | 314 | 305 | 10 | 45 | 45 | 45 | 0 (0.0%) | 0 | 182 | 27 / 341 / 155 | 9.82% | 0 |
| front-098-vault-full-afternoon | Orientation-only | 314 | 305 | 10 | 45 | 45 | 45 | 0 (0.0%) | 0 | 182 | 27 / 341 / 155 | 9.82% | 0 |
| front-098-vault-full-afternoon | Full-grid ownership | 314 | 305 | 10 | 45 | 45 | 45 | 0 (0.0%) | 0 | 182 | 27 / 341 / 155 | 9.82% | 0 |
| front-098-vault-full-afternoon | Source-only size check | 314 | 305 | 10 | 45 | 45 | 45 | 0 (0.0%) | 0 | 182 | 27 / 341 / 155 | 9.82% | 0 |
| front-099-arcade-full-afternoon | Expanded Split-Border | 5,183 | 4,998 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-099-arcade-full-afternoon | Orientation-only | 5,183 | 4,998 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-099-arcade-full-afternoon | Full-grid ownership | 5,183 | 4,998 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-099-arcade-full-afternoon | Source-only size check | 5,183 | 4,998 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-100-sawtooth-full-afternoon | Expanded Split-Border | 75 | 75 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 3,237 | 25 / 44 / 3,212 | 1.51% | 0 |
| front-100-sawtooth-full-afternoon | Orientation-only | 75 | 75 | 0 | 0 | 44 | 44 | 23 (30.7%) | 13 | 23 | 23 / 46 / 0 | 50.00% | 13 |
| front-100-sawtooth-full-afternoon | Full-grid ownership | 75 | 75 | 0 | 0 | 44 | 44 | 23 (30.7%) | 13 | 23 | 23 / 46 / 0 | 50.00% | 13 |
| front-100-sawtooth-full-afternoon | Source-only size check | 75 | 75 | 0 | 0 | 44 | 44 | 23 (30.7%) | 13 | 23 | 23 / 46 / 0 | 50.00% | 13 |
