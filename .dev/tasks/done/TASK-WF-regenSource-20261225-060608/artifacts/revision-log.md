# Revision 2 log

- old package: TASK-WF-regenSource-20261225-060217
- new package: TASK-WF-regenSource-20261225-060608
- old plan sha256: ba9b96f3d000b4b03fe33946be711c82127973a6b80acc7acef94def17af93b7
- review report: .dev/reflect/rereview-regenSource-20261225-060217/review-3.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 4, "note": 1}
- route: medium

## Fix map

| Status | Result |
|---|---|
| DONE | Repaired the four Medium findings (M2 to M5) from the second plan review, one finding per edit. |
| NEXT | Run the final review of the repaired plan. |

**Candidate plan** (the only file I edited): `/tmp/sc-workflow-revise.2fjqp0w0/TASK-WF-regenSource-20261225-060608/TASK-WF-regenSource-20261225-060608.md`

**Delivery:** a launch-level guard hook blocked my `SendMessage` to `team-lead`, because this session may not message other agents. I did not retry or go around it, so this final output is the only copy of the report.

**Exact wording now fixed in the plan**
- **M2:** the "Never run Decide twice" bullet (line 34 of `refs/watch.md`, the coordinator's instructions for watching workers) will end "run `build` again: it returns that run folder or refuses." The phrase the tests require, "Never run Decide twice for one ask id", stays.
- **M4:** refusals for an unusable output folder or lock file end "Remove or rename that path, then run build again."
- **M5:** the refusal text holds "run build again" with no code marks.

**Bytes changed** (counted by hand, not with a tool)

| Finding | Added | Deleted |
|---|---|---|
| R2:M2 | 658 | 203 |
| R2:M3 | 963 | 220 |
| R2:M4 | 427 | 0 |
| R2:M5 | 166 | 2 |

I left the other findings alone. I ran no tests or code, and I have not graded the repaired plan.

## Fix map

```fixmap-v1
{"id": "R2:M2", "action": "applied", "reason": "The plan now changes the end of the old 'do not build again' bullet to exact new wording, and the constraint and acceptance lines that limit changes to refs/watch.md say the same."}
{"id": "R2:M3", "action": "applied", "reason": "Any link, an output folder that is not a folder and a lock file that is not a regular file are now refused run_dir_exists before the lock is taken, with test cases, acceptance and reference wording to match."}
{"id": "R2:M4", "action": "applied", "reason": "The output folder and lock file refusals now have their own exact closing sentence, the link tests check it, and the run folder next step is limited to run folder refusals."}
{"id": "R2:M5", "action": "applied", "reason": "The refusal text now holds 'run build again' without code marks, which is the same string the tests assert."}
```
