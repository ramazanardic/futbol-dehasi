# Audit Hardening Implementation Plan

**Goal:** Close the six reproduced integrity failures without changing the model, 1.20 rule or betting workflow.
**Design:** Fail closed on missing final prices, invalid input, ambiguous fixtures, or portfolio violations. Leave
partial scores unresolved. Treat duplicate exports as one measurement observation; only infer with sufficient independent data.

- Reproduce in focused tests and confirm they fail on the old implementation.
- Validate final live-price read, propagate portfolio denial, and reject non-finite/out-of-range probability values.
- Parse only complete regulation evidence; isolate malformed results so valid neighbors are preserved.
- Resolve identical name matches by verified kickoff proximity; deny equally plausible matches.
- Make CLV diagnostics explicit about insufficient evidence and duplicate or correlated observations.
- Run the full suite, verify policy and calibration files are unchanged, and publish a reviewed PR.
