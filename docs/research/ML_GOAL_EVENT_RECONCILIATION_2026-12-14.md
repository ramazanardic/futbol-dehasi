# Goal timing: reconciliation and missing-label gate (14 Dec 2026)

Evidence: [successful coverage job 49300958219](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49300958219), artifact 16759197350, code 6249411e659d83e2da2ae90abd212336fd167c5e. All six reconciliation unit tests passed.

20,851 fixtures across nine explicitly mapped men's leagues; 117,772 raw goal events. 8,638 timing-eligible fixtures, including 1,319 scoreless fixtures and 2,887 recovered multi-source timing records. First/last goal team eligible: 8,615. 625 conflicting identities and 108 without a complete event identity excluded. 4,432 fixtures have named scorers on a single verified identity, not validated player market settlement. Compared with the eight-alias audit (5,751 timing-eligible), reconciliation recovers exactly 2,887; compared with the original nine-label audit (8,111), net +527.

## Critical missingness

7,319 of 19,532 scoring fixtures (37.47%) have reconciled timing. 0-0 fixtures have outcome labels without event rows. Therefore complete-case results would be heavily biased toward 0-0. Across all 63 league/calendar-year cohorts, none has 95% coverage of scoring matches; the best is about 83.2% (N1, 2020). In 2026, none of the 2,555 scoring fixtures in scope has verified event timing (calendar year through Dec 13); no valid 2026 timing holdout from this source. Do not mistake goal-free fixtures for event coverage.

New research gate: at least 100 scoring fixtures and >=95% verified scoring-fixture coverage per league/calendar-year, no unresolved ambiguous fixture IDs. First/last team must separately pass. Thresholds are conservative design choices, not empirical guarantees. No performance comparison or promotion on incomplete cohorts. Goal timing and player markets stay unmeasured unless another existing archive can supply verified labels. No new source downloads, no production changes.
