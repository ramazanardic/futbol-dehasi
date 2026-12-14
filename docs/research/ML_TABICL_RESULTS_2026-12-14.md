# TabICLv2 bounded pilot result

[Run 49309679417](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49309679417), artifact 16762878747. All CI passed. Same 3,000 training and 512 test fixtures per calendar year.

| Year | Logistic | CatBoost | TabICLv2 |
|---|---:|---:|---:|
| 2024 | .541811 | .537833 | .537818 |
| 2025 | .531166 | .530613 | .528313 |
| 2026 | .544590 | .542408 | .541323 |

2026 TabICL vs logistic weekly CI [-.007914,.001181], crosses zero. No direct paired CI vs CatBoost. CPU inference 23.775 s for 512 fixtures vs .001 s rounded for CatBoost; tiny point-estimate gain does not establish production value. Retain research only.

Next: bounded actual footBayes MCMC bivariate Poisson vs static team Poisson GLM, E0 fixed July 1 cutoff, same half split for all 318 goal-derived options. Official documentation https://leoegidi.github.io/footBayes/articles/predictions.html and https://rdrr.io/cran/footBayes/man/stan_foot.html. No claim of native half modeling, no production dependency changes. TabPFN gated on licensed checkpoint and user-authorized download; no license acceptance assumed.
