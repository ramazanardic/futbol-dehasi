# Price-free form shadow: evidence at d57f0b7

All six research jobs and CI passed for this head. The historical evaluation covers
2,966 matches across 22 allowed men's leagues (2026/27 through December 13).
These are archive-form comparisons, not a test of the full production engine.

| Experiment | Reference loss | Candidate loss | Interpretation |
| --- | ---: | ---: | --- |
| [Form shrinkage](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49314024440) | 0.800120 | 0.795420 | Frozen shrink_12; all ten measured full-time outputs had lower log-loss |
| [Calibration](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49314024465) | 0.795420 | 0.794052 | Temperature; exploratory |
| [Rebuilt within-league Elo](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49314024706) | 0.795420 | 0.793018 | Weak K=10 Elo; exploratory, not ClubElo |
| [Dixon–Coles adjustment](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49314024436) | 0.795420 | 0.795590 | Selected rho worsened on the later sample |

The [opponent experiment](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49314024547) selected the
unchanged shrink_12 reference. The [half-model experiment](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49314024464)
found exploratory log-loss differences of −0.003514 at HT 1X2, −0.002553 at
second-half 1X2 and −0.005030 at HT/FT versus baseline empirical.
Do not combine these independent diagnostic changes or select a production
configuration from the repeatedly inspected 2026/27 sample.

## Frozen fixture pilot, not settled evidence

GitHub [artifact 16766231045](https://github.com/ramazanardic/futbol-dehasi/actions/runs/49314024440/artifacts/16766231045)
was generated from the checked-out branch on December 14 at 14:53:43 UTC and
uploaded at 14:53:44 UTC. The archive digest matches Actions metadata. It
contains nine real-provider fixture-snapshot records (not synthetic test
fixtures) with listed kickoffs 17:00–20:15 UTC; none are scored here.
Pregame capture of a source fixture does not prove canonical identity, that
the match took place, or that the score is official.

After these fixtures reach final status (last listed kickoff 20:15 UTC),
independently confirm identity, actual kickoff, and official normal-time
score. Reject postponed, mismatched, or unverified rows; do not replace the
published probabilities or tune from the pilot. The existing workflow
captures but does not settle records. A reproducible read-only settlement
step and a larger genuinely future sample are needed before making any
performance or promotion claim.
