# Revision 1 log

- old package: TASK-WF-issue1549ScPrSub-20261219-211455
- new package: TASK-WF-issue1549ScPrSub-20261219-215229
- old plan sha256: bcdffed95b9538c8b2dd4acefd0e275934ea92629ff2b36dbd2ecb819275eb43
- review report: .dev/reflect/pre-issue1549-20261219212000/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 5, "note": 1}

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Task 6, the hunk from 'and leaves the PR Ready' to 'Probe bullet': the window keeps the status instead of sending clean, a stream named missing is dropped from the window's in-scope list, an out-of-lines window finding gets the Step 1 reply and does not count, and a re-draft at the cap is final (redraft_without_progress)."}
{"id": "F2", "action": "applied", "reason": "Task 6 Step 1, two hunks: the 'Wave 3 ... in_diff false' test is replaced by comparing the thread's path, line and body code with the changed lines of the diff, with no in_diff; and the parenthesis after 'so it does not hold' says a router-lowered finding counts at the lowered tier and a Low one is report-only."}
{"id": "F6", "action": "applied", "reason": "Task 6 Step 1 hunk 'also at the round cap, so a cap or a missing review releases only when every finding left is Low, unverified or out of lines' (the smaller option: limit the release), plus the Task 3 first-test hunk that now sets threads_blocking=0 to match."}
```
