# Meta-Engine V3: constrained joint mixture (research)

V1 (market-by-market selection) and V2 (joint selection) did not demonstrate reliable historical superiority. V2 improved the normalized statistical-route objective by 0.059%, with a weekly 95% interval crossing zero; the price route did not change. Both remain outside production.

V3 preserves joint-distribution consistency by mixing **the same nonnegative weights across every market of a given match**. It stores full probability vectors per fixture from the existing chronological reconstruction, rather than mixing already-computed loss scores. The 22-league source replay is regenerated because the old artifacts only retained weekly sums. Compare each new league's archive hash and coverage to the frozen season replay (run 49272589537); do not merge incompatible samples.

* Development: 2026-07-01 through 2026-10-04; evaluation: 2026-10-05 through 2026-12-13. This period has already been explored and is not a new blind holdout.
* Six fixed objective markets: 1X2, O/U 2.5, BTTS, first-half 1X2, second-half 1X2, HT/FT. Equal weight after dividing each log-loss by log(number of classes). All joint-derived representative markets are scored, including rare 5.5 over.
* Candidate family: existing joint baseline, reconstructed Initial, GAS, Market Ratings, DC, BP, Pi, and pure TimesFM. A matched control substitutes the identical-history simple mean for TimesFM. Absent Market Ratings explicitly falls back to the route baseline. Historical price and statistical routes are distinct.
* Caps fixed before this execution: at least 70% statistical baseline / 85% price baseline; signal at most 15%; nonnegative simplex; L2 penalty 0.02. Global weights require 120 matches and six weeks; league weights require 60 and six weeks, then shrink toward global.
* Frozen weights use development only. Rolling weights are refit only on earlier weeks, never on the current week. Both compared to baseline, matched learned mean controls, and fixed 15% signal/mean controls on the same fixtures.
* Report log-loss, Brier, accuracy, unadjusted paired weekly intervals (minimum ten weeks), observed-class residual correlations and weight histories. No ROI, no claim of independent validation; market timestamps not synchronized to historical model calls.
* No production changes; no count/goal-minute/player coverage claimed. An independent prospective protocol with immutable prematch records, predeclared endpoints, paired comparisons and adequate outcomes is required before deployment. No policy can be approved by these diagnostics alone.
