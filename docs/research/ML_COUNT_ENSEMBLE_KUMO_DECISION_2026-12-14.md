# Count ensemble and stronger Kumo controls — 2026-12-14

Count ensemble [run 49315459389](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49315459389), artifact 16766498205, successful. Matched score/count archive SHA256 728ac9d0d304cad2c670187ed47fc907b5339df592e05686405ea93c4dde7d23. One convex vector per full-time count distribution, weights learned from earlier out-of-year predictions only. CI = exploratory paired weekly-block 95% interval of log-loss difference vs current ratings.

| Year | Family | N | Current | Past-only blend | Delta CI | Improved options |
|---|---|---:|---:|---:|---|---:|
|2025|Corners|5995|.565069|.561678|[-.004343,-.002439]|59/61|
|2026|Corners|5461|.567429|.563612|[-.004772,-.002887]|59/61|
|2025|Cards|5995|.499707|.498061|[-.002405,-.000894]|47/51|
|2026|Cards|5461|.493896|.491677|[-.002896,-.001482]|51/51|

2026 summed Brier improves .385185 to .382076 (corners), .323585 to .321971 (cards). Odd/even corners slightly worsen in both years, 2025 four card options worsen. Correlated options are not independent evidence. Equal blends also improve but no selection on test outcomes. Current fixed ratings constants may reflect hindsight, and no provider settlement or live parity was established.

## Freeze for forward validation, not production

Predeclare two candidate vectors from the earlier-year training of the 2026 test. Do not retune using 2026 outcomes. Use same grouped empirical templates and past-only features, training cutoff before each prediction cohort. Do not replace live component. Required before any promotion: actual coherent distribution rather than independent option mixing; exact probability/settlement parity; dated pre-match snapshots with model/data version and weights, no retroactive edits; at least 1,000 matched male fixtures and at least 12 distinct calendar weeks per family, collected strictly after 2026-12-14; matched current ratings reference with same inputs; no missing-outcome imputation; report excluded coverage and paired weekly intervals, log loss and Brier. Require upper paired 95% log-loss bound < 0 and no Brier deterioration, plus operational review of latency, reproducibility, data completeness and provider settlement. Minimum sample is a gate, not a guarantee of statistical power. No claim of profit. No scheduled capture implemented by this document.

Kumo stronger controls [run 49315974139](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49315974139), artifact 16766907070, successful. Same 128 previously examined fixtures/year. Kumo .555044/.546189/.559795; prior .554703/.545775/.558409; aggregate logistic .536748/.547658/.548186; aggregate CatBoost .542551/.540811/.551270. Kumo worse than prior all three by point estimate and 2026 paired delta CI vs prior [.000256,.002642]. 2026 delta vs CatBoost CI [.000039,.016497]. Remove from promotion shortlist, retain research scripts. Not general proof of model inferiority.

Goal market-half component retained; no learned ensemble improvement. Chronos-2, Kumo, NGBoost not promoted. TabICL, TabPFN, XGBoostLSS exploratory only. footBayes still unresolved at this checkpoint. Player and timing gates remain blocked. No production changes.
