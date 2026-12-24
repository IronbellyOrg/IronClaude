review: final, outside the 4-review cap

Saved by the orchestrator from the reflect-reviewer (opus) reply; prose condensed, findings block verbatim.

Candidate: `.dev/tasks/to-do/TASK-WF-issueSummary-20261224-031642/TASK-WF-issueSummary-20261224-031642.md`

## Findings

- F1, Blocking (Decision), line 75: the list cap makes list length a pass or fail test ahead of tokens, against the coordinator's binding order, with no recorded agreement. Fix: remove the cap and report list length beside the winner, or quote the coordinator's agreement in Constraints.
- F2, Medium, lines 75 and 79: which saved record represents a check is not named.
- F3, Medium, line 163: saved records already show repeats of identical requests with different list lengths, so "unmeasured" is contradicted.
- F4, Medium, line 100: after `freeze --again`, checks saved by the faulty runner are still skipped, and nothing refuses changed forms or scorer.
- F5, Medium, lines 60, 85, 106: the test lists do not cover several new rules.
- F6, Note, line 175: "this task" reads as Task 7 only.

verdict: FAIL

## Findings block

```findings-v1
{"id": "F1", "severity": "CRITICAL", "blocking": true, "category": "contradiction", "anchor": "A form with a limit below 0.23 passes only if its total list is no longer than the present form's on the same issues (M4).", "refs": [], "claim": "The cap makes list length a pass or fail test ahead of tokens, so a form that keeps every protected issue with fewer tokens can lose to the present form, against the coordinator's binding order and with no recorded agreement."}
{"id": "F2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "The present form's figures come from its saved records, one record per check for tokens, time and length.", "refs": [], "claim": "The plan does not say which saved record represents a check with several pairs, and their list lengths differ (144, 141 and 140 for one new issue), so the figure the list cap compares against is not fixed."}
{"id": "F3", "severity": "MAJOR", "blocking": false, "category": "contradiction", "anchor": "whether Jev repeats its saved answers is unmeasured, so a narrow miss at the limit may be noise (M12)", "refs": [], "claim": "The saved records already hold repeats of identical requests with different list lengths, so the result file is told to state something the data contradicts."}
{"id": "F4", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "which keeps the old freeze file under a numbered name and the spent total", "refs": [], "claim": "After freeze --again, checks saved by the faulty runner are still skipped and scored, and nothing makes the command refuse changed forms or a changed scorer."}
{"id": "F5", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "each branch of the limit rule, a failing form, both outcomes of the", "refs": [], "claim": "The test lists do not cover the list cap, the projection formula, freeze --again, the saved elapsed seconds or comment removal in the richer entry."}
{"id": "F6", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "Every file this task changed is one of the allowed files in Constraints", "refs": [], "claim": "Read literally, the check covers only the files Task 7 changed, not those of the whole plan."}
```
