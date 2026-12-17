# HC3 unmask / sweep / classifier card

- anchor_failure: settle.sh steps print success-like lines on a pull request that has not merged.
- sibling_family_discovery_method: every step of settle.sh that reads or acts on a PR, found by grep for `PR` use and `mergedAt` (producers.md P1-P11, contract-ledger.md).
- K_true: 5 (issue, audit, evidence, entry, task). `check` is an offline validator with no PR; `branch-landed.sh` already decides merge and stays unchanged.
- K_swept: 0 today. The regression matrix of candidate-fixes.md must cover all 5 for both OPEN and CLOSED, so `K_swept` must equal `K_true`.
- coverage_proof: not yet produced (the matrix does not exist).
- Heuristic parser over generated prose: none involved; the merge decision is one structured field test, so the word-boundary near-miss fixtures (`incomplete`, `representation`) do not apply.
- positive_fixture / sibling_negative_fixture / full_artifact_mixed_fixture: positive = open-PR case still stops with `not_merged`; sibling negative = merged PR through the same step still settles; mixed = the `--match differs`-on-open-PR case, which must keep `merge_differs`. All three are named in candidate-fixes.md and are not yet written.
- Status: N/A for the classifier part with rationale (no substring or prose classifier is in play); the sibling sweep part is PENDING until the matrix exists. Treated as `N/A with rationale` in the aggregation, which gives at best `advisory`.
