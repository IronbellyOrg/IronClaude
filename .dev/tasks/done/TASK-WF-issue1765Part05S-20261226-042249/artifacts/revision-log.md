# Revision 2 log

- old package: TASK-WF-issue1765Part05S-20261226-041617
- new package: TASK-WF-issue1765Part05S-20261226-042249
- old plan sha256: d8ff8917602da459639a92f159ccc4175326bf9d38f7d85899667720400dc06d
- review report: .dev/reflect/rereview-TASK-WF-issue1765Part05S-20261226-0430/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 6, "note": 1}
- changed sections: Constraints, Task 1, Task 2, Task 6, Task 7
- route: medium

## Fix map

Medium repair pass done: all six listed findings are applied to the plan copy. I claim no PASS and ran no test. A launch guard blocked my message to the team lead, so this reply is the only report.

File edited (the only one): `/tmp/sc-workflow-revise.i8z9ahtv/TASK-WF-issue1765Part05S-20261226-042249/TASK-WF-issue1765Part05S-20261226-042249.md`

Bytes added and deleted, counted by hand from the replaced text:

| Finding | What it covers | Added | Deleted |
|---|---|---|---|
| R2:F2 | guard in the test for keeping raw worker output | 80 | 1 |
| R2:F3 | second fake worker launcher in the run-input tests | 59 | 1 |
| R2:F4 | acceptance line for the document edits | 78 | 21 |
| R2:F5 | caller notice about the real end-to-end script | 290 | 117 |
| R2:F6 | naming the passing tests in the failing-run evidence | 101 | 0 |
| R2:F7 | two tests for refused runs | 578 | 4 |

Two things to know, neither edited:
- **The R2:F6 repair has a limit.** The evidence summary is capped at 1000 lines, and passing-test names are filled in last (`/home/coder/workspaces/worktrees/IronClaude/issue-1765/src/superclaude/cli/evidence/summarize.py:745-806`). Very long failure traces could push them out.
- **A stale name remains.** The evidence command in the plan's Constraints still names the archived first plan (`TASK-WF-issue1765Part05S-20261226-031152`) as owner. No listed finding covers it.

```fixmap-v1
{"id": "R2:F2", "action": "applied", "reason": "The raw-retention bullet now points at line 91 and says the guard at lines 89 to 90 lets SystemExit through."}
{"id": "R2:F3", "action": "applied", "reason": "The run-inputs bullet now also changes the fake dispatch at lines 411 to 420."}
{"id": "R2:F4", "action": "applied", "reason": "The acceptance line now asks all five codes of the exit code table and 0, 1, 2 and 3 of the two global lines, which changes fewer lines than editing both edit lines."}
{"id": "R2:F5", "action": "applied", "reason": "The caller notice now says the script only runs pytest and names the three exit-0 assertions at lines 338, 369 and 386 as follow-up."}
{"id": "R2:F6", "action": "applied", "reason": "The evidence constraint now requires -rA on each failing run."}
{"id": "R2:F7", "action": "applied", "reason": "A refused new run test (Task 1) and a refused resume test (Task 2) were added, both marked as passing today and named in their task's fail log line."}
```
