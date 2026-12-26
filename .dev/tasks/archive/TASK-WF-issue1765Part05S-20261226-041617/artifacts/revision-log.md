# Revision 1 log

- old package: TASK-WF-issue1765Part05S-20261226-031152
- new package: TASK-WF-issue1765Part05S-20261226-041617
- old plan sha256: 010c3a19ef3daccbc062eb580ba57cbb892ccde08333dcbc3325c76b13963ec3
- review report: .dev/reflect/pre-TASK-WF-issue1765Part05S-20261226032525/REPORT.md
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 6, "note": 5}
- changed sections: Task 1, Task 3

## Fix map

| Status | Result |
|---|---|
| DONE | Repaired the one blocking finding (F1) on the plan copy: the reused-folder test and the order test now sit in Task 1, where they can fail before the change. |
| NEXT | A separate reviewer re-checks the repaired copy. I have not passed it myself. |

**File edited (the only one):** `/tmp/sc-workflow-revise.zuz1bbj1/TASK-WF-issue1765Part05S-20261226-041617/TASK-WF-issue1765Part05S-20261226-041617.md`

**Size:** 25111 bytes before, 25169 after. For F1: 1174 bytes added and 1116 deleted (net +58). The moved text counts in both.

**One change beyond the lines F1 names:** Task 3's "Source:" line cited the source rows for these two tests, so I moved that citation to Task 1.

**Not checked:** no test was run. The other findings (F2 to F12) are untouched.

**Delivery:** a launch guard blocked my attempt to send this to `team-lead` with `SendMessage`, so this reply is the only copy. I did not try another way to send it.

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Changed hunks (current line numbers): Task 1 Source line 39 now cites the two test rows, the reused-folder and order bullets moved whole to lines 50-51, the line 65 fail log names the reused-folder success case, the line 66 pass list adds tests/swarm/test_done_sentinel.py, and in Task 3 the title (line 93), Source line (line 97), the two moved bullets and the line 109 fail-log clause were cut, leaving the failed-start tests to fail first there."}
```
