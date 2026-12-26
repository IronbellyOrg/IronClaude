# Revision 1 log

- old package: TASK-WF-plan06CommandTes-20261226-075914
- new package: TASK-WF-plan06CommandTes-20261226-090411
- old plan sha256: 677985c89ad86355abde8f29b76b47f43d1d554f69485fb466173d9bb5c534a1
- review report: .dev/reflect/pre-plan06CommandTes-20261226081000/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 0, "medium": 0, "note": 5}
- changed sections: Constraints, Task 1, Task 2, Task 3, Task 8

## Fix map

The three blocking findings are repaired on the candidate plan (command tests of the evaluation harness, part 06 of issue 1763). It has not been re-reviewed.

| Status | Result |
|---|---|
| DONE | Repaired all three blocking findings. |
| DONE | Edited only `/tmp/sc-workflow-revise.zsbosfd5/TASK-WF-plan06CommandTes-20261226-090411/TASK-WF-plan06CommandTes-20261226-090411.md`. |
| NEXT | Re-review the candidate. |

**Size:** 43874 bytes before and 45131 after, a net gain of 1257 (measured).

| Finding | Added | Deleted | Net |
|---|---|---|---|
| Interrupt test evidence could not show the test names (B1) | 1104 | 716 | +388 |
| "Only allowed files changed" check had holes (B2) | 1805 | 1084 | +721 |
| Two sync commands could not share one evidence file (B3) | 268 | 120 | +148 |

"Added" and "deleted" count whole replaced passages by hand. They agree with the measured net for each finding.

- **One change from the report's suggested fix (B2):** the check on staged task records accepts any earlier archived plan of this part (`.dev/tasks/archive/TASK-WF-plan06CommandTes-*`), not only the first one. The plan this candidate replaces will be archived too, so the report's wording could fail a correct change.
- **Seen but not touched:** line 29 of the candidate still labels evidence files with the replaced plan's id (ending `075914`), while the candidate's own id ends `090411`.
- **Not sent by message:** a hook (`launch-level-guard.sh`) blocked my `SendMessage` to the team lead, so this reply is the only report. I did not try another route.
- **Not checked:** nothing was run, so the new test, git and `make` commands are untried.

## Fix map

```fixmap-v1
{"id": "B1", "action": "applied", "reason": "Task 2 case ids (line 77) are now lower case, the Task 3 proof paragraph (line 117) captures with kind pytest and -v -rfEp, and the red and green criteria (lines 120 and 121) name the summary lines that must appear."}
{"id": "B2", "action": "applied", "reason": "The Task 1 status bullet and criterion (lines 45 and 60), the Task 8 command list and files paragraph (lines 258 and 260) and the last two criteria (lines 269 and 270) now compare tracked files against HEAD and list every untracked file at start and end."}
{"id": "B3", "action": "applied", "reason": "The full-checks constraint (line 32), the Task 8 command list (line 258) and the sync criterion (line 266) now run make sync-dev and make verify-sync as two captures, t8-sync.md and t8-verify-sync.md."}
```
