# Revision 2 log

- old package: TASK-WF-part01Regen-20261226-225414
- new package: TASK-WF-part01Regen-20261226-233406
- old plan sha256: 058abc977d750ee134332f374af81fb2b73eeccf24c7d6fbafe538bd3a5b3476
- review report: .dev/reflect/pre-TASK-WF-part01Regen-20261226-225414/REPORT.md
- finding_counts: {"blocking": 7, "label_high": 2, "medium": 6, "note": 2}
- changed sections: Constraints, Task 1, Task 4, Task 6, Task 7, Task 10

## Fix map

I repaired all seven blocking findings (N1 to N7) on the candidate plan. I have not given it a PASS, and nothing was run. My attempt to send this to `team-lead` was blocked by the launch-level guard hook (it forbids this session from messaging agents), so it is returned here only.

| Status | Result |
|---|---|
| DONE | Edited only `/tmp/sc-workflow-revise.vua83qm7/TASK-WF-part01Regen-20261226-233406/TASK-WF-part01Regen-20261226-233406.md`. |
| NEXT | Review the repaired plan again. |

The file was 46,543 bytes before and is 49,566 bytes after (3,382 added, 359 deleted).

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| N1: the keep list misses paths that tests and scripts read | 902 | 257 |
| N2: a restored file is still staged as deleted | 700 | 32 |
| N3: a log named only by a record inside an archive can be deleted | 315 | 0 |
| N4: the weekly index ignores the 200,000-byte commit limit | 216 | 2 |
| N5: a stopped run can pack items twice | 636 | 0 |
| N6: the "nothing newly added" check has no starting state | 309 | 0 |
| N7: the lower-count check fails on a very small run | 304 | 68 |

The change in file size for each finding was measured; I counted the deleted bytes by hand.

One consequence of the N1 repair: `scripts/reflect_verdict_replay.py` reads every review record under `.dev/reflect` whose folder name starts with `pre-`. Those records are now kept, so packing that folder will save much less.

## Fix map

```fixmap-v1
{"id": "N1", "action": "applied", "reason": "The Task 1 'Keep list' paragraph now has EXTRA_KEEP hold paths or wildcard patterns filled before any dry run, and a new Task 1 acceptance bullet tests the review folders built from pieces and the pre-* scan."}
{"id": "N2", "action": "applied", "reason": "The Task 6 and Task 10 restore steps now run git restore --staged on the restored paths, each task has a new no-staged-deletion bullet, the Task 6 working-tree bullet excepts restored items, and the Constraints line on always staging .dev/tasks now agrees with exact staging."}
{"id": "N3", "action": "applied", "reason": "The Task 7 'Frozen records' paragraph now includes frozen records inside .zip and .tgz files, read as bytes, and the Task 7 'Archive tests' bullet tests a bare file name match in each."}
{"id": "N4", "action": "applied", "reason": "The Task 1 'Order for each part' paragraph adds the 200,000-byte index limit, a new Task 1 bullet tests the move to a second index, and the Task 4 classifier acceptance bullet names the byte limit."}
{"id": "N5", "action": "applied", "reason": "The Task 1 'Rerun rule' paragraph now handles items that are in a part but have no index row, and a new Task 1 acceptance bullet tests a stop between naming the part and writing its rows."}
{"id": "N6", "action": "applied", "reason": "The Constraints 'Baseline rule' now saves the status output itself, Task 6 and Task 10 record it before their first run, and the Task 6 newly-added bullet compares with it."}
{"id": "N7", "action": "applied", "reason": "The Task 6 lower-count acceptance bullet now requires a lower count or byte total only when the run removed more than was added, and otherwise requires the reason."}
```
