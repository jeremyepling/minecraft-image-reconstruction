# Fixed Front 100 noon, harmonic grids and size check

Measured 100 screenshots. Fixture SHA-256 `45a1ea6ff7e7ee3059a822201616e9acac8ccaf53e866c4fe09ec516d897440c`. [Measurement definitions](stage-dropoff.md)

## Pooled results

| Role | Run | Disposition | Visible | Masked | Seed | Expanded | Split eligible | Oriented wall | Visible wall faces matched | Matched face IDs | Packed blocks | Strict correct / missed / extra | Strict placement F1 | Facade placement F1 | Strict XYZ + ID F1 | Facade XYZ + ID F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Baseline | Expanded Split-Border | Current default | 135,897 | 128,146 | 1,836 | 16,302 | 16,302 | 15,474 | 8,633 (6.4%) | 3,341 | 78,694 | 25,960 / 115,612 / 52,734 | 23.57% | 24.66% | 4.67% | 4.89% |
| Challenger | Orientation-only | Retained challenger | 135,897 | 128,146 | 1,836 | 16,302 | 18,627 | 17,799 | 10,783 (7.9%) | 4,655 | 49,949 | 25,851 / 115,721 / 24,098 | 27.00% | 28.45% | 6.81% | 7.18% |
| Challenger | Full-grid ownership | Retained challenger | 135,897 | 128,146 | 1,836 | 16,302 | 18,627 | 17,799 | 10,830 (8.0%) | 4,680 | 48,505 | 25,778 / 115,794 / 22,727 | 27.12% | 28.60% | 6.88% | 7.26% |
| Experiment | Source-only size check | Experimental | 135,897 | 128,146 | 1,836 | 16,302 | 18,627 | 17,799 | 10,830 (8.0%) | 4,680 | 48,505 | 25,778 / 115,794 / 22,727 | 27.12% | 28.60% | 6.88% | 7.26% |

## Each screenshot and run

| Build and view | Run | Visible | Masked | Seed | Expanded | Split eligible | Oriented wall | Visible wall faces matched | Matched face IDs | Packed blocks | Strict correct / missed / extra | Strict placement F1 | Strict exact IDs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| front-001-arcade-full-noon | Expanded Split-Border | 252 | 245 | 6 | 4 | 4 | 4 | 0 (0.0%) | 0 | 563 | 101 / 169 / 462 | 24.25% | 0 |
| front-001-arcade-full-noon | Orientation-only | 252 | 245 | 6 | 4 | 116 | 116 | 112 (44.4%) | 112 | 112 | 112 / 158 / 0 | 58.64% | 112 |
| front-001-arcade-full-noon | Full-grid ownership | 252 | 245 | 6 | 4 | 116 | 116 | 112 (44.4%) | 112 | 112 | 112 / 158 / 0 | 58.64% | 112 |
| front-001-arcade-full-noon | Source-only size check | 252 | 245 | 6 | 4 | 116 | 116 | 112 (44.4%) | 112 | 112 | 112 / 158 / 0 | 58.64% | 112 |
| front-002-sawtooth-full-noon | Expanded Split-Border | 889 | 846 | 14 | 126 | 126 | 95 | 71 (8.0%) | 35 | 420 | 181 / 679 / 239 | 28.28% | 33 |
| front-002-sawtooth-full-noon | Orientation-only | 889 | 846 | 14 | 126 | 126 | 95 | 71 (8.0%) | 35 | 420 | 181 / 679 / 239 | 28.28% | 33 |
| front-002-sawtooth-full-noon | Full-grid ownership | 889 | 846 | 14 | 126 | 126 | 95 | 71 (8.0%) | 35 | 420 | 181 / 679 / 239 | 28.28% | 33 |
| front-002-sawtooth-full-noon | Source-only size check | 889 | 846 | 14 | 126 | 126 | 95 | 71 (8.0%) | 35 | 420 | 181 / 679 / 239 | 28.28% | 33 |
| front-003-skybridge-full-noon | Expanded Split-Border | 2,832 | 2,699 | 14 | 400 | 400 | 400 | 6 (0.2%) | 0 | 1,643 | 813 / 2,040 / 830 | 36.17% | 57 |
| front-003-skybridge-full-noon | Orientation-only | 2,832 | 2,699 | 14 | 400 | 1,002 | 1,002 | 394 (13.9%) | 95 | 860 | 757 / 2,096 / 103 | 40.78% | 202 |
| front-003-skybridge-full-noon | Full-grid ownership | 2,832 | 2,699 | 14 | 400 | 1,002 | 1,002 | 394 (13.9%) | 95 | 860 | 757 / 2,096 / 103 | 40.78% | 202 |
| front-003-skybridge-full-noon | Source-only size check | 2,832 | 2,699 | 14 | 400 | 1,002 | 1,002 | 394 (13.9%) | 95 | 860 | 757 / 2,096 / 103 | 40.78% | 202 |
| front-004-terrace-full-noon | Expanded Split-Border | 99 | 94 | 0 | 13 | 13 | 13 | 1 (1.0%) | 0 | 42 | 42 / 81 / 0 | 50.91% | 18 |
| front-004-terrace-full-noon | Orientation-only | 99 | 94 | 0 | 13 | 13 | 13 | 1 (1.0%) | 0 | 42 | 42 / 81 / 0 | 50.91% | 18 |
| front-004-terrace-full-noon | Full-grid ownership | 99 | 94 | 0 | 13 | 13 | 13 | 1 (1.0%) | 0 | 42 | 42 / 81 / 0 | 50.91% | 18 |
| front-004-terrace-full-noon | Source-only size check | 99 | 94 | 0 | 13 | 13 | 13 | 1 (1.0%) | 0 | 42 | 42 / 81 / 0 | 50.91% | 18 |
| front-005-portico-full-noon | Expanded Split-Border | 467 | 452 | 125 | 194 | 194 | 97 | 19 (4.1%) | 16 | 43 | 33 / 390 / 10 | 14.16% | 20 |
| front-005-portico-full-noon | Orientation-only | 467 | 452 | 125 | 194 | 194 | 97 | 19 (4.1%) | 16 | 43 | 33 / 390 / 10 | 14.16% | 20 |
| front-005-portico-full-noon | Full-grid ownership | 467 | 452 | 125 | 194 | 194 | 97 | 19 (4.1%) | 16 | 43 | 33 / 390 / 10 | 14.16% | 20 |
| front-005-portico-full-noon | Source-only size check | 467 | 452 | 125 | 194 | 194 | 97 | 19 (4.1%) | 16 | 43 | 33 / 390 / 10 | 14.16% | 20 |
| front-006-bell-tower-full-noon | Expanded Split-Border | 2,541 | 2,495 | 18 | 692 | 692 | 692 | 692 (27.2%) | 278 | 2,531 | 1,063 / 1,442 / 1,468 | 42.22% | 283 |
| front-006-bell-tower-full-noon | Orientation-only | 2,541 | 2,495 | 18 | 692 | 692 | 692 | 692 (27.2%) | 278 | 2,531 | 1,063 / 1,442 / 1,468 | 42.22% | 283 |
| front-006-bell-tower-full-noon | Full-grid ownership | 2,541 | 2,495 | 18 | 692 | 692 | 692 | 692 (27.2%) | 278 | 2,531 | 1,063 / 1,442 / 1,468 | 42.22% | 283 |
| front-006-bell-tower-full-noon | Source-only size check | 2,541 | 2,495 | 18 | 692 | 692 | 692 | 692 (27.2%) | 278 | 2,531 | 1,063 / 1,442 / 1,468 | 42.22% | 283 |
| front-007-viaduct-full-noon | Expanded Split-Border | 173 | 171 | 7 | 39 | 39 | 39 | 24 (13.9%) | 11 | 57 | 36 / 124 / 21 | 33.18% | 12 |
| front-007-viaduct-full-noon | Orientation-only | 173 | 171 | 7 | 39 | 39 | 39 | 24 (13.9%) | 11 | 57 | 36 / 124 / 21 | 33.18% | 12 |
| front-007-viaduct-full-noon | Full-grid ownership | 173 | 171 | 7 | 39 | 39 | 39 | 24 (13.9%) | 11 | 57 | 36 / 124 / 21 | 33.18% | 12 |
| front-007-viaduct-full-noon | Source-only size check | 173 | 171 | 7 | 39 | 39 | 39 | 24 (13.9%) | 11 | 57 | 36 / 124 / 21 | 33.18% | 12 |
| front-008-observatory-full-noon | Expanded Split-Border | 676 | 646 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 5,058 | 380 / 339 / 4,678 | 13.16% | 1 |
| front-008-observatory-full-noon | Orientation-only | 676 | 646 | 0 | 0 | 467 | 467 | 404 (59.8%) | 301 | 437 | 380 / 339 / 57 | 65.74% | 300 |
| front-008-observatory-full-noon | Full-grid ownership | 676 | 646 | 0 | 0 | 467 | 467 | 404 (59.8%) | 301 | 437 | 380 / 339 / 57 | 65.74% | 300 |
| front-008-observatory-full-noon | Source-only size check | 676 | 646 | 0 | 0 | 467 | 467 | 404 (59.8%) | 301 | 437 | 380 / 339 / 57 | 65.74% | 300 |
| front-009-gatehouse-full-noon | Expanded Split-Border | 4,392 | 4,183 | 49 | 1,341 | 1,341 | 1,341 | 367 (8.4%) | 96 | 1,144 | 970 / 3,889 / 174 | 32.32% | 174 |
| front-009-gatehouse-full-noon | Orientation-only | 4,392 | 4,183 | 49 | 1,341 | 1,341 | 1,341 | 367 (8.4%) | 96 | 1,144 | 970 / 3,889 / 174 | 32.32% | 174 |
| front-009-gatehouse-full-noon | Full-grid ownership | 4,392 | 4,183 | 49 | 1,341 | 1,341 | 1,341 | 367 (8.4%) | 96 | 1,144 | 970 / 3,889 / 174 | 32.32% | 174 |
| front-009-gatehouse-full-noon | Source-only size check | 4,392 | 4,183 | 49 | 1,341 | 1,341 | 1,341 | 367 (8.4%) | 96 | 1,144 | 970 / 3,889 / 174 | 32.32% | 174 |
| front-010-gabled-hall-full-noon | Expanded Split-Border | 159 | 158 | 35 | 68 | 68 | 63 | 0 (0.0%) | 0 | 558 | 56 / 80 / 502 | 16.14% | 1 |
| front-010-gabled-hall-full-noon | Orientation-only | 159 | 158 | 35 | 68 | 68 | 63 | 0 (0.0%) | 0 | 558 | 56 / 80 / 502 | 16.14% | 1 |
| front-010-gabled-hall-full-noon | Full-grid ownership | 159 | 158 | 35 | 68 | 68 | 63 | 0 (0.0%) | 0 | 558 | 56 / 80 / 502 | 16.14% | 1 |
| front-010-gabled-hall-full-noon | Source-only size check | 159 | 158 | 35 | 68 | 68 | 63 | 0 (0.0%) | 0 | 558 | 56 / 80 / 502 | 16.14% | 1 |
| front-011-crane-full-noon | Expanded Split-Border | 241 | 238 | 34 | 82 | 82 | 82 | 43 (17.8%) | 25 | 108 | 69 / 187 / 39 | 37.91% | 33 |
| front-011-crane-full-noon | Orientation-only | 241 | 238 | 34 | 82 | 82 | 82 | 43 (17.8%) | 25 | 108 | 69 / 187 / 39 | 37.91% | 33 |
| front-011-crane-full-noon | Full-grid ownership | 241 | 238 | 34 | 82 | 82 | 82 | 43 (17.8%) | 25 | 108 | 69 / 187 / 39 | 37.91% | 33 |
| front-011-crane-full-noon | Source-only size check | 241 | 238 | 34 | 82 | 82 | 82 | 43 (17.8%) | 25 | 108 | 69 / 187 / 39 | 37.91% | 33 |
| front-012-water-tower-full-noon | Expanded Split-Border | 2,237 | 2,058 | 20 | 294 | 294 | 294 | 242 (10.8%) | 52 | 1,008 | 719 / 1,472 / 289 | 44.95% | 53 |
| front-012-water-tower-full-noon | Orientation-only | 2,237 | 2,058 | 20 | 294 | 294 | 294 | 242 (10.8%) | 52 | 1,008 | 719 / 1,472 / 289 | 44.95% | 53 |
| front-012-water-tower-full-noon | Full-grid ownership | 2,237 | 2,058 | 20 | 294 | 294 | 294 | 242 (10.8%) | 52 | 1,008 | 719 / 1,472 / 289 | 44.95% | 53 |
| front-012-water-tower-full-noon | Source-only size check | 2,237 | 2,058 | 20 | 294 | 294 | 294 | 242 (10.8%) | 52 | 1,008 | 719 / 1,472 / 289 | 44.95% | 53 |
| front-013-windmill-full-noon | Expanded Split-Border | 92 | 90 | 8 | 31 | 31 | 31 | 23 (25.0%) | 9 | 40 | 32 / 45 / 8 | 54.70% | 12 |
| front-013-windmill-full-noon | Orientation-only | 92 | 90 | 8 | 31 | 31 | 31 | 23 (25.0%) | 9 | 40 | 32 / 45 / 8 | 54.70% | 12 |
| front-013-windmill-full-noon | Full-grid ownership | 92 | 90 | 8 | 31 | 31 | 31 | 23 (25.0%) | 9 | 40 | 32 / 45 / 8 | 54.70% | 12 |
| front-013-windmill-full-noon | Source-only size check | 92 | 90 | 8 | 31 | 31 | 31 | 23 (25.0%) | 9 | 40 | 32 / 45 / 8 | 54.70% | 12 |
| front-014-vault-full-noon | Expanded Split-Border | 200 | 191 | 2 | 3 | 3 | 3 | 0 (0.0%) | 0 | 116 | 40 / 182 / 76 | 23.67% | 0 |
| front-014-vault-full-noon | Orientation-only | 200 | 191 | 2 | 3 | 3 | 3 | 0 (0.0%) | 0 | 116 | 40 / 182 / 76 | 23.67% | 0 |
| front-014-vault-full-noon | Full-grid ownership | 200 | 191 | 2 | 3 | 3 | 3 | 0 (0.0%) | 0 | 116 | 40 / 182 / 76 | 23.67% | 0 |
| front-014-vault-full-noon | Source-only size check | 200 | 191 | 2 | 3 | 3 | 3 | 0 (0.0%) | 0 | 116 | 40 / 182 / 76 | 23.67% | 0 |
| front-015-arcade-full-noon | Expanded Split-Border | 4,443 | 4,187 | 1 | 196 | 196 | 196 | 196 (4.4%) | 31 | 1,084 | 839 / 3,631 / 245 | 30.21% | 60 |
| front-015-arcade-full-noon | Orientation-only | 4,443 | 4,187 | 1 | 196 | 196 | 196 | 196 (4.4%) | 31 | 1,084 | 839 / 3,631 / 245 | 30.21% | 60 |
| front-015-arcade-full-noon | Full-grid ownership | 4,443 | 4,187 | 1 | 196 | 196 | 196 | 196 (4.4%) | 31 | 1,084 | 839 / 3,631 / 245 | 30.21% | 60 |
| front-015-arcade-full-noon | Source-only size check | 4,443 | 4,187 | 1 | 196 | 196 | 196 | 196 (4.4%) | 31 | 1,084 | 839 / 3,631 / 245 | 30.21% | 60 |
| front-016-sawtooth-full-noon | Expanded Split-Border | 181 | 175 | 26 | 79 | 79 | 79 | 25 (13.8%) | 18 | 25 | 25 / 129 / 0 | 27.93% | 18 |
| front-016-sawtooth-full-noon | Orientation-only | 181 | 175 | 26 | 79 | 79 | 79 | 25 (13.8%) | 18 | 25 | 25 / 129 / 0 | 27.93% | 18 |
| front-016-sawtooth-full-noon | Full-grid ownership | 181 | 175 | 26 | 79 | 79 | 79 | 25 (13.8%) | 18 | 25 | 25 / 129 / 0 | 27.93% | 18 |
| front-016-sawtooth-full-noon | Source-only size check | 181 | 175 | 26 | 79 | 79 | 79 | 25 (13.8%) | 18 | 25 | 25 / 129 / 0 | 27.93% | 18 |
| front-017-skybridge-full-noon | Expanded Split-Border | 775 | 716 | 2 | 83 | 83 | 83 | 80 (10.3%) | 42 | 735 | 217 / 578 / 518 | 28.37% | 48 |
| front-017-skybridge-full-noon | Orientation-only | 775 | 716 | 2 | 83 | 83 | 83 | 80 (10.3%) | 42 | 735 | 217 / 578 / 518 | 28.37% | 48 |
| front-017-skybridge-full-noon | Full-grid ownership | 775 | 716 | 2 | 83 | 83 | 83 | 80 (10.3%) | 42 | 735 | 217 / 578 / 518 | 28.37% | 48 |
| front-017-skybridge-full-noon | Source-only size check | 775 | 716 | 2 | 83 | 83 | 83 | 80 (10.3%) | 42 | 735 | 217 / 578 / 518 | 28.37% | 48 |
| front-018-terrace-full-noon | Expanded Split-Border | 3,709 | 2,897 | 5 | 11 | 11 | 11 | 0 (0.0%) | 0 | 107 | 107 / 3,953 / 0 | 5.14% | 11 |
| front-018-terrace-full-noon | Orientation-only | 3,709 | 2,897 | 5 | 11 | 11 | 11 | 0 (0.0%) | 0 | 107 | 107 / 3,953 / 0 | 5.14% | 11 |
| front-018-terrace-full-noon | Full-grid ownership | 3,709 | 2,897 | 5 | 11 | 11 | 11 | 0 (0.0%) | 0 | 107 | 107 / 3,953 / 0 | 5.14% | 11 |
| front-018-terrace-full-noon | Source-only size check | 3,709 | 2,897 | 5 | 11 | 11 | 11 | 0 (0.0%) | 0 | 107 | 107 / 3,953 / 0 | 5.14% | 11 |
| front-019-portico-full-noon | Expanded Split-Border | 104 | 95 | 10 | 43 | 43 | 43 | 0 (0.0%) | 0 | 1,203 | 22 / 81 / 1,181 | 3.37% | 0 |
| front-019-portico-full-noon | Orientation-only | 104 | 95 | 10 | 43 | 43 | 43 | 0 (0.0%) | 0 | 1,203 | 22 / 81 / 1,181 | 3.37% | 0 |
| front-019-portico-full-noon | Full-grid ownership | 104 | 95 | 10 | 43 | 43 | 43 | 0 (0.0%) | 0 | 1,203 | 22 / 81 / 1,181 | 3.37% | 0 |
| front-019-portico-full-noon | Source-only size check | 104 | 95 | 10 | 43 | 43 | 43 | 0 (0.0%) | 0 | 1,203 | 22 / 81 / 1,181 | 3.37% | 0 |
| front-020-bell-tower-full-noon | Expanded Split-Border | 587 | 567 | 0 | 51 | 51 | 51 | 51 (8.7%) | 9 | 2,032 | 255 / 394 / 1,777 | 19.02% | 6 |
| front-020-bell-tower-full-noon | Orientation-only | 587 | 567 | 0 | 51 | 245 | 245 | 245 (41.7%) | 220 | 427 | 221 / 428 / 206 | 41.08% | 220 |
| front-020-bell-tower-full-noon | Full-grid ownership | 587 | 567 | 0 | 51 | 245 | 245 | 245 (41.7%) | 220 | 427 | 221 / 428 / 206 | 41.08% | 220 |
| front-020-bell-tower-full-noon | Source-only size check | 587 | 567 | 0 | 51 | 245 | 245 | 245 (41.7%) | 220 | 427 | 221 / 428 / 206 | 41.08% | 220 |
| front-021-viaduct-full-noon | Expanded Split-Border | 4,994 | 4,585 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-021-viaduct-full-noon | Orientation-only | 4,994 | 4,585 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-021-viaduct-full-noon | Full-grid ownership | 4,994 | 4,585 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-021-viaduct-full-noon | Source-only size check | 4,994 | 4,585 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,163 / 0 | 0.00% | 0 |
| front-022-observatory-full-noon | Expanded Split-Border | 73 | 70 | 18 | 33 | 33 | 33 | 0 (0.0%) | 0 | 347 | 25 / 49 / 322 | 11.88% | 0 |
| front-022-observatory-full-noon | Orientation-only | 73 | 70 | 18 | 33 | 33 | 33 | 0 (0.0%) | 0 | 347 | 25 / 49 / 322 | 11.88% | 0 |
| front-022-observatory-full-noon | Full-grid ownership | 73 | 70 | 18 | 33 | 33 | 33 | 0 (0.0%) | 0 | 347 | 25 / 49 / 322 | 11.88% | 0 |
| front-022-observatory-full-noon | Source-only size check | 73 | 70 | 18 | 33 | 33 | 33 | 0 (0.0%) | 0 | 347 | 25 / 49 / 322 | 11.88% | 0 |
| front-023-gatehouse-full-noon | Expanded Split-Border | 419 | 404 | 29 | 155 | 155 | 155 | 0 (0.0%) | 0 | 106 | 63 / 303 / 43 | 26.69% | 3 |
| front-023-gatehouse-full-noon | Orientation-only | 419 | 404 | 29 | 155 | 155 | 155 | 0 (0.0%) | 0 | 106 | 63 / 303 / 43 | 26.69% | 3 |
| front-023-gatehouse-full-noon | Full-grid ownership | 419 | 404 | 29 | 155 | 155 | 155 | 0 (0.0%) | 0 | 106 | 63 / 303 / 43 | 26.69% | 3 |
| front-023-gatehouse-full-noon | Source-only size check | 419 | 404 | 29 | 155 | 155 | 155 | 0 (0.0%) | 0 | 106 | 63 / 303 / 43 | 26.69% | 3 |
| front-024-gabled-hall-full-noon | Expanded Split-Border | 3,218 | 3,080 | 8 | 351 | 351 | 351 | 351 (10.9%) | 56 | 1,468 | 1,021 / 2,210 / 447 | 43.46% | 94 |
| front-024-gabled-hall-full-noon | Orientation-only | 3,218 | 3,080 | 8 | 351 | 351 | 351 | 351 (10.9%) | 56 | 1,468 | 1,021 / 2,210 / 447 | 43.46% | 94 |
| front-024-gabled-hall-full-noon | Full-grid ownership | 3,218 | 3,080 | 8 | 351 | 351 | 351 | 351 (10.9%) | 56 | 1,468 | 1,021 / 2,210 / 447 | 43.46% | 94 |
| front-024-gabled-hall-full-noon | Source-only size check | 3,218 | 3,080 | 8 | 351 | 351 | 351 | 351 (10.9%) | 56 | 1,468 | 1,021 / 2,210 / 447 | 43.46% | 94 |
| front-025-crane-full-noon | Expanded Split-Border | 64 | 64 | 3 | 5 | 5 | 5 | 0 (0.0%) | 0 | 10 | 9 / 42 / 1 | 29.51% | 0 |
| front-025-crane-full-noon | Orientation-only | 64 | 64 | 3 | 5 | 5 | 5 | 0 (0.0%) | 0 | 10 | 9 / 42 / 1 | 29.51% | 0 |
| front-025-crane-full-noon | Full-grid ownership | 64 | 64 | 3 | 5 | 5 | 5 | 0 (0.0%) | 0 | 10 | 9 / 42 / 1 | 29.51% | 0 |
| front-025-crane-full-noon | Source-only size check | 64 | 64 | 3 | 5 | 5 | 5 | 0 (0.0%) | 0 | 10 | 9 / 42 / 1 | 29.51% | 0 |
| front-026-water-tower-full-noon | Expanded Split-Border | 542 | 509 | 25 | 162 | 162 | 162 | 150 (27.7%) | 66 | 333 | 201 / 317 / 132 | 47.24% | 87 |
| front-026-water-tower-full-noon | Orientation-only | 542 | 509 | 25 | 162 | 162 | 162 | 150 (27.7%) | 66 | 333 | 201 / 317 / 132 | 47.24% | 87 |
| front-026-water-tower-full-noon | Full-grid ownership | 542 | 509 | 25 | 162 | 162 | 162 | 150 (27.7%) | 66 | 333 | 201 / 317 / 132 | 47.24% | 87 |
| front-026-water-tower-full-noon | Source-only size check | 542 | 509 | 25 | 162 | 162 | 162 | 150 (27.7%) | 66 | 333 | 201 / 317 / 132 | 47.24% | 87 |
| front-027-windmill-full-noon | Expanded Split-Border | 2,152 | 1,980 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 2,042 / 0 | 0.00% | 0 |
| front-027-windmill-full-noon | Orientation-only | 2,152 | 1,980 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 2,042 / 0 | 0.00% | 0 |
| front-027-windmill-full-noon | Full-grid ownership | 2,152 | 1,980 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 2,042 / 0 | 0.00% | 0 |
| front-027-windmill-full-noon | Source-only size check | 2,152 | 1,980 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 2,042 / 0 | 0.00% | 0 |
| front-028-vault-full-noon | Expanded Split-Border | 142 | 140 | 2 | 5 | 5 | 5 | 0 (0.0%) | 0 | 220 | 26 / 133 / 194 | 13.72% | 0 |
| front-028-vault-full-noon | Orientation-only | 142 | 140 | 2 | 5 | 5 | 5 | 0 (0.0%) | 0 | 220 | 26 / 133 / 194 | 13.72% | 0 |
| front-028-vault-full-noon | Full-grid ownership | 142 | 140 | 2 | 5 | 5 | 5 | 0 (0.0%) | 0 | 220 | 26 / 133 / 194 | 13.72% | 0 |
| front-028-vault-full-noon | Source-only size check | 142 | 140 | 2 | 5 | 5 | 5 | 0 (0.0%) | 0 | 220 | 26 / 133 / 194 | 13.72% | 0 |
| front-029-arcade-full-noon | Expanded Split-Border | 714 | 678 | 46 | 202 | 202 | 202 | 79 (11.1%) | 48 | 367 | 169 / 480 / 198 | 33.27% | 57 |
| front-029-arcade-full-noon | Orientation-only | 714 | 678 | 46 | 202 | 202 | 202 | 79 (11.1%) | 48 | 367 | 169 / 480 / 198 | 33.27% | 57 |
| front-029-arcade-full-noon | Full-grid ownership | 714 | 678 | 46 | 202 | 202 | 202 | 79 (11.1%) | 48 | 367 | 169 / 480 / 198 | 33.27% | 57 |
| front-029-arcade-full-noon | Source-only size check | 714 | 678 | 46 | 202 | 202 | 202 | 79 (11.1%) | 48 | 367 | 169 / 480 / 198 | 33.27% | 57 |
| front-030-sawtooth-full-noon | Expanded Split-Border | 3,797 | 3,685 | 6 | 362 | 362 | 362 | 62 (1.6%) | 14 | 1,601 | 586 / 3,149 / 1,015 | 21.96% | 47 |
| front-030-sawtooth-full-noon | Orientation-only | 3,797 | 3,685 | 6 | 362 | 362 | 362 | 62 (1.6%) | 14 | 1,601 | 586 / 3,149 / 1,015 | 21.96% | 47 |
| front-030-sawtooth-full-noon | Full-grid ownership | 3,797 | 3,685 | 6 | 362 | 362 | 362 | 62 (1.6%) | 14 | 1,601 | 586 / 3,149 / 1,015 | 21.96% | 47 |
| front-030-sawtooth-full-noon | Source-only size check | 3,797 | 3,685 | 6 | 362 | 362 | 362 | 62 (1.6%) | 14 | 1,601 | 586 / 3,149 / 1,015 | 21.96% | 47 |
| front-031-skybridge-full-noon | Expanded Split-Border | 112 | 110 | 9 | 34 | 34 | 34 | 17 (15.2%) | 3 | 32 | 17 / 87 / 15 | 25.00% | 8 |
| front-031-skybridge-full-noon | Orientation-only | 112 | 110 | 9 | 34 | 34 | 34 | 17 (15.2%) | 3 | 32 | 17 / 87 / 15 | 25.00% | 8 |
| front-031-skybridge-full-noon | Full-grid ownership | 112 | 110 | 9 | 34 | 34 | 34 | 17 (15.2%) | 3 | 32 | 17 / 87 / 15 | 25.00% | 8 |
| front-031-skybridge-full-noon | Source-only size check | 112 | 110 | 9 | 34 | 34 | 34 | 17 (15.2%) | 3 | 32 | 17 / 87 / 15 | 25.00% | 8 |
| front-032-terrace-full-noon | Expanded Split-Border | 356 | 346 | 0 | 186 | 186 | 186 | 136 (38.2%) | 109 | 175 | 120 / 285 / 55 | 41.38% | 101 |
| front-032-terrace-full-noon | Orientation-only | 356 | 346 | 0 | 186 | 186 | 186 | 136 (38.2%) | 109 | 175 | 120 / 285 / 55 | 41.38% | 101 |
| front-032-terrace-full-noon | Full-grid ownership | 356 | 346 | 0 | 186 | 186 | 186 | 136 (38.2%) | 109 | 175 | 120 / 285 / 55 | 41.38% | 101 |
| front-032-terrace-full-noon | Source-only size check | 356 | 346 | 0 | 186 | 186 | 186 | 136 (38.2%) | 109 | 175 | 120 / 285 / 55 | 41.38% | 101 |
| front-033-portico-full-noon | Expanded Split-Border | 5,738 | 5,666 | 85 | 1,354 | 1,354 | 1,354 | 736 (12.8%) | 373 | 2,405 | 1,808 / 3,875 / 597 | 44.71% | 758 |
| front-033-portico-full-noon | Orientation-only | 5,738 | 5,666 | 85 | 1,354 | 1,092 | 1,092 | 736 (12.8%) | 373 | 2,405 | 1,808 / 3,875 / 597 | 44.71% | 758 |
| front-033-portico-full-noon | Full-grid ownership | 5,738 | 5,666 | 85 | 1,354 | 1,092 | 1,092 | 736 (12.8%) | 373 | 2,405 | 1,808 / 3,875 / 597 | 44.71% | 758 |
| front-033-portico-full-noon | Source-only size check | 5,738 | 5,666 | 85 | 1,354 | 1,092 | 1,092 | 736 (12.8%) | 373 | 2,405 | 1,808 / 3,875 / 597 | 44.71% | 758 |
| front-034-bell-tower-full-noon | Expanded Split-Border | 63 | 62 | 0 | 18 | 18 | 18 | 0 (0.0%) | 0 | 1,355 | 24 / 52 / 1,331 | 3.35% | 0 |
| front-034-bell-tower-full-noon | Orientation-only | 63 | 62 | 0 | 18 | 37 | 37 | 18 (28.6%) | 7 | 18 | 18 / 58 / 0 | 38.30% | 7 |
| front-034-bell-tower-full-noon | Full-grid ownership | 63 | 62 | 0 | 18 | 37 | 37 | 18 (28.6%) | 7 | 18 | 18 / 58 / 0 | 38.30% | 7 |
| front-034-bell-tower-full-noon | Source-only size check | 63 | 62 | 0 | 18 | 37 | 37 | 18 (28.6%) | 7 | 18 | 18 / 58 / 0 | 38.30% | 7 |
| front-035-viaduct-full-noon | Expanded Split-Border | 366 | 362 | 35 | 139 | 139 | 139 | 71 (19.4%) | 31 | 169 | 115 / 259 / 54 | 42.36% | 33 |
| front-035-viaduct-full-noon | Orientation-only | 366 | 362 | 35 | 139 | 139 | 139 | 71 (19.4%) | 31 | 169 | 115 / 259 / 54 | 42.36% | 33 |
| front-035-viaduct-full-noon | Full-grid ownership | 366 | 362 | 35 | 139 | 139 | 139 | 71 (19.4%) | 31 | 169 | 115 / 259 / 54 | 42.36% | 33 |
| front-035-viaduct-full-noon | Source-only size check | 366 | 362 | 35 | 139 | 139 | 139 | 71 (19.4%) | 31 | 169 | 115 / 259 / 54 | 42.36% | 33 |
| front-036-observatory-full-noon | Expanded Split-Border | 3,303 | 3,264 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 3,695 / 0 | 0.00% | 0 |
| front-036-observatory-full-noon | Orientation-only | 3,303 | 3,264 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 3,695 / 0 | 0.00% | 0 |
| front-036-observatory-full-noon | Full-grid ownership | 3,303 | 3,264 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 3,695 / 0 | 0.00% | 0 |
| front-036-observatory-full-noon | Source-only size check | 3,303 | 3,264 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 3,695 / 0 | 0.00% | 0 |
| front-037-gatehouse-full-noon | Expanded Split-Border | 148 | 145 | 18 | 56 | 56 | 56 | 36 (24.3%) | 27 | 36 | 36 / 92 / 0 | 43.90% | 27 |
| front-037-gatehouse-full-noon | Orientation-only | 148 | 145 | 18 | 56 | 56 | 56 | 36 (24.3%) | 27 | 36 | 36 / 92 / 0 | 43.90% | 27 |
| front-037-gatehouse-full-noon | Full-grid ownership | 148 | 145 | 18 | 56 | 56 | 56 | 36 (24.3%) | 27 | 36 | 36 / 92 / 0 | 43.90% | 27 |
| front-037-gatehouse-full-noon | Source-only size check | 148 | 145 | 18 | 56 | 56 | 56 | 36 (24.3%) | 27 | 36 | 36 / 92 / 0 | 43.90% | 27 |
| front-038-gabled-hall-full-noon | Expanded Split-Border | 749 | 725 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 107 | 76 / 624 / 31 | 18.84% | 4 |
| front-038-gabled-hall-full-noon | Orientation-only | 749 | 725 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 107 | 76 / 624 / 31 | 18.84% | 4 |
| front-038-gabled-hall-full-noon | Full-grid ownership | 749 | 725 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 107 | 76 / 624 / 31 | 18.84% | 4 |
| front-038-gabled-hall-full-noon | Source-only size check | 749 | 725 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 107 | 76 / 624 / 31 | 18.84% | 4 |
| front-039-crane-full-noon | Expanded Split-Border | 1,508 | 1,473 | 116 | 346 | 346 | 346 | 150 (9.9%) | 43 | 1,223 | 812 / 798 / 411 | 57.32% | 208 |
| front-039-crane-full-noon | Orientation-only | 1,508 | 1,473 | 116 | 346 | 346 | 346 | 150 (9.9%) | 43 | 1,223 | 812 / 798 / 411 | 57.32% | 208 |
| front-039-crane-full-noon | Full-grid ownership | 1,508 | 1,473 | 116 | 346 | 346 | 346 | 150 (9.9%) | 43 | 1,223 | 812 / 798 / 411 | 57.32% | 208 |
| front-039-crane-full-noon | Source-only size check | 1,508 | 1,473 | 116 | 346 | 346 | 346 | 150 (9.9%) | 43 | 1,223 | 812 / 798 / 411 | 57.32% | 208 |
| front-040-water-tower-full-noon | Expanded Split-Border | 87 | 87 | 3 | 4 | 4 | 4 | 0 (0.0%) | 0 | 568 | 51 / 35 / 517 | 15.60% | 0 |
| front-040-water-tower-full-noon | Orientation-only | 87 | 87 | 3 | 4 | 4 | 4 | 0 (0.0%) | 0 | 4 | 3 / 83 / 1 | 6.67% | 0 |
| front-040-water-tower-full-noon | Full-grid ownership | 87 | 87 | 3 | 4 | 4 | 4 | 0 (0.0%) | 0 | 4 | 3 / 83 / 1 | 6.67% | 0 |
| front-040-water-tower-full-noon | Source-only size check | 87 | 87 | 3 | 4 | 4 | 4 | 0 (0.0%) | 0 | 4 | 3 / 83 / 1 | 6.67% | 0 |
| front-041-windmill-full-noon | Expanded Split-Border | 543 | 513 | 0 | 8 | 8 | 8 | 8 (1.5%) | 1 | 1,178 | 221 / 256 / 957 | 26.71% | 12 |
| front-041-windmill-full-noon | Orientation-only | 543 | 513 | 0 | 8 | 235 | 235 | 235 (43.3%) | 174 | 368 | 225 / 252 / 143 | 53.25% | 171 |
| front-041-windmill-full-noon | Full-grid ownership | 543 | 513 | 0 | 8 | 235 | 235 | 235 (43.3%) | 174 | 368 | 225 / 252 / 143 | 53.25% | 171 |
| front-041-windmill-full-noon | Source-only size check | 543 | 513 | 0 | 8 | 235 | 235 | 235 (43.3%) | 174 | 368 | 225 / 252 / 143 | 53.25% | 171 |
| front-042-vault-full-noon | Expanded Split-Border | 2,132 | 1,952 | 5 | 165 | 165 | 165 | 89 (4.2%) | 44 | 1,122 | 414 / 2,582 / 708 | 20.11% | 119 |
| front-042-vault-full-noon | Orientation-only | 2,132 | 1,952 | 5 | 165 | 165 | 165 | 89 (4.2%) | 44 | 1,122 | 414 / 2,582 / 708 | 20.11% | 119 |
| front-042-vault-full-noon | Full-grid ownership | 2,132 | 1,952 | 5 | 165 | 165 | 165 | 89 (4.2%) | 44 | 1,122 | 414 / 2,582 / 708 | 20.11% | 119 |
| front-042-vault-full-noon | Source-only size check | 2,132 | 1,952 | 5 | 165 | 165 | 165 | 89 (4.2%) | 44 | 1,122 | 414 / 2,582 / 708 | 20.11% | 119 |
| front-043-arcade-full-noon | Expanded Split-Border | 71 | 69 | 0 | 16 | 16 | 16 | 16 (22.5%) | 9 | 27 | 26 / 42 / 1 | 54.74% | 16 |
| front-043-arcade-full-noon | Orientation-only | 71 | 69 | 0 | 16 | 16 | 16 | 16 (22.5%) | 9 | 27 | 26 / 42 / 1 | 54.74% | 16 |
| front-043-arcade-full-noon | Full-grid ownership | 71 | 69 | 0 | 16 | 16 | 16 | 16 (22.5%) | 9 | 27 | 26 / 42 / 1 | 54.74% | 16 |
| front-043-arcade-full-noon | Source-only size check | 71 | 69 | 0 | 16 | 16 | 16 | 16 (22.5%) | 9 | 27 | 26 / 42 / 1 | 54.74% | 16 |
| front-044-sawtooth-full-noon | Expanded Split-Border | 907 | 868 | 12 | 160 | 160 | 160 | 160 (17.6%) | 82 | 716 | 322 / 573 / 394 | 39.98% | 80 |
| front-044-sawtooth-full-noon | Orientation-only | 907 | 868 | 12 | 160 | 160 | 160 | 160 (17.6%) | 82 | 716 | 322 / 573 / 394 | 39.98% | 80 |
| front-044-sawtooth-full-noon | Full-grid ownership | 907 | 868 | 12 | 160 | 160 | 160 | 160 (17.6%) | 82 | 716 | 322 / 573 / 394 | 39.98% | 80 |
| front-044-sawtooth-full-noon | Source-only size check | 907 | 868 | 12 | 160 | 160 | 160 | 160 (17.6%) | 82 | 716 | 322 / 573 / 394 | 39.98% | 80 |
| front-045-skybridge-full-noon | Expanded Split-Border | 3,366 | 3,267 | 2 | 338 | 338 | 338 | 338 (10.0%) | 126 | 1,295 | 749 / 2,957 / 546 | 29.95% | 167 |
| front-045-skybridge-full-noon | Orientation-only | 3,366 | 3,267 | 2 | 338 | 338 | 338 | 338 (10.0%) | 126 | 1,295 | 749 / 2,957 / 546 | 29.95% | 167 |
| front-045-skybridge-full-noon | Full-grid ownership | 3,366 | 3,267 | 2 | 338 | 338 | 338 | 338 (10.0%) | 126 | 1,295 | 749 / 2,957 / 546 | 29.95% | 167 |
| front-045-skybridge-full-noon | Source-only size check | 3,366 | 3,267 | 2 | 338 | 338 | 338 | 338 (10.0%) | 126 | 1,295 | 749 / 2,957 / 546 | 29.95% | 167 |
| front-046-terrace-full-noon | Expanded Split-Border | 147 | 145 | 17 | 41 | 41 | 41 | 0 (0.0%) | 0 | 1,058 | 77 / 104 / 981 | 12.43% | 2 |
| front-046-terrace-full-noon | Orientation-only | 147 | 145 | 17 | 41 | 104 | 104 | 65 (44.2%) | 31 | 68 | 65 / 116 / 3 | 52.21% | 31 |
| front-046-terrace-full-noon | Full-grid ownership | 147 | 145 | 17 | 41 | 104 | 104 | 65 (44.2%) | 31 | 68 | 65 / 116 / 3 | 52.21% | 31 |
| front-046-terrace-full-noon | Source-only size check | 147 | 145 | 17 | 41 | 104 | 104 | 65 (44.2%) | 31 | 68 | 65 / 116 / 3 | 52.21% | 31 |
| front-047-portico-full-noon | Expanded Split-Border | 1,208 | 1,156 | 76 | 177 | 177 | 177 | 0 (0.0%) | 0 | 798 | 326 / 861 / 472 | 32.85% | 42 |
| front-047-portico-full-noon | Orientation-only | 1,208 | 1,156 | 76 | 177 | 334 | 334 | 81 (6.7%) | 25 | 544 | 372 / 815 / 172 | 42.98% | 109 |
| front-047-portico-full-noon | Full-grid ownership | 1,208 | 1,156 | 76 | 177 | 334 | 334 | 81 (6.7%) | 25 | 544 | 372 / 815 / 172 | 42.98% | 109 |
| front-047-portico-full-noon | Source-only size check | 1,208 | 1,156 | 76 | 177 | 334 | 334 | 81 (6.7%) | 25 | 544 | 372 / 815 / 172 | 42.98% | 109 |
| front-048-bell-tower-full-noon | Expanded Split-Border | 2,627 | 2,576 | 12 | 184 | 184 | 184 | 184 (7.0%) | 82 | 2,129 | 1,210 / 1,448 / 919 | 50.55% | 208 |
| front-048-bell-tower-full-noon | Orientation-only | 2,627 | 2,576 | 12 | 184 | 184 | 184 | 184 (7.0%) | 82 | 2,129 | 1,210 / 1,448 / 919 | 50.55% | 208 |
| front-048-bell-tower-full-noon | Full-grid ownership | 2,627 | 2,576 | 12 | 184 | 184 | 184 | 184 (7.0%) | 82 | 2,129 | 1,210 / 1,448 / 919 | 50.55% | 208 |
| front-048-bell-tower-full-noon | Source-only size check | 2,627 | 2,576 | 12 | 184 | 184 | 184 | 184 (7.0%) | 82 | 2,129 | 1,210 / 1,448 / 919 | 50.55% | 208 |
| front-049-viaduct-full-noon | Expanded Split-Border | 115 | 114 | 20 | 42 | 42 | 21 | 0 (0.0%) | 0 | 852 | 40 / 72 / 812 | 8.30% | 0 |
| front-049-viaduct-full-noon | Orientation-only | 115 | 114 | 20 | 42 | 53 | 32 | 21 (18.3%) | 9 | 21 | 21 / 91 / 0 | 31.58% | 9 |
| front-049-viaduct-full-noon | Full-grid ownership | 115 | 114 | 20 | 42 | 53 | 32 | 21 (18.3%) | 9 | 21 | 21 / 91 / 0 | 31.58% | 9 |
| front-049-viaduct-full-noon | Source-only size check | 115 | 114 | 20 | 42 | 53 | 32 | 21 (18.3%) | 9 | 21 | 21 / 91 / 0 | 31.58% | 9 |
| front-050-observatory-full-noon | Expanded Split-Border | 833 | 792 | 84 | 161 | 161 | 161 | 50 (6.0%) | 25 | 593 | 208 / 667 / 385 | 28.34% | 37 |
| front-050-observatory-full-noon | Orientation-only | 833 | 792 | 84 | 161 | 275 | 275 | 164 (19.7%) | 53 | 239 | 189 / 686 / 50 | 33.93% | 33 |
| front-050-observatory-full-noon | Full-grid ownership | 833 | 792 | 84 | 161 | 275 | 275 | 164 (19.7%) | 53 | 239 | 189 / 686 / 50 | 33.93% | 33 |
| front-050-observatory-full-noon | Source-only size check | 833 | 792 | 84 | 161 | 275 | 275 | 164 (19.7%) | 53 | 239 | 189 / 686 / 50 | 33.93% | 33 |
| front-051-gatehouse-full-noon | Expanded Split-Border | 3,416 | 3,316 | 52 | 1,131 | 1,131 | 1,131 | 270 (7.9%) | 61 | 856 | 625 / 3,148 / 231 | 27.00% | 73 |
| front-051-gatehouse-full-noon | Orientation-only | 3,416 | 3,316 | 52 | 1,131 | 1,131 | 1,131 | 270 (7.9%) | 61 | 856 | 625 / 3,148 / 231 | 27.00% | 73 |
| front-051-gatehouse-full-noon | Full-grid ownership | 3,416 | 3,316 | 52 | 1,131 | 1,131 | 1,131 | 270 (7.9%) | 61 | 856 | 625 / 3,148 / 231 | 27.00% | 73 |
| front-051-gatehouse-full-noon | Source-only size check | 3,416 | 3,316 | 52 | 1,131 | 1,131 | 1,131 | 270 (7.9%) | 61 | 856 | 625 / 3,148 / 231 | 27.00% | 73 |
| front-052-gabled-hall-full-noon | Expanded Split-Border | 238 | 231 | 28 | 73 | 73 | 73 | 26 (10.9%) | 7 | 72 | 34 / 171 / 38 | 24.55% | 2 |
| front-052-gabled-hall-full-noon | Orientation-only | 238 | 231 | 28 | 73 | 73 | 73 | 26 (10.9%) | 7 | 72 | 34 / 171 / 38 | 24.55% | 2 |
| front-052-gabled-hall-full-noon | Full-grid ownership | 238 | 231 | 28 | 73 | 73 | 73 | 26 (10.9%) | 7 | 72 | 34 / 171 / 38 | 24.55% | 2 |
| front-052-gabled-hall-full-noon | Source-only size check | 238 | 231 | 28 | 73 | 73 | 73 | 26 (10.9%) | 7 | 72 | 34 / 171 / 38 | 24.55% | 2 |
| front-053-crane-full-noon | Expanded Split-Border | 403 | 397 | 4 | 92 | 92 | 92 | 92 (22.8%) | 54 | 287 | 185 / 242 / 102 | 51.82% | 59 |
| front-053-crane-full-noon | Orientation-only | 403 | 397 | 4 | 92 | 92 | 92 | 92 (22.8%) | 54 | 287 | 185 / 242 / 102 | 51.82% | 59 |
| front-053-crane-full-noon | Full-grid ownership | 403 | 397 | 4 | 92 | 92 | 92 | 92 (22.8%) | 54 | 287 | 185 / 242 / 102 | 51.82% | 59 |
| front-053-crane-full-noon | Source-only size check | 403 | 397 | 4 | 92 | 92 | 92 | 92 (22.8%) | 54 | 287 | 185 / 242 / 102 | 51.82% | 59 |
| front-054-water-tower-full-noon | Expanded Split-Border | 3,057 | 2,601 | 0 | 8 | 8 | 8 | 8 (0.3%) | 2 | 530 | 467 / 2,668 / 63 | 25.48% | 30 |
| front-054-water-tower-full-noon | Orientation-only | 3,057 | 2,601 | 0 | 8 | 8 | 8 | 8 (0.3%) | 2 | 530 | 467 / 2,668 / 63 | 25.48% | 30 |
| front-054-water-tower-full-noon | Full-grid ownership | 3,057 | 2,601 | 0 | 8 | 8 | 8 | 8 (0.3%) | 2 | 530 | 467 / 2,668 / 63 | 25.48% | 30 |
| front-054-water-tower-full-noon | Source-only size check | 3,057 | 2,601 | 0 | 8 | 8 | 8 | 8 (0.3%) | 2 | 530 | 467 / 2,668 / 63 | 25.48% | 30 |
| front-055-windmill-full-noon | Expanded Split-Border | 113 | 109 | 33 | 51 | 51 | 51 | 27 (23.9%) | 21 | 64 | 38 / 61 / 26 | 46.63% | 5 |
| front-055-windmill-full-noon | Orientation-only | 113 | 109 | 33 | 51 | 51 | 51 | 27 (23.9%) | 21 | 64 | 38 / 61 / 26 | 46.63% | 5 |
| front-055-windmill-full-noon | Full-grid ownership | 113 | 109 | 33 | 51 | 51 | 51 | 27 (23.9%) | 21 | 64 | 38 / 61 / 26 | 46.63% | 5 |
| front-055-windmill-full-noon | Source-only size check | 113 | 109 | 33 | 51 | 51 | 51 | 27 (23.9%) | 21 | 64 | 38 / 61 / 26 | 46.63% | 5 |
| front-056-vault-full-noon | Expanded Split-Border | 555 | 529 | 3 | 54 | 54 | 54 | 42 (7.6%) | 15 | 156 | 107 / 687 / 49 | 22.53% | 21 |
| front-056-vault-full-noon | Orientation-only | 555 | 529 | 3 | 54 | 54 | 54 | 42 (7.6%) | 15 | 156 | 107 / 687 / 49 | 22.53% | 21 |
| front-056-vault-full-noon | Full-grid ownership | 555 | 529 | 3 | 54 | 54 | 54 | 42 (7.6%) | 15 | 156 | 107 / 687 / 49 | 22.53% | 21 |
| front-056-vault-full-noon | Source-only size check | 555 | 529 | 3 | 54 | 54 | 54 | 42 (7.6%) | 15 | 156 | 107 / 687 / 49 | 22.53% | 21 |
| front-057-arcade-full-noon | Expanded Split-Border | 5,883 | 5,126 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 6,099 / 0 | 0.00% | 0 |
| front-057-arcade-full-noon | Orientation-only | 5,883 | 5,126 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 6,099 / 0 | 0.00% | 0 |
| front-057-arcade-full-noon | Full-grid ownership | 5,883 | 5,126 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 6,099 / 0 | 0.00% | 0 |
| front-057-arcade-full-noon | Source-only size check | 5,883 | 5,126 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 6,099 / 0 | 0.00% | 0 |
| front-058-sawtooth-full-noon | Expanded Split-Border | 163 | 161 | 21 | 56 | 56 | 32 | 15 (9.2%) | 6 | 84 | 35 / 114 / 49 | 30.04% | 1 |
| front-058-sawtooth-full-noon | Orientation-only | 163 | 161 | 21 | 56 | 56 | 32 | 15 (9.2%) | 6 | 84 | 35 / 114 / 49 | 30.04% | 1 |
| front-058-sawtooth-full-noon | Full-grid ownership | 163 | 161 | 21 | 56 | 56 | 32 | 15 (9.2%) | 6 | 84 | 35 / 114 / 49 | 30.04% | 1 |
| front-058-sawtooth-full-noon | Source-only size check | 163 | 161 | 21 | 56 | 56 | 32 | 15 (9.2%) | 6 | 84 | 35 / 114 / 49 | 30.04% | 1 |
| front-059-skybridge-full-noon | Expanded Split-Border | 612 | 601 | 17 | 134 | 134 | 134 | 39 (6.4%) | 22 | 159 | 100 / 524 / 59 | 25.54% | 27 |
| front-059-skybridge-full-noon | Orientation-only | 612 | 601 | 17 | 134 | 134 | 134 | 39 (6.4%) | 22 | 159 | 100 / 524 / 59 | 25.54% | 27 |
| front-059-skybridge-full-noon | Full-grid ownership | 612 | 601 | 17 | 134 | 134 | 134 | 39 (6.4%) | 22 | 159 | 100 / 524 / 59 | 25.54% | 27 |
| front-059-skybridge-full-noon | Source-only size check | 612 | 601 | 17 | 134 | 134 | 134 | 39 (6.4%) | 22 | 159 | 100 / 524 / 59 | 25.54% | 27 |
| front-060-terrace-full-noon | Expanded Split-Border | 3,207 | 3,112 | 0 | 409 | 409 | 409 | 409 (12.8%) | 151 | 2,094 | 861 / 2,603 / 1,233 | 30.98% | 173 |
| front-060-terrace-full-noon | Orientation-only | 3,207 | 3,112 | 0 | 409 | 409 | 409 | 409 (12.8%) | 151 | 2,094 | 861 / 2,603 / 1,233 | 30.98% | 173 |
| front-060-terrace-full-noon | Full-grid ownership | 3,207 | 3,112 | 0 | 409 | 409 | 409 | 409 (12.8%) | 151 | 2,094 | 861 / 2,603 / 1,233 | 30.98% | 173 |
| front-060-terrace-full-noon | Source-only size check | 3,207 | 3,112 | 0 | 409 | 409 | 409 | 409 (12.8%) | 151 | 2,094 | 861 / 2,603 / 1,233 | 30.98% | 173 |
| front-061-portico-full-noon | Expanded Split-Border | 198 | 191 | 13 | 53 | 53 | 53 | 0 (0.0%) | 0 | 985 | 52 / 137 / 933 | 8.86% | 0 |
| front-061-portico-full-noon | Orientation-only | 198 | 191 | 13 | 53 | 74 | 74 | 0 (0.0%) | 0 | 985 | 52 / 137 / 933 | 8.86% | 0 |
| front-061-portico-full-noon | Full-grid ownership | 198 | 191 | 13 | 53 | 74 | 74 | 0 (0.0%) | 0 | 985 | 52 / 137 / 933 | 8.86% | 0 |
| front-061-portico-full-noon | Source-only size check | 198 | 191 | 13 | 53 | 74 | 74 | 0 (0.0%) | 0 | 985 | 52 / 137 / 933 | 8.86% | 0 |
| front-062-bell-tower-full-noon | Expanded Split-Border | 328 | 316 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 1,999 | 130 / 199 / 1,869 | 11.17% | 4 |
| front-062-bell-tower-full-noon | Orientation-only | 328 | 316 | 0 | 0 | 138 | 138 | 138 (42.1%) | 39 | 198 | 130 / 199 / 68 | 49.34% | 39 |
| front-062-bell-tower-full-noon | Full-grid ownership | 328 | 316 | 0 | 0 | 138 | 138 | 138 (42.1%) | 39 | 198 | 130 / 199 / 68 | 49.34% | 39 |
| front-062-bell-tower-full-noon | Source-only size check | 328 | 316 | 0 | 0 | 138 | 138 | 138 (42.1%) | 39 | 198 | 130 / 199 / 68 | 49.34% | 39 |
| front-063-viaduct-full-noon | Expanded Split-Border | 4,512 | 4,254 | 6 | 297 | 297 | 28 | 28 (0.6%) | 5 | 47 | 0 / 4,567 / 47 | 0.00% | 0 |
| front-063-viaduct-full-noon | Orientation-only | 4,512 | 4,254 | 6 | 297 | 297 | 28 | 28 (0.6%) | 5 | 47 | 0 / 4,567 / 47 | 0.00% | 0 |
| front-063-viaduct-full-noon | Full-grid ownership | 4,512 | 4,254 | 6 | 297 | 297 | 28 | 28 (0.6%) | 5 | 47 | 0 / 4,567 / 47 | 0.00% | 0 |
| front-063-viaduct-full-noon | Source-only size check | 4,512 | 4,254 | 6 | 297 | 297 | 28 | 28 (0.6%) | 5 | 47 | 0 / 4,567 / 47 | 0.00% | 0 |
| front-064-observatory-full-noon | Expanded Split-Border | 72 | 69 | 2 | 21 | 21 | 21 | 0 (0.0%) | 0 | 2,466 | 28 / 38 / 2,438 | 2.21% | 0 |
| front-064-observatory-full-noon | Orientation-only | 72 | 69 | 2 | 21 | 29 | 29 | 0 (0.0%) | 0 | 904 | 28 / 38 / 876 | 5.77% | 0 |
| front-064-observatory-full-noon | Full-grid ownership | 72 | 69 | 2 | 21 | 29 | 29 | 0 (0.0%) | 0 | 904 | 28 / 38 / 876 | 5.77% | 0 |
| front-064-observatory-full-noon | Source-only size check | 72 | 69 | 2 | 21 | 29 | 29 | 0 (0.0%) | 0 | 904 | 28 / 38 / 876 | 5.77% | 0 |
| front-065-gatehouse-full-noon | Expanded Split-Border | 1,061 | 996 | 20 | 234 | 234 | 234 | 97 (9.1%) | 43 | 309 | 188 / 822 / 121 | 28.51% | 37 |
| front-065-gatehouse-full-noon | Orientation-only | 1,061 | 996 | 20 | 234 | 234 | 234 | 97 (9.1%) | 43 | 309 | 188 / 822 / 121 | 28.51% | 37 |
| front-065-gatehouse-full-noon | Full-grid ownership | 1,061 | 996 | 20 | 234 | 234 | 234 | 97 (9.1%) | 43 | 309 | 188 / 822 / 121 | 28.51% | 37 |
| front-065-gatehouse-full-noon | Source-only size check | 1,061 | 996 | 20 | 234 | 234 | 234 | 97 (9.1%) | 43 | 309 | 188 / 822 / 121 | 28.51% | 37 |
| front-066-gabled-hall-full-noon | Expanded Split-Border | 3,603 | 3,413 | 43 | 459 | 459 | 459 | 162 (4.5%) | 60 | 1,307 | 501 / 3,049 / 806 | 20.63% | 96 |
| front-066-gabled-hall-full-noon | Orientation-only | 3,603 | 3,413 | 43 | 459 | 459 | 459 | 162 (4.5%) | 60 | 1,307 | 501 / 3,049 / 806 | 20.63% | 96 |
| front-066-gabled-hall-full-noon | Full-grid ownership | 3,603 | 3,413 | 43 | 459 | 459 | 459 | 162 (4.5%) | 60 | 1,307 | 501 / 3,049 / 806 | 20.63% | 96 |
| front-066-gabled-hall-full-noon | Source-only size check | 3,603 | 3,413 | 43 | 459 | 459 | 459 | 162 (4.5%) | 60 | 1,307 | 501 / 3,049 / 806 | 20.63% | 96 |
| front-067-crane-full-noon | Expanded Split-Border | 56 | 56 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 51 / 0 | 0.00% | 0 |
| front-067-crane-full-noon | Orientation-only | 56 | 56 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 51 / 0 | 0.00% | 0 |
| front-067-crane-full-noon | Full-grid ownership | 56 | 56 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 51 / 0 | 0.00% | 0 |
| front-067-crane-full-noon | Source-only size check | 56 | 56 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 51 / 0 | 0.00% | 0 |
| front-068-water-tower-full-noon | Expanded Split-Border | 585 | 576 | 41 | 162 | 162 | 162 | 124 (21.2%) | 76 | 424 | 258 / 352 / 166 | 49.90% | 101 |
| front-068-water-tower-full-noon | Orientation-only | 585 | 576 | 41 | 162 | 162 | 162 | 124 (21.2%) | 76 | 424 | 258 / 352 / 166 | 49.90% | 101 |
| front-068-water-tower-full-noon | Full-grid ownership | 585 | 576 | 41 | 162 | 162 | 162 | 124 (21.2%) | 76 | 424 | 258 / 352 / 166 | 49.90% | 101 |
| front-068-water-tower-full-noon | Source-only size check | 585 | 576 | 41 | 162 | 162 | 162 | 124 (21.2%) | 76 | 424 | 258 / 352 / 166 | 49.90% | 101 |
| front-069-windmill-full-noon | Expanded Split-Border | 1,762 | 1,675 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 1,661 / 0 | 0.00% | 0 |
| front-069-windmill-full-noon | Orientation-only | 1,762 | 1,675 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 1,661 / 0 | 0.00% | 0 |
| front-069-windmill-full-noon | Full-grid ownership | 1,762 | 1,675 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 1,661 / 0 | 0.00% | 0 |
| front-069-windmill-full-noon | Source-only size check | 1,762 | 1,675 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 1,661 / 0 | 0.00% | 0 |
| front-070-vault-full-noon | Expanded Split-Border | 127 | 127 | 33 | 59 | 59 | 47 | 0 (0.0%) | 0 | 666 | 28 / 110 / 638 | 6.97% | 4 |
| front-070-vault-full-noon | Orientation-only | 127 | 127 | 33 | 59 | 66 | 54 | 0 (0.0%) | 0 | 467 | 27 / 111 / 440 | 8.93% | 1 |
| front-070-vault-full-noon | Full-grid ownership | 127 | 127 | 33 | 59 | 66 | 54 | 7 (5.5%) | 4 | 7 | 7 / 131 / 0 | 9.66% | 4 |
| front-070-vault-full-noon | Source-only size check | 127 | 127 | 33 | 59 | 66 | 54 | 7 (5.5%) | 4 | 7 | 7 / 131 / 0 | 9.66% | 4 |
| front-071-arcade-full-noon | Expanded Split-Border | 505 | 495 | 54 | 167 | 167 | 167 | 114 (22.6%) | 62 | 183 | 126 / 338 / 57 | 38.95% | 63 |
| front-071-arcade-full-noon | Orientation-only | 505 | 495 | 54 | 167 | 167 | 167 | 114 (22.6%) | 62 | 183 | 126 / 338 / 57 | 38.95% | 63 |
| front-071-arcade-full-noon | Full-grid ownership | 505 | 495 | 54 | 167 | 167 | 167 | 114 (22.6%) | 62 | 183 | 126 / 338 / 57 | 38.95% | 63 |
| front-071-arcade-full-noon | Source-only size check | 505 | 495 | 54 | 167 | 167 | 167 | 114 (22.6%) | 62 | 183 | 126 / 338 / 57 | 38.95% | 63 |
| front-072-sawtooth-full-noon | Expanded Split-Border | 4,107 | 3,204 | 8 | 280 | 280 | 280 | 280 (6.8%) | 128 | 2,669 | 1,045 / 2,993 / 1,624 | 31.16% | 153 |
| front-072-sawtooth-full-noon | Orientation-only | 4,107 | 3,204 | 8 | 280 | 280 | 280 | 280 (6.8%) | 128 | 2,669 | 1,045 / 2,993 / 1,624 | 31.16% | 153 |
| front-072-sawtooth-full-noon | Full-grid ownership | 4,107 | 3,204 | 8 | 280 | 280 | 280 | 280 (6.8%) | 128 | 2,669 | 1,045 / 2,993 / 1,624 | 31.16% | 153 |
| front-072-sawtooth-full-noon | Source-only size check | 4,107 | 3,204 | 8 | 280 | 280 | 280 | 280 (6.8%) | 128 | 2,669 | 1,045 / 2,993 / 1,624 | 31.16% | 153 |
| front-073-skybridge-full-noon | Expanded Split-Border | 102 | 101 | 2 | 20 | 20 | 20 | 0 (0.0%) | 0 | 2,393 | 38 / 59 / 2,355 | 3.05% | 0 |
| front-073-skybridge-full-noon | Orientation-only | 102 | 101 | 2 | 20 | 38 | 38 | 0 (0.0%) | 0 | 228 | 25 / 72 / 203 | 15.38% | 0 |
| front-073-skybridge-full-noon | Full-grid ownership | 102 | 101 | 2 | 20 | 38 | 38 | 18 (17.6%) | 6 | 18 | 18 / 79 / 0 | 31.30% | 6 |
| front-073-skybridge-full-noon | Source-only size check | 102 | 101 | 2 | 20 | 38 | 38 | 18 (17.6%) | 6 | 18 | 18 / 79 / 0 | 31.30% | 6 |
| front-074-terrace-full-noon | Expanded Split-Border | 412 | 389 | 0 | 2 | 2 | 2 | 2 (0.5%) | 0 | 80 | 68 / 373 / 12 | 26.10% | 7 |
| front-074-terrace-full-noon | Orientation-only | 412 | 389 | 0 | 2 | 2 | 2 | 2 (0.5%) | 0 | 80 | 68 / 373 / 12 | 26.10% | 7 |
| front-074-terrace-full-noon | Full-grid ownership | 412 | 389 | 0 | 2 | 2 | 2 | 2 (0.5%) | 0 | 80 | 68 / 373 / 12 | 26.10% | 7 |
| front-074-terrace-full-noon | Source-only size check | 412 | 389 | 0 | 2 | 2 | 2 | 2 (0.5%) | 0 | 80 | 68 / 373 / 12 | 26.10% | 7 |
| front-075-portico-full-noon | Expanded Split-Border | 4,820 | 4,662 | 61 | 1,224 | 1,224 | 978 | 456 (9.5%) | 187 | 1,157 | 929 / 4,044 / 228 | 30.31% | 352 |
| front-075-portico-full-noon | Orientation-only | 4,820 | 4,662 | 61 | 1,224 | 1,150 | 904 | 456 (9.5%) | 187 | 1,157 | 929 / 4,044 / 228 | 30.31% | 352 |
| front-075-portico-full-noon | Full-grid ownership | 4,820 | 4,662 | 61 | 1,224 | 1,150 | 904 | 456 (9.5%) | 187 | 1,157 | 929 / 4,044 / 228 | 30.31% | 352 |
| front-075-portico-full-noon | Source-only size check | 4,820 | 4,662 | 61 | 1,224 | 1,150 | 904 | 456 (9.5%) | 187 | 1,157 | 929 / 4,044 / 228 | 30.31% | 352 |
| front-076-bell-tower-full-noon | Expanded Split-Border | 117 | 115 | 5 | 35 | 35 | 35 | 0 (0.0%) | 0 | 1,547 | 54 / 88 / 1,493 | 6.39% | 0 |
| front-076-bell-tower-full-noon | Orientation-only | 117 | 115 | 5 | 35 | 52 | 52 | 0 (0.0%) | 0 | 314 | 54 / 88 / 260 | 23.68% | 2 |
| front-076-bell-tower-full-noon | Full-grid ownership | 117 | 115 | 5 | 35 | 52 | 52 | 0 (0.0%) | 0 | 314 | 54 / 88 / 260 | 23.68% | 2 |
| front-076-bell-tower-full-noon | Source-only size check | 117 | 115 | 5 | 35 | 52 | 52 | 0 (0.0%) | 0 | 314 | 54 / 88 / 260 | 23.68% | 2 |
| front-077-viaduct-full-noon | Expanded Split-Border | 520 | 512 | 45 | 96 | 96 | 3 | 0 (0.0%) | 0 | 1,359 | 163 / 293 / 1,196 | 17.96% | 14 |
| front-077-viaduct-full-noon | Orientation-only | 520 | 512 | 45 | 96 | 281 | 188 | 185 (35.6%) | 183 | 188 | 184 / 272 / 4 | 57.14% | 183 |
| front-077-viaduct-full-noon | Full-grid ownership | 520 | 512 | 45 | 96 | 281 | 188 | 185 (35.6%) | 183 | 188 | 184 / 272 / 4 | 57.14% | 183 |
| front-077-viaduct-full-noon | Source-only size check | 520 | 512 | 45 | 96 | 281 | 188 | 185 (35.6%) | 183 | 188 | 184 / 272 / 4 | 57.14% | 183 |
| front-078-observatory-full-noon | Expanded Split-Border | 2,746 | 2,662 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 2,959 / 0 | 0.00% | 0 |
| front-078-observatory-full-noon | Orientation-only | 2,746 | 2,662 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 2,959 / 0 | 0.00% | 0 |
| front-078-observatory-full-noon | Full-grid ownership | 2,746 | 2,662 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 2,959 / 0 | 0.00% | 0 |
| front-078-observatory-full-noon | Source-only size check | 2,746 | 2,662 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 2,959 / 0 | 0.00% | 0 |
| front-079-gatehouse-full-noon | Expanded Split-Border | 145 | 142 | 5 | 12 | 12 | 12 | 0 (0.0%) | 0 | 1,525 | 26 / 99 / 1,499 | 3.15% | 0 |
| front-079-gatehouse-full-noon | Orientation-only | 145 | 142 | 5 | 12 | 34 | 34 | 0 (0.0%) | 0 | 168 | 42 / 83 / 126 | 28.67% | 3 |
| front-079-gatehouse-full-noon | Full-grid ownership | 145 | 142 | 5 | 12 | 34 | 34 | 11 (7.6%) | 11 | 11 | 11 / 114 / 0 | 16.18% | 11 |
| front-079-gatehouse-full-noon | Source-only size check | 145 | 142 | 5 | 12 | 34 | 34 | 11 (7.6%) | 11 | 11 | 11 / 114 / 0 | 16.18% | 11 |
| front-080-gabled-hall-full-noon | Expanded Split-Border | 962 | 925 | 18 | 198 | 198 | 198 | 150 (15.6%) | 59 | 465 | 196 / 703 / 269 | 28.74% | 35 |
| front-080-gabled-hall-full-noon | Orientation-only | 962 | 925 | 18 | 198 | 198 | 198 | 150 (15.6%) | 59 | 465 | 196 / 703 / 269 | 28.74% | 35 |
| front-080-gabled-hall-full-noon | Full-grid ownership | 962 | 925 | 18 | 198 | 198 | 198 | 150 (15.6%) | 59 | 465 | 196 / 703 / 269 | 28.74% | 35 |
| front-080-gabled-hall-full-noon | Source-only size check | 962 | 925 | 18 | 198 | 198 | 198 | 150 (15.6%) | 59 | 465 | 196 / 703 / 269 | 28.74% | 35 |
| front-081-crane-full-noon | Expanded Split-Border | 1,821 | 1,749 | 19 | 350 | 350 | 350 | 350 (19.2%) | 98 | 1,171 | 884 / 1,199 / 287 | 54.33% | 155 |
| front-081-crane-full-noon | Orientation-only | 1,821 | 1,749 | 19 | 350 | 451 | 451 | 350 (19.2%) | 98 | 1,171 | 884 / 1,199 / 287 | 54.33% | 155 |
| front-081-crane-full-noon | Full-grid ownership | 1,821 | 1,749 | 19 | 350 | 451 | 451 | 350 (19.2%) | 98 | 1,171 | 884 / 1,199 / 287 | 54.33% | 155 |
| front-081-crane-full-noon | Source-only size check | 1,821 | 1,749 | 19 | 350 | 451 | 451 | 350 (19.2%) | 98 | 1,171 | 884 / 1,199 / 287 | 54.33% | 155 |
| front-082-water-tower-full-noon | Expanded Split-Border | 103 | 103 | 2 | 3 | 3 | 3 | 3 (2.9%) | 3 | 3 | 3 / 84 / 0 | 6.67% | 3 |
| front-082-water-tower-full-noon | Orientation-only | 103 | 103 | 2 | 3 | 3 | 3 | 3 (2.9%) | 3 | 3 | 3 / 84 / 0 | 6.67% | 3 |
| front-082-water-tower-full-noon | Full-grid ownership | 103 | 103 | 2 | 3 | 3 | 3 | 3 (2.9%) | 3 | 3 | 3 / 84 / 0 | 6.67% | 3 |
| front-082-water-tower-full-noon | Source-only size check | 103 | 103 | 2 | 3 | 3 | 3 | 3 (2.9%) | 3 | 3 | 3 / 84 / 0 | 6.67% | 3 |
| front-083-windmill-full-noon | Expanded Split-Border | 337 | 321 | 8 | 67 | 67 | 67 | 63 (18.7%) | 36 | 152 | 73 / 218 / 79 | 32.96% | 16 |
| front-083-windmill-full-noon | Orientation-only | 337 | 321 | 8 | 67 | 67 | 67 | 63 (18.7%) | 36 | 152 | 73 / 218 / 79 | 32.96% | 16 |
| front-083-windmill-full-noon | Full-grid ownership | 337 | 321 | 8 | 67 | 67 | 67 | 63 (18.7%) | 36 | 152 | 73 / 218 / 79 | 32.96% | 16 |
| front-083-windmill-full-noon | Source-only size check | 337 | 321 | 8 | 67 | 67 | 67 | 63 (18.7%) | 36 | 152 | 73 / 218 / 79 | 32.96% | 16 |
| front-084-vault-full-noon | Expanded Split-Border | 2,633 | 2,490 | 0 | 225 | 225 | 225 | 164 (6.2%) | 33 | 1,061 | 547 / 3,107 / 514 | 23.20% | 75 |
| front-084-vault-full-noon | Orientation-only | 2,633 | 2,490 | 0 | 225 | 225 | 225 | 164 (6.2%) | 33 | 1,061 | 547 / 3,107 / 514 | 23.20% | 75 |
| front-084-vault-full-noon | Full-grid ownership | 2,633 | 2,490 | 0 | 225 | 225 | 225 | 164 (6.2%) | 33 | 1,061 | 547 / 3,107 / 514 | 23.20% | 75 |
| front-084-vault-full-noon | Source-only size check | 2,633 | 2,490 | 0 | 225 | 225 | 225 | 164 (6.2%) | 33 | 1,061 | 547 / 3,107 / 514 | 23.20% | 75 |
| front-085-arcade-full-noon | Expanded Split-Border | 194 | 193 | 39 | 62 | 62 | 32 | 32 (16.5%) | 15 | 77 | 49 / 133 / 28 | 37.84% | 19 |
| front-085-arcade-full-noon | Orientation-only | 194 | 193 | 39 | 62 | 62 | 32 | 32 (16.5%) | 15 | 77 | 49 / 133 / 28 | 37.84% | 19 |
| front-085-arcade-full-noon | Full-grid ownership | 194 | 193 | 39 | 62 | 62 | 32 | 32 (16.5%) | 15 | 77 | 49 / 133 / 28 | 37.84% | 19 |
| front-085-arcade-full-noon | Source-only size check | 194 | 193 | 39 | 62 | 62 | 32 | 32 (16.5%) | 15 | 77 | 49 / 133 / 28 | 37.84% | 19 |
| front-086-sawtooth-full-noon | Expanded Split-Border | 373 | 365 | 18 | 72 | 72 | 72 | 46 (12.3%) | 14 | 137 | 108 / 238 / 29 | 44.72% | 33 |
| front-086-sawtooth-full-noon | Orientation-only | 373 | 365 | 18 | 72 | 72 | 72 | 46 (12.3%) | 14 | 137 | 108 / 238 / 29 | 44.72% | 33 |
| front-086-sawtooth-full-noon | Full-grid ownership | 373 | 365 | 18 | 72 | 72 | 72 | 46 (12.3%) | 14 | 137 | 108 / 238 / 29 | 44.72% | 33 |
| front-086-sawtooth-full-noon | Source-only size check | 373 | 365 | 18 | 72 | 72 | 72 | 46 (12.3%) | 14 | 137 | 108 / 238 / 29 | 44.72% | 33 |
| front-087-skybridge-full-noon | Expanded Split-Border | 3,372 | 3,182 | 11 | 0 | 0 | 0 | 0 (0.0%) | 0 | 52 | 52 / 3,747 / 0 | 2.70% | 0 |
| front-087-skybridge-full-noon | Orientation-only | 3,372 | 3,182 | 11 | 0 | 0 | 0 | 0 (0.0%) | 0 | 52 | 52 / 3,747 / 0 | 2.70% | 0 |
| front-087-skybridge-full-noon | Full-grid ownership | 3,372 | 3,182 | 11 | 0 | 0 | 0 | 0 (0.0%) | 0 | 52 | 52 / 3,747 / 0 | 2.70% | 0 |
| front-087-skybridge-full-noon | Source-only size check | 3,372 | 3,182 | 11 | 0 | 0 | 0 | 0 (0.0%) | 0 | 52 | 52 / 3,747 / 0 | 2.70% | 0 |
| front-088-terrace-full-noon | Expanded Split-Border | 155 | 149 | 21 | 72 | 72 | 72 | 35 (22.6%) | 11 | 72 | 53 / 114 / 19 | 44.35% | 18 |
| front-088-terrace-full-noon | Orientation-only | 155 | 149 | 21 | 72 | 72 | 72 | 35 (22.6%) | 11 | 72 | 53 / 114 / 19 | 44.35% | 18 |
| front-088-terrace-full-noon | Full-grid ownership | 155 | 149 | 21 | 72 | 72 | 72 | 35 (22.6%) | 11 | 72 | 53 / 114 / 19 | 44.35% | 18 |
| front-088-terrace-full-noon | Source-only size check | 155 | 149 | 21 | 72 | 72 | 72 | 35 (22.6%) | 11 | 72 | 53 / 114 / 19 | 44.35% | 18 |
| front-089-portico-full-noon | Expanded Split-Border | 1,022 | 981 | 68 | 274 | 274 | 274 | 0 (0.0%) | 0 | 746 | 225 / 777 / 521 | 25.74% | 10 |
| front-089-portico-full-noon | Orientation-only | 1,022 | 981 | 68 | 274 | 319 | 319 | 102 (10.0%) | 58 | 263 | 189 / 813 / 74 | 29.88% | 94 |
| front-089-portico-full-noon | Full-grid ownership | 1,022 | 981 | 68 | 274 | 319 | 319 | 102 (10.0%) | 58 | 263 | 189 / 813 / 74 | 29.88% | 94 |
| front-089-portico-full-noon | Source-only size check | 1,022 | 981 | 68 | 274 | 319 | 319 | 102 (10.0%) | 58 | 263 | 189 / 813 / 74 | 29.88% | 94 |
| front-090-bell-tower-full-noon | Expanded Split-Border | 3,081 | 2,999 | 2 | 122 | 122 | 122 | 122 (4.0%) | 21 | 498 | 464 / 2,733 / 34 | 25.12% | 48 |
| front-090-bell-tower-full-noon | Orientation-only | 3,081 | 2,999 | 2 | 122 | 122 | 122 | 122 (4.0%) | 21 | 498 | 464 / 2,733 / 34 | 25.12% | 48 |
| front-090-bell-tower-full-noon | Full-grid ownership | 3,081 | 2,999 | 2 | 122 | 122 | 122 | 122 (4.0%) | 21 | 498 | 464 / 2,733 / 34 | 25.12% | 48 |
| front-090-bell-tower-full-noon | Source-only size check | 3,081 | 2,999 | 2 | 122 | 122 | 122 | 122 (4.0%) | 21 | 498 | 464 / 2,733 / 34 | 25.12% | 48 |
| front-091-viaduct-full-noon | Expanded Split-Border | 158 | 154 | 53 | 109 | 109 | 109 | 80 (50.6%) | 49 | 80 | 80 / 79 / 0 | 66.95% | 49 |
| front-091-viaduct-full-noon | Orientation-only | 158 | 154 | 53 | 109 | 109 | 109 | 80 (50.6%) | 49 | 80 | 80 / 79 / 0 | 66.95% | 49 |
| front-091-viaduct-full-noon | Full-grid ownership | 158 | 154 | 53 | 109 | 109 | 109 | 80 (50.6%) | 49 | 80 | 80 / 79 / 0 | 66.95% | 49 |
| front-091-viaduct-full-noon | Source-only size check | 158 | 154 | 53 | 109 | 109 | 109 | 80 (50.6%) | 49 | 80 | 80 / 79 / 0 | 66.95% | 49 |
| front-092-observatory-full-noon | Expanded Split-Border | 617 | 581 | 51 | 167 | 167 | 167 | 0 (0.0%) | 0 | 377 | 126 / 503 / 251 | 25.05% | 6 |
| front-092-observatory-full-noon | Orientation-only | 617 | 581 | 51 | 167 | 266 | 266 | 78 (12.6%) | 29 | 187 | 165 / 464 / 22 | 40.44% | 45 |
| front-092-observatory-full-noon | Full-grid ownership | 617 | 581 | 51 | 167 | 266 | 266 | 78 (12.6%) | 29 | 187 | 165 / 464 / 22 | 40.44% | 45 |
| front-092-observatory-full-noon | Source-only size check | 617 | 581 | 51 | 167 | 266 | 266 | 78 (12.6%) | 29 | 187 | 165 / 464 / 22 | 40.44% | 45 |
| front-093-gatehouse-full-noon | Expanded Split-Border | 4,129 | 4,026 | 0 | 487 | 487 | 487 | 487 (11.8%) | 120 | 2,436 | 1,103 / 3,510 / 1,333 | 31.30% | 228 |
| front-093-gatehouse-full-noon | Orientation-only | 4,129 | 4,026 | 0 | 487 | 487 | 487 | 487 (11.8%) | 120 | 2,436 | 1,103 / 3,510 / 1,333 | 31.30% | 228 |
| front-093-gatehouse-full-noon | Full-grid ownership | 4,129 | 4,026 | 0 | 487 | 487 | 487 | 487 (11.8%) | 120 | 2,436 | 1,103 / 3,510 / 1,333 | 31.30% | 228 |
| front-093-gatehouse-full-noon | Source-only size check | 4,129 | 4,026 | 0 | 487 | 487 | 487 | 487 (11.8%) | 120 | 2,436 | 1,103 / 3,510 / 1,333 | 31.30% | 228 |
| front-094-gabled-hall-full-noon | Expanded Split-Border | 80 | 77 | 0 | 22 | 22 | 22 | 0 (0.0%) | 0 | 1,752 | 26 / 38 / 1,726 | 2.86% | 6 |
| front-094-gabled-hall-full-noon | Orientation-only | 80 | 77 | 0 | 22 | 33 | 33 | 0 (0.0%) | 0 | 628 | 26 / 38 / 602 | 7.51% | 4 |
| front-094-gabled-hall-full-noon | Full-grid ownership | 80 | 77 | 0 | 22 | 33 | 33 | 11 (13.8%) | 4 | 11 | 11 / 53 / 0 | 29.33% | 4 |
| front-094-gabled-hall-full-noon | Source-only size check | 80 | 77 | 0 | 22 | 33 | 33 | 11 (13.8%) | 4 | 11 | 11 / 53 / 0 | 29.33% | 4 |
| front-095-crane-full-noon | Expanded Split-Border | 296 | 284 | 12 | 84 | 84 | 84 | 59 (19.9%) | 46 | 145 | 92 / 241 / 53 | 38.49% | 60 |
| front-095-crane-full-noon | Orientation-only | 296 | 284 | 12 | 84 | 84 | 84 | 59 (19.9%) | 46 | 145 | 92 / 241 / 53 | 38.49% | 60 |
| front-095-crane-full-noon | Full-grid ownership | 296 | 284 | 12 | 84 | 84 | 84 | 59 (19.9%) | 46 | 145 | 92 / 241 / 53 | 38.49% | 60 |
| front-095-crane-full-noon | Source-only size check | 296 | 284 | 12 | 84 | 84 | 84 | 59 (19.9%) | 46 | 145 | 92 / 241 / 53 | 38.49% | 60 |
| front-096-water-tower-full-noon | Expanded Split-Border | 1,961 | 1,914 | 5 | 378 | 378 | 378 | 378 (19.3%) | 175 | 2,083 | 932 / 972 / 1,151 | 46.75% | 206 |
| front-096-water-tower-full-noon | Orientation-only | 1,961 | 1,914 | 5 | 378 | 378 | 378 | 378 (19.3%) | 175 | 2,083 | 932 / 972 / 1,151 | 46.75% | 206 |
| front-096-water-tower-full-noon | Full-grid ownership | 1,961 | 1,914 | 5 | 378 | 378 | 378 | 378 (19.3%) | 175 | 2,083 | 932 / 972 / 1,151 | 46.75% | 206 |
| front-096-water-tower-full-noon | Source-only size check | 1,961 | 1,914 | 5 | 378 | 378 | 378 | 378 (19.3%) | 175 | 2,083 | 932 / 972 / 1,151 | 46.75% | 206 |
| front-097-windmill-full-noon | Expanded Split-Border | 63 | 63 | 4 | 3 | 3 | 3 | 0 (0.0%) | 0 | 114 | 38 / 20 / 76 | 44.19% | 5 |
| front-097-windmill-full-noon | Orientation-only | 63 | 63 | 4 | 3 | 3 | 3 | 0 (0.0%) | 0 | 114 | 38 / 20 / 76 | 44.19% | 5 |
| front-097-windmill-full-noon | Full-grid ownership | 63 | 63 | 4 | 3 | 3 | 3 | 0 (0.0%) | 0 | 114 | 38 / 20 / 76 | 44.19% | 5 |
| front-097-windmill-full-noon | Source-only size check | 63 | 63 | 4 | 3 | 3 | 3 | 0 (0.0%) | 0 | 114 | 38 / 20 / 76 | 44.19% | 5 |
| front-098-vault-full-noon | Expanded Split-Border | 314 | 305 | 2 | 8 | 8 | 8 | 0 (0.0%) | 0 | 165 | 46 / 322 / 119 | 17.26% | 0 |
| front-098-vault-full-noon | Orientation-only | 314 | 305 | 2 | 8 | 8 | 8 | 0 (0.0%) | 0 | 165 | 46 / 322 / 119 | 17.26% | 0 |
| front-098-vault-full-noon | Full-grid ownership | 314 | 305 | 2 | 8 | 8 | 8 | 0 (0.0%) | 0 | 165 | 46 / 322 / 119 | 17.26% | 0 |
| front-098-vault-full-noon | Source-only size check | 314 | 305 | 2 | 8 | 8 | 8 | 0 (0.0%) | 0 | 165 | 46 / 322 / 119 | 17.26% | 0 |
| front-099-arcade-full-noon | Expanded Split-Border | 5,183 | 4,982 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-099-arcade-full-noon | Orientation-only | 5,183 | 4,982 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-099-arcade-full-noon | Full-grid ownership | 5,183 | 4,982 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-099-arcade-full-noon | Source-only size check | 5,183 | 4,982 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 0 | 0 / 5,144 / 0 | 0.00% | 0 |
| front-100-sawtooth-full-noon | Expanded Split-Border | 75 | 75 | 0 | 16 | 16 | 16 | 0 (0.0%) | 0 | 4,883 | 25 / 44 / 4,858 | 1.01% | 0 |
| front-100-sawtooth-full-noon | Orientation-only | 75 | 75 | 0 | 16 | 39 | 39 | 23 (30.7%) | 13 | 23 | 23 / 46 / 0 | 50.00% | 13 |
| front-100-sawtooth-full-noon | Full-grid ownership | 75 | 75 | 0 | 16 | 39 | 39 | 23 (30.7%) | 13 | 23 | 23 / 46 / 0 | 50.00% | 13 |
| front-100-sawtooth-full-noon | Source-only size check | 75 | 75 | 0 | 16 | 39 | 39 | 23 (30.7%) | 13 | 23 | 23 / 46 / 0 | 50.00% | 13 |
