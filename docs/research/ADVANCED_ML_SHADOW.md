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

## Expanded scope after user clarification

No special prioritization of rare goals or half BTTS. All 20 families are tracked. The original six-target pilot remains a diagnostic only.

| Family | Research coverage in this branch |
|---|---|
| 1 Match result | All catalog options |
| 2 Double chance | All catalog options, internal evaluation only |
| 3 Draw no bet | Full settlement distribution |
| 4 Totals | All catalog lines |
| 5 Goal ranges | All catalog options |
| 6 Odd/even | All catalog options, internal evaluation only |
| 7 BTTS | All catalog options |
| 8 European handicap | All catalog options |
| 9 Asian handicap / totals | All catalog lines, five settlement classes |
| 10 Correct score | Catalog score cells and other |
| 11 First half | All catalog options |
| 12 Second half | All catalog options |
| 13 HT/FT | All nine results |
| 14 Team goals | All catalog options |
| 15 Goal timing | Most-goals half only; first/last goals and minutes untested |
| 16 Goalscorer | Not measured until verified player outcome + prior profiles exist |
| 17 Player props | Not measured until matched exact statistics exist |
| 18 Corners | All full-time catalog options; first and half-time corners untested |
| 19 Cards | Internal card counts, red cards, 10/25 point convention; no provider equivalence |
| 20 Combinations | Catalog goal-only intersections; mixed-stat combinations untested |

New executable: `scripts/advanced_ml_all_markets.py`. Fits a compact multinomial score partition (total goals 0–5 or 6+, match result) with CatBoost / LightGBM / logistic regression, then projects into an empirical joint four-part score distribution learned **only from training years**. This is coherent but the conditional template is pooled across leagues and cannot learn within-group differences by fixture; unobserved score states get zero mass. It is an initial baseline, not a final model. Binary option scores and five-state settlement scores are not directly comparable across different target types. Goal options are exactly the current goal catalog, not all provider-specific dynamically offered options.

`scripts/advanced_ml_count_markets.py` uses the same framework separately for corners and cards. It joins complete observed count rows only to valid fixture keys; currently uses goal-history features rather than count-history features. Reports missing data rather than assuming zero. The existing provider card-point mismatch is not solved by an internal score. No mixed-stat joint dependence is claimed.

Run both with:
```sh
PYTHONPATH=src python scripts/advanced_ml_all_markets.py --output /tmp/advanced_ml_all.json
PYTHONPATH=src python scripts/advanced_ml_count_markets.py --output /tmp/advanced_ml_counts.json
```
All reports are exploratory, not a future blind test or evidence of superiority. No production policies are modified. Next stage: audit existing goal-minute and player files for exact fixture/event linkage and historical availability; add count history and the current production baselines; expand men's league registry only after source validation. NGBoost and XGBoostLSS remain pending.
