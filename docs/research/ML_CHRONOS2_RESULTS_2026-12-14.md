# Chronos-2 bounded match-history pilot

[Run 49312252528](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49312252528), CI 49312272464, both successful. Family-balanced log loss on 256 matched historical fixtures per calendar year; 318 score-derived options.

| Year | Mean 25 | Mean 5 | EWMA 25 | Chronos-2 |
|---|---:|---:|---:|---:|
| 2024 | .537545 | .556367 | .540042 | .548035 |
| 2025 | .538735 | .563779 | .542102 | .552036 |
| 2026 | .541953 | .547675 | .540676 | .545585 |

Chronos-2 has no point-estimate advantage over mean25 or EWMA in these three samples. No promotion. This experiment uses match-indexed histories and a shared independent Poisson projection, not native joint forecasts or a prospective blind test.

TabPFN run 49311582423 failed on a private sklearn import after resolving sklearn 1.10.0. Isolate and try sklearn 1.8.x, with explicit import smoke check before running model. Not yet verified. footBayes run 49310807757 failed because footBayes was not installed; fs configuration reported missing libuv. Also install cmdstanr and CmdStan before source installation of footBayes per official guide https://leoegidi.github.io/footBayes/articles/get-started.html. Add explicit namespace checks. No production lock changes.
