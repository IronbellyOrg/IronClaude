# Calibration Report (reviewer 1 card; returned by confidence-calibrator, persisted by the orchestrator)

**Card**: reviewer-cards/reviewer-1-card.md (mtime 2026-12-03T08:34:21Z) | **Tier**: 2 | **Mode**: pre | **Timestamp**: 2026-12-03T08:37:11Z

## Spot-check of the card's citations

- Finding 1 (Blocking): verified. branch-landed.sh:182-199 matches; today's `same_sets 100` fails on `merge~100...head` so rc=2 and `unchecked` (the plan's "passes today" holds). Under plan Task 5 (lines 86-87) `rebase_pairs 100` walks i=0 upward; the squash subject `squash (#N)` (test_closeout_protocol.py:636) differs from the PR subject `pr N commit i` (:621), both calls succeed and return unequal non-empty lines, so it returns 1 and the result stays `differs`; the failing `~k` read is never reached; Task 2's "after Task 5 the same command passes" (plan line 54) fails on this test. source.md:30 asks for a test where the identity call fails and the result is `unchecked`.
- Finding 2 (Medium): verified (squash helper takes only `number` and `extra`, message hard-coded; `Scratch.git` has no per-call environment; Task 1 adds only `drop`).
- Finding 3 (Note): verified. Finding 4 (Note): consistent with what was read.
- Not re-read: the `1 + 3` pin at :876, the test near :2265, the settle.sh lines, docs/designs/sc-closeout.md:279 and :296.

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| Citation grounding | 0.85 | load-bearing findings 1 and 2 match the source exactly; git traces marked [INFERRED]; some supporting cites not re-read |
| Coverage completeness | 0.80 | five findings, cross-checks and slice verdicts for INF-001 to INF-016; Task 7 and the lint/sync gates not mentioned |
| Deviation-classification clarity | 0.70 | one grade per finding with rationale; grades are not the Aligned/Refinement/Drift/Regression scheme; two "unclear" verdicts hedged |
| Risk surface coverage | 0.85 | finds the unreachable `return 2` path and the test that cannot guard it; tests R1 and R2, refutes R3 |
| Recommendation actionability | 0.80 | finding 1 names the exact change needed; finding 2 names the missing helper parameters; finding 5 supplies no grep pattern; no verifiable success criterion |

## Confidence

- Mean of the five dimensions: (0.85 + 0.80 + 0.70 + 0.85 + 0.80) / 5 = 0.80
- Self-reported: 0.80 (not used as input)
- **Calibrated C**: 0.80 (delta 0.00)

## Escalation recommendation

- **Verdict**: ESCALATE (rubric threshold result: C < 0.85)
- Reason: low_confidence. Substantive note: the card's FAIL verdict and Blocking finding 1 are independently confirmed by the calibrator's own trace; the escalation concerns card confidence, not doubt about the finding. If the other cards agree, the finding can be accepted on the strength of the verification.

## Notes

Finding 1 is the only claim that changes the plan's acceptance: fix Task 2's fifth test setup or its expected result and the acceptance wording at plan lines 50 and 54. Finding 2 confirmed: Task 1 needs `msg` and `author_date` parameters. The card ran nothing; its git behaviour is hand-traced and the calibrator's own trace also rests on reading only. No assertions input was given.
