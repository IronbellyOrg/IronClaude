# Blind calibration of the Tier 1 card

Calibrator: agent type confidence-calibrator, launch alias opus (class disjoint from the reviewers sonnet and haiku and from the executor class fable). Input: `t1-card.md` only. calibrator_diversity: full.

Overall confidence: 0.60 (plain average of the six scores). Recommendation: escalate.

| Dimension | Score | Reason |
|---|---|---|
| Evidence specificity | 0.70 | Most findings cite a plan or sub-issue line. F4's "26 with and without" has no command or output path, F2's "measured reason" is not stated, F3 and F6 cite no plan line. |
| Coverage of the stated source | 0.60 | All 10 inferred rows, 7 acceptance checks and 7 tests are mapped. No ids were parsed, and the broad rows INF-006 and INF-007 count as fully covered although F1 and F3 name gaps inside them. |
| Internal consistency | 0.50 | The card reports coverage 1.0 and deviation density 0.0, yet F1, F3 and F4 describe departures from the source. |
| Falsifiability of each finding | 0.75 | F1 to F4 and F6 can be checked by reading named text. F5 is a conditional risk, F7 is an inference with no test named. |
| Alternative explanations considered | 0.45 | F3, F4 and F6 each weigh another reading. F1 does not ask whether the live census makes the list unnecessary; F7 leaves both outcomes open. |
| Calibration of its own claims | 0.60 | F7 is marked inferred and the degraded coverage is disclosed. No finding has a severity, the card gives no overall confidence, and the 1.0 coverage figure overstates. |

What the calibrator asked the next tier to check:

- Starting list (F1): does any plan task read or compare `snapshot-list.tsv`? The proposed fix (R1) only logs a mismatch and does not say whether the run should stop.
- Acceptance check 3: shared files can bring the archive count below 42; the check is worded as three archives per selected case.
- Size: the plan's limits (300 lines of code plus 250 of tests) are 550 of the 1,300 lines budgeted for all eight parts.
- Missing recommendations: F4, F6 and F7 have none.
