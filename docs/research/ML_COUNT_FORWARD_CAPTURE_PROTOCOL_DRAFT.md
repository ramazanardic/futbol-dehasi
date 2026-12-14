# Count-model forward validation: capture protocol draft

This is a research implementation checklist, **not** a preregistration, a capture start, or an approval to change production. It covers the already-frozen full-time corner and card candidates only. Use the weights, model order, scope and evidence identified in [the frozen candidate](../../reports/research/ml_count_forward_candidate_2026_12_14.json). Do not select weights or alter the option catalog using forward outcomes. The earliest eligible date remains 2026-12-15 UTC and collection cannot start until the protocol, software and storage pass the listed checks.

## Capture contract

1. Before launch, publish the final analysis end in UTC, the exact corner/card event catalogs and settlement definitions, the fixed model and control policy hashes, and the sources and eligibility rules. Choose one fixed end without checking prospective metrics; if 1,000 matched fixtures or 12 distinct calendar weeks are not reached in a family, that family is inconclusive. No interim promotion reviews. If the policy or analysis end changes, the next run must be a distinct study; do not silently pool.
2. Use only verified men's fixture identities. Join by provider fixture ID and canonical home/away IDs, scheduled kickoff UTC, competition and season. Deduplicate revisions of the same fixture, and quarantine identity or kickoff conflicts rather than selecting a convenient row.
3. Save both candidate and current-ratings reference together, using the exact same fixture and information cutoff. Keep the coherent full-time count distributions and pinned mapping from counts to all 61 corner or 51 card options. Record code, data and policy digests, weight vector, timestamps, and input provenance. Train only on allowed prior observations and verify the control against live ratings for the same inputs. Do not infer a provider's card points from raw counts.
4. Require a trustworthy server receipt before actual kickoff, not just a local timestamp supplied by the producer. Reject any capture whose feature or training cutoff is after receipt, whose hashes or scope mismatch, or whose historical provenance cannot be reproduced. Keep only the first eligible matched capture per fixture/family, without overwriting it. Store results separately and accept only verified full-time counts; for missing results, log the reason and exclude rather than fill with zero. No odds or wagering actions.
5. Save immutable capture bundles and their receipts somewhere verifiably retrievable through final independent review. Before launch, perform an end-to-end write/readback test with synthetic fixtures (including late receipt, wrong hash, conflicting identity, missing outcomes and invalid probability mass). Do not depend solely on 90-day GitHub Actions artifacts; the historical evidence artifact for source run 49315459389 currently expires on 2027-03-14 UTC. Do not confuse the historical artifact with forward predictions.

## Scoring contract

Within each family, average option log loss and summed binary Brier per fixture, then compare candidate minus reference on the identical settled fixture set. Do not count each correlated option as a fixture. Use paired UTC calendar-week blocks for uncertainty. Report both family-specific paired intervals and the conclusions after adjustment for the two family tests over the predeclared primary endpoint; report Brier non-deterioration separately. Finalize the resampling seed, repetition count and adjustment method before any eligible capture. Log exclusions and sample counts by family and date. No promotion unless the frozen evidence thresholds, adjusted log-loss result, Brier check, provider settlement review and operational review all pass.

## Still blocked

This file does not implement the pre-match producer, live reference parity check, trusted receipt/capture storage, independent settlement readback, scoring executable or a workflow. None has been activated here. No scheduled capture has been started and no production rule was changed.

## Daily LightGBM reference: overlap before any live comparison

The archived Current Ratings comparison is not the daily LightGBM reference. The daily path calls `korner_kart_piyasa.live_row` using team history and the available sharp 1X2/2.5 price snapshot, then `line_probs`. Before capture, run a read-only comparison on the identical fixture/time cutoff. Do not replace absent probabilities with another model, count complements as separate evidence or silently swap the 61/51-option study endpoint.

Direct probability outputs shared with the historical candidate catalog (expected-count scalars are not events):

- Corners (14): `Korner 7.5 Üst`, `Korner 8.5 Üst`, `Korner 9.5 Üst`, `Korner 10.5 Üst`, `Korner 11.5 Üst`, `Korner 12.5 Üst`, `Ev Korner 3.5 Üst`, `Ev Korner 4.5 Üst`, `Ev Korner 5.5 Üst`, `Dep Korner 3.5 Üst`, `Dep Korner 4.5 Üst`, `Dep Korner 5.5 Üst`, `Korner 1`, `Korner 2`.
- Raw cards (11): `Kart 2.5 Üst`, `Kart 3.5 Üst`, `Kart 4.5 Üst`, `Kart 5.5 Üst`, `Kart 6.5 Üst`, `Ev Kart 0.5 Üst`, `Ev Kart 1.5 Üst`, `Ev Kart 2.5 Üst`, `Dep Kart 0.5 Üst`, `Dep Kart 1.5 Üst`, `Dep Kart 2.5 Üst`.

Raw cards here mean yellow plus red per team, not the internal 10/25 points, provider card points or a red-card-only event. Check provider-specific result rules separately. If there is a future study limited to the directly shared options, publish its exact catalog, eligibility and endpoints separately before collecting outcomes; these 25 events do not discharge the original broader gate. This is a code-level inventory, not proof of live parity or a capture start.
