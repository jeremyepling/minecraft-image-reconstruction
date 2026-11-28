# noon

Every arm reuses the source packet and the ordinary horizontal charts for its grid input. Strict and facade scores use one geometry-selected translation. Counts are pooled across frames.

## ordinary-grid

100 views and 135,897 visible wall faces. Ordinary orientation accepted 327 of 358 supplied nonempty wall charts.

| Arm | Placed / missed / extra | Strict / facade placement F1 | Exact IDs | Strict / facade XYZ + ID F1 | Native faces / IDs |
| --- | --- | --- | ---: | --- | --- |
| ordinary | 25,960 / 115,612 / 52,734 | 23.57% / 24.66% | 5,144 | 4.67% / 4.89% | 8,633 / 3,341 |
| hint-only | 26,007 / 115,565 / 52,687 | 23.61% / 24.71% | 5,148 | 4.67% / 4.90% | 8,633 / 3,341 |
| lenient | 25,960 / 115,612 / 52,734 | 23.57% / 24.66% | 5,144 | 4.67% / 4.89% | 8,633 / 3,341 |
| seam | 25,960 / 115,612 / 52,734 | 23.57% / 24.66% | 5,144 | 4.67% / 4.89% | 8,633 / 3,341 |
| bypass | 26,660 / 114,912 / 52,740 | 24.13% / 25.25% | 5,185 | 4.69% / 4.92% | 8,913 / 3,384 |
| winding | 26,660 / 114,912 / 52,740 | 24.13% / 25.25% | 5,185 | 4.69% / 4.92% | 8,913 / 3,384 |
| winding-hint | 26,660 / 114,912 / 52,740 | 24.13% / 25.25% | 5,185 | 4.69% / 4.92% | 8,913 / 3,384 |
| winding-fallback | 26,629 / 114,943 / 52,748 | 24.10% / 25.22% | 5,150 | 4.66% / 4.88% | 8,874 / 3,346 |
| Perfect strict choice | 26,660 / 114,912 / 52,740 | 24.13% / 25.25% | 5,185 | 4.69% / 4.92% | – |
| Perfect ID choice | 26,038 / 115,534 / 52,679 | 23.64% / 24.74% | 5,183 | 4.71% / 4.93% | – |

| Arm | Rescued / remaining rejected | Joined / selected / contributed | Written by rescued charts | Local packs changed | Previously unresolved now registered | Correct gained / lost | Registered extras added / removed | Unresolved extra charge change |
| --- | --- | --- | ---: | ---: | ---: | --- | --- | ---: |
| ordinary | 0 / 31 | 0 / 0 / 0 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | +0 |
| hint-only | 0 / 31 | 0 / 0 / 0 | 0 | 0 | 1 | 47 / 0 | 0 / 0 | -47 |
| lenient | 3 / 28 | 0 / 0 / 0 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | +0 |
| seam | 1 / 30 | 1 / 0 / 0 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | +0 |
| bypass | 31 / 0 | 6 / 4 / 4 | 755 | 3 | 1 | 733 / 33 | 63 / 10 | -47 |
| winding | 18 / 13 | 3 / 4 / 4 | 755 | 3 | 1 | 733 / 33 | 63 / 10 | -47 |
| winding-hint | 18 / 13 | 3 / 4 / 4 | 755 | 3 | 1 | 733 / 33 | 63 / 10 | -47 |
| winding-fallback | 2 / 29 | 0 / 2 / 2 | 730 | 2 | 1 | 669 / 0 | 61 / 0 | -47 |

A selected chart contributes only when the writer credits it with at least one visible cell. For an unresolved nonempty pack the scorer charges its full size as extras. Resolving it removes that charge before counting any newly registered extras. Perfect choice uses reference scores to choose one of the eight complete packs for each image. Each objective maximizes its own pooled strict F1.

## appearance-grid

100 views and 135,897 visible wall faces. Ordinary orientation accepted 355 of 386 supplied nonempty wall charts.

| Arm | Placed / missed / extra | Strict / facade placement F1 | Exact IDs | Strict / facade XYZ + ID F1 | Native faces / IDs |
| --- | --- | --- | ---: | --- | --- |
| ordinary | 37,798 / 103,774 / 15,660 | 38.76% / 40.84% | 31,368 | 32.17% / 33.90% | 35,958 / 31,442 |
| hint-only | 37,798 / 103,774 / 15,660 | 38.76% / 40.84% | 31,368 | 32.17% / 33.90% | 35,958 / 31,442 |
| lenient | 37,825 / 103,747 / 15,639 | 38.79% / 40.87% | 31,414 | 32.21% / 33.95% | 36,005 / 31,488 |
| seam | 38,215 / 103,357 / 15,970 | 39.04% / 41.13% | 30,918 | 31.59% / 33.28% | 36,320 / 31,519 |
| bypass | 38,251 / 103,321 / 16,002 | 39.07% / 41.15% | 30,945 | 31.60% / 33.30% | 36,380 / 31,575 |
| winding | 38,224 / 103,348 / 15,993 | 39.05% / 41.13% | 30,899 | 31.56% / 33.26% | 36,303 / 31,499 |
| winding-hint | 38,224 / 103,348 / 15,993 | 39.05% / 41.13% | 30,899 | 31.56% / 33.26% | 36,303 / 31,499 |
| winding-fallback | 37,798 / 103,774 / 15,660 | 38.76% / 40.84% | 31,368 | 32.17% / 33.90% | 35,958 / 31,442 |
| Perfect strict choice | 38,251 / 103,321 / 15,972 | 39.07% / 41.16% | 30,945 | 31.61% / 33.31% | – |
| Perfect ID choice | 37,924 / 103,648 / 15,641 | 38.87% / 40.95% | 31,469 | 32.25% / 33.99% | – |

| Arm | Rescued / remaining rejected | Joined / selected / contributed | Written by rescued charts | Local packs changed | Previously unresolved now registered | Correct gained / lost | Registered extras added / removed | Unresolved extra charge change |
| --- | --- | --- | ---: | ---: | ---: | --- | --- | ---: |
| ordinary | 0 / 31 | 0 / 0 / 0 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | +0 |
| hint-only | 0 / 31 | 0 / 0 / 0 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | +0 |
| lenient | 3 / 28 | 1 / 1 / 1 | 12 | 1 | 0 | 28 / 1 | 0 / 21 | +0 |
| seam | 5 / 26 | 5 / 4 / 4 | 733 | 3 | 0 | 696 / 279 | 331 / 21 | +0 |
| bypass | 31 / 0 | 13 / 8 / 8 | 794 | 5 | 0 | 766 / 313 | 363 / 21 | +0 |
| winding | 18 / 13 | 8 / 6 / 6 | 752 | 3 | 0 | 738 / 312 | 333 / 0 | +0 |
| winding-hint | 18 / 13 | 8 / 6 / 6 | 752 | 3 | 0 | 738 / 312 | 333 / 0 | +0 |
| winding-fallback | 0 / 31 | 0 / 0 / 0 | 0 | 0 | 0 | 0 / 0 | 0 / 0 | +0 |

A selected chart contributes only when the writer credits it with at least one visible cell. For an unresolved nonempty pack the scorer charges its full size as extras. Resolving it removes that charge before counting any newly registered extras. Perfect choice uses reference scores to choose one of the eight complete packs for each image. Each objective maximizes its own pooled strict F1.
