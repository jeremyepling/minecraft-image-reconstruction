# Portico 075 afternoon

Measured 1 screenshot. Fixture SHA-256 `22cc9eb18097c7973b21ed7ec8d758efb92cf591bddc4d63f06b968174af20e8`. [Measurement definitions](stage-dropoff.md)

## Pooled results

| Role | Run | Disposition | Visible | Masked | Seed | Expanded | Split eligible | Oriented wall | Visible wall faces matched | Matched face IDs | Packed blocks | Strict correct / missed / extra | Strict placement F1 | Facade placement F1 | Strict XYZ + ID F1 | Facade XYZ + ID F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Baseline | Expanded Split-Border | Current default | 4,820 | 4,687 | 77 | 984 | 984 | 800 | 331 (6.9%) | 159 | 1,523 | 968 / 4,005 / 555 | 29.80% | 31.12% | 11.33% | 11.86% |
| Challenger | Orientation-only | Retained challenger | 4,820 | 4,687 | 77 | 984 | 530 | 346 | 178 (3.7%) | 91 | 754 | 507 / 4,466 / 247 | 17.71% | 18.60% | 4.33% | 4.56% |
| Challenger | Full-grid ownership | Retained challenger | 4,820 | 4,687 | 77 | 984 | 530 | 346 | 0 (0.0%) | 0 | 279 | 256 / 4,717 / 23 | 9.75% | 10.31% | 0.00% | 0.00% |
| Experiment | Source-only size check | Experimental | 4,820 | 4,687 | 77 | 984 | 530 | 346 | 178 (3.7%) | 91 | 754 | 507 / 4,466 / 247 | 17.71% | 18.60% | 4.33% | 4.56% |
| Experiment | Reference grid inside retained masks | Reference only | 4,820 | 4,687 | Bypass | Bypass | 4,324 | 3,514 | 2,297 (47.7%) | 2,225 | 2,357 | 2,357 / 2,616 / 0 | 64.31% | 66.92% | 62.26% | 64.79% |
| Experiment | Reference masks and grid | Reference only | 4,820 | Bypass | Bypass | Bypass | 4,439 | 3,615 | 2,297 (47.7%) | 2,219 | 2,357 | 2,357 / 2,616 / 0 | 64.31% | 66.92% | 62.10% | 64.62% |

## Each screenshot and run

| Build and view | Run | Visible | Masked | Seed | Expanded | Split eligible | Oriented wall | Visible wall faces matched | Matched face IDs | Packed blocks | Strict correct / missed / extra | Strict placement F1 | Strict exact IDs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| front-075-portico-full-afternoon | Expanded Split-Border | 4,820 | 4,687 | 77 | 984 | 984 | 800 | 331 (6.9%) | 159 | 1,523 | 968 / 4,005 / 555 | 29.80% | 368 |
| front-075-portico-full-afternoon | Orientation-only | 4,820 | 4,687 | 77 | 984 | 530 | 346 | 178 (3.7%) | 91 | 754 | 507 / 4,466 / 247 | 17.71% | 124 |
| front-075-portico-full-afternoon | Full-grid ownership | 4,820 | 4,687 | 77 | 984 | 530 | 346 | 0 (0.0%) | 0 | 279 | 256 / 4,717 / 23 | 9.75% | 0 |
| front-075-portico-full-afternoon | Source-only size check | 4,820 | 4,687 | 77 | 984 | 530 | 346 | 178 (3.7%) | 91 | 754 | 507 / 4,466 / 247 | 17.71% | 124 |
| front-075-portico-full-afternoon | Reference grid inside retained masks | 4,820 | 4,687 | Bypass | Bypass | 4,324 | 3,514 | 2,297 (47.7%) | 2,225 | 2,357 | 2,357 / 2,616 / 0 | 64.31% | 2,282 |
| front-075-portico-full-afternoon | Reference masks and grid | 4,820 | Bypass | Bypass | Bypass | 4,439 | 3,615 | 2,297 (47.7%) | 2,219 | 2,357 | 2,357 / 2,616 / 0 | 64.31% | 2,276 |
