# Revision 2 log

- old package: TASK-WF-buildSubIssue188-20261225-212851
- new package: TASK-WF-buildSubIssue188-20261225-213306
- old plan sha256: f287830f35d9479f6f2efe8c08f36a707d53fc2e748acbea34e6a4a60de79a0b
- review report: .dev/reflect/rereview-buildSubIssue188-20261225213500/rereview-3.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 5, "note": 1}
- route: medium

## Fix map

| Status | Result |
|---|---|
| DONE | Repaired all five medium findings (M2 to M6 of the second review) in the candidate plan. |
| NEXT | The candidate still needs its final review. I have not graded it. |

**Candidate:** `/tmp/sc-workflow-revise.zllczsqp/TASK-WF-buildSubIssue188-20261225-213306/TASK-WF-buildSubIssue188-20261225-213306.md`

**Message not sent:** a launch guard blocked my message to the team lead, because this session may not message other agents. I did not work around it, so this reply is the only copy of the result.

| Finding | Bytes added | Bytes deleted |
|---|---|---|
| R2:M2 (findings named only by a status line were lost) | 882 | 346 |
| R2:M3 (skip patterns could drop delivered files) | 500 | 108 |
| R2:M4 (one place could be counted as two) | 335 | 48 |
| R2:M5 (the counter's limits were not stated) | 442 | 0 |
| R2:M6 (why a passed repair cannot count twice) | 188 | 0 |

- **One choice I made:** when a finding gives an absolute file path, the plan now reports `unknown` instead of converting the path. The finding allowed either.
- **Left alone:** one test line in the table task already had `.dev/tasks/to-do/<package>/` paths before this pass. I added none.
- **Not checked:** I counted the bytes by hand, and nothing was run.

## Fix map

```fixmap-v1
{"id": "R2:M2", "action": "applied", "reason": "The next_fix paragraph and its two rules now take review-1.md plus the repair files and look up open or regressed status ids, with matching changes to the counting words, the Task 3 test and the Task 4 call."}
{"id": "R2:M3", "action": "applied", "reason": "The Task 1 pattern rule now stops * at folder separators, the Task 4 exclude list uses * and ** anchored to the package folder, and the exclude test keeps a deeper progress.md and drops a deeper retry record."}
{"id": "R2:M4", "action": "applied", "reason": "The place rule in Task 3 now cuts the at= value at the first colon and gives unknown for an absolute path, in the rule text, both unknown conditions and the line-number test."}
{"id": "R2:M5", "action": "applied", "reason": "A new Constraints bullet states what the counter cannot see, and the Task 4 output paragraph and table-log criterion require that sentence under the table."}
{"id": "R2:M6", "action": "applied", "reason": "One sentence in the Task 4 bullet about files that are not read says why a passed second-round repair cannot be counted twice for a listed case."}
```
