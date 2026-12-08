# Calibrations of the second review (persisted by the orchestrator from three confidence-calibrator agents, alias sonnet)

calibrator_diversity: degraded (calibrator class sonnet equals the executor class; disjoint from the reviewer classes opus and haiku). Reviewer 2 self-reported an unverifiable runtime model ("OpenAI assistant").

## T1 card: calibrated 0.73 (self-reported 0.78): ESCALATE low_confidence
Citation grounding 0.88, coverage completeness 0.90, deviation-classification clarity 0.70, risk surface 0.68, actionability 0.50. Facts confirmed (coverage 26 inferred, 24 matched, 0.9231; F1 to F12 mapped to tasks; O9 uniqueness hazard at tests/skills/test_worker_contract.py:4601-4618). Missed by the card: Task 1 omits the rule that an Orca-retained row gets `not-releasable`; Task 9 row B names an owner's-order case that does not pin `person-kept`; Task 3's "colon clause is covered" is not testable.

## Reviewer 1 card (analyzer, opus): calibrated 0.86 (STOP margin thin)
Citation grounding 0.95, coverage 0.88, classification clarity 0.80, risk surface 0.85, actionability 0.85. All findings confirmed by reading.
- A1 Blocking (Missing): confirmed and the grade is right; F1 was Blocking in Revision 1 and the limit that names the line 446 clause is still missing from Task 4.
- A2 Blocking (Decision): confirmed as a real inconsistency; the calibrator would grade it Medium (Decision), because the first review graded the same point Medium (FIRST:78 = merged F10), the plan copies the spec's own wording (SPEC:19 versus SPEC:454), and the failure is safe (the terminal is kept and the person can repeat the order).
- A3 Medium confirmed (right). A4 Medium confirmed, slightly high (Low or Note). A5 to A10 Notes confirmed; A10 is a spec slip carried into the plan.
Missed: the PLAN:43 "no answer words" rule sits oddly beside text the sub-bullet must contain ("no hand-back pending", "keeps the terminal"); low risk.

## Reviewer 2 card (qa, haiku): calibrated 0.77 (ESCALATE low_confidence)
Citation grounding 0.90, coverage 0.85, classification clarity 0.55, risk surface 0.70, actionability 0.85. All four cited ranges resolve; the grades are inflated (the card labels QA-1 to QA-3 MEDIUM in severity and Blocking in grade).
- QA-1 (line 446 test does not require the standing order to be named): confirmed; calibrator grade Medium (SPEC:442 lists only F1 to F4 as Blocking).
- QA-2 (paper-run rows not required in the pull request description): confirmed; calibrator grade Medium or Low (SPEC:447 files F8 under Medium).
- QA-3 (no confirmation with 1209's owner): not confirmed as a plan defect; SPEC:24 gives that step to the coordinator, and the plan carries the conditional task as specified. At most Low.
- QA-4 (matrix gap): confirmed; a review-evidence remark, Low.
Missed by the card: Task 4 does not require a limit that names the line 446 clause (the same root as A1).
