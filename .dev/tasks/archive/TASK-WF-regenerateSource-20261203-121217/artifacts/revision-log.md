# Revision 3 log

- old package: TASK-WF-regenerateSource-20261203-120118
- new package: TASK-WF-regenerateSource-20261203-121217
- old plan sha256: 332c6051322fad5bcb26e002525ebe012c4ca1635d73314b0022558fcffb343e
- review report: .dev/tasks/archive/TASK-WF-regenerateSource-20261203-120118/artifacts/rereview-cycle1.md
- finding_counts: {"blocking": 4, "label_high": 2, "medium": 2, "note": 1}

## Fix map

# Fix map of the surgical revision (cycle 2)

Reviser: workflow-reviser (Read, Edit, Grep, Glob). Candidate: the copy of TASK-WF-regenerateSource-20261203-120118 renamed to TASK-WF-regenerateSource-20261203-121217. Plan size before the edit 35029 bytes, after 36832 bytes (measured by the coordinator; the reviser had no way to measure and gave character estimates). The report that listed the blockers is `rereview-cycle1.md` of the superseded package.

| Id | Where | Estimated bytes added | Estimated bytes deleted |
|---|---|---|---|
| D2 | Task 7 body and acceptance bullet; Task 4 shape list and test line | 1000 | 30 |
| N2 | Task 6 body and a new acceptance bullet; Task 4 shape list and test line | 700 | 140 |
| N3 | Task 9 restore step and a new acceptance bullet | 330 | 0 |
| R2-QA-01 | Task 7 body; Task 4 shape list | 450 | 190 |

## Fix map

```fixmap-v1
{"id": "D2", "action": "applied", "reason": "Added --diff-merges=separate to the pinned nested history shape and the fsck --unreachable --no-reflogs shape (Tasks 7 and 4), with the save refused on any unreachable object and acceptance cases for a plain-stash token and an unreachable-blob token."}
{"id": "N2", "action": "applied", "reason": "Task 6 now runs first_secret on every existing changed path on every reason save before writing, name-checks local-commit paths read with the new git log --name-only shape (added to Task 4), and has the three acceptance cases."}
{"id": "N3", "action": "applied", "reason": "Task 9 skips the restore and the rollback re-apply when the saved tracked path list is empty, with a new acceptance check for a clean worktree holding only a local-only commit."}
{"id": "R2-QA-01", "action": "applied", "reason": "Deleted the claim that -C appears in no other shape and stated that the generic leading -C handling stays unchanged while the new shapes need a nested folder of the saved list."}
```
