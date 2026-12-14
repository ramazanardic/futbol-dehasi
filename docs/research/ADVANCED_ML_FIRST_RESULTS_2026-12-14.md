# First all-market ML pilot results — 2026-12-14

Decision: **do not promote any model**. Keep logistic regression as a mandatory cheap reference; CatBoost is worth another controlled comparison. No evidence of beating the actual production engines or available market probabilities.

Source: [completed run 49296764878](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49296764878), [raw report artifact 16757181000](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49296764878/artifacts/16757181000), code commit b45cd40b4ae33dff20192b3700f3da65c9f7c328. Input SHA256 728ac9d0d304cad2c670187ed47fc907b5339df592e05686405ea93c4dde7d23.

## Scope and descriptive metrics

16 approved men's leagues, 40,605 feature rows, test calendar years 2024 (5,988 matches), 2025 (5,995), 2026 through December 13 (5,464): 17,447 matches total. 318 goal options (including settlement distributions), 61 full-time corner and 51 card options: 430 catalog options, not all provider offers. Corner/card sample 5,461 matches in 2026. Models share the same matches within each experiment.

Mean option log loss (not an independent statistical test; equal option weights, duplicated/complementary and correlated events; five-class settlement and binary events mixed; do not compare values across different families):

| Year | CatBoost | LightGBM | Logistic | League prior | CatBoost lower than LightGBM (options) |
|---|---:|---:|---:|---:|---:|
| 2024 | .456396 | .458260 | .455995 | .468896 | 266/318 |
| 2025 | .452480 | .453178 | .452373 | .463208 | 230/318 |
| 2026 | .457531 | .459250 | .457592 | .469729 | 274/318 |

2026 family mean option log loss:

| Family | CatBoost | LightGBM | Logistic | League prior |
|---|---:|---:|---:|---:|
| Match result | .59720 | .59871 | .59746 | .62441 |
| Totals | .45291 | .45623 | .45322 | .45849 |
| Asian totals | .83599 | .84138 | .83629 | .84344 |
| Asian handicap | .61650 | .61800 | .61623 | .64757 |
| European handicap | .34343 | .34410 | .34313 | .36012 |
| Draw no bet | 1.02400 | 1.02711 | 1.02435 | 1.07494 |
| Exact score | .07842 | .07911 | .07853 | .07970 |
| BTTS | .53954 | .54095 | .53999 | .54183 |
| Combinations | .49171 | .49383 | .49201 | .50240 |
| First half | .30786 | .30809 | .30776 | .31157 |
| Second half | .58038 | .58183 | .58030 | .58704 |
| HT/FT | .31281 | .31321 | .31282 | .32008 |
| Team goals | .48125 | .48257 | .48113 | .49977 |
| Odd/even | .69026 | .69155 | .69040 | .69014 |
| Goal ranges | .56081 | .56432 | .56124 | .56308 |
| Double chance | .59720 | .59871 | .59746 | .62441 |
| Most goals half | .61974 | .62044 | .61980 | .62043 |

CatBoost mean log loss in 2026 was 0.374% below the comparable LightGBM implementation, only 0.013% below logistic. Logistic was descriptively better in both previous calendar years. 2026 CatBoost Brier sum .286087 versus logistic .286071. Do not promote complexity for a negligible advantage.

| Count family (2026) | CatBoost | LightGBM | League prior |
|---|---:|---:|---:|
| Corners | .57190 | .57325 | .58508 |
| Cards | .50464 | .50431 | .50173 |

Card candidate fails the simple league prior. Corner candidate beats the same-feature LightGBM descriptively; dedicated current corner engine not compared. Card scoring is internal 10/25, not bookmaker settlement. No count-history features, player-specific markets, timing bins, or mixed-stat combinations measured. No prediction runtime/memory measurements or per-league promotion evidence; no family-wise corrected significance or genuine forward holdout.

## Next decision gates

1. Match production First/Half/Closing/Corner/Card references on identical observations and information availability; never mix odds-free and odds-aware model inputs.
2. Add strict calendar/league scope, count-history ablation, runtime and memory cost, family-balanced aggregates and simultaneous paired inference, plus proper joint distribution scores. Check if logistic already explains the apparent improvement.
3. Do not increase the number of active engines. Only consider promotion on independently frozen forward data with material incremental performance.
