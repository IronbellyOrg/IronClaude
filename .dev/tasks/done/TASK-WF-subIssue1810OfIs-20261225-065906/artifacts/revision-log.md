# Revision 2 log

- old package: TASK-WF-subIssue1810OfIs-20261225-065457
- new package: TASK-WF-subIssue1810OfIs-20261225-065906
- old plan sha256: 3143507430c63780e1761fabf377e320c64e67e255fbba24a037b4f5b33cccbd
- review report: .dev/reflect/rereview-TASK-WF-subIssue1810OfIs-20261225-065457/rereview-1.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 5, "note": 4}
- route: medium

## Fix map

All five medium findings are fixed in the candidate plan. I have not graded the result.

Plan file: `/tmp/sc-workflow-revise.3zfu0zw8/TASK-WF-subIssue1810OfIs-20261225-065906/TASK-WF-subIssue1810OfIs-20261225-065906.md`

| Status | Result |
|---|---|
| DONE | Edited only that file. No new headings, checkboxes or numbered lists. |
| DONE | The byte counts below are counted by hand on the replaced text, not measured. |
| NEXT | The team lead runs the re-review. |

| Finding | What changed | Bytes added | Bytes deleted |
|---|---|---|---|
| Close markers ending in a line break were untested (F2) | Tasks 3 and 6 now test them | 165 | 0 |
| A new test could go in a file the pass command skips (F3) | Removed that file choice | 5 | 35 |
| Resume tests could not compare prompts (F4) | Task 6 names a transport kind that builds a prompt | 181 | 70 |
| A test file was missing from a pass command (F6) | Added it | 35 | 0 |
| The resume refusal listed only one of three bad marker kinds (F8) | Task 6 now lists all three | 118 | 25 |
| **Total** | | **504** | **130** |

A launch-level safety hook blocked my message to the team lead, because this session may not message other agents. I did not try another route, so this reply is the only report.

## Fix map

```fixmap-v1
{"id": "F2", "action": "applied", "reason": "Task 3 and the Task 6 resume test now both name a close marker ending in a line feed and one ending in a carriage return."}
{"id": "F3", "action": "applied", "reason": "Dropped test_preflight.py as a choice for the manifest test, so it lands in test_resume_context.py, which the t5-pass command runs."}
{"id": "F4", "action": "applied", "reason": "Task 6 resume tests now use the openai_compat transport kind with model calls isolated, because a stub resume builds no prompt (checked at commands.py line 2747)."}
{"id": "F6", "action": "applied", "reason": "Added tests/swarm/test_inv_suite.py to the t6-pass command."}
{"id": "F8", "action": "applied", "reason": "Task 6 now lists the resume refusal for all three bad close-marker kinds, each leaving done.json unchanged."}
```

Skipped: the note-level findings, as instructed. No tests were run, since this pass only edits the plan.
