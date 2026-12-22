# Revision 3 log

- old package: TASK-WF-issue1332RunTheE-20261222-190308
- new package: TASK-WF-issue1332RunTheE-20261222-190558
- old plan sha256: e63236febd0d700fba60ec0c22385533c6b3500f811ffe2fb7aad92b40494965
- review report: .dev/reflect/pre-issue1332RunTheE-20261222190700/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 5, "note": 3}
- route: medium

## Fix map

```fixmap-v1
{"id": "P-02", "action": "applied", "reason": "Every mention of the raw folder, including the IRONCLAUDE_PAID_EVIDENCE value, now uses the git-ignored `.dev/eval-runs/issue-1332-paid-run/`, and Constraints says it is git-ignored."}
{"id": "P-03", "action": "applied", "reason": "Task 3 now adds the sentence as new text after line 8 and keeps both guarded phrases, citing the free test at tests/paid/test_harness.py lines 2067 to 2074."}
{"id": "P-04", "action": "applied", "reason": "Task 5 now has the verdict form `five target cases passed; free tests failed: <text>` for five passed cases with a failed free test."}
{"id": "P-05", "action": "applied", "reason": "A blocked start now lets the `not run` file satisfy Task 2's first criterion, skips Tasks 3 and 4, and has Task 5 write a short not-run results record, with the Task 1 and Task 2 sentences reworded to agree."}
{"id": "P-06", "action": "applied", "reason": "The Task 2 command is now one `;`-joined line, bash only with PIPESTATUS in the same list, and the coordinator is told to start it detached because a foreground call with a time limit could kill the single run."}
```
