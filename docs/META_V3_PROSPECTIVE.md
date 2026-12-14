# Meta V3 independent forward validation — preregistered scoring contract

This contract is intentionally separate from the historical 2026/27 diagnostics. No retrospective result can count. The earliest eligible prediction is 15 December 2026 UTC, or the verified publication time of the frozen policy, whichever is later. The fixed analysis end is 30 June 2027 23:59:59 UTC.

Before the first record, freeze exactly one candidate policy and its corresponding simple-mean control, including the model versions, weight-learning schedule, feature schema, and baseline definitions. Publish the policy SHA256 and server publication timestamp. Do not pick a new endpoint or policy after viewing future outcomes. A revised policy needs a new study. No candidate is selected by this document; V3 historical tests are still underway.

* Compare statistical and price routes independently on exactly the same fixtures per route. Each candidate must provide baseline and control vectors for all six predeclared objective markets plus 5.5 over.
* Main endpoint: equal-weight mean log-loss across MS 1X2, 2.5 over, BTTS, first-half 1X2, second-half 1X2, and HT/FT, each normalized by log(class count). Four primary tests (two routes x two comparators); weekly paired block bootstrap 20,000 repetitions, Bonferroni familywise 95% intervals. No interim significance claims or automatic deployment.
* Fixed-end review requires at least 500 fully settled unique fixtures, 12 weeks and 50 positive 5.5-over events per route, complete artifact scan, no invalid/conflicting records, and both adjusted upper loss-difference bounds below zero. These are preselected conservative thresholds, not a power calculation or a guarantee of adequate evidence.
* Exact canonical fixture identity, verified men's league, source timestamp at most 24 hours old, server upload at least two hours before kickoff, strictly previous-day history, frozen policy hash. Use only first eligible artifact per fixture/route; reject contradictory canonical IDs. Only independently verified regulation FT and HT outcomes are eligible. Invalid forecasts never count as wins.
* Implementation: scripts/meta_v3_prospective.py is a scoring contract, not a live predictor or an artifact authentication service. The caller must authenticate server upload metadata and report digest, verify policy publication metadata, validate match results as of the scoring timestamp, and attest full scan coverage. Do not pass arbitrary user timestamps as trusted metadata.
* Remaining prerequisites before activating live records: finish V3 diagnostics; freeze policy and matched control; implement exact prematch forecast generation without using actual outcomes; bind artifacts to policy and code hashes; adapt verified artifact reader to dedicated workflow; ensure durable retention through the fixed end (90-day artifacts are insufficient, expired or missing records block approval). Add end-to-end integration tests, then activate research-only capture. Production remains unchanged.

## Historical diagnostic decision (14 December 2026)

[GitHub run and verified report artifact](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49288233250/artifacts/16752047921) (`4cb03f2`; ZIP SHA-256 `6ae8e0f7571119b914c60409ce90d874ae2ed0d634b2a0a841e124143d62693d`) covers 2,321 unique fixtures across 22 men's leagues. The evaluation windows contain 1,316 statistical-route and 1,177 price-route matches; these are overlapping sets, not additive. The development cut is 5 October 2026. This is a historical diagnostic, not an independently unseen forward test.

Mean paired differences across the six objective markets (each market divided by log of its class count; candidate minus reference; negative is better):

| Route | Candidate | vs baseline | vs its matched mean control |
| --- | --- | ---: | ---: |
| Statistical | Frozen | -0.001038 | +0.000002 |
| Statistical | Rolling | -0.001158 | +0.000078 |
| Price | Frozen | -0.000124 | +0.000032 |
| Price | Rolling | -0.000131 | +0.000010 |

Both variants are descriptively better than their route baseline on this objective, but neither beats its corresponding mean control. The rolling statistical 5.5-over comparison against its mean control is favorable in isolation (-0.000217 raw log-loss); it does not override the joint objective or constitute independent evidence after examining multiple historical comparisons. No candidate is promoted or frozen by this diagnostic; the production weights remain unchanged. The separately documented Light Meta pilot is not evidence for this V3 contract.
