# Reviewer card calibrations (persisted by the orchestrator from two confidence-calibrator agents, alias sonnet)

calibrator_diversity: degraded. The calibrator class (sonnet) is disjoint from the reviewer classes (opus, haiku) but equals the executor class. Reviewer 2 self-reported its runtime model as "OpenAI ChatGPT", so its declared haiku class is unverified.

## Reviewer 1 card (analyzer, opus): calibrated 0.85 (self-reported: none)

Dimensions: citation grounding 0.95, coverage completeness 0.90, deviation-classification clarity 0.70, risk surface 0.85, actionability 0.85.
Findings re-read by the calibrator:
- B1 confirmed, Blocking is right: TESTS:4485-4568 holds 8 `STANDING_ORDERS` rows; TESTS:4583-4588 asserts the bullet count equals that tuple's length and zips with `strict=True`; a ninth O9 bullet fails the test and the parametrized tests at 4601-4618; no plan task adds an O9 row.
- B2 confirmed as a text conflict; severity arguable (Medium-High): PLAN:35 requires backticked `waiting-on-person`, PLAN:96 allows only marks, codes and `by-dispatch`. The spec's own draft check passed (SPEC:353), so the real check must be more lenient than described.
- B3 confirmed that the omission exists; severity arguable (Medium): `test_closeout_design_records_terminal_settlement` (SPEC:328) is dropped silently; Task 7 acceptance partly covers it by hand.
- M1 confirmed (Medium-Low), M2 confirmed (Medium), M3 partly confirmed (small), N1 confirmed for the tests read, N2 confirmed, N3 not fully confirmed, N4 confirmed.
Missed by the card: the plan drops the spec's 15-file regression group (SPEC:366).

## Reviewer 2 card (qa, haiku): calibrated 0.82

Dimensions: citation grounding 0.92, coverage completeness 0.85, deviation-classification clarity 0.70, risk surface 0.80, actionability 0.85.
Findings re-read by the calibrator:
- QA-1 confirmed (paper accounting run not scheduled); the Blocking grade is arguable because it is a design-time walkthrough.
- QA-2 confirmed (design-document test dropped; PLAN:96 also mislabels the closeout pin as "the design's sixth test", the spec numbers it fifth).
- QA-3 confirmed (15-file regression group not required).
- QA-4 confirmed as a literal contradiction; the predicted failure was not run and SPEC:353 says the check passed against the draft.
- QA-5 confirmed in part (matrix cites only source lines 15 to 40).
Missed by the card: Task 5 gives no `old` text for the "makes `unclear` or `partial` release" mutation; the "eight codes" wording of PLAN:35.
