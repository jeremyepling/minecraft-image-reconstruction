# Paired source and decoded results

The comparator column controls the paired changes in the final three columns. All views use the documented whole-build translation. Only the offset diagnostic and per-frame chooser use reference labels to make a decision.

## 23 distinct layouts

Source masks cover 4,830 of 4,859 native full-block wall faces. Seed and expanded counts were recovered on 23/23 views (1,124 and 2,207 faces).

| Method | Compared with | Native grid / oriented | Joins / charts selected | Native selected / exact IDs | Strict correct / missed / extras | Placement strict / facade | XYZ + ID strict / facade | Correct gained / lost | Extras added / removed | Unregistered extras Δ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ordinary | baseline | 2,207 / 2,207 | 48 / 45 | 1,094 / 601 | 1,491 / 3,905 / 1,156 | 37.08% / 38.33% | 14.55% / 15.18% | +0/−0 | +0/−0 | 0 |
| Ordinary • 5 px unrestricted | ordinary | 2,207 / 2,207 | 58 / 49 | 1,141 / 623 | 1,542 / 3,854 / 1,182 | 37.98% / 39.26% | 14.85% / 15.49% | +105/−54 | +42/−16 | 0 |
| Ordinary • two edges | ordinary | 2,207 / 2,207 | 51 / 45 | 1,094 / 601 | 1,491 / 3,905 / 1,156 | 37.08% / 38.33% | 14.55% / 15.18% | +0/−0 | +0/−0 | 0 |
| Ordinary • photo or two edges | ordinary | 2,207 / 2,207 | 53 / 46 | 1,121 / 618 | 1,518 / 3,878 / 1,156 | 37.62% / 38.89% | 14.92% / 15.57% | +27/−0 | +0/−0 | 0 |
| Ordinary • additional source depth test | ordinary | 2,207 / 2,207 | 53 / 46 | 1,121 / 618 | 1,518 / 3,878 / 1,156 | 37.62% / 38.89% | 14.92% / 15.57% | +27/−0 | +0/−0 | 0 |
| Ordinary • require opposing interiors | ordinary | 2,207 / 2,207 | 53 / 46 | 1,121 / 618 | 1,518 / 3,878 / 1,156 | 37.62% / 38.89% | 14.92% / 15.57% | +27/−0 | +0/−0 | 0 |
| Ordinary • veto contradictory interiors | ordinary | 2,207 / 2,207 | 53 / 46 | 1,121 / 618 | 1,518 / 3,878 / 1,156 | 37.62% / 38.89% | 14.92% / 15.57% | +27/−0 | +0/−0 | 0 |
| Folded grid | ordinary | 2,534 / 2,534 | 64 / 50 | 1,334 / 897 | 1,642 / 3,754 / 1,248 | 39.63% / 40.98% | 19.45% / 20.27% | +242/−91 | +173/−89 | 8 |
| Folded • endpoint rollback | folded | 2,534 / 2,534 | 64 / 50 | 1,334 / 873 | 1,649 / 3,747 / 1,252 | 39.75% / 41.10% | 18.99% / 19.79% | +12/−5 | +4/−0 | 0 |
| Folded • transported seam | folded | 2,534 / 2,534 | 64 / 50 | 1,334 / 897 | 1,642 / 3,754 / 1,248 | 39.63% / 40.98% | 19.45% / 20.27% | +0/−0 | +0/−0 | 0 |
| Appearance grid | ordinary | 2,368 / 2,368 | 62 / 50 | 1,176 / 870 | 1,547 / 3,849 / 1,056 | 38.68% / 40.03% | 19.95% / 20.82% | +264/−208 | +90/−198 | 8 |
| Appearance • endpoint rollback | appearance | 2,368 / 2,368 | 60 / 49 | 1,176 / 846 | 1,542 / 3,854 / 1,060 | 38.56% / 39.91% | 19.38% / 20.23% | +12/−17 | +4/−0 | 0 |
| Appearance • transported seam | appearance | 2,368 / 2,368 | 62 / 50 | 1,176 / 870 | 1,547 / 3,849 / 1,056 | 38.68% / 40.03% | 19.95% / 20.82% | +0/−0 | +0/−0 | 0 |
| Appearance • photo or two edges | appearance | 2,368 / 2,368 | 68 / 52 | 1,202 / 895 | 1,560 / 3,836 / 1,055 | 38.95% / 40.31% | 20.30% / 21.18% | +16/−3 | +6/−13 | 6 |
| Appearance • photo and seam transport | appearance | 2,368 / 2,368 | 68 / 52 | 1,202 / 895 | 1,560 / 3,836 / 1,055 | 38.95% / 40.31% | 20.30% / 21.18% | +16/−3 | +6/−13 | 6 |
| Appearance • require opposing interiors | appearance | 2,368 / 2,368 | 68 / 52 | 1,202 / 895 | 1,560 / 3,836 / 1,055 | 38.95% / 40.31% | 20.30% / 21.18% | +16/−3 | +6/−13 | 6 |
| Appearance • veto contradictory interiors | appearance | 2,368 / 2,368 | 68 / 52 | 1,202 / 895 | 1,560 / 3,836 / 1,055 | 38.95% / 40.31% | 20.30% / 21.18% | +16/−3 | +6/−13 | 6 |
| Appearance • opposing interiors and seam transport | appearance | 2,368 / 2,368 | 68 / 52 | 1,202 / 895 | 1,560 / 3,836 / 1,055 | 38.95% / 40.31% | 20.30% / 21.18% | +16/−3 | +6/−13 | 6 |
| Appearance • contradiction veto and seam transport | appearance | 2,368 / 2,368 | 68 / 52 | 1,202 / 895 | 1,560 / 3,836 / 1,055 | 38.95% / 40.31% | 20.30% / 21.18% | +16/−3 | +6/−13 | 6 |
| Reference • selected strict edge offsets | ordinary | 2,207 / 2,207 | 48 / 45 | 1,094 / 601 | 1,491 / 3,905 / 1,157 | 37.07% / 38.32% | 14.52% / 15.15% | +0/−0 | +4/−3 | 0 |
| Reference • selected photo edge offsets | photo | 2,207 / 2,207 | 53 / 46 | 1,121 / 618 | 1,518 / 3,878 / 1,157 | 37.62% / 38.89% | 14.89% / 15.54% | +0/−0 | +4/−3 | 0 |
| Reference • admitted photo edge offsets only | photo | 2,207 / 2,207 | 53 / 46 | 1,121 / 618 | 1,518 / 3,878 / 1,156 | 37.62% / 38.89% | 14.92% / 15.57% | +0/−0 | +0/−0 | 0 |

## 69 additional captures of those layouts

Source masks cover 14,421 of 14,575 native full-block wall faces. Seed and expanded counts were recovered on 69/69 views (3,982 and 7,534 faces).

| Method | Compared with | Native grid / oriented | Joins / charts selected | Native selected / exact IDs | Strict correct / missed / extras | Placement strict / facade | XYZ + ID strict / facade | Correct gained / lost | Extras added / removed | Unregistered extras Δ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ordinary | baseline | 7,534 / 7,529 | 131 / 137 | 4,002 / 2,209 | 5,093 / 11,999 / 3,081 | 40.32% / 43.26% | 15.06% / 16.46% | +0/−0 | +0/−0 | 0 |
| Ordinary • 5 px unrestricted | ordinary | 7,534 / 7,529 | 165 / 152 | 4,290 / 2,360 | 5,427 / 11,665 / 3,119 | 42.34% / 45.44% | 15.93% / 17.41% | +546/−212 | +57/−25 | 6 |
| Ordinary • two edges | ordinary | 7,534 / 7,529 | 153 / 146 | 4,243 / 2,336 | 5,373 / 11,719 / 3,116 | 42.01% / 45.09% | 15.79% / 17.26% | +428/−148 | +53/−24 | 6 |
| Ordinary • photo or two edges | ordinary | 7,534 / 7,529 | 157 / 148 | 4,249 / 2,339 | 5,382 / 11,710 / 3,116 | 42.06% / 45.15% | 15.82% / 17.29% | +495/−206 | +54/−25 | 6 |
| Ordinary • additional source depth test | ordinary | 7,534 / 7,529 | 157 / 148 | 4,249 / 2,339 | 5,382 / 11,710 / 3,116 | 42.06% / 45.15% | 15.82% / 17.29% | +495/−206 | +54/−25 | 6 |
| Ordinary • require opposing interiors | ordinary | 7,534 / 7,529 | 156 / 147 | 4,239 / 2,344 | 5,358 / 11,734 / 3,110 | 41.92% / 45.00% | 15.84% / 17.31% | +428/−163 | +48/−25 | 6 |
| Ordinary • veto contradictory interiors | ordinary | 7,534 / 7,529 | 157 / 148 | 4,249 / 2,339 | 5,382 / 11,710 / 3,116 | 42.06% / 45.15% | 15.82% / 17.29% | +495/−206 | +54/−25 | 6 |
| Folded grid | ordinary | 7,937 / 7,932 | 156 / 148 | 4,369 / 3,204 | 5,286 / 11,806 / 2,933 | 41.77% / 44.97% | 21.45% / 23.43% | +915/−722 | +281/−448 | 19 |
| Folded • endpoint rollback | folded | 7,903 / 7,898 | 165 / 156 | 4,514 / 3,073 | 5,534 / 11,558 / 3,124 | 42.98% / 46.25% | 20.10% / 21.91% | +277/−29 | +234/−43 | 0 |
| Folded • transported seam | folded | 7,937 / 7,932 | 160 / 153 | 4,535 / 3,345 | 5,505 / 11,587 / 2,980 | 43.05% / 46.35% | 22.36% / 24.41% | +221/−2 | +51/−4 | 0 |
| Appearance grid | ordinary | 7,541 / 7,536 | 152 / 144 | 4,078 / 3,175 | 5,100 / 11,992 / 2,392 | 41.49% / 44.91% | 24.45% / 26.90% | +1137/−1130 | +102/−798 | 7 |
| Appearance • endpoint rollback | appearance | 7,523 / 7,518 | 163 / 154 | 4,244 / 3,039 | 5,369 / 11,723 / 2,583 | 42.88% / 46.37% | 22.95% / 25.20% | +361/−92 | +234/−43 | 0 |
| Appearance • transported seam | appearance | 7,541 / 7,536 | 156 / 149 | 4,234 / 3,316 | 5,309 / 11,783 / 2,439 | 42.75% / 46.26% | 25.36% / 27.88% | +211/−2 | +51/−4 | 0 |
| Appearance • photo or two edges | appearance | 7,541 / 7,536 | 173 / 152 | 4,333 / 3,380 | 5,401 / 11,691 / 2,442 | 43.32% / 46.88% | 25.80% / 28.36% | +424/−123 | +71/−21 | 0 |
| Appearance • photo and seam transport | appearance | 7,541 / 7,536 | 173 / 152 | 4,333 / 3,380 | 5,401 / 11,691 / 2,442 | 43.32% / 46.88% | 25.80% / 28.36% | +424/−123 | +71/−21 | 0 |
| Appearance • require opposing interiors | appearance | 7,541 / 7,536 | 171 / 150 | 4,244 / 3,294 | 5,322 / 11,770 / 2,439 | 42.83% / 46.35% | 25.18% / 27.68% | +345/−123 | +52/−5 | 0 |
| Appearance • veto contradictory interiors | appearance | 7,541 / 7,536 | 173 / 152 | 4,333 / 3,380 | 5,401 / 11,691 / 2,442 | 43.32% / 46.88% | 25.80% / 28.36% | +424/−123 | +71/−21 | 0 |
| Appearance • opposing interiors and seam transport | appearance | 7,541 / 7,536 | 171 / 150 | 4,244 / 3,294 | 5,322 / 11,770 / 2,439 | 42.83% / 46.35% | 25.18% / 27.68% | +345/−123 | +52/−5 | 0 |
| Appearance • contradiction veto and seam transport | appearance | 7,541 / 7,536 | 173 / 152 | 4,333 / 3,380 | 5,401 / 11,691 / 2,442 | 43.32% / 46.88% | 25.80% / 28.36% | +424/−123 | +71/−21 | 0 |
| Reference • selected strict edge offsets | ordinary | 7,534 / 7,529 | 130 / 137 | 4,003 / 2,209 | 5,098 / 11,994 / 3,080 | 40.35% / 43.30% | 15.05% / 16.46% | +10/−5 | +20/−21 | 0 |
| Reference • selected photo edge offsets | photo | 7,534 / 7,529 | 156 / 148 | 4,254 / 2,340 | 5,379 / 11,713 / 3,127 | 42.03% / 45.11% | 15.76% / 17.22% | +41/−44 | +33/−22 | 0 |
| Reference • admitted photo edge offsets only | photo | 7,534 / 7,529 | 157 / 148 | 4,253 / 2,340 | 5,374 / 11,718 / 3,128 | 41.99% / 45.07% | 15.76% / 17.23% | +31/−39 | +13/−1 | 0 |

## Front 100 noon

Source masks cover 128,146 of 135,897 native full-block wall faces. Seed and expanded counts were recovered on 100/100 views (1,836 and 16,302 faces).

| Method | Compared with | Native grid / oriented | Joins / charts selected | Native selected / exact IDs | Strict correct / missed / extras | Placement strict / facade | XYZ + ID strict / facade | Correct gained / lost | Extras added / removed | Unregistered extras Δ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ordinary | baseline | 16,302 / 15,474 | 52 / 114 | 8,633 / 3,341 | 25,960 / 115,612 / 52,734 | 23.57% / 24.66% | 4.67% / 4.89% | +0/−0 | +0/−0 | 0 |
| Ordinary • 5 px unrestricted | ordinary | 16,302 / 15,474 | 54 / 115 | 8,657 / 3,362 | 25,960 / 115,612 / 52,769 | 23.57% / 24.66% | 4.67% / 4.89% | +0/−0 | +35/−0 | 0 |
| Ordinary • two edges | ordinary | 16,302 / 15,474 | 52 / 114 | 8,633 / 3,341 | 25,960 / 115,612 / 52,734 | 23.57% / 24.66% | 4.67% / 4.89% | +0/−0 | +0/−0 | 0 |
| Ordinary • photo or two edges | ordinary | 16,302 / 15,474 | 53 / 114 | 8,633 / 3,341 | 25,960 / 115,612 / 52,734 | 23.57% / 24.66% | 4.67% / 4.89% | +0/−0 | +0/−0 | 0 |
| Ordinary • additional source depth test | ordinary | 16,302 / 15,474 | 53 / 114 | 8,633 / 3,341 | 25,960 / 115,612 / 52,734 | 23.57% / 24.66% | 4.67% / 4.89% | +0/−0 | +0/−0 | 0 |
| Ordinary • require opposing interiors | ordinary | 16,302 / 15,474 | 53 / 114 | 8,633 / 3,341 | 25,960 / 115,612 / 52,734 | 23.57% / 24.66% | 4.67% / 4.89% | +0/−0 | +0/−0 | 0 |
| Ordinary • veto contradictory interiors | ordinary | 16,302 / 15,474 | 53 / 114 | 8,633 / 3,341 | 25,960 / 115,612 / 52,734 | 23.57% / 24.66% | 4.67% / 4.89% | +0/−0 | +0/−0 | 0 |
| Folded grid | ordinary | 32,194 / 31,354 | 73 / 134 | 21,723 / 15,988 | 29,099 / 112,473 / 28,564 | 29.21% / 30.73% | 15.99% / 16.83% | +7490/−4351 | +3492/−27615 | -47 |
| Folded • endpoint rollback | folded | 32,037 / 31,197 | 74 / 135 | 21,279 / 15,584 | 29,019 / 112,553 / 28,937 | 29.09% / 30.60% | 15.60% / 16.42% | +26/−106 | +417/−44 | 0 |
| Folded • transported seam | folded | 32,194 / 31,354 | 73 / 134 | 21,723 / 15,988 | 29,099 / 112,473 / 28,564 | 29.21% / 30.73% | 15.99% / 16.83% | +0/−0 | +0/−0 | 0 |
| Appearance grid | ordinary | 48,612 / 47,773 | 72 / 138 | 35,958 / 31,442 | 37,798 / 103,774 / 15,660 | 38.76% / 40.84% | 32.17% / 33.90% | +17187/−5349 | +931/−37958 | -47 |
| Appearance • endpoint rollback | appearance | 48,468 / 47,629 | 73 / 139 | 35,552 / 31,038 | 37,720 / 103,852 / 16,129 | 38.60% / 40.67% | 31.73% / 33.44% | +28/−106 | +471/−2 | 0 |
| Appearance • transported seam | appearance | 48,612 / 47,773 | 72 / 138 | 35,958 / 31,442 | 37,798 / 103,774 / 15,660 | 38.76% / 40.84% | 32.17% / 33.90% | +0/−0 | +0/−0 | 0 |
| Appearance • photo or two edges | appearance | 48,612 / 47,773 | 74 / 139 | 35,961 / 31,445 | 37,801 / 103,771 / 15,660 | 38.76% / 40.84% | 32.17% / 33.90% | +3/−0 | +0/−0 | 0 |
| Appearance • photo and seam transport | appearance | 48,612 / 47,773 | 74 / 139 | 35,961 / 31,445 | 37,801 / 103,771 / 15,660 | 38.76% / 40.84% | 32.17% / 33.90% | +3/−0 | +0/−0 | 0 |
| Appearance • require opposing interiors | appearance | 48,612 / 47,773 | 74 / 139 | 35,961 / 31,445 | 37,801 / 103,771 / 15,660 | 38.76% / 40.84% | 32.17% / 33.90% | +3/−0 | +0/−0 | 0 |
| Appearance • veto contradictory interiors | appearance | 48,612 / 47,773 | 74 / 139 | 35,961 / 31,445 | 37,801 / 103,771 / 15,660 | 38.76% / 40.84% | 32.17% / 33.90% | +3/−0 | +0/−0 | 0 |
| Appearance • opposing interiors and seam transport | appearance | 48,612 / 47,773 | 74 / 139 | 35,961 / 31,445 | 37,801 / 103,771 / 15,660 | 38.76% / 40.84% | 32.17% / 33.90% | +3/−0 | +0/−0 | 0 |
| Appearance • contradiction veto and seam transport | appearance | 48,612 / 47,773 | 74 / 139 | 35,961 / 31,445 | 37,801 / 103,771 / 15,660 | 38.76% / 40.84% | 32.17% / 33.90% | +3/−0 | +0/−0 | 0 |
| Reference • selected strict edge offsets | ordinary | 16,302 / 15,474 | 52 / 114 | 8,633 / 3,341 | 25,960 / 115,612 / 52,734 | 23.57% / 24.66% | 4.67% / 4.89% | +0/−0 | +0/−0 | 0 |
| Reference • selected photo edge offsets | photo | 16,302 / 15,474 | 53 / 114 | 8,633 / 3,341 | 25,960 / 115,612 / 52,734 | 23.57% / 24.66% | 4.67% / 4.89% | +0/−0 | +0/−0 | 0 |
| Reference • admitted photo edge offsets only | photo | 16,302 / 15,474 | 53 / 114 | 8,633 / 3,341 | 25,960 / 115,612 / 52,734 | 23.57% / 24.66% | 4.67% / 4.89% | +0/−0 | +0/−0 | 0 |

## Front 100 morning

Source masks cover 129,237 of 135,897 native full-block wall faces. Seed and expanded counts were recovered on 100/100 views (2,595 and 19,119 faces).

| Method | Compared with | Native grid / oriented | Joins / charts selected | Native selected / exact IDs | Strict correct / missed / extras | Placement strict / facade | XYZ + ID strict / facade | Correct gained / lost | Extras added / removed | Unregistered extras Δ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ordinary | baseline | 19,119 / 18,806 | 131 / 132 | 13,925 / 4,692 | 27,941 / 113,631 / 69,680 | 23.36% / 24.35% | 4.54% / 4.74% | +0/−0 | +0/−0 | 0 |
| Ordinary • 5 px unrestricted | ordinary | 19,119 / 18,806 | 137 / 133 | 13,951 / 4,717 | 27,941 / 113,631 / 69,706 | 23.36% / 24.35% | 4.54% / 4.74% | +0/−0 | +26/−0 | 0 |
| Ordinary • two edges | ordinary | 19,119 / 18,806 | 132 / 132 | 13,925 / 4,692 | 27,941 / 113,631 / 69,680 | 23.36% / 24.35% | 4.54% / 4.74% | +0/−0 | +0/−0 | 0 |
| Ordinary • photo or two edges | ordinary | 19,119 / 18,806 | 136 / 133 | 13,951 / 4,717 | 27,941 / 113,631 / 69,706 | 23.36% / 24.35% | 4.54% / 4.74% | +0/−0 | +26/−0 | 0 |
| Ordinary • additional source depth test | ordinary | 19,119 / 18,806 | 135 / 133 | 13,951 / 4,717 | 27,941 / 113,631 / 69,706 | 23.36% / 24.35% | 4.54% / 4.74% | +0/−0 | +26/−0 | 0 |
| Ordinary • require opposing interiors | ordinary | 19,119 / 18,806 | 136 / 133 | 13,951 / 4,717 | 27,941 / 113,631 / 69,706 | 23.36% / 24.35% | 4.54% / 4.74% | +0/−0 | +26/−0 | 0 |
| Ordinary • veto contradictory interiors | ordinary | 19,119 / 18,806 | 136 / 133 | 13,951 / 4,717 | 27,941 / 113,631 / 69,706 | 23.36% / 24.35% | 4.54% / 4.74% | +0/−0 | +26/−0 | 0 |
| Folded grid | ordinary | 29,515 / 29,170 | 151 / 149 | 21,369 / 10,764 | 27,891 / 113,681 / 38,150 | 26.87% / 28.20% | 10.24% / 10.76% | +5330/−5380 | +5311/−36841 | 0 |
| Folded • endpoint rollback | folded | 29,515 / 29,170 | 151 / 149 | 21,369 / 10,764 | 27,891 / 113,681 / 38,150 | 26.87% / 28.20% | 10.24% / 10.76% | +0/−0 | +0/−0 | 0 |
| Folded • transported seam | folded | 29,515 / 29,170 | 151 / 149 | 21,369 / 10,764 | 27,891 / 113,681 / 38,150 | 26.87% / 28.20% | 10.24% / 10.76% | +0/−0 | +0/−0 | 0 |
| Appearance grid | ordinary | 41,218 / 40,891 | 151 / 151 | 31,246 / 18,321 | 34,614 / 106,958 / 27,845 | 33.93% / 35.66% | 17.79% / 18.70% | +13949/−7276 | +3817/−45652 | 0 |
| Appearance • endpoint rollback | appearance | 41,218 / 40,891 | 151 / 151 | 31,246 / 18,321 | 34,614 / 106,958 / 27,845 | 33.93% / 35.66% | 17.79% / 18.70% | +0/−0 | +0/−0 | 0 |
| Appearance • transported seam | appearance | 41,218 / 40,891 | 151 / 151 | 31,246 / 18,321 | 34,614 / 106,958 / 27,845 | 33.93% / 35.66% | 17.79% / 18.70% | +0/−0 | +0/−0 | 0 |
| Appearance • photo or two edges | appearance | 41,218 / 40,891 | 153 / 151 | 31,246 / 18,321 | 34,614 / 106,958 / 27,845 | 33.93% / 35.66% | 17.79% / 18.70% | +0/−0 | +0/−0 | 0 |
| Appearance • photo and seam transport | appearance | 41,218 / 40,891 | 153 / 151 | 31,246 / 18,321 | 34,614 / 106,958 / 27,845 | 33.93% / 35.66% | 17.79% / 18.70% | +0/−0 | +0/−0 | 0 |
| Appearance • require opposing interiors | appearance | 41,218 / 40,891 | 153 / 151 | 31,246 / 18,321 | 34,614 / 106,958 / 27,845 | 33.93% / 35.66% | 17.79% / 18.70% | +0/−0 | +0/−0 | 0 |
| Appearance • veto contradictory interiors | appearance | 41,218 / 40,891 | 153 / 151 | 31,246 / 18,321 | 34,614 / 106,958 / 27,845 | 33.93% / 35.66% | 17.79% / 18.70% | +0/−0 | +0/−0 | 0 |
| Appearance • opposing interiors and seam transport | appearance | 41,218 / 40,891 | 153 / 151 | 31,246 / 18,321 | 34,614 / 106,958 / 27,845 | 33.93% / 35.66% | 17.79% / 18.70% | +0/−0 | +0/−0 | 0 |
| Appearance • contradiction veto and seam transport | appearance | 41,218 / 40,891 | 153 / 151 | 31,246 / 18,321 | 34,614 / 106,958 / 27,845 | 33.93% / 35.66% | 17.79% / 18.70% | +0/−0 | +0/−0 | 0 |
| Reference • selected strict edge offsets | ordinary | 19,119 / 18,806 | 131 / 132 | 13,925 / 4,692 | 27,941 / 113,631 / 69,680 | 23.36% / 24.35% | 4.54% / 4.74% | +0/−0 | +0/−0 | 0 |
| Reference • selected photo edge offsets | photo | 19,119 / 18,806 | 136 / 133 | 13,951 / 4,717 | 27,941 / 113,631 / 69,706 | 23.36% / 24.35% | 4.54% / 4.74% | +0/−0 | +0/−0 | 0 |
| Reference • admitted photo edge offsets only | photo | 19,119 / 18,806 | 136 / 133 | 13,951 / 4,717 | 27,941 / 113,631 / 69,706 | 23.36% / 24.35% | 4.54% / 4.74% | +0/−0 | +0/−0 | 0 |

## Front 100 afternoon

Source masks cover 128,345 of 135,897 native full-block wall faces. Seed and expanded counts were recovered on 100/100 views (2,157 and 17,827 faces).

| Method | Compared with | Native grid / oriented | Joins / charts selected | Native selected / exact IDs | Strict correct / missed / extras | Placement strict / facade | XYZ + ID strict / facade | Correct gained / lost | Extras added / removed | Unregistered extras Δ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Ordinary | baseline | 17,827 / 17,038 | 179 / 126 | 11,928 / 4,037 | 29,200 / 112,372 / 64,942 | 24.78% / 25.84% | 4.82% / 5.03% | +0/−0 | +0/−0 | 0 |
| Ordinary • 5 px unrestricted | ordinary | 17,827 / 17,038 | 180 / 126 | 11,928 / 4,037 | 29,200 / 112,372 / 64,942 | 24.78% / 25.84% | 4.82% / 5.03% | +0/−0 | +0/−0 | 0 |
| Ordinary • two edges | ordinary | 17,827 / 17,038 | 179 / 126 | 11,928 / 4,037 | 29,200 / 112,372 / 64,942 | 24.78% / 25.84% | 4.82% / 5.03% | +0/−0 | +0/−0 | 0 |
| Ordinary • photo or two edges | ordinary | 17,827 / 17,038 | 180 / 126 | 11,928 / 4,037 | 29,200 / 112,372 / 64,942 | 24.78% / 25.84% | 4.82% / 5.03% | +0/−0 | +0/−0 | 0 |
| Ordinary • additional source depth test | ordinary | 17,827 / 17,038 | 180 / 126 | 11,928 / 4,037 | 29,200 / 112,372 / 64,942 | 24.78% / 25.84% | 4.82% / 5.03% | +0/−0 | +0/−0 | 0 |
| Ordinary • require opposing interiors | ordinary | 17,827 / 17,038 | 180 / 126 | 11,928 / 4,037 | 29,200 / 112,372 / 64,942 | 24.78% / 25.84% | 4.82% / 5.03% | +0/−0 | +0/−0 | 0 |
| Ordinary • veto contradictory interiors | ordinary | 17,827 / 17,038 | 180 / 126 | 11,928 / 4,037 | 29,200 / 112,372 / 64,942 | 24.78% / 25.84% | 4.82% / 5.03% | +0/−0 | +0/−0 | 0 |
| Folded grid | ordinary | 34,326 / 33,537 | 199 / 147 | 24,510 / 14,514 | 31,546 / 110,026 / 34,914 | 30.33% / 31.83% | 13.82% / 14.52% | +6761/−4415 | +3366/−33394 | 0 |
| Folded • endpoint rollback | folded | 34,326 / 33,537 | 199 / 147 | 24,510 / 14,514 | 31,546 / 110,026 / 34,914 | 30.33% / 31.83% | 13.82% / 14.52% | +0/−0 | +0/−0 | 0 |
| Folded • transported seam | folded | 34,326 / 33,537 | 199 / 147 | 24,510 / 14,514 | 31,546 / 110,026 / 34,914 | 30.33% / 31.83% | 13.82% / 14.52% | +0/−0 | +0/−0 | 0 |
| Appearance grid | ordinary | 45,856 / 45,067 | 199 / 149 | 33,276 / 24,023 | 35,719 / 105,853 / 21,375 | 35.96% / 37.85% | 23.66% / 24.91% | +13742/−7223 | +1215/−44782 | 0 |
| Appearance • endpoint rollback | appearance | 45,856 / 45,067 | 199 / 149 | 33,276 / 24,023 | 35,719 / 105,853 / 21,375 | 35.96% / 37.85% | 23.66% / 24.91% | +0/−0 | +0/−0 | 0 |
| Appearance • transported seam | appearance | 45,856 / 45,067 | 199 / 149 | 33,276 / 24,023 | 35,719 / 105,853 / 21,375 | 35.96% / 37.85% | 23.66% / 24.91% | +0/−0 | +0/−0 | 0 |
| Appearance • photo or two edges | appearance | 45,856 / 45,067 | 203 / 151 | 33,353 / 24,062 | 35,727 / 105,845 / 21,551 | 35.93% / 37.82% | 23.64% / 24.89% | +8/−0 | +176/−0 | 0 |
| Appearance • photo and seam transport | appearance | 45,856 / 45,067 | 203 / 151 | 33,353 / 24,062 | 35,727 / 105,845 / 21,551 | 35.93% / 37.82% | 23.64% / 24.89% | +8/−0 | +176/−0 | 0 |
| Appearance • require opposing interiors | appearance | 45,856 / 45,067 | 202 / 150 | 33,285 / 24,027 | 35,727 / 105,845 / 21,376 | 35.97% / 37.86% | 23.66% / 24.91% | +8/−0 | +1/−0 | 0 |
| Appearance • veto contradictory interiors | appearance | 45,856 / 45,067 | 203 / 151 | 33,353 / 24,062 | 35,727 / 105,845 / 21,551 | 35.93% / 37.82% | 23.64% / 24.89% | +8/−0 | +176/−0 | 0 |
| Appearance • opposing interiors and seam transport | appearance | 45,856 / 45,067 | 202 / 150 | 33,285 / 24,027 | 35,727 / 105,845 / 21,376 | 35.97% / 37.86% | 23.66% / 24.91% | +8/−0 | +1/−0 | 0 |
| Appearance • contradiction veto and seam transport | appearance | 45,856 / 45,067 | 203 / 151 | 33,353 / 24,062 | 35,727 / 105,845 / 21,551 | 35.93% / 37.82% | 23.64% / 24.89% | +8/−0 | +176/−0 | 0 |
| Reference • selected strict edge offsets | ordinary | 17,827 / 17,038 | 179 / 126 | 11,928 / 4,037 | 29,200 / 112,372 / 64,942 | 24.78% / 25.84% | 4.82% / 5.03% | +0/−0 | +0/−0 | 0 |
| Reference • selected photo edge offsets | photo | 17,827 / 17,038 | 180 / 126 | 11,928 / 4,037 | 29,200 / 112,372 / 64,942 | 24.78% / 25.84% | 4.82% / 5.03% | +0/−0 | +0/−0 | 0 |
| Reference • admitted photo edge offsets only | photo | 17,827 / 17,038 | 180 / 126 | 11,928 / 4,037 | 29,200 / 112,372 / 64,942 | 24.78% / 25.84% | 4.82% / 5.03% | +0/−0 | +0/−0 | 0 |
