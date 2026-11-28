# 12 development views, neighboring ruler reuse

Measured 12 screenshots. Fixture SHA-256 `45a1ea6ff7e7ee3059a822201616e9acac8ccaf53e866c4fe09ec516d897440c`. [Measurement definitions](stage-dropoff.md)

## Pooled results

| Role | Run | Disposition | Visible | Masked | Seed | Expanded | Split eligible | Oriented wall | Visible wall faces matched | Matched face IDs | Packed blocks | Strict correct / missed / extra | Strict placement F1 | Facade placement F1 | Strict XYZ + ID F1 | Facade XYZ + ID F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Baseline | Expanded Split-Border | Current default | 10,029 | 9,264 | 161 | 1,041 | 1,041 | 1,008 | 570 (5.7%) | 190 | 16,610 | 2,510 / 7,856 / 14,100 | 18.61% | 19.11% | 2.25% | 2.31% |
| Experiment | Neighbor ruler reuse | Experimental | 10,029 | 9,264 | 161 | 1,041 | 1,041 | 1,008 | 570 (5.7%) | 190 | 16,610 | 2,510 / 7,856 / 14,100 | 18.61% | 19.11% | 2.25% | 2.31% |

## Each screenshot and run

| Build and view | Run | Visible | Masked | Seed | Expanded | Split eligible | Oriented wall | Visible wall faces matched | Matched face IDs | Packed blocks | Strict correct / missed / extra | Strict placement F1 | Strict exact IDs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| front-008-observatory-full-noon | Expanded Split-Border | 676 | 646 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 5,058 | 380 / 339 / 4,678 | 13.16% | 1 |
| front-008-observatory-full-noon | Neighbor ruler reuse | 676 | 646 | 0 | 0 | 0 | 0 | 0 (0.0%) | 0 | 5,058 | 380 / 339 / 4,678 | 13.16% | 1 |
| front-013-windmill-full-noon | Expanded Split-Border | 92 | 90 | 8 | 31 | 31 | 31 | 23 (25.0%) | 9 | 40 | 32 / 45 / 8 | 54.70% | 12 |
| front-013-windmill-full-noon | Neighbor ruler reuse | 92 | 90 | 8 | 31 | 31 | 31 | 23 (25.0%) | 9 | 40 | 32 / 45 / 8 | 54.70% | 12 |
| front-014-vault-full-noon | Expanded Split-Border | 200 | 191 | 2 | 3 | 3 | 3 | 0 (0.0%) | 0 | 116 | 40 / 182 / 76 | 23.67% | 0 |
| front-014-vault-full-noon | Neighbor ruler reuse | 200 | 191 | 2 | 3 | 3 | 3 | 0 (0.0%) | 0 | 116 | 40 / 182 / 76 | 23.67% | 0 |
| front-034-bell-tower-full-noon | Expanded Split-Border | 63 | 62 | 0 | 18 | 18 | 18 | 0 (0.0%) | 0 | 1,355 | 24 / 52 / 1,331 | 3.35% | 0 |
| front-034-bell-tower-full-noon | Neighbor ruler reuse | 63 | 62 | 0 | 18 | 18 | 18 | 0 (0.0%) | 0 | 1,355 | 24 / 52 / 1,331 | 3.35% | 0 |
| front-040-water-tower-full-noon | Expanded Split-Border | 87 | 87 | 3 | 4 | 4 | 4 | 0 (0.0%) | 0 | 568 | 51 / 35 / 517 | 15.60% | 0 |
| front-040-water-tower-full-noon | Neighbor ruler reuse | 87 | 87 | 3 | 4 | 4 | 4 | 0 (0.0%) | 0 | 568 | 51 / 35 / 517 | 15.60% | 0 |
| front-049-viaduct-full-noon | Expanded Split-Border | 115 | 114 | 20 | 42 | 42 | 21 | 0 (0.0%) | 0 | 852 | 40 / 72 / 812 | 8.30% | 0 |
| front-049-viaduct-full-noon | Neighbor ruler reuse | 115 | 114 | 20 | 42 | 42 | 21 | 0 (0.0%) | 0 | 852 | 40 / 72 / 812 | 8.30% | 0 |
| front-054-water-tower-full-noon | Expanded Split-Border | 3,057 | 2,601 | 0 | 8 | 8 | 8 | 8 (0.3%) | 2 | 530 | 467 / 2,668 / 63 | 25.48% | 30 |
| front-054-water-tower-full-noon | Neighbor ruler reuse | 3,057 | 2,601 | 0 | 8 | 8 | 8 | 8 (0.3%) | 2 | 530 | 467 / 2,668 / 63 | 25.48% | 30 |
| front-055-windmill-full-noon | Expanded Split-Border | 113 | 109 | 33 | 51 | 51 | 51 | 27 (23.9%) | 21 | 64 | 38 / 61 / 26 | 46.63% | 5 |
| front-055-windmill-full-noon | Neighbor ruler reuse | 113 | 109 | 33 | 51 | 51 | 51 | 27 (23.9%) | 21 | 64 | 38 / 61 / 26 | 46.63% | 5 |
| front-066-gabled-hall-full-noon | Expanded Split-Border | 3,603 | 3,413 | 43 | 459 | 459 | 459 | 162 (4.5%) | 60 | 1,307 | 501 / 3,049 / 806 | 20.63% | 96 |
| front-066-gabled-hall-full-noon | Neighbor ruler reuse | 3,603 | 3,413 | 43 | 459 | 459 | 459 | 162 (4.5%) | 60 | 1,307 | 501 / 3,049 / 806 | 20.63% | 96 |
| front-070-vault-full-noon | Expanded Split-Border | 127 | 127 | 33 | 59 | 59 | 47 | 0 (0.0%) | 0 | 666 | 28 / 110 / 638 | 6.97% | 4 |
| front-070-vault-full-noon | Neighbor ruler reuse | 127 | 127 | 33 | 59 | 59 | 47 | 0 (0.0%) | 0 | 666 | 28 / 110 / 638 | 6.97% | 4 |
| front-081-crane-full-noon | Expanded Split-Border | 1,821 | 1,749 | 19 | 350 | 350 | 350 | 350 (19.2%) | 98 | 1,171 | 884 / 1,199 / 287 | 54.33% | 155 |
| front-081-crane-full-noon | Neighbor ruler reuse | 1,821 | 1,749 | 19 | 350 | 350 | 350 | 350 (19.2%) | 98 | 1,171 | 884 / 1,199 / 287 | 54.33% | 155 |
| front-100-sawtooth-full-noon | Expanded Split-Border | 75 | 75 | 0 | 16 | 16 | 16 | 0 (0.0%) | 0 | 4,883 | 25 / 44 / 4,858 | 1.01% | 0 |
| front-100-sawtooth-full-noon | Neighbor ruler reuse | 75 | 75 | 0 | 16 | 16 | 16 | 0 (0.0%) | 0 | 4,883 | 25 / 44 / 4,858 | 1.01% | 0 |
