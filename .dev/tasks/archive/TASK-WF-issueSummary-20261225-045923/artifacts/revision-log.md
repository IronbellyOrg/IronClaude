# Revision 1 log

- old package: TASK-WF-issueSummary-20261225-041602
- new package: TASK-WF-issueSummary-20261225-045923
- old plan sha256: c7fcfd5ebfb54acfabfef7a7709cab39725d065b3fb2ba349aa6a1258c9ca537
- review report: .dev/reflect/pre-TASK-WF-issueSummary-20261225-041602/REPORT.md
- finding_counts: {"blocking": 8, "label_high": 6, "medium": 10, "note": 0}

## Fix map

## Fix map

```fixmap-v1
{"id": "M1", "action": "applied", "reason": "Task 3 body now says an existing period archive or index is never overwritten (new numbered part, appended rows), with a new acceptance line that packs twice into one period."}
{"id": "M2", "action": "applied", "reason": "In Task 8 the unsaved-work list now covers local refs, the current commit even when detached, the reflog and stashes, 'fetched and clean' and the bundle use that one definition, and the first acceptance line has a test per kind."}
{"id": "M3", "action": "applied", "reason": "Task 3 body now skips any whole item with an untracked file or a secret scan hit, has a new test line, and narrows its skip-list acceptance line to paths a test or hook reads so that line can still pass."}
{"id": "M4", "action": "applied", "reason": "The first Task 5 acceptance line now uses git check-ignore -q with expected exit codes 1 and 0 and says this meets the issue's 'prints nothing'."}
{"id": "M5", "action": "applied", "reason": "Task 7 body now adds cases for removing one worktree's .dev checkout and then removing the worktree unforced, git clean inside a submodule, and orca worktree rm run by the coordinator while the executor halts."}
{"id": "M6", "action": "applied", "reason": "Task 9 body now names the .dev commit recorded at the merge base as the compare point, with a new acceptance line for a failed package committed after it."}
{"id": "M7", "action": "applied", "reason": "Task 11 body now reports unknown on any include key and puts --ignore-submodules=all on the new read, with a new acceptance line testing both."}
{"id": "M8", "action": "applied", "reason": "The Task 15 preflight list and saved archive now include modified and staged files, and the Task 7 body has the matching checkout case."}
```
