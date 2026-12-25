# Revision 4 log

- old package: TASK-WF-planInput2-20261225-063203
- new package: TASK-WF-planInput2-20261225-072231
- old plan sha256: ce5d2fdd01e5c9eb14509713389f44e189184576a5e7789dd1cf6b3d09ce3ec2
- review report: .dev/reflect/pre-issue1264-20261225063817/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 3, "note": 1}

## Fix map

| Status | Result |
|---|---|
| DONE | Repaired both blocking findings (M-01, M-02) on the candidate copy. I have not graded it. |
| NEXT | The team lead has the repaired copy re-reviewed. |

The repaired plan is `/tmp/sc-workflow-revise.318p7uk0/TASK-WF-planInput2-20261225-072231/TASK-WF-planInput2-20261225-072231.md`. A launch guard (a hook that limits what this session may start or message) blocked my message to the team lead, so this reply is the only copy of the result. I did not try another way to send it.

**Size:** 23464 bytes before, 25582 bytes after. A replaced passage counts in full as both deleted and added. No lines were added or removed, so line numbers are unchanged.

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| M-01: the plan's false-alarm count came from a script that cut long lines | 1595 | 869 |
| M-02: the plan promised more wake-ups than the unchanged change watcher gives | 1603 | 211 |

**Not checked:** I cannot run commands, so the corrected count script has not been written or run. The figures of 9 marked loops and 0 false alarms come from the review's recount file. The Task 3 heading still ends "and wake once", because neither finding named it.

## Fix map

```fixmap-v1
{"id": "M-01", "action": "applied", "reason": "Changed line 24 (count figures in Constraints), line 36 (Task 1 copies only the findings file, writes a corrected script, reruns it and says what the outputs replace), lines 41, 48 and 50 (Task 1 acceptance criteria) and line 90 (deleted the false-mark shape label from the Task 3 case)."}
{"id": "M-02", "action": "applied", "reason": "Changed line 15 (Goal narrowed to what the watcher does), line 83 (wake limits added to Task 3's printed limits) and line 106 (Task 4 engine guide note rewritten with the two-scan condition, the no-wake cases and the second wake)."}
```
