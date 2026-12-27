# Coordinator review of the part 04 plan (issue 1671)

## In plain words

Background: the coordinator did not approve the plan (messages msg_87d71726bbb5 and msg_84406d02cbb4). What each answer does: No answer needed. Risks: a missing value in a record counts in favour of passing.

Plan reviewed: `.dev/tasks/to-do/TASK-WF-part04Request-20261227-103950/TASK-WF-part04Request-20261227-103950.md`.

## Findings, the coordinator's words

"one blocking fault from my review of the 1671 part 04 plan. A second-step row may leave the outcome empty on an unprotected finding; under D1, D3 and D7 it then neither blocks nor counts as dismissed and nothing stops the scorer, so a missing value counts in favour of passing. Add to D7: a valid two-step row with an unprotected finding that has no outcome stops the scorer, with a test. Also: say whether blocking findings in failed rows on clean cases need a label and define a confirmed defective clean case (spec FR-36: any yes on a blocking finding from either review); Task 5 must carry D10 as well; state whether the dismissed number counts findings or cases; require sorted lists in the output now."

## Ids and the change each one needs

- C1 (blocking): D7 gains: a valid arm B row with an unprotected finding whose outcome is null stops the scorer. Task 3 gains its test.
- C2: state that blocking findings in failed rows of a clean case need a `clean-block` label, and define a confirmed defective clean case: any `yes` on a blocking finding of either arm, in any repeat, failed rows included (SPEC.md FR-36: "Every blocking finding on every clean case, from both arms, goes onto the label sheet").
- C3: Task 5 records D1 to D10, not D1 to D9.
- C4: the dismissed count `E` counts cases, not findings (SPEC.md section 5.1); a test with two dismissed findings on one case gives 1.
- C5: every list the functions return is sorted, so the same records give the same output; a test feeds the rows in another order.
