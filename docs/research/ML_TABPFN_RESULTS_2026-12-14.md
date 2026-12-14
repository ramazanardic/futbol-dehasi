# TabPFN v2 matched small-context pilot

[Run 49313759749](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49313759749) successful after isolating sklearn 1.8.x. Same 1000 historical training rows, 256 test rows and nine score-result classes each year.

| Year | Logistic | CatBoost | TabICL | TabPFN |
|---|---:|---:|---:|---:|
| 2024 | .560755 | .543362 | .540966 | .542199 |
| 2025 | .541245 | .533806 | .531497 | .530981 |
| 2026 | .609673 | .547636 | .543104 | .543498 |

TabPFN outperforms CatBoost in these small contexts, TabICL has lower loss in two of three years. No significant gain established; 2026 CPU prediction 6.831 s vs TabICL 2.989 s and CatBoost .001 s rounded. Not comparable to prior larger context experiments. No promotion.

Next experiment: past-only convex ensemble weights for all 318 score-derived options on price-matched 2024/25, 2025/26 and 2026/27 historical seasons. A single shared nonnegative normalized weight vector is used for coherent probability projections. Fit on earlier season predictions only; equal-weight and individual reference controls. No future selection, no production change.
