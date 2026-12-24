# Reflect deviation patterns: issue-1700

## pre-TASK-WF-issueSummary-20261224192100 (UC-1, late answers and task notices, issue 1700)

- Verdict: FAIL (tier 2, convergence 1.0, calibrated 0.78). 6 blocking, 4 medium. 1 of 38 citations dropped.
- Recurring plan-defect class: a rule that reads "any text that is not an error, timeout or receipt is an answer" accepts partial reads, empty output and placeholders. State what a positive answer looks like.
- Recurring plan-defect class: a new "ignore this record type" predicate applied at some call sites and not at the sibling ones.

## pre-TASK-WF-issueSummary-20261224-193623 (UC-1, regenerated plan, issue 1700)

- Verdict: FAIL (tier 2, convergence 1.0, calibrated 0.83). 8 blocking, 4 medium. 0 of 31 citations dropped.
- Recurring plan-defect class: a parsing rule written without a captured sample of the real record (trailing empty numbered line, the no-output placeholder).
- Recurring plan-defect class: a guard added for an unobserved behaviour creates its own wrong outcome. Measure first.
