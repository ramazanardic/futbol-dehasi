# XGBoostLSS Poisson result, 2026-12-14

[Completed experiment](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49304839097), commit 4bcf20f8e1f2e27cf480c5fe2ed06453f91062c5. Family-balanced log loss:

| Calendar year | GLM | Native XGBoost | XGBoostLSS |
|---|---:|---:|---:|
| 2024 | .5363468 | .5367541 | .5364030 |
| 2025 | .5337582 | .5339287 | .5335670 |
| 2026 | .5372084 | .5371219 | .5366716 |

2026 exact four-count log loss: GLM 4.339661, native XGB 4.341261, LSS 4.339138. LSS improves family-balanced loss by roughly 0.10% relative to GLM, not demonstrated significant. Fit times 0.107, 1.003 and 2.169 seconds in same run. LSS requires NumPy <2.4 (production lock 2.5.5), isolated resolver environment succeeded after failed original install. No production change. Poisson-only pilot cannot settle multi-parameter distribution quality. No promotion; retain inexpensive GLM as mandatory reference and test against existing market/half components on season-matched rows.
