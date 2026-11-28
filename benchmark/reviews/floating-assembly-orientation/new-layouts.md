# new-layouts

Every arm reuses the source packet and the ordinary horizontal charts for its grid input. Strict and facade scores use one geometry-selected translation. Counts are pooled across frames.

## ordinary-grid

23 views and 4,859 visible wall faces. Ordinary orientation accepted 116 of 117 supplied nonempty wall charts.

| Arm | Placed / missed / extra | Strict / facade placement F1 | Exact IDs | Strict / facade XYZ + ID F1 | Native faces / IDs |
| --- | --- | --- | ---: | --- | --- |
| ordinary | 1,491 / 3,905 / 1,156 | 37.08% / 38.33% | 585 | 14.55% / 15.18% | 1,094 / 601 |
| hint-only | 1,569 / 3,827 / 1,078 | 39.02% / 40.35% | 626 | 15.57% / 16.24% | 1,094 / 601 |
| lenient | 1,491 / 3,905 / 1,156 | 37.08% / 38.33% | 585 | 14.55% / 15.18% | 1,094 / 601 |
| seam | 1,520 / 3,876 / 1,144 | 37.72% / 39.00% | 586 | 14.54% / 15.17% | 1,046 / 566 |
| bypass | 1,520 / 3,876 / 1,144 | 37.72% / 39.00% | 586 | 14.54% / 15.17% | 1,046 / 566 |
| winding | 1,491 / 3,905 / 1,156 | 37.08% / 38.33% | 585 | 14.55% / 15.18% | 1,094 / 601 |
| winding-hint | 1,569 / 3,827 / 1,078 | 39.02% / 40.35% | 626 | 15.57% / 16.24% | 1,094 / 601 |
| winding-fallback | 1,569 / 3,827 / 1,078 | 39.02% / 40.35% | 626 | 15.57% / 16.24% | 1,094 / 601 |
| Perfect strict choice | 1,569 / 3,827 / 1,078 | 39.02% / 40.35% | 626 | 15.57% / 16.24% | – |
| Perfect ID choice | 1,569 / 3,827 / 1,078 | 39.02% / 40.35% | 626 | 15.57% / 16.24% | – |

| Arm | Rescued / remaining rejected | Joined / selected / contributed | Written by rescued charts | Local packs changed | Previously unresolved now registered | Correct gained / lost | Registered extras added / removed | Unresolved extra charge change |
| --- | --- | --- | ---: | ---: | ---: | --- | --- | ---: |
| ordinary | 0 / 1 | 0 / 0 / 0 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | +0 |
| hint-only | 0 / 1 | 0 / 0 / 0 | 0 | 0 | 1 | 78 / 0 | 0 / 0 | -78 |
| lenient | 0 / 1 | 0 / 0 / 0 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | +0 |
| seam | 1 / 0 | 1 / 1 / 1 | 89 | 1 | 1 | 29 / 0 | 66 / 0 | -78 |
| bypass | 1 / 0 | 1 / 1 / 1 | 89 | 1 | 1 | 29 / 0 | 66 / 0 | -78 |
| winding | 0 / 1 | 0 / 0 / 0 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | +0 |
| winding-hint | 0 / 1 | 0 / 0 / 0 | 0 | 0 | 1 | 78 / 0 | 0 / 0 | -78 |
| winding-fallback | 0 / 1 | 0 / 0 / 0 | 0 | 0 | 1 | 78 / 0 | 0 / 0 | -78 |

A selected chart contributes only when the writer credits it with at least one visible cell. For an unresolved nonempty pack the scorer charges its full size as extras. Resolving it removes that charge before counting any newly registered extras. Perfect choice uses reference scores to choose one of the eight complete packs for each image. Each objective maximizes its own pooled strict F1.

## appearance-grid

23 views and 4,859 visible wall faces. Ordinary orientation accepted 118 of 119 supplied nonempty wall charts.

| Arm | Placed / missed / extra | Strict / facade placement F1 | Exact IDs | Strict / facade XYZ + ID F1 | Native faces / IDs |
| --- | --- | --- | ---: | --- | --- |
| ordinary | 1,547 / 3,849 / 1,056 | 38.68% / 40.03% | 798 | 19.95% / 20.82% | 1,176 / 870 |
| hint-only | 1,633 / 3,763 / 970 | 40.83% / 42.28% | 884 | 22.10% / 23.07% | 1,176 / 870 |
| lenient | 1,547 / 3,849 / 1,056 | 38.68% / 40.03% | 798 | 19.95% / 20.82% | 1,176 / 870 |
| seam | 1,547 / 3,849 / 1,056 | 38.68% / 40.03% | 798 | 19.95% / 20.82% | 1,176 / 870 |
| bypass | 1,576 / 3,820 / 1,032 | 39.38% / 40.76% | 799 | 19.97% / 20.84% | 1,090 / 784 |
| winding | 1,547 / 3,849 / 1,056 | 38.68% / 40.03% | 798 | 19.95% / 20.82% | 1,176 / 870 |
| winding-hint | 1,633 / 3,763 / 970 | 40.83% / 42.28% | 884 | 22.10% / 23.07% | 1,176 / 870 |
| winding-fallback | 1,633 / 3,763 / 970 | 40.83% / 42.28% | 884 | 22.10% / 23.07% | 1,176 / 870 |
| Perfect strict choice | 1,633 / 3,763 / 970 | 40.83% / 42.28% | 884 | 22.10% / 23.07% | – |
| Perfect ID choice | 1,633 / 3,763 / 970 | 40.83% / 42.28% | 884 | 22.10% / 23.07% | – |

| Arm | Rescued / remaining rejected | Joined / selected / contributed | Written by rescued charts | Local packs changed | Previously unresolved now registered | Correct gained / lost | Registered extras added / removed | Unresolved extra charge change |
| --- | --- | --- | ---: | ---: | ---: | --- | --- | ---: |
| ordinary | 0 / 1 | 0 / 0 / 0 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | +0 |
| hint-only | 0 / 1 | 0 / 0 / 0 | 0 | 0 | 1 | 86 / 0 | 0 / 0 | -86 |
| lenient | 0 / 1 | 0 / 0 / 0 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | +0 |
| seam | 0 / 1 | 0 / 0 / 0 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | +0 |
| bypass | 1 / 0 | 0 / 1 / 1 | 91 | 1 | 1 | 29 / 0 | 62 / 0 | -86 |
| winding | 0 / 1 | 0 / 0 / 0 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | +0 |
| winding-hint | 0 / 1 | 0 / 0 / 0 | 0 | 0 | 1 | 86 / 0 | 0 / 0 | -86 |
| winding-fallback | 0 / 1 | 0 / 0 / 0 | 0 | 0 | 1 | 86 / 0 | 0 / 0 | -86 |

A selected chart contributes only when the writer credits it with at least one visible cell. For an unresolved nonempty pack the scorer charges its full size as extras. Resolving it removes that charge before counting any newly registered extras. Perfect choice uses reference scores to choose one of the eight complete packs for each image. Each objective maximizes its own pooled strict F1.
