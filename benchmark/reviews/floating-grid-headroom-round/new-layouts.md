# 23 distinct layout transfer views

Measured 23 screenshots. Fixture SHA-256 `32e170026f7ba4798ec853840e776d395ae939eef6101630a57f63ce7306359f`. [Measurement definitions](stage-dropoff.md)

## Pooled results

| Role | Run | Disposition | Visible | Masked | Seed | Expanded | Split eligible | Oriented wall | Visible wall faces matched | Matched face IDs | Packed blocks | Strict correct / missed / extra | Strict placement F1 | Facade placement F1 | Strict XYZ + ID F1 | Facade XYZ + ID F1 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Baseline | Expanded Split-Border | Current default | 4,859 | 4,830 | 1,124 | 2,207 | 2,207 | 2,207 | 1,094 (22.5%) | 601 | 2,647 | 1,491 / 3,905 / 1,156 | 37.08% | 38.33% | 14.55% | 15.18% |
| Challenger | Orientation-only | Retained challenger | 4,859 | 4,830 | 1,124 | 2,207 | 2,207 | 2,207 | 1,094 (22.5%) | 601 | 2,647 | 1,491 / 3,905 / 1,156 | 37.08% | 38.33% | 14.55% | 15.18% |
| Challenger | Full-grid ownership | Retained challenger | 4,859 | 4,830 | 1,124 | 2,207 | 2,207 | 2,207 | 1,094 (22.5%) | 601 | 2,647 | 1,491 / 3,905 / 1,156 | 37.08% | 38.33% | 14.55% | 15.18% |
| Experiment | Source-only size check | Experimental | 4,859 | 4,830 | 1,124 | 2,207 | 2,207 | 2,207 | 1,094 (22.5%) | 601 | 2,647 | 1,491 / 3,905 / 1,156 | 37.08% | 38.33% | 14.55% | 15.18% |
| Challenger | Independent grids with photographed appearance | New challenger | 4,859 | 4,830 | 1,124 | 2,207 | 2,368 | 2,368 | 1,176 (24.2%) | 870 | 2,603 | 1,547 / 3,849 / 1,056 | 38.68% | 40.03% | 19.95% | 20.82% |
| Experiment | Independent grids with unrestricted footprints | Experimental | 4,859 | 4,830 | 1,124 | 2,207 | 2,534 | 2,534 | 1,334 (27.5%) | 903 | 2,902 | 1,654 / 3,742 / 1,248 | 39.87% | 41.22% | 19.69% | 20.52% |
| Experiment | Independent grids with nearby support | Experimental | 4,859 | 4,830 | 1,124 | 2,207 | 2,458 | 2,458 | 1,214 (25.0%) | 869 | 2,694 | 1,569 / 3,827 / 1,125 | 38.79% | 40.13% | 20.15% | 21.02% |
| Experiment | Independent grids with atlas-verified footprints | Experimental | 4,859 | 4,830 | 1,124 | 2,207 | 2,331 | 2,331 | 1,149 (23.6%) | 870 | 2,574 | 1,522 / 3,874 / 1,052 | 38.19% | 39.53% | 20.03% | 20.90% |
| Experiment | Folded-pixel grid bank | Experimental | 4,859 | 4,830 | 1,124 | 2,207 | 2,534 | 2,534 | 1,334 (27.5%) | 897 | 2,890 | 1,642 / 3,754 / 1,248 | 39.63% | 40.98% | 19.45% | 20.27% |
| Experiment | Local texture correspondences | Experimental | 4,859 | 4,830 | 1,124 | 2,207 | 2,540 | 2,540 | 1,018 (21.0%) | 707 | 3,377 | 1,496 / 3,900 / 1,881 | 34.10% | 35.11% | 14.32% | 14.89% |
| Experiment | Locally corroborated plane joins | Experimental | 4,859 | 4,830 | 1,124 | 2,207 | 2,207 | 2,207 | 1,094 (22.5%) | 601 | 2,647 | 1,491 / 3,905 / 1,156 | 37.08% | 38.33% | 14.55% | 15.18% |
| Experiment | Wider corner seam tolerance | Experimental | 4,859 | 4,830 | 1,124 | 2,207 | 2,207 | 2,207 | 1,141 (23.5%) | 623 | 2,724 | 1,542 / 3,854 / 1,182 | 37.98% | 39.26% | 14.85% | 15.49% |
| Experiment | Folded grids with local plane joins | Experimental | 4,859 | 4,830 | 1,124 | 2,207 | 2,534 | 2,534 | 1,334 (27.5%) | 897 | 2,890 | 1,642 / 3,754 / 1,248 | 39.63% | 40.98% | 19.45% | 20.27% |
| Experiment | Neighbor ruler reuse | Experimental | 4,859 | 4,830 | 1,124 | 2,207 | 2,207 | 2,207 | 1,094 (22.5%) | 601 | 2,647 | 1,491 / 3,905 / 1,156 | 37.08% | 38.33% | 14.55% | 15.18% |
| Experiment | Reference grid inside retained masks | Reference only | 4,859 | 4,830 | Bypass | Bypass | 4,467 | 4,467 | 3,420 (70.4%) | 2,973 | 4,256 | 4,217 / 1,179 / 39 | 87.38% | 89.44% | 70.45% | 73.41% |
| Experiment | Reference masks and grid | Reference only | 4,859 | Bypass | Bypass | Bypass | 4,484 | 4,484 | 3,428 (70.5%) | 2,965 | 4,283 | 4,244 / 1,152 / 39 | 87.70% | 89.76% | 70.61% | 73.57% |

## Each screenshot and run

| Build and view | Run | Visible | Masked | Seed | Expanded | Split eligible | Oriented wall | Visible wall faces matched | Matched face IDs | Packed blocks | Strict correct / missed / extra | Strict placement F1 | Strict exact IDs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| test-twinspire1-earth-high-right | Expanded Split-Border | 220 | 220 | 105 | 172 | 172 | 172 | 63 (28.6%) | 60 | 63 | 63 / 163 / 0 | 43.60% | 60 |
| test-twinspire1-earth-high-right | Orientation-only | 220 | 220 | 105 | 172 | 172 | 172 | 63 (28.6%) | 60 | 63 | 63 / 163 / 0 | 43.60% | 60 |
| test-twinspire1-earth-high-right | Full-grid ownership | 220 | 220 | 105 | 172 | 172 | 172 | 63 (28.6%) | 60 | 63 | 63 / 163 / 0 | 43.60% | 60 |
| test-twinspire1-earth-high-right | Source-only size check | 220 | 220 | 105 | 172 | 172 | 172 | 63 (28.6%) | 60 | 63 | 63 / 163 / 0 | 43.60% | 60 |
| test-twinspire1-earth-high-right | Independent grids with photographed appearance | 220 | 220 | 105 | 172 | 170 | 170 | 87 (39.5%) | 82 | 87 | 87 / 139 / 0 | 55.59% | 82 |
| test-twinspire1-earth-high-right | Independent grids with unrestricted footprints | 220 | 220 | 105 | 172 | 182 | 182 | 90 (40.9%) | 81 | 90 | 90 / 136 / 0 | 56.96% | 81 |
| test-twinspire1-earth-high-right | Independent grids with nearby support | 220 | 220 | 105 | 172 | 173 | 173 | 90 (40.9%) | 81 | 90 | 90 / 136 / 0 | 56.96% | 81 |
| test-twinspire1-earth-high-right | Independent grids with atlas-verified footprints | 220 | 220 | 105 | 172 | 161 | 161 | 85 (38.6%) | 82 | 85 | 85 / 141 / 0 | 54.66% | 82 |
| test-twinspire1-earth-high-right | Folded-pixel grid bank | 220 | 220 | 105 | 172 | 182 | 182 | 90 (40.9%) | 76 | 90 | 90 / 136 / 0 | 56.96% | 76 |
| test-twinspire1-earth-high-right | Local texture correspondences | 220 | 220 | 105 | 172 | 184 | 184 | 90 (40.9%) | 81 | 90 | 90 / 136 / 0 | 56.96% | 81 |
| test-twinspire1-earth-high-right | Locally corroborated plane joins | 220 | 220 | 105 | 172 | 172 | 172 | 63 (28.6%) | 60 | 63 | 63 / 163 / 0 | 43.60% | 60 |
| test-twinspire1-earth-high-right | Wider corner seam tolerance | 220 | 220 | 105 | 172 | 172 | 172 | 90 (40.9%) | 77 | 90 | 90 / 136 / 0 | 56.96% | 77 |
| test-twinspire1-earth-high-right | Folded grids with local plane joins | 220 | 220 | 105 | 172 | 182 | 182 | 90 (40.9%) | 76 | 90 | 90 / 136 / 0 | 56.96% | 76 |
| test-twinspire1-earth-high-right | Neighbor ruler reuse | 220 | 220 | 105 | 172 | 172 | 172 | 63 (28.6%) | 60 | 63 | 63 / 163 / 0 | 43.60% | 60 |
| test-twinspire1-earth-high-right | Reference grid inside retained masks | 220 | 220 | Bypass | Bypass | 208 | 208 | 142 (64.5%) | 142 | 151 | 151 / 75 / 0 | 80.11% | 148 |
| test-twinspire1-earth-high-right | Reference masks and grid | 220 | Bypass | Bypass | Bypass | 208 | 208 | 142 (64.5%) | 142 | 151 | 151 / 75 / 0 | 80.11% | 148 |
| test-twinspire2-cool-low-left | Expanded Split-Border | 278 | 276 | 122 | 178 | 178 | 178 | 97 (34.9%) | 48 | 112 | 112 / 166 / 0 | 57.44% | 48 |
| test-twinspire2-cool-low-left | Orientation-only | 278 | 276 | 122 | 178 | 178 | 178 | 97 (34.9%) | 48 | 112 | 112 / 166 / 0 | 57.44% | 48 |
| test-twinspire2-cool-low-left | Full-grid ownership | 278 | 276 | 122 | 178 | 178 | 178 | 97 (34.9%) | 48 | 112 | 112 / 166 / 0 | 57.44% | 48 |
| test-twinspire2-cool-low-left | Source-only size check | 278 | 276 | 122 | 178 | 178 | 178 | 97 (34.9%) | 48 | 112 | 112 / 166 / 0 | 57.44% | 48 |
| test-twinspire2-cool-low-left | Independent grids with photographed appearance | 278 | 276 | 122 | 178 | 177 | 177 | 96 (34.5%) | 89 | 110 | 110 / 168 / 0 | 56.70% | 89 |
| test-twinspire2-cool-low-left | Independent grids with unrestricted footprints | 278 | 276 | 122 | 178 | 178 | 178 | 97 (34.9%) | 89 | 111 | 111 / 167 / 0 | 57.07% | 89 |
| test-twinspire2-cool-low-left | Independent grids with nearby support | 278 | 276 | 122 | 178 | 178 | 178 | 97 (34.9%) | 89 | 111 | 111 / 167 / 0 | 57.07% | 89 |
| test-twinspire2-cool-low-left | Independent grids with atlas-verified footprints | 278 | 276 | 122 | 178 | 177 | 177 | 96 (34.5%) | 89 | 110 | 110 / 168 / 0 | 56.70% | 89 |
| test-twinspire2-cool-low-left | Folded-pixel grid bank | 278 | 276 | 122 | 178 | 178 | 178 | 97 (34.9%) | 88 | 111 | 111 / 167 / 0 | 57.07% | 88 |
| test-twinspire2-cool-low-left | Local texture correspondences | 278 | 276 | 122 | 178 | 178 | 178 | 97 (34.9%) | 89 | 111 | 111 / 167 / 0 | 57.07% | 89 |
| test-twinspire2-cool-low-left | Locally corroborated plane joins | 278 | 276 | 122 | 178 | 178 | 178 | 97 (34.9%) | 48 | 112 | 112 / 166 / 0 | 57.44% | 48 |
| test-twinspire2-cool-low-left | Wider corner seam tolerance | 278 | 276 | 122 | 178 | 178 | 178 | 97 (34.9%) | 48 | 112 | 112 / 166 / 0 | 57.44% | 48 |
| test-twinspire2-cool-low-left | Folded grids with local plane joins | 278 | 276 | 122 | 178 | 178 | 178 | 97 (34.9%) | 88 | 111 | 111 / 167 / 0 | 57.07% | 88 |
| test-twinspire2-cool-low-left | Neighbor ruler reuse | 278 | 276 | 122 | 178 | 178 | 178 | 97 (34.9%) | 48 | 112 | 112 / 166 / 0 | 57.44% | 48 |
| test-twinspire2-cool-low-left | Reference grid inside retained masks | 278 | 276 | Bypass | Bypass | 260 | 260 | 228 (82.0%) | 226 | 233 | 233 / 45 / 0 | 91.19% | 228 |
| test-twinspire2-cool-low-left | Reference masks and grid | 278 | Bypass | Bypass | Bypass | 260 | 260 | 228 (82.0%) | 226 | 233 | 233 / 45 / 0 | 91.19% | 230 |
| test-twinspire3-earth-low-left | Expanded Split-Border | 335 | 335 | 130 | 215 | 215 | 215 | 122 (36.4%) | 80 | 125 | 122 / 231 / 3 | 51.05% | 80 |
| test-twinspire3-earth-low-left | Orientation-only | 335 | 335 | 130 | 215 | 215 | 215 | 122 (36.4%) | 80 | 125 | 122 / 231 / 3 | 51.05% | 80 |
| test-twinspire3-earth-low-left | Full-grid ownership | 335 | 335 | 130 | 215 | 215 | 215 | 122 (36.4%) | 80 | 125 | 122 / 231 / 3 | 51.05% | 80 |
| test-twinspire3-earth-low-left | Source-only size check | 335 | 335 | 130 | 215 | 215 | 215 | 122 (36.4%) | 80 | 125 | 122 / 231 / 3 | 51.05% | 80 |
| test-twinspire3-earth-low-left | Independent grids with photographed appearance | 335 | 335 | 130 | 215 | 215 | 215 | 122 (36.4%) | 80 | 125 | 122 / 231 / 3 | 51.05% | 80 |
| test-twinspire3-earth-low-left | Independent grids with unrestricted footprints | 335 | 335 | 130 | 215 | 215 | 215 | 122 (36.4%) | 80 | 125 | 122 / 231 / 3 | 51.05% | 80 |
| test-twinspire3-earth-low-left | Independent grids with nearby support | 335 | 335 | 130 | 215 | 215 | 215 | 122 (36.4%) | 80 | 125 | 122 / 231 / 3 | 51.05% | 80 |
| test-twinspire3-earth-low-left | Independent grids with atlas-verified footprints | 335 | 335 | 130 | 215 | 215 | 215 | 122 (36.4%) | 80 | 125 | 122 / 231 / 3 | 51.05% | 80 |
| test-twinspire3-earth-low-left | Folded-pixel grid bank | 335 | 335 | 130 | 215 | 215 | 215 | 122 (36.4%) | 80 | 125 | 122 / 231 / 3 | 51.05% | 80 |
| test-twinspire3-earth-low-left | Local texture correspondences | 335 | 335 | 130 | 215 | 215 | 215 | 122 (36.4%) | 80 | 125 | 122 / 231 / 3 | 51.05% | 80 |
| test-twinspire3-earth-low-left | Locally corroborated plane joins | 335 | 335 | 130 | 215 | 215 | 215 | 122 (36.4%) | 80 | 125 | 122 / 231 / 3 | 51.05% | 80 |
| test-twinspire3-earth-low-left | Wider corner seam tolerance | 335 | 335 | 130 | 215 | 215 | 215 | 122 (36.4%) | 80 | 125 | 122 / 231 / 3 | 51.05% | 80 |
| test-twinspire3-earth-low-left | Folded grids with local plane joins | 335 | 335 | 130 | 215 | 215 | 215 | 122 (36.4%) | 80 | 125 | 122 / 231 / 3 | 51.05% | 80 |
| test-twinspire3-earth-low-left | Neighbor ruler reuse | 335 | 335 | 130 | 215 | 215 | 215 | 122 (36.4%) | 80 | 125 | 122 / 231 / 3 | 51.05% | 80 |
| test-twinspire3-earth-low-left | Reference grid inside retained masks | 335 | 335 | Bypass | Bypass | 317 | 317 | 266 (79.4%) | 198 | 270 | 270 / 83 / 0 | 86.68% | 198 |
| test-twinspire3-earth-low-left | Reference masks and grid | 335 | Bypass | Bypass | Bypass | 317 | 317 | 266 (79.4%) | 198 | 270 | 270 / 83 / 0 | 86.68% | 198 |
| validation-cloister1-earth-high-right | Expanded Split-Border | 152 | 146 | 86 | 95 | 95 | 95 | 83 (54.6%) | 54 | 165 | 133 / 41 / 32 | 78.47% | 70 |
| validation-cloister1-earth-high-right | Orientation-only | 152 | 146 | 86 | 95 | 95 | 95 | 83 (54.6%) | 54 | 165 | 133 / 41 / 32 | 78.47% | 70 |
| validation-cloister1-earth-high-right | Full-grid ownership | 152 | 146 | 86 | 95 | 95 | 95 | 83 (54.6%) | 54 | 165 | 133 / 41 / 32 | 78.47% | 70 |
| validation-cloister1-earth-high-right | Source-only size check | 152 | 146 | 86 | 95 | 95 | 95 | 83 (54.6%) | 54 | 165 | 133 / 41 / 32 | 78.47% | 70 |
| validation-cloister1-earth-high-right | Independent grids with photographed appearance | 152 | 146 | 86 | 95 | 95 | 95 | 83 (54.6%) | 78 | 166 | 138 / 36 / 28 | 81.18% | 93 |
| validation-cloister1-earth-high-right | Independent grids with unrestricted footprints | 152 | 146 | 86 | 95 | 95 | 95 | 83 (54.6%) | 78 | 166 | 138 / 36 / 28 | 81.18% | 93 |
| validation-cloister1-earth-high-right | Independent grids with nearby support | 152 | 146 | 86 | 95 | 95 | 95 | 83 (54.6%) | 78 | 166 | 138 / 36 / 28 | 81.18% | 93 |
| validation-cloister1-earth-high-right | Independent grids with atlas-verified footprints | 152 | 146 | 86 | 95 | 95 | 95 | 83 (54.6%) | 78 | 166 | 138 / 36 / 28 | 81.18% | 93 |
| validation-cloister1-earth-high-right | Folded-pixel grid bank | 152 | 146 | 86 | 95 | 95 | 95 | 83 (54.6%) | 78 | 154 | 126 / 48 / 28 | 76.83% | 88 |
| validation-cloister1-earth-high-right | Local texture correspondences | 152 | 146 | 86 | 95 | 95 | 95 | 83 (54.6%) | 78 | 166 | 138 / 36 / 28 | 81.18% | 93 |
| validation-cloister1-earth-high-right | Locally corroborated plane joins | 152 | 146 | 86 | 95 | 95 | 95 | 83 (54.6%) | 54 | 165 | 133 / 41 / 32 | 78.47% | 70 |
| validation-cloister1-earth-high-right | Wider corner seam tolerance | 152 | 146 | 86 | 95 | 95 | 95 | 83 (54.6%) | 54 | 165 | 133 / 41 / 32 | 78.47% | 70 |
| validation-cloister1-earth-high-right | Folded grids with local plane joins | 152 | 146 | 86 | 95 | 95 | 95 | 83 (54.6%) | 78 | 154 | 126 / 48 / 28 | 76.83% | 88 |
| validation-cloister1-earth-high-right | Neighbor ruler reuse | 152 | 146 | 86 | 95 | 95 | 95 | 83 (54.6%) | 54 | 165 | 133 / 41 / 32 | 78.47% | 70 |
| validation-cloister1-earth-high-right | Reference grid inside retained masks | 152 | 146 | Bypass | Bypass | 140 | 140 | 127 (83.6%) | 127 | 143 | 143 / 31 / 0 | 90.22% | 143 |
| validation-cloister1-earth-high-right | Reference masks and grid | 152 | Bypass | Bypass | Bypass | 140 | 140 | 127 (83.6%) | 127 | 149 | 149 / 25 / 0 | 92.26% | 146 |
| validation-cloister2-cool-low-left | Expanded Split-Border | 187 | 187 | 23 | 66 | 66 | 66 | 54 (28.9%) | 39 | 78 | 0 / 174 / 78 | 0.00% | 0 |
| validation-cloister2-cool-low-left | Orientation-only | 187 | 187 | 23 | 66 | 66 | 66 | 54 (28.9%) | 39 | 78 | 0 / 174 / 78 | 0.00% | 0 |
| validation-cloister2-cool-low-left | Full-grid ownership | 187 | 187 | 23 | 66 | 66 | 66 | 54 (28.9%) | 39 | 78 | 0 / 174 / 78 | 0.00% | 0 |
| validation-cloister2-cool-low-left | Source-only size check | 187 | 187 | 23 | 66 | 66 | 66 | 54 (28.9%) | 39 | 78 | 0 / 174 / 78 | 0.00% | 0 |
| validation-cloister2-cool-low-left | Independent grids with photographed appearance | 187 | 187 | 23 | 66 | 98 | 98 | 86 (46.0%) | 86 | 86 | 0 / 174 / 86 | 0.00% | 0 |
| validation-cloister2-cool-low-left | Independent grids with unrestricted footprints | 187 | 187 | 23 | 66 | 98 | 98 | 86 (46.0%) | 86 | 86 | 0 / 174 / 86 | 0.00% | 0 |
| validation-cloister2-cool-low-left | Independent grids with nearby support | 187 | 187 | 23 | 66 | 98 | 98 | 86 (46.0%) | 86 | 86 | 0 / 174 / 86 | 0.00% | 0 |
| validation-cloister2-cool-low-left | Independent grids with atlas-verified footprints | 187 | 187 | 23 | 66 | 98 | 98 | 86 (46.0%) | 86 | 86 | 0 / 174 / 86 | 0.00% | 0 |
| validation-cloister2-cool-low-left | Folded-pixel grid bank | 187 | 187 | 23 | 66 | 98 | 98 | 86 (46.0%) | 86 | 86 | 0 / 174 / 86 | 0.00% | 0 |
| validation-cloister2-cool-low-left | Local texture correspondences | 187 | 187 | 23 | 66 | 92 | 92 | 86 (46.0%) | 86 | 86 | 0 / 174 / 86 | 0.00% | 0 |
| validation-cloister2-cool-low-left | Locally corroborated plane joins | 187 | 187 | 23 | 66 | 66 | 66 | 54 (28.9%) | 39 | 78 | 0 / 174 / 78 | 0.00% | 0 |
| validation-cloister2-cool-low-left | Wider corner seam tolerance | 187 | 187 | 23 | 66 | 66 | 66 | 54 (28.9%) | 39 | 78 | 0 / 174 / 78 | 0.00% | 0 |
| validation-cloister2-cool-low-left | Folded grids with local plane joins | 187 | 187 | 23 | 66 | 98 | 98 | 86 (46.0%) | 86 | 86 | 0 / 174 / 86 | 0.00% | 0 |
| validation-cloister2-cool-low-left | Neighbor ruler reuse | 187 | 187 | 23 | 66 | 66 | 66 | 54 (28.9%) | 39 | 78 | 0 / 174 / 78 | 0.00% | 0 |
| validation-cloister2-cool-low-left | Reference grid inside retained masks | 187 | 187 | Bypass | Bypass | 183 | 183 | 163 (87.2%) | 163 | 166 | 166 / 8 / 0 | 97.65% | 165 |
| validation-cloister2-cool-low-left | Reference masks and grid | 187 | Bypass | Bypass | Bypass | 183 | 183 | 163 (87.2%) | 163 | 166 | 166 / 8 / 0 | 97.65% | 165 |
| validation-cloister3-earth-low-left | Expanded Split-Border | 241 | 241 | 8 | 31 | 31 | 31 | 0 (0.0%) | 0 | 228 | 79 / 147 / 149 | 34.80% | 0 |
| validation-cloister3-earth-low-left | Orientation-only | 241 | 241 | 8 | 31 | 31 | 31 | 0 (0.0%) | 0 | 228 | 79 / 147 / 149 | 34.80% | 0 |
| validation-cloister3-earth-low-left | Full-grid ownership | 241 | 241 | 8 | 31 | 31 | 31 | 0 (0.0%) | 0 | 228 | 79 / 147 / 149 | 34.80% | 0 |
| validation-cloister3-earth-low-left | Source-only size check | 241 | 241 | 8 | 31 | 31 | 31 | 0 (0.0%) | 0 | 228 | 79 / 147 / 149 | 34.80% | 0 |
| validation-cloister3-earth-low-left | Independent grids with photographed appearance | 241 | 241 | 8 | 31 | 145 | 145 | 0 (0.0%) | 0 | 228 | 79 / 147 / 149 | 34.80% | 0 |
| validation-cloister3-earth-low-left | Independent grids with unrestricted footprints | 241 | 241 | 8 | 31 | 145 | 145 | 0 (0.0%) | 0 | 228 | 79 / 147 / 149 | 34.80% | 0 |
| validation-cloister3-earth-low-left | Independent grids with nearby support | 241 | 241 | 8 | 31 | 145 | 145 | 0 (0.0%) | 0 | 228 | 79 / 147 / 149 | 34.80% | 0 |
| validation-cloister3-earth-low-left | Independent grids with atlas-verified footprints | 241 | 241 | 8 | 31 | 145 | 145 | 0 (0.0%) | 0 | 228 | 79 / 147 / 149 | 34.80% | 0 |
| validation-cloister3-earth-low-left | Folded-pixel grid bank | 241 | 241 | 8 | 31 | 145 | 145 | 0 (0.0%) | 0 | 228 | 79 / 147 / 149 | 34.80% | 0 |
| validation-cloister3-earth-low-left | Local texture correspondences | 241 | 241 | 8 | 31 | 145 | 145 | 0 (0.0%) | 0 | 228 | 79 / 147 / 149 | 34.80% | 0 |
| validation-cloister3-earth-low-left | Locally corroborated plane joins | 241 | 241 | 8 | 31 | 31 | 31 | 0 (0.0%) | 0 | 228 | 79 / 147 / 149 | 34.80% | 0 |
| validation-cloister3-earth-low-left | Wider corner seam tolerance | 241 | 241 | 8 | 31 | 31 | 31 | 0 (0.0%) | 0 | 228 | 79 / 147 / 149 | 34.80% | 0 |
| validation-cloister3-earth-low-left | Folded grids with local plane joins | 241 | 241 | 8 | 31 | 145 | 145 | 0 (0.0%) | 0 | 228 | 79 / 147 / 149 | 34.80% | 0 |
| validation-cloister3-earth-low-left | Neighbor ruler reuse | 241 | 241 | 8 | 31 | 31 | 31 | 0 (0.0%) | 0 | 228 | 79 / 147 / 149 | 34.80% | 0 |
| validation-cloister3-earth-low-left | Reference grid inside retained masks | 241 | 241 | Bypass | Bypass | 235 | 235 | 212 (88.0%) | 178 | 217 | 217 / 9 / 0 | 97.97% | 178 |
| validation-cloister3-earth-low-left | Reference masks and grid | 241 | Bypass | Bypass | Bypass | 235 | 235 | 212 (88.0%) | 178 | 217 | 217 / 9 / 0 | 97.97% | 178 |
| train-arcbridge1-earth-high-right | Expanded Split-Border | 126 | 126 | 22 | 46 | 46 | 46 | 18 (14.3%) | 14 | 36 | 29 / 169 / 7 | 24.79% | 6 |
| train-arcbridge1-earth-high-right | Orientation-only | 126 | 126 | 22 | 46 | 46 | 46 | 18 (14.3%) | 14 | 36 | 29 / 169 / 7 | 24.79% | 6 |
| train-arcbridge1-earth-high-right | Full-grid ownership | 126 | 126 | 22 | 46 | 46 | 46 | 18 (14.3%) | 14 | 36 | 29 / 169 / 7 | 24.79% | 6 |
| train-arcbridge1-earth-high-right | Source-only size check | 126 | 126 | 22 | 46 | 46 | 46 | 18 (14.3%) | 14 | 36 | 29 / 169 / 7 | 24.79% | 6 |
| train-arcbridge1-earth-high-right | Independent grids with photographed appearance | 126 | 126 | 22 | 46 | 46 | 46 | 18 (14.3%) | 14 | 36 | 29 / 169 / 7 | 24.79% | 6 |
| train-arcbridge1-earth-high-right | Independent grids with unrestricted footprints | 126 | 126 | 22 | 46 | 46 | 46 | 18 (14.3%) | 14 | 36 | 29 / 169 / 7 | 24.79% | 6 |
| train-arcbridge1-earth-high-right | Independent grids with nearby support | 126 | 126 | 22 | 46 | 46 | 46 | 18 (14.3%) | 14 | 36 | 29 / 169 / 7 | 24.79% | 6 |
| train-arcbridge1-earth-high-right | Independent grids with atlas-verified footprints | 126 | 126 | 22 | 46 | 46 | 46 | 18 (14.3%) | 14 | 36 | 29 / 169 / 7 | 24.79% | 6 |
| train-arcbridge1-earth-high-right | Folded-pixel grid bank | 126 | 126 | 22 | 46 | 46 | 46 | 18 (14.3%) | 14 | 36 | 29 / 169 / 7 | 24.79% | 6 |
| train-arcbridge1-earth-high-right | Local texture correspondences | 126 | 126 | 22 | 46 | 46 | 46 | 18 (14.3%) | 14 | 36 | 29 / 169 / 7 | 24.79% | 6 |
| train-arcbridge1-earth-high-right | Locally corroborated plane joins | 126 | 126 | 22 | 46 | 46 | 46 | 18 (14.3%) | 14 | 36 | 29 / 169 / 7 | 24.79% | 6 |
| train-arcbridge1-earth-high-right | Wider corner seam tolerance | 126 | 126 | 22 | 46 | 46 | 46 | 18 (14.3%) | 14 | 36 | 29 / 169 / 7 | 24.79% | 6 |
| train-arcbridge1-earth-high-right | Folded grids with local plane joins | 126 | 126 | 22 | 46 | 46 | 46 | 18 (14.3%) | 14 | 36 | 29 / 169 / 7 | 24.79% | 6 |
| train-arcbridge1-earth-high-right | Neighbor ruler reuse | 126 | 126 | 22 | 46 | 46 | 46 | 18 (14.3%) | 14 | 36 | 29 / 169 / 7 | 24.79% | 6 |
| train-arcbridge1-earth-high-right | Reference grid inside retained masks | 126 | 126 | Bypass | Bypass | 109 | 109 | 28 (22.2%) | 28 | 92 | 89 / 109 / 3 | 61.38% | 80 |
| train-arcbridge1-earth-high-right | Reference masks and grid | 126 | Bypass | Bypass | Bypass | 109 | 109 | 28 (22.2%) | 28 | 92 | 89 / 109 / 3 | 61.38% | 80 |
| train-arcbridge2-cool-low-left | Expanded Split-Border | 172 | 171 | 6 | 19 | 19 | 19 | 10 (5.8%) | 10 | 10 | 10 / 180 / 0 | 10.00% | 10 |
| train-arcbridge2-cool-low-left | Orientation-only | 172 | 171 | 6 | 19 | 19 | 19 | 10 (5.8%) | 10 | 10 | 10 / 180 / 0 | 10.00% | 10 |
| train-arcbridge2-cool-low-left | Full-grid ownership | 172 | 171 | 6 | 19 | 19 | 19 | 10 (5.8%) | 10 | 10 | 10 / 180 / 0 | 10.00% | 10 |
| train-arcbridge2-cool-low-left | Source-only size check | 172 | 171 | 6 | 19 | 19 | 19 | 10 (5.8%) | 10 | 10 | 10 / 180 / 0 | 10.00% | 10 |
| train-arcbridge2-cool-low-left | Independent grids with photographed appearance | 172 | 171 | 6 | 19 | 19 | 19 | 10 (5.8%) | 10 | 10 | 10 / 180 / 0 | 10.00% | 10 |
| train-arcbridge2-cool-low-left | Independent grids with unrestricted footprints | 172 | 171 | 6 | 19 | 19 | 19 | 10 (5.8%) | 10 | 10 | 10 / 180 / 0 | 10.00% | 10 |
| train-arcbridge2-cool-low-left | Independent grids with nearby support | 172 | 171 | 6 | 19 | 19 | 19 | 10 (5.8%) | 10 | 10 | 10 / 180 / 0 | 10.00% | 10 |
| train-arcbridge2-cool-low-left | Independent grids with atlas-verified footprints | 172 | 171 | 6 | 19 | 19 | 19 | 10 (5.8%) | 10 | 10 | 10 / 180 / 0 | 10.00% | 10 |
| train-arcbridge2-cool-low-left | Folded-pixel grid bank | 172 | 171 | 6 | 19 | 19 | 19 | 10 (5.8%) | 10 | 10 | 10 / 180 / 0 | 10.00% | 10 |
| train-arcbridge2-cool-low-left | Local texture correspondences | 172 | 171 | 6 | 19 | 19 | 19 | 10 (5.8%) | 10 | 10 | 10 / 180 / 0 | 10.00% | 10 |
| train-arcbridge2-cool-low-left | Locally corroborated plane joins | 172 | 171 | 6 | 19 | 19 | 19 | 10 (5.8%) | 10 | 10 | 10 / 180 / 0 | 10.00% | 10 |
| train-arcbridge2-cool-low-left | Wider corner seam tolerance | 172 | 171 | 6 | 19 | 19 | 19 | 10 (5.8%) | 10 | 10 | 10 / 180 / 0 | 10.00% | 10 |
| train-arcbridge2-cool-low-left | Folded grids with local plane joins | 172 | 171 | 6 | 19 | 19 | 19 | 10 (5.8%) | 10 | 10 | 10 / 180 / 0 | 10.00% | 10 |
| train-arcbridge2-cool-low-left | Neighbor ruler reuse | 172 | 171 | 6 | 19 | 19 | 19 | 10 (5.8%) | 10 | 10 | 10 / 180 / 0 | 10.00% | 10 |
| train-arcbridge2-cool-low-left | Reference grid inside retained masks | 172 | 171 | Bypass | Bypass | 171 | 171 | 152 (88.4%) | 91 | 152 | 152 / 38 / 0 | 88.89% | 91 |
| train-arcbridge2-cool-low-left | Reference masks and grid | 172 | Bypass | Bypass | Bypass | 172 | 172 | 152 (88.4%) | 91 | 152 | 152 / 38 / 0 | 88.89% | 91 |
| train-arcbridge3-earth-low-left | Expanded Split-Border | 214 | 214 | 10 | 87 | 87 | 87 | 42 (19.6%) | 13 | 67 | 42 / 217 / 25 | 25.77% | 13 |
| train-arcbridge3-earth-low-left | Orientation-only | 214 | 214 | 10 | 87 | 87 | 87 | 42 (19.6%) | 13 | 67 | 42 / 217 / 25 | 25.77% | 13 |
| train-arcbridge3-earth-low-left | Full-grid ownership | 214 | 214 | 10 | 87 | 87 | 87 | 42 (19.6%) | 13 | 67 | 42 / 217 / 25 | 25.77% | 13 |
| train-arcbridge3-earth-low-left | Source-only size check | 214 | 214 | 10 | 87 | 87 | 87 | 42 (19.6%) | 13 | 67 | 42 / 217 / 25 | 25.77% | 13 |
| train-arcbridge3-earth-low-left | Independent grids with photographed appearance | 214 | 214 | 10 | 87 | 47 | 47 | 29 (13.6%) | 28 | 29 | 29 / 230 / 0 | 20.14% | 28 |
| train-arcbridge3-earth-low-left | Independent grids with unrestricted footprints | 214 | 214 | 10 | 87 | 94 | 94 | 91 (42.5%) | 44 | 118 | 73 / 186 / 45 | 38.73% | 16 |
| train-arcbridge3-earth-low-left | Independent grids with nearby support | 214 | 214 | 10 | 87 | 70 | 70 | 36 (16.8%) | 28 | 45 | 29 / 230 / 16 | 19.08% | 28 |
| train-arcbridge3-earth-low-left | Independent grids with atlas-verified footprints | 214 | 214 | 10 | 87 | 47 | 47 | 29 (13.6%) | 28 | 29 | 29 / 230 / 0 | 20.14% | 28 |
| train-arcbridge3-earth-low-left | Folded-pixel grid bank | 214 | 214 | 10 | 87 | 94 | 94 | 91 (42.5%) | 44 | 118 | 73 / 186 / 45 | 38.73% | 16 |
| train-arcbridge3-earth-low-left | Local texture correspondences | 214 | 214 | 10 | 87 | 100 | 100 | 55 (25.7%) | 26 | 75 | 48 / 211 / 27 | 28.74% | 22 |
| train-arcbridge3-earth-low-left | Locally corroborated plane joins | 214 | 214 | 10 | 87 | 87 | 87 | 42 (19.6%) | 13 | 67 | 42 / 217 / 25 | 25.77% | 13 |
| train-arcbridge3-earth-low-left | Wider corner seam tolerance | 214 | 214 | 10 | 87 | 87 | 87 | 42 (19.6%) | 13 | 67 | 42 / 217 / 25 | 25.77% | 13 |
| train-arcbridge3-earth-low-left | Folded grids with local plane joins | 214 | 214 | 10 | 87 | 94 | 94 | 91 (42.5%) | 44 | 118 | 73 / 186 / 45 | 38.73% | 16 |
| train-arcbridge3-earth-low-left | Neighbor ruler reuse | 214 | 214 | 10 | 87 | 87 | 87 | 42 (19.6%) | 13 | 67 | 42 / 217 / 25 | 25.77% | 13 |
| train-arcbridge3-earth-low-left | Reference grid inside retained masks | 214 | 214 | Bypass | Bypass | 214 | 214 | 191 (89.3%) | 161 | 246 | 243 / 16 / 3 | 96.24% | 164 |
| train-arcbridge3-earth-low-left | Reference masks and grid | 214 | Bypass | Bypass | Bypass | 214 | 214 | 191 (89.3%) | 155 | 246 | 243 / 16 / 3 | 96.24% | 158 |
| train-steppedhall1-earth-high-right | Expanded Split-Border | 150 | 150 | 42 | 94 | 94 | 94 | 0 (0.0%) | 0 | 307 | 52 / 145 / 255 | 20.63% | 0 |
| train-steppedhall1-earth-high-right | Orientation-only | 150 | 150 | 42 | 94 | 94 | 94 | 0 (0.0%) | 0 | 307 | 52 / 145 / 255 | 20.63% | 0 |
| train-steppedhall1-earth-high-right | Full-grid ownership | 150 | 150 | 42 | 94 | 94 | 94 | 0 (0.0%) | 0 | 307 | 52 / 145 / 255 | 20.63% | 0 |
| train-steppedhall1-earth-high-right | Source-only size check | 150 | 150 | 42 | 94 | 94 | 94 | 0 (0.0%) | 0 | 307 | 52 / 145 / 255 | 20.63% | 0 |
| train-steppedhall1-earth-high-right | Independent grids with photographed appearance | 150 | 150 | 42 | 94 | 94 | 94 | 0 (0.0%) | 0 | 307 | 52 / 145 / 255 | 20.63% | 0 |
| train-steppedhall1-earth-high-right | Independent grids with unrestricted footprints | 150 | 150 | 42 | 94 | 94 | 94 | 0 (0.0%) | 0 | 307 | 52 / 145 / 255 | 20.63% | 0 |
| train-steppedhall1-earth-high-right | Independent grids with nearby support | 150 | 150 | 42 | 94 | 94 | 94 | 0 (0.0%) | 0 | 307 | 52 / 145 / 255 | 20.63% | 0 |
| train-steppedhall1-earth-high-right | Independent grids with atlas-verified footprints | 150 | 150 | 42 | 94 | 94 | 94 | 0 (0.0%) | 0 | 307 | 52 / 145 / 255 | 20.63% | 0 |
| train-steppedhall1-earth-high-right | Folded-pixel grid bank | 150 | 150 | 42 | 94 | 94 | 94 | 0 (0.0%) | 0 | 307 | 52 / 145 / 255 | 20.63% | 0 |
| train-steppedhall1-earth-high-right | Local texture correspondences | 150 | 150 | 42 | 94 | 94 | 94 | 0 (0.0%) | 0 | 307 | 52 / 145 / 255 | 20.63% | 0 |
| train-steppedhall1-earth-high-right | Locally corroborated plane joins | 150 | 150 | 42 | 94 | 94 | 94 | 0 (0.0%) | 0 | 307 | 52 / 145 / 255 | 20.63% | 0 |
| train-steppedhall1-earth-high-right | Wider corner seam tolerance | 150 | 150 | 42 | 94 | 94 | 94 | 0 (0.0%) | 0 | 307 | 52 / 145 / 255 | 20.63% | 0 |
| train-steppedhall1-earth-high-right | Folded grids with local plane joins | 150 | 150 | 42 | 94 | 94 | 94 | 0 (0.0%) | 0 | 307 | 52 / 145 / 255 | 20.63% | 0 |
| train-steppedhall1-earth-high-right | Neighbor ruler reuse | 150 | 150 | 42 | 94 | 94 | 94 | 0 (0.0%) | 0 | 307 | 52 / 145 / 255 | 20.63% | 0 |
| train-steppedhall1-earth-high-right | Reference grid inside retained masks | 150 | 150 | Bypass | Bypass | 145 | 145 | 134 (89.3%) | 108 | 206 | 197 / 0 / 9 | 97.77% | 166 |
| train-steppedhall1-earth-high-right | Reference masks and grid | 150 | Bypass | Bypass | Bypass | 145 | 145 | 134 (89.3%) | 108 | 206 | 197 / 0 / 9 | 97.77% | 166 |
| train-steppedhall2-cool-low-left | Expanded Split-Border | 248 | 248 | 90 | 127 | 127 | 127 | 84 (33.9%) | 15 | 185 | 140 / 91 / 45 | 67.31% | 39 |
| train-steppedhall2-cool-low-left | Orientation-only | 248 | 248 | 90 | 127 | 127 | 127 | 84 (33.9%) | 15 | 185 | 140 / 91 / 45 | 67.31% | 39 |
| train-steppedhall2-cool-low-left | Full-grid ownership | 248 | 248 | 90 | 127 | 127 | 127 | 84 (33.9%) | 15 | 185 | 140 / 91 / 45 | 67.31% | 39 |
| train-steppedhall2-cool-low-left | Source-only size check | 248 | 248 | 90 | 127 | 127 | 127 | 84 (33.9%) | 15 | 185 | 140 / 91 / 45 | 67.31% | 39 |
| train-steppedhall2-cool-low-left | Independent grids with photographed appearance | 248 | 248 | 90 | 127 | 142 | 142 | 84 (33.9%) | 15 | 185 | 140 / 91 / 45 | 67.31% | 39 |
| train-steppedhall2-cool-low-left | Independent grids with unrestricted footprints | 248 | 248 | 90 | 127 | 142 | 142 | 84 (33.9%) | 15 | 185 | 140 / 91 / 45 | 67.31% | 39 |
| train-steppedhall2-cool-low-left | Independent grids with nearby support | 248 | 248 | 90 | 127 | 142 | 142 | 84 (33.9%) | 15 | 185 | 140 / 91 / 45 | 67.31% | 39 |
| train-steppedhall2-cool-low-left | Independent grids with atlas-verified footprints | 248 | 248 | 90 | 127 | 142 | 142 | 84 (33.9%) | 15 | 185 | 140 / 91 / 45 | 67.31% | 39 |
| train-steppedhall2-cool-low-left | Folded-pixel grid bank | 248 | 248 | 90 | 127 | 142 | 142 | 84 (33.9%) | 15 | 185 | 140 / 91 / 45 | 67.31% | 39 |
| train-steppedhall2-cool-low-left | Local texture correspondences | 248 | 248 | 90 | 127 | 142 | 142 | 84 (33.9%) | 15 | 185 | 140 / 91 / 45 | 67.31% | 39 |
| train-steppedhall2-cool-low-left | Locally corroborated plane joins | 248 | 248 | 90 | 127 | 127 | 127 | 84 (33.9%) | 15 | 185 | 140 / 91 / 45 | 67.31% | 39 |
| train-steppedhall2-cool-low-left | Wider corner seam tolerance | 248 | 248 | 90 | 127 | 127 | 127 | 84 (33.9%) | 15 | 185 | 140 / 91 / 45 | 67.31% | 39 |
| train-steppedhall2-cool-low-left | Folded grids with local plane joins | 248 | 248 | 90 | 127 | 142 | 142 | 84 (33.9%) | 15 | 185 | 140 / 91 / 45 | 67.31% | 39 |
| train-steppedhall2-cool-low-left | Neighbor ruler reuse | 248 | 248 | 90 | 127 | 127 | 127 | 84 (33.9%) | 15 | 185 | 140 / 91 / 45 | 67.31% | 39 |
| train-steppedhall2-cool-low-left | Reference grid inside retained masks | 248 | 248 | Bypass | Bypass | 219 | 219 | 200 (80.6%) | 153 | 229 | 229 / 2 / 0 | 99.57% | 180 |
| train-steppedhall2-cool-low-left | Reference masks and grid | 248 | Bypass | Bypass | Bypass | 219 | 219 | 200 (80.6%) | 153 | 229 | 229 / 2 / 0 | 99.57% | 180 |
| train-steppedhall3-earth-low-left | Expanded Split-Border | 341 | 340 | 16 | 90 | 90 | 90 | 64 (18.8%) | 20 | 152 | 92 / 228 / 60 | 38.98% | 7 |
| train-steppedhall3-earth-low-left | Orientation-only | 341 | 340 | 16 | 90 | 90 | 90 | 64 (18.8%) | 20 | 152 | 92 / 228 / 60 | 38.98% | 7 |
| train-steppedhall3-earth-low-left | Full-grid ownership | 341 | 340 | 16 | 90 | 90 | 90 | 64 (18.8%) | 20 | 152 | 92 / 228 / 60 | 38.98% | 7 |
| train-steppedhall3-earth-low-left | Source-only size check | 341 | 340 | 16 | 90 | 90 | 90 | 64 (18.8%) | 20 | 152 | 92 / 228 / 60 | 38.98% | 7 |
| train-steppedhall3-earth-low-left | Independent grids with photographed appearance | 341 | 340 | 16 | 90 | 111 | 111 | 90 (26.4%) | 68 | 90 | 90 / 230 / 0 | 43.90% | 68 |
| train-steppedhall3-earth-low-left | Independent grids with unrestricted footprints | 341 | 340 | 16 | 90 | 145 | 145 | 124 (36.4%) | 68 | 183 | 108 / 212 / 75 | 42.94% | 68 |
| train-steppedhall3-earth-low-left | Independent grids with nearby support | 341 | 340 | 16 | 90 | 122 | 122 | 101 (29.6%) | 68 | 101 | 97 / 223 / 4 | 46.08% | 68 |
| train-steppedhall3-earth-low-left | Independent grids with atlas-verified footprints | 341 | 340 | 16 | 90 | 93 | 93 | 73 (21.4%) | 68 | 73 | 73 / 247 / 0 | 37.15% | 68 |
| train-steppedhall3-earth-low-left | Folded-pixel grid bank | 341 | 340 | 16 | 90 | 145 | 145 | 124 (36.4%) | 68 | 183 | 108 / 212 / 75 | 42.94% | 68 |
| train-steppedhall3-earth-low-left | Local texture correspondences | 341 | 340 | 16 | 90 | 197 | 197 | 0 (0.0%) | 0 | 290 | 73 / 247 / 217 | 23.93% | 0 |
| train-steppedhall3-earth-low-left | Locally corroborated plane joins | 341 | 340 | 16 | 90 | 90 | 90 | 64 (18.8%) | 20 | 152 | 92 / 228 / 60 | 38.98% | 7 |
| train-steppedhall3-earth-low-left | Wider corner seam tolerance | 341 | 340 | 16 | 90 | 90 | 90 | 64 (18.8%) | 20 | 152 | 92 / 228 / 60 | 38.98% | 7 |
| train-steppedhall3-earth-low-left | Folded grids with local plane joins | 341 | 340 | 16 | 90 | 145 | 145 | 124 (36.4%) | 68 | 183 | 108 / 212 / 75 | 42.94% | 68 |
| train-steppedhall3-earth-low-left | Neighbor ruler reuse | 341 | 340 | 16 | 90 | 90 | 90 | 64 (18.8%) | 20 | 152 | 92 / 228 / 60 | 38.98% | 7 |
| train-steppedhall3-earth-low-left | Reference grid inside retained masks | 341 | 340 | Bypass | Bypass | 297 | 297 | 274 (80.4%) | 265 | 318 | 318 / 2 / 0 | 99.69% | 298 |
| train-steppedhall3-earth-low-left | Reference masks and grid | 341 | Bypass | Bypass | Bypass | 297 | 297 | 274 (80.4%) | 256 | 319 | 319 / 1 / 0 | 99.84% | 297 |
| train-watchpost1-earth-high-right | Expanded Split-Border | 143 | 143 | 58 | 86 | 86 | 86 | 20 (14.0%) | 20 | 76 | 75 / 128 / 1 | 53.76% | 20 |
| train-watchpost1-earth-high-right | Orientation-only | 143 | 143 | 58 | 86 | 86 | 86 | 20 (14.0%) | 20 | 76 | 75 / 128 / 1 | 53.76% | 20 |
| train-watchpost1-earth-high-right | Full-grid ownership | 143 | 143 | 58 | 86 | 86 | 86 | 20 (14.0%) | 20 | 76 | 75 / 128 / 1 | 53.76% | 20 |
| train-watchpost1-earth-high-right | Source-only size check | 143 | 143 | 58 | 86 | 86 | 86 | 20 (14.0%) | 20 | 76 | 75 / 128 / 1 | 53.76% | 20 |
| train-watchpost1-earth-high-right | Independent grids with photographed appearance | 143 | 143 | 58 | 86 | 85 | 85 | 20 (14.0%) | 20 | 76 | 75 / 128 / 1 | 53.76% | 20 |
| train-watchpost1-earth-high-right | Independent grids with unrestricted footprints | 143 | 143 | 58 | 86 | 86 | 86 | 20 (14.0%) | 20 | 76 | 75 / 128 / 1 | 53.76% | 20 |
| train-watchpost1-earth-high-right | Independent grids with nearby support | 143 | 143 | 58 | 86 | 84 | 84 | 20 (14.0%) | 20 | 76 | 75 / 128 / 1 | 53.76% | 20 |
| train-watchpost1-earth-high-right | Independent grids with atlas-verified footprints | 143 | 143 | 58 | 86 | 83 | 83 | 20 (14.0%) | 20 | 76 | 75 / 128 / 1 | 53.76% | 20 |
| train-watchpost1-earth-high-right | Folded-pixel grid bank | 143 | 143 | 58 | 86 | 86 | 86 | 20 (14.0%) | 20 | 76 | 75 / 128 / 1 | 53.76% | 20 |
| train-watchpost1-earth-high-right | Local texture correspondences | 143 | 143 | 58 | 86 | 86 | 86 | 20 (14.0%) | 20 | 76 | 75 / 128 / 1 | 53.76% | 20 |
| train-watchpost1-earth-high-right | Locally corroborated plane joins | 143 | 143 | 58 | 86 | 86 | 86 | 20 (14.0%) | 20 | 76 | 75 / 128 / 1 | 53.76% | 20 |
| train-watchpost1-earth-high-right | Wider corner seam tolerance | 143 | 143 | 58 | 86 | 86 | 86 | 20 (14.0%) | 20 | 76 | 75 / 128 / 1 | 53.76% | 20 |
| train-watchpost1-earth-high-right | Folded grids with local plane joins | 143 | 143 | 58 | 86 | 86 | 86 | 20 (14.0%) | 20 | 76 | 75 / 128 / 1 | 53.76% | 20 |
| train-watchpost1-earth-high-right | Neighbor ruler reuse | 143 | 143 | 58 | 86 | 86 | 86 | 20 (14.0%) | 20 | 76 | 75 / 128 / 1 | 53.76% | 20 |
| train-watchpost1-earth-high-right | Reference grid inside retained masks | 143 | 143 | Bypass | Bypass | 140 | 140 | 28 (19.6%) | 8 | 84 | 83 / 120 / 1 | 57.84% | 8 |
| train-watchpost1-earth-high-right | Reference masks and grid | 143 | Bypass | Bypass | Bypass | 140 | 140 | 28 (19.6%) | 8 | 84 | 83 / 120 / 1 | 57.84% | 8 |
| train-watchpost2-cool-low-left | Expanded Split-Border | 193 | 192 | 90 | 102 | 102 | 102 | 89 (46.1%) | 21 | 145 | 120 / 203 / 25 | 51.28% | 21 |
| train-watchpost2-cool-low-left | Orientation-only | 193 | 192 | 90 | 102 | 102 | 102 | 89 (46.1%) | 21 | 145 | 120 / 203 / 25 | 51.28% | 21 |
| train-watchpost2-cool-low-left | Full-grid ownership | 193 | 192 | 90 | 102 | 102 | 102 | 89 (46.1%) | 21 | 145 | 120 / 203 / 25 | 51.28% | 21 |
| train-watchpost2-cool-low-left | Source-only size check | 193 | 192 | 90 | 102 | 102 | 102 | 89 (46.1%) | 21 | 145 | 120 / 203 / 25 | 51.28% | 21 |
| train-watchpost2-cool-low-left | Independent grids with photographed appearance | 193 | 192 | 90 | 102 | 102 | 102 | 89 (46.1%) | 80 | 145 | 120 / 203 / 25 | 51.28% | 80 |
| train-watchpost2-cool-low-left | Independent grids with unrestricted footprints | 193 | 192 | 90 | 102 | 102 | 102 | 89 (46.1%) | 80 | 145 | 120 / 203 / 25 | 51.28% | 80 |
| train-watchpost2-cool-low-left | Independent grids with nearby support | 193 | 192 | 90 | 102 | 102 | 102 | 89 (46.1%) | 80 | 145 | 120 / 203 / 25 | 51.28% | 80 |
| train-watchpost2-cool-low-left | Independent grids with atlas-verified footprints | 193 | 192 | 90 | 102 | 97 | 97 | 84 (43.5%) | 80 | 140 | 115 / 208 / 25 | 49.68% | 80 |
| train-watchpost2-cool-low-left | Folded-pixel grid bank | 193 | 192 | 90 | 102 | 102 | 102 | 89 (46.1%) | 80 | 145 | 120 / 203 / 25 | 51.28% | 80 |
| train-watchpost2-cool-low-left | Local texture correspondences | 193 | 192 | 90 | 102 | 94 | 94 | 9 (4.7%) | 2 | 95 | 54 / 269 / 41 | 25.84% | 2 |
| train-watchpost2-cool-low-left | Locally corroborated plane joins | 193 | 192 | 90 | 102 | 102 | 102 | 89 (46.1%) | 21 | 145 | 120 / 203 / 25 | 51.28% | 21 |
| train-watchpost2-cool-low-left | Wider corner seam tolerance | 193 | 192 | 90 | 102 | 102 | 102 | 89 (46.1%) | 21 | 145 | 120 / 203 / 25 | 51.28% | 21 |
| train-watchpost2-cool-low-left | Folded grids with local plane joins | 193 | 192 | 90 | 102 | 102 | 102 | 89 (46.1%) | 80 | 145 | 120 / 203 / 25 | 51.28% | 80 |
| train-watchpost2-cool-low-left | Neighbor ruler reuse | 193 | 192 | 90 | 102 | 102 | 102 | 89 (46.1%) | 21 | 145 | 120 / 203 / 25 | 51.28% | 21 |
| train-watchpost2-cool-low-left | Reference grid inside retained masks | 193 | 192 | Bypass | Bypass | 190 | 190 | 144 (74.6%) | 137 | 167 | 167 / 156 / 0 | 68.16% | 149 |
| train-watchpost2-cool-low-left | Reference masks and grid | 193 | Bypass | Bypass | Bypass | 191 | 191 | 144 (74.6%) | 137 | 167 | 167 / 156 / 0 | 68.16% | 149 |
| train-arcade1-earth-high-right | Expanded Split-Border | 122 | 121 | 36 | 44 | 44 | 44 | 0 (0.0%) | 0 | 376 | 27 / 204 / 349 | 8.90% | 0 |
| train-arcade1-earth-high-right | Orientation-only | 122 | 121 | 36 | 44 | 44 | 44 | 0 (0.0%) | 0 | 376 | 27 / 204 / 349 | 8.90% | 0 |
| train-arcade1-earth-high-right | Full-grid ownership | 122 | 121 | 36 | 44 | 44 | 44 | 0 (0.0%) | 0 | 376 | 27 / 204 / 349 | 8.90% | 0 |
| train-arcade1-earth-high-right | Source-only size check | 122 | 121 | 36 | 44 | 44 | 44 | 0 (0.0%) | 0 | 376 | 27 / 204 / 349 | 8.90% | 0 |
| train-arcade1-earth-high-right | Independent grids with photographed appearance | 122 | 121 | 36 | 44 | 44 | 44 | 0 (0.0%) | 0 | 376 | 27 / 204 / 349 | 8.90% | 0 |
| train-arcade1-earth-high-right | Independent grids with unrestricted footprints | 122 | 121 | 36 | 44 | 44 | 44 | 0 (0.0%) | 0 | 376 | 27 / 204 / 349 | 8.90% | 0 |
| train-arcade1-earth-high-right | Independent grids with nearby support | 122 | 121 | 36 | 44 | 44 | 44 | 0 (0.0%) | 0 | 376 | 27 / 204 / 349 | 8.90% | 0 |
| train-arcade1-earth-high-right | Independent grids with atlas-verified footprints | 122 | 121 | 36 | 44 | 44 | 44 | 0 (0.0%) | 0 | 376 | 27 / 204 / 349 | 8.90% | 0 |
| train-arcade1-earth-high-right | Folded-pixel grid bank | 122 | 121 | 36 | 44 | 44 | 44 | 0 (0.0%) | 0 | 376 | 27 / 204 / 349 | 8.90% | 0 |
| train-arcade1-earth-high-right | Local texture correspondences | 122 | 121 | 36 | 44 | 44 | 44 | 0 (0.0%) | 0 | 376 | 27 / 204 / 349 | 8.90% | 0 |
| train-arcade1-earth-high-right | Locally corroborated plane joins | 122 | 121 | 36 | 44 | 44 | 44 | 0 (0.0%) | 0 | 376 | 27 / 204 / 349 | 8.90% | 0 |
| train-arcade1-earth-high-right | Wider corner seam tolerance | 122 | 121 | 36 | 44 | 44 | 44 | 0 (0.0%) | 0 | 376 | 27 / 204 / 349 | 8.90% | 0 |
| train-arcade1-earth-high-right | Folded grids with local plane joins | 122 | 121 | 36 | 44 | 44 | 44 | 0 (0.0%) | 0 | 376 | 27 / 204 / 349 | 8.90% | 0 |
| train-arcade1-earth-high-right | Neighbor ruler reuse | 122 | 121 | 36 | 44 | 44 | 44 | 0 (0.0%) | 0 | 376 | 27 / 204 / 349 | 8.90% | 0 |
| train-arcade1-earth-high-right | Reference grid inside retained masks | 122 | 121 | Bypass | Bypass | 104 | 104 | 24 (19.7%) | 24 | 154 | 154 / 77 / 0 | 80.00% | 137 |
| train-arcade1-earth-high-right | Reference masks and grid | 122 | Bypass | Bypass | Bypass | 105 | 105 | 24 (19.7%) | 24 | 154 | 154 / 77 / 0 | 80.00% | 137 |
| train-arcade2-cool-low-left | Expanded Split-Border | 185 | 183 | 45 | 63 | 63 | 63 | 0 (0.0%) | 0 | 70 | 19 / 226 / 51 | 12.06% | 1 |
| train-arcade2-cool-low-left | Orientation-only | 185 | 183 | 45 | 63 | 63 | 63 | 0 (0.0%) | 0 | 70 | 19 / 226 / 51 | 12.06% | 1 |
| train-arcade2-cool-low-left | Full-grid ownership | 185 | 183 | 45 | 63 | 63 | 63 | 0 (0.0%) | 0 | 70 | 19 / 226 / 51 | 12.06% | 1 |
| train-arcade2-cool-low-left | Source-only size check | 185 | 183 | 45 | 63 | 63 | 63 | 0 (0.0%) | 0 | 70 | 19 / 226 / 51 | 12.06% | 1 |
| train-arcade2-cool-low-left | Independent grids with photographed appearance | 185 | 183 | 45 | 63 | 77 | 77 | 0 (0.0%) | 0 | 52 | 17 / 228 / 35 | 11.45% | 0 |
| train-arcade2-cool-low-left | Independent grids with unrestricted footprints | 185 | 183 | 45 | 63 | 81 | 81 | 0 (0.0%) | 0 | 117 | 25 / 220 / 92 | 13.81% | 0 |
| train-arcade2-cool-low-left | Independent grids with nearby support | 185 | 183 | 45 | 63 | 81 | 81 | 0 (0.0%) | 0 | 90 | 18 / 227 / 72 | 10.75% | 0 |
| train-arcade2-cool-low-left | Independent grids with atlas-verified footprints | 185 | 183 | 45 | 63 | 77 | 77 | 0 (0.0%) | 0 | 50 | 17 / 228 / 33 | 11.53% | 0 |
| train-arcade2-cool-low-left | Folded-pixel grid bank | 185 | 183 | 45 | 63 | 81 | 81 | 0 (0.0%) | 0 | 117 | 25 / 220 / 92 | 13.81% | 0 |
| train-arcade2-cool-low-left | Local texture correspondences | 185 | 183 | 45 | 63 | 81 | 81 | 0 (0.0%) | 0 | 329 | 41 / 204 / 288 | 14.29% | 0 |
| train-arcade2-cool-low-left | Locally corroborated plane joins | 185 | 183 | 45 | 63 | 63 | 63 | 0 (0.0%) | 0 | 70 | 19 / 226 / 51 | 12.06% | 1 |
| train-arcade2-cool-low-left | Wider corner seam tolerance | 185 | 183 | 45 | 63 | 63 | 63 | 0 (0.0%) | 0 | 70 | 19 / 226 / 51 | 12.06% | 1 |
| train-arcade2-cool-low-left | Folded grids with local plane joins | 185 | 183 | 45 | 63 | 81 | 81 | 0 (0.0%) | 0 | 117 | 25 / 220 / 92 | 13.81% | 0 |
| train-arcade2-cool-low-left | Neighbor ruler reuse | 185 | 183 | 45 | 63 | 63 | 63 | 0 (0.0%) | 0 | 70 | 19 / 226 / 51 | 12.06% | 1 |
| train-arcade2-cool-low-left | Reference grid inside retained masks | 185 | 183 | Bypass | Bypass | 160 | 160 | 130 (70.3%) | 103 | 196 | 196 / 49 / 0 | 88.89% | 122 |
| train-arcade2-cool-low-left | Reference masks and grid | 185 | Bypass | Bypass | Bypass | 161 | 161 | 130 (70.3%) | 102 | 197 | 197 / 48 / 0 | 89.14% | 121 |
| train-arcade3-earth-low-left | Expanded Split-Border | 256 | 250 | 74 | 139 | 139 | 139 | 21 (8.2%) | 20 | 21 | 21 / 299 / 0 | 12.32% | 20 |
| train-arcade3-earth-low-left | Orientation-only | 256 | 250 | 74 | 139 | 139 | 139 | 21 (8.2%) | 20 | 21 | 21 / 299 / 0 | 12.32% | 20 |
| train-arcade3-earth-low-left | Full-grid ownership | 256 | 250 | 74 | 139 | 139 | 139 | 21 (8.2%) | 20 | 21 | 21 / 299 / 0 | 12.32% | 20 |
| train-arcade3-earth-low-left | Source-only size check | 256 | 250 | 74 | 139 | 139 | 139 | 21 (8.2%) | 20 | 21 | 21 / 299 / 0 | 12.32% | 20 |
| train-arcade3-earth-low-left | Independent grids with photographed appearance | 256 | 250 | 74 | 139 | 122 | 122 | 0 (0.0%) | 0 | 58 | 22 / 298 / 36 | 11.64% | 0 |
| train-arcade3-earth-low-left | Independent grids with unrestricted footprints | 256 | 250 | 74 | 139 | 122 | 122 | 0 (0.0%) | 0 | 62 | 22 / 298 / 40 | 11.52% | 0 |
| train-arcade3-earth-low-left | Independent grids with nearby support | 256 | 250 | 74 | 139 | 122 | 122 | 0 (0.0%) | 0 | 58 | 22 / 298 / 36 | 11.64% | 0 |
| train-arcade3-earth-low-left | Independent grids with atlas-verified footprints | 256 | 250 | 74 | 139 | 122 | 122 | 0 (0.0%) | 0 | 58 | 22 / 298 / 36 | 11.64% | 0 |
| train-arcade3-earth-low-left | Folded-pixel grid bank | 256 | 250 | 74 | 139 | 122 | 122 | 0 (0.0%) | 0 | 62 | 22 / 298 / 40 | 11.52% | 0 |
| train-arcade3-earth-low-left | Local texture correspondences | 256 | 250 | 74 | 139 | 122 | 122 | 0 (0.0%) | 0 | 338 | 52 / 268 / 286 | 15.81% | 0 |
| train-arcade3-earth-low-left | Locally corroborated plane joins | 256 | 250 | 74 | 139 | 139 | 139 | 21 (8.2%) | 20 | 21 | 21 / 299 / 0 | 12.32% | 20 |
| train-arcade3-earth-low-left | Wider corner seam tolerance | 256 | 250 | 74 | 139 | 139 | 139 | 29 (11.3%) | 19 | 31 | 27 / 293 / 4 | 15.38% | 19 |
| train-arcade3-earth-low-left | Folded grids with local plane joins | 256 | 250 | 74 | 139 | 122 | 122 | 0 (0.0%) | 0 | 62 | 22 / 298 / 40 | 11.52% | 0 |
| train-arcade3-earth-low-left | Neighbor ruler reuse | 256 | 250 | 74 | 139 | 139 | 139 | 21 (8.2%) | 20 | 21 | 21 / 299 / 0 | 12.32% | 20 |
| train-arcade3-earth-low-left | Reference grid inside retained masks | 256 | 250 | Bypass | Bypass | 217 | 217 | 142 (55.5%) | 127 | 209 | 209 / 111 / 0 | 79.02% | 131 |
| train-arcade3-earth-low-left | Reference masks and grid | 256 | Bypass | Bypass | Bypass | 222 | 222 | 144 (56.2%) | 128 | 212 | 212 / 108 / 0 | 79.70% | 134 |
| train-sawtooth1-earth-high-right | Expanded Split-Border | 201 | 201 | 31 | 104 | 104 | 104 | 39 (19.4%) | 19 | 78 | 46 / 134 / 32 | 35.66% | 17 |
| train-sawtooth1-earth-high-right | Orientation-only | 201 | 201 | 31 | 104 | 104 | 104 | 39 (19.4%) | 19 | 78 | 46 / 134 / 32 | 35.66% | 17 |
| train-sawtooth1-earth-high-right | Full-grid ownership | 201 | 201 | 31 | 104 | 104 | 104 | 39 (19.4%) | 19 | 78 | 46 / 134 / 32 | 35.66% | 17 |
| train-sawtooth1-earth-high-right | Source-only size check | 201 | 201 | 31 | 104 | 104 | 104 | 39 (19.4%) | 19 | 78 | 46 / 134 / 32 | 35.66% | 17 |
| train-sawtooth1-earth-high-right | Independent grids with photographed appearance | 201 | 201 | 31 | 104 | 95 | 95 | 50 (24.9%) | 22 | 70 | 70 / 110 / 0 | 56.00% | 24 |
| train-sawtooth1-earth-high-right | Independent grids with unrestricted footprints | 201 | 201 | 31 | 104 | 98 | 98 | 50 (24.9%) | 22 | 70 | 70 / 110 / 0 | 56.00% | 24 |
| train-sawtooth1-earth-high-right | Independent grids with nearby support | 201 | 201 | 31 | 104 | 95 | 95 | 50 (24.9%) | 22 | 70 | 70 / 110 / 0 | 56.00% | 24 |
| train-sawtooth1-earth-high-right | Independent grids with atlas-verified footprints | 201 | 201 | 31 | 104 | 95 | 95 | 50 (24.9%) | 22 | 70 | 70 / 110 / 0 | 56.00% | 24 |
| train-sawtooth1-earth-high-right | Folded-pixel grid bank | 201 | 201 | 31 | 104 | 98 | 98 | 50 (24.9%) | 22 | 70 | 70 / 110 / 0 | 56.00% | 24 |
| train-sawtooth1-earth-high-right | Local texture correspondences | 201 | 201 | 31 | 104 | 98 | 98 | 42 (20.9%) | 39 | 79 | 45 / 135 / 34 | 34.75% | 15 |
| train-sawtooth1-earth-high-right | Locally corroborated plane joins | 201 | 201 | 31 | 104 | 104 | 104 | 39 (19.4%) | 19 | 78 | 46 / 134 / 32 | 35.66% | 17 |
| train-sawtooth1-earth-high-right | Wider corner seam tolerance | 201 | 201 | 31 | 104 | 104 | 104 | 39 (19.4%) | 19 | 78 | 46 / 134 / 32 | 35.66% | 17 |
| train-sawtooth1-earth-high-right | Folded grids with local plane joins | 201 | 201 | 31 | 104 | 98 | 98 | 50 (24.9%) | 22 | 70 | 70 / 110 / 0 | 56.00% | 24 |
| train-sawtooth1-earth-high-right | Neighbor ruler reuse | 201 | 201 | 31 | 104 | 104 | 104 | 39 (19.4%) | 19 | 78 | 46 / 134 / 32 | 35.66% | 17 |
| train-sawtooth1-earth-high-right | Reference grid inside retained masks | 201 | 201 | Bypass | Bypass | 180 | 180 | 156 (77.6%) | 156 | 191 | 177 / 3 / 14 | 95.42% | 175 |
| train-sawtooth1-earth-high-right | Reference masks and grid | 201 | Bypass | Bypass | Bypass | 180 | 180 | 156 (77.6%) | 156 | 191 | 177 / 3 / 14 | 95.42% | 176 |
| train-sawtooth2-cool-low-left | Expanded Split-Border | 249 | 248 | 7 | 86 | 86 | 86 | 62 (24.9%) | 20 | 72 | 60 / 159 / 12 | 41.24% | 17 |
| train-sawtooth2-cool-low-left | Orientation-only | 249 | 248 | 7 | 86 | 86 | 86 | 62 (24.9%) | 20 | 72 | 60 / 159 / 12 | 41.24% | 17 |
| train-sawtooth2-cool-low-left | Full-grid ownership | 249 | 248 | 7 | 86 | 86 | 86 | 62 (24.9%) | 20 | 72 | 60 / 159 / 12 | 41.24% | 17 |
| train-sawtooth2-cool-low-left | Source-only size check | 249 | 248 | 7 | 86 | 86 | 86 | 62 (24.9%) | 20 | 72 | 60 / 159 / 12 | 41.24% | 17 |
| train-sawtooth2-cool-low-left | Independent grids with photographed appearance | 249 | 248 | 7 | 86 | 98 | 98 | 62 (24.9%) | 20 | 72 | 60 / 159 / 12 | 41.24% | 17 |
| train-sawtooth2-cool-low-left | Independent grids with unrestricted footprints | 249 | 248 | 7 | 86 | 98 | 98 | 62 (24.9%) | 20 | 72 | 60 / 159 / 12 | 41.24% | 17 |
| train-sawtooth2-cool-low-left | Independent grids with nearby support | 249 | 248 | 7 | 86 | 98 | 98 | 62 (24.9%) | 20 | 72 | 60 / 159 / 12 | 41.24% | 17 |
| train-sawtooth2-cool-low-left | Independent grids with atlas-verified footprints | 249 | 248 | 7 | 86 | 98 | 98 | 62 (24.9%) | 20 | 72 | 60 / 159 / 12 | 41.24% | 17 |
| train-sawtooth2-cool-low-left | Folded-pixel grid bank | 249 | 248 | 7 | 86 | 98 | 98 | 62 (24.9%) | 20 | 72 | 60 / 159 / 12 | 41.24% | 17 |
| train-sawtooth2-cool-low-left | Local texture correspondences | 249 | 248 | 7 | 86 | 98 | 98 | 62 (24.9%) | 20 | 72 | 60 / 159 / 12 | 41.24% | 17 |
| train-sawtooth2-cool-low-left | Locally corroborated plane joins | 249 | 248 | 7 | 86 | 86 | 86 | 62 (24.9%) | 20 | 72 | 60 / 159 / 12 | 41.24% | 17 |
| train-sawtooth2-cool-low-left | Wider corner seam tolerance | 249 | 248 | 7 | 86 | 86 | 86 | 62 (24.9%) | 20 | 72 | 60 / 159 / 12 | 41.24% | 17 |
| train-sawtooth2-cool-low-left | Folded grids with local plane joins | 249 | 248 | 7 | 86 | 98 | 98 | 62 (24.9%) | 20 | 72 | 60 / 159 / 12 | 41.24% | 17 |
| train-sawtooth2-cool-low-left | Neighbor ruler reuse | 249 | 248 | 7 | 86 | 86 | 86 | 62 (24.9%) | 20 | 72 | 60 / 159 / 12 | 41.24% | 17 |
| train-sawtooth2-cool-low-left | Reference grid inside retained masks | 249 | 248 | Bypass | Bypass | 206 | 206 | 177 (71.1%) | 177 | 210 | 210 / 9 / 0 | 97.90% | 210 |
| train-sawtooth2-cool-low-left | Reference masks and grid | 249 | Bypass | Bypass | Bypass | 207 | 207 | 177 (71.1%) | 177 | 219 | 219 / 0 / 0 | 100.00% | 219 |
| train-sawtooth3-earth-low-left | Expanded Split-Border | 327 | 326 | 75 | 169 | 169 | 169 | 131 (40.1%) | 99 | 159 | 144 / 142 / 15 | 64.72% | 106 |
| train-sawtooth3-earth-low-left | Orientation-only | 327 | 326 | 75 | 169 | 169 | 169 | 131 (40.1%) | 99 | 159 | 144 / 142 / 15 | 64.72% | 106 |
| train-sawtooth3-earth-low-left | Full-grid ownership | 327 | 326 | 75 | 169 | 169 | 169 | 131 (40.1%) | 99 | 159 | 144 / 142 / 15 | 64.72% | 106 |
| train-sawtooth3-earth-low-left | Source-only size check | 327 | 326 | 75 | 169 | 169 | 169 | 131 (40.1%) | 99 | 159 | 144 / 142 / 15 | 64.72% | 106 |
| train-sawtooth3-earth-low-left | Independent grids with photographed appearance | 327 | 326 | 75 | 169 | 206 | 206 | 199 (60.9%) | 144 | 203 | 195 / 91 / 8 | 79.75% | 142 |
| train-sawtooth3-earth-low-left | Independent grids with unrestricted footprints | 327 | 326 | 75 | 169 | 212 | 212 | 205 (62.7%) | 144 | 215 | 195 / 91 / 20 | 77.84% | 142 |
| train-sawtooth3-earth-low-left | Independent grids with nearby support | 327 | 326 | 75 | 169 | 212 | 212 | 205 (62.7%) | 144 | 215 | 195 / 91 / 20 | 77.84% | 142 |
| train-sawtooth3-earth-low-left | Independent grids with atlas-verified footprints | 327 | 326 | 75 | 169 | 203 | 203 | 196 (59.9%) | 144 | 200 | 194 / 92 / 6 | 79.84% | 142 |
| train-sawtooth3-earth-low-left | Folded-pixel grid bank | 327 | 326 | 75 | 169 | 212 | 212 | 205 (62.7%) | 144 | 215 | 195 / 91 / 20 | 77.84% | 142 |
| train-sawtooth3-earth-low-left | Local texture correspondences | 327 | 326 | 75 | 169 | 169 | 169 | 131 (40.1%) | 99 | 159 | 144 / 142 / 15 | 64.72% | 106 |
| train-sawtooth3-earth-low-left | Locally corroborated plane joins | 327 | 326 | 75 | 169 | 169 | 169 | 131 (40.1%) | 99 | 159 | 144 / 142 / 15 | 64.72% | 106 |
| train-sawtooth3-earth-low-left | Wider corner seam tolerance | 327 | 326 | 75 | 169 | 169 | 169 | 131 (40.1%) | 99 | 159 | 144 / 142 / 15 | 64.72% | 106 |
| train-sawtooth3-earth-low-left | Folded grids with local plane joins | 327 | 326 | 75 | 169 | 212 | 212 | 205 (62.7%) | 144 | 215 | 195 / 91 / 20 | 77.84% | 142 |
| train-sawtooth3-earth-low-left | Neighbor ruler reuse | 327 | 326 | 75 | 169 | 169 | 169 | 131 (40.1%) | 99 | 159 | 144 / 142 / 15 | 64.72% | 106 |
| train-sawtooth3-earth-low-left | Reference grid inside retained masks | 327 | 326 | Bypass | Bypass | 272 | 272 | 231 (70.6%) | 167 | 285 | 285 / 1 / 0 | 99.82% | 177 |
| train-sawtooth3-earth-low-left | Reference masks and grid | 327 | Bypass | Bypass | Bypass | 272 | 272 | 231 (70.6%) | 167 | 286 | 286 / 0 / 0 | 100.00% | 177 |
| train-terrace1-earth-high-right | Expanded Split-Border | 137 | 131 | 23 | 93 | 93 | 93 | 24 (17.5%) | 10 | 28 | 28 / 146 / 0 | 27.72% | 10 |
| train-terrace1-earth-high-right | Orientation-only | 137 | 131 | 23 | 93 | 93 | 93 | 24 (17.5%) | 10 | 28 | 28 / 146 / 0 | 27.72% | 10 |
| train-terrace1-earth-high-right | Full-grid ownership | 137 | 131 | 23 | 93 | 93 | 93 | 24 (17.5%) | 10 | 28 | 28 / 146 / 0 | 27.72% | 10 |
| train-terrace1-earth-high-right | Source-only size check | 137 | 131 | 23 | 93 | 93 | 93 | 24 (17.5%) | 10 | 28 | 28 / 146 / 0 | 27.72% | 10 |
| train-terrace1-earth-high-right | Independent grids with photographed appearance | 137 | 131 | 23 | 93 | 87 | 87 | 24 (17.5%) | 10 | 28 | 28 / 146 / 0 | 27.72% | 10 |
| train-terrace1-earth-high-right | Independent grids with unrestricted footprints | 137 | 131 | 23 | 93 | 93 | 93 | 24 (17.5%) | 10 | 28 | 28 / 146 / 0 | 27.72% | 10 |
| train-terrace1-earth-high-right | Independent grids with nearby support | 137 | 131 | 23 | 93 | 93 | 93 | 24 (17.5%) | 10 | 28 | 28 / 146 / 0 | 27.72% | 10 |
| train-terrace1-earth-high-right | Independent grids with atlas-verified footprints | 137 | 131 | 23 | 93 | 87 | 87 | 24 (17.5%) | 10 | 28 | 28 / 146 / 0 | 27.72% | 10 |
| train-terrace1-earth-high-right | Folded-pixel grid bank | 137 | 131 | 23 | 93 | 93 | 93 | 24 (17.5%) | 10 | 28 | 28 / 146 / 0 | 27.72% | 10 |
| train-terrace1-earth-high-right | Local texture correspondences | 137 | 131 | 23 | 93 | 93 | 93 | 24 (17.5%) | 10 | 28 | 28 / 146 / 0 | 27.72% | 10 |
| train-terrace1-earth-high-right | Locally corroborated plane joins | 137 | 131 | 23 | 93 | 93 | 93 | 24 (17.5%) | 10 | 28 | 28 / 146 / 0 | 27.72% | 10 |
| train-terrace1-earth-high-right | Wider corner seam tolerance | 137 | 131 | 23 | 93 | 93 | 93 | 24 (17.5%) | 10 | 28 | 28 / 146 / 0 | 27.72% | 10 |
| train-terrace1-earth-high-right | Folded grids with local plane joins | 137 | 131 | 23 | 93 | 93 | 93 | 24 (17.5%) | 10 | 28 | 28 / 146 / 0 | 27.72% | 10 |
| train-terrace1-earth-high-right | Neighbor ruler reuse | 137 | 131 | 23 | 93 | 93 | 93 | 24 (17.5%) | 10 | 28 | 28 / 146 / 0 | 27.72% | 10 |
| train-terrace1-earth-high-right | Reference grid inside retained masks | 137 | 131 | Bypass | Bypass | 131 | 131 | 121 (88.3%) | 110 | 170 | 161 / 13 / 9 | 93.60% | 114 |
| train-terrace1-earth-high-right | Reference masks and grid | 137 | Bypass | Bypass | Bypass | 137 | 137 | 127 (92.7%) | 117 | 176 | 167 / 7 / 9 | 95.43% | 121 |
| train-terrace2-cool-low-left | Expanded Split-Border | 173 | 172 | 13 | 68 | 68 | 68 | 38 (22.0%) | 23 | 49 | 33 / 143 / 16 | 29.33% | 23 |
| train-terrace2-cool-low-left | Orientation-only | 173 | 172 | 13 | 68 | 68 | 68 | 38 (22.0%) | 23 | 49 | 33 / 143 / 16 | 29.33% | 23 |
| train-terrace2-cool-low-left | Full-grid ownership | 173 | 172 | 13 | 68 | 68 | 68 | 38 (22.0%) | 23 | 49 | 33 / 143 / 16 | 29.33% | 23 |
| train-terrace2-cool-low-left | Source-only size check | 173 | 172 | 13 | 68 | 68 | 68 | 38 (22.0%) | 23 | 49 | 33 / 143 / 16 | 29.33% | 23 |
| train-terrace2-cool-low-left | Independent grids with photographed appearance | 173 | 172 | 13 | 68 | 75 | 75 | 9 (5.2%) | 6 | 46 | 29 / 147 / 17 | 26.13% | 10 |
| train-terrace2-cool-low-left | Independent grids with unrestricted footprints | 173 | 172 | 13 | 68 | 102 | 102 | 36 (20.8%) | 24 | 52 | 36 / 140 / 16 | 31.58% | 24 |
| train-terrace2-cool-low-left | Independent grids with nearby support | 173 | 172 | 13 | 68 | 102 | 102 | 9 (5.2%) | 6 | 46 | 29 / 147 / 17 | 26.13% | 10 |
| train-terrace2-cool-low-left | Independent grids with atlas-verified footprints | 173 | 172 | 13 | 68 | 75 | 75 | 9 (5.2%) | 6 | 46 | 29 / 147 / 17 | 26.13% | 10 |
| train-terrace2-cool-low-left | Folded-pixel grid bank | 173 | 172 | 13 | 68 | 102 | 102 | 36 (20.8%) | 24 | 52 | 36 / 140 / 16 | 31.58% | 24 |
| train-terrace2-cool-low-left | Local texture correspondences | 173 | 172 | 13 | 68 | 68 | 68 | 38 (22.0%) | 23 | 49 | 33 / 143 / 16 | 29.33% | 23 |
| train-terrace2-cool-low-left | Locally corroborated plane joins | 173 | 172 | 13 | 68 | 68 | 68 | 38 (22.0%) | 23 | 49 | 33 / 143 / 16 | 29.33% | 23 |
| train-terrace2-cool-low-left | Wider corner seam tolerance | 173 | 172 | 13 | 68 | 68 | 68 | 50 (28.9%) | 29 | 89 | 51 / 125 / 38 | 38.49% | 25 |
| train-terrace2-cool-low-left | Folded grids with local plane joins | 173 | 172 | 13 | 68 | 102 | 102 | 36 (20.8%) | 24 | 52 | 36 / 140 / 16 | 31.58% | 24 |
| train-terrace2-cool-low-left | Neighbor ruler reuse | 173 | 172 | 13 | 68 | 68 | 68 | 38 (22.0%) | 23 | 49 | 33 / 143 / 16 | 29.33% | 23 |
| train-terrace2-cool-low-left | Reference grid inside retained masks | 173 | 172 | Bypass | Bypass | 166 | 166 | 69 (39.9%) | 69 | 76 | 76 / 100 / 0 | 60.32% | 76 |
| train-terrace2-cool-low-left | Reference masks and grid | 173 | Bypass | Bypass | Bypass | 167 | 167 | 69 (39.9%) | 69 | 76 | 76 / 100 / 0 | 60.32% | 76 |
| train-terrace3-earth-low-left | Expanded Split-Border | 209 | 209 | 12 | 33 | 33 | 33 | 33 (15.8%) | 16 | 45 | 44 / 169 / 1 | 34.11% | 17 |
| train-terrace3-earth-low-left | Orientation-only | 209 | 209 | 12 | 33 | 33 | 33 | 33 (15.8%) | 16 | 45 | 44 / 169 / 1 | 34.11% | 17 |
| train-terrace3-earth-low-left | Full-grid ownership | 209 | 209 | 12 | 33 | 33 | 33 | 33 (15.8%) | 16 | 45 | 44 / 169 / 1 | 34.11% | 17 |
| train-terrace3-earth-low-left | Source-only size check | 209 | 209 | 12 | 33 | 33 | 33 | 33 (15.8%) | 16 | 45 | 44 / 169 / 1 | 34.11% | 17 |
| train-terrace3-earth-low-left | Independent grids with photographed appearance | 209 | 209 | 12 | 33 | 18 | 18 | 18 (8.6%) | 18 | 18 | 18 / 195 / 0 | 15.58% | 0 |
| train-terrace3-earth-low-left | Independent grids with unrestricted footprints | 209 | 209 | 12 | 33 | 43 | 43 | 43 (20.6%) | 18 | 44 | 44 / 169 / 0 | 34.24% | 18 |
| train-terrace3-earth-low-left | Independent grids with nearby support | 209 | 209 | 12 | 33 | 28 | 28 | 28 (13.4%) | 18 | 28 | 28 / 185 / 0 | 23.24% | 18 |
| train-terrace3-earth-low-left | Independent grids with atlas-verified footprints | 209 | 209 | 12 | 33 | 18 | 18 | 18 (8.6%) | 18 | 18 | 18 / 195 / 0 | 15.58% | 0 |
| train-terrace3-earth-low-left | Folded-pixel grid bank | 209 | 209 | 12 | 33 | 43 | 43 | 43 (20.6%) | 18 | 44 | 44 / 169 / 0 | 34.24% | 18 |
| train-terrace3-earth-low-left | Local texture correspondences | 209 | 209 | 12 | 33 | 80 | 80 | 47 (22.5%) | 15 | 67 | 45 / 168 / 22 | 32.14% | 15 |
| train-terrace3-earth-low-left | Locally corroborated plane joins | 209 | 209 | 12 | 33 | 33 | 33 | 33 (15.8%) | 16 | 45 | 44 / 169 / 1 | 34.11% | 17 |
| train-terrace3-earth-low-left | Wider corner seam tolerance | 209 | 209 | 12 | 33 | 33 | 33 | 33 (15.8%) | 16 | 45 | 44 / 169 / 1 | 34.11% | 17 |
| train-terrace3-earth-low-left | Folded grids with local plane joins | 209 | 209 | 12 | 33 | 43 | 43 | 43 (20.6%) | 18 | 44 | 44 / 169 / 0 | 34.24% | 18 |
| train-terrace3-earth-low-left | Neighbor ruler reuse | 209 | 209 | 12 | 33 | 33 | 33 | 33 (15.8%) | 16 | 45 | 44 / 169 / 1 | 34.11% | 17 |
| train-terrace3-earth-low-left | Reference grid inside retained masks | 209 | 209 | Bypass | Bypass | 203 | 203 | 81 (38.8%) | 55 | 91 | 91 / 122 / 0 | 59.87% | 62 |
| train-terrace3-earth-low-left | Reference masks and grid | 209 | Bypass | Bypass | Bypass | 203 | 203 | 81 (38.8%) | 55 | 91 | 91 / 122 / 0 | 59.87% | 62 |
