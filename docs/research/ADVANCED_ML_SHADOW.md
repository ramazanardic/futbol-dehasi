# Advanced ML shadow pilot — 14 December 2026

Status: research only; not a live predictor. No archive modifications, new data sources, odds inputs, bet rules, or production configuration changes.

## Phase 1 (implemented)

CatBoost vs LightGBM vs standardized logistic regression, with league historical frequency and the existing archive form rates + Dixon-Coles grid without Elo as controls. The latter is only a partial reproduction of the First Engine; it is not a claim of full live parity. All candidates share the identical match sample and numeric features. Complete valid half-time and full-time scores only, explicitly listed men's domestic leagues, 2020-01-01 to 2026-12-13. Other archive sources and leagues are not yet included; exclusions and missing halves reduce coverage.

Features: league-scoped rolling goals scored/conceded, first/second half scoring, recent 6+ goals and half BTTS frequencies, rest, sample counts and existing form rates. Whole calendar day is frozen before results update; no contemporaneous score or odds columns enter features. Outcomes: 1X2, 6+, FT BTTS, first-half BTTS, second-half BTTS, BTTS in both halves. Direct independent classifiers are not a coherent joint distribution and must not be used to multiply correlated events.

Expanding calendar-year splits: fit on 2020–2023 then test 2024; fit before 2025 then test 2025; fit before 2026 then test 2026 through 13 December. Within each test year past-day observed results can update features, not model weights. Parameters fixed before first run, no test-set tuning. Report class counts, observed rates via counts, mean predicted probabilities, log loss, summed multiclass/binary Brier (binary is twice scalar Brier), paired weekly bootstrap delta against LightGBM (exploratory 95%, not multiplicity-adjusted). Input hash and package versions recorded. Historical periods are already researched, so this is **not** a pristine blind test.

Run:
```sh
pip install -c requirements-lock.txt -e . pytest catboost
pytest -q tests/test_advanced_ml_shadow.py
PYTHONPATH=src python scripts/advanced_ml_shadow.py --output /tmp/advanced_ml.json
```

## Next experiments (not implemented)

* NGBoost Poisson total-goal distribution vs count baseline; use exact discrete tail CDF for 6+. No assumption that marginal goal distributions determine joint score or half events.
* XGBoostLSS Poisson/negative-binomial distribution; verify parameterization with upstream test cases and compare full count log score and rare-event calibration.
* Separate odds-aware comparison with genuinely time-stamped matching inputs; full First Engine and existing Half Engine parity on matching fixtures. Evaluate per league and missingness.
* Only candidates that survive the historical screen may enter frozen pre-match forward measurement, pre-registered family-wise inference and an untouched holdout. No automatic promotion.

Upstream:
- https://catboost.ai/docs/en/concepts/python-reference_catboostclassifier_predict_proba
- https://stanfordmlgroup.github.io/ngboost/useage/
- https://github.com/StatMixedML/XGBoostLSS/blob/master/docs/distributions.md
- https://statmixedml.github.io/XGBoostLSS/api/
