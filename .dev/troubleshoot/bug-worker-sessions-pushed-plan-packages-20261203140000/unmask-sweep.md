# HC3 Unmask / Sweep / Classifier Card

Status: N/A with rationale.

| Field | Value |
|---|---|
| anchor_failure | three plan packages with `review_verdict: FAIL` published (PRs 1129, 1132, 1137) |
| sibling_family_discovery_method | ledger in `contract-ledger.md` (same token, same shape: every consumer and every publish-path component) |
| K_true | 11 ledger rows (7 producing or consuming files, 1 test group, publish-path gap rows) |
| K_swept | 0 fixtures run: the classifier (the proposed gate's text parser) is not built |
| coverage_proof | not applicable until built; the fixtures to run are pre-registered as cases A1 to A22 of the quality-engineer card (`tier2-quality-engineer-hypothesis.md`) |
| positive_fixture | A1: FAIL with `open_blockers: ["F1"]` refused; A17: branch edits a live FAIL package refused |
| sibling_negative_fixture | A12: nested `artifacts/reflect-pre/return-contract.yaml` with FAIL and a clean leaf passes; A15: passing replacement with archived FAIL predecessors passes; A16: untouched FAIL package passes |
| full_artifact_mixed_fixture | a package tree with a clean leaf, a nested FAIL reflect contract and an archived FAIL predecessor together (to be generated when the gate is built) |
| severity_assertions_by_consumer | launch-prompt submit step: HALT (no commit, no push); `/sc:pr-submit` Wave 0: HALT (no PR); reflect handoff and implement: unchanged (already HALT) |
| heuristic_cost_rationale | the gate is a hard-fatal text heuristic; it is worth gating because the false positives (nested contracts, stale counts) are enumerated in A12, A7 and A8 and the refusal names the package and key |

Rationale for N/A: HC3 tests a classifier after a fix; there is no fix and no classifier to sweep yet. The mandatory near-miss fixtures (quotes, case, `PARTIAL`, nested map) are in the pre-registered matrix and become the HC3 proof when the gate is built.
