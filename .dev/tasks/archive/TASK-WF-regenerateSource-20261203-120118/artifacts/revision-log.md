# Revision 2 log

- old package: TASK-WF-regenerateSource-20261203-095536
- new package: TASK-WF-regenerateSource-20261203-120118
- old plan sha256: 2dd89b089eec3ac5243d173753af0583a04fb6584590c33d0f1d37decb756acf
- review report: .dev/tasks/archive/TASK-WF-regenerateSource-20261203-095536/artifacts/rereview-report.md
- finding_counts: {"blocking": 10, "label_high": 5, "medium": 11, "note": 4}

## Fix map

# Fix map of the surgical revision (cycle 1)

Reviser: workflow-reviser (Read, Edit, Grep, Glob). Candidate: the copy of TASK-WF-regenerateSource-20261203-095536 renamed to TASK-WF-regenerateSource-20261203-120118. Plan size after the edit: 35029 bytes (the reviser had no way to measure sizes; the per-id byte counts below are its estimates).

| Id | Task | Bytes added (estimate) | Bytes deleted (estimate) |
|---|---|---|---|
| D1 | 6 | 520 | 0 |
| D2 | 7 | 420 | 95 |
| D3 | 2 | 220 | 0 |
| D4 | 8 | 325 | 0 |
| D5 | 9 | 270 | 40 |
| R2-01 | 6, 8 | 480 | 0 |
| R2-02 | 4 | 325 | 70 |
| R2-03 | 3, 5, 9 | 250 | 0 |
| R2-07 | 8 | 500 | 0 |
| R2-08 | 11 | 130 | 0 |

Judgment calls reported by the reviser: D2 scans all refs, the reflog and the stash with the pinned shape `git -C <nested folder> log -p --all --reflog --no-ext-diff --no-textconv`; unreachable objects that no reflog entry points to are not scanned (the "refuse when unreachable objects exist" option was not added). R2-03: `_one_worktree` passes `args.apply` into `assess` so a dry run skips the fetch. R2-07: the process check sits in Task 8's archive branch and reuses the `ProcScan` already passed to `assess`.

## Fix map

```fixmap-v1
{"id": "D1", "action": "applied", "reason": "Task 6 scans both patches' bytes with SECRET_CONTENT_RES on every reason save before they are written to the partial folder, with a token-in-tracked-edit acceptance case."}
{"id": "D2", "action": "applied", "reason": "Task 7 scans history with the pinned shape git -C <nested folder> log -p --all --reflog --no-ext-diff --no-textconv in the original nested folder, with a non-current-ref and stash token case."}
{"id": "D3", "action": "applied", "reason": "Task 2 records an unreadable cmdline as unreadable (not empty) and keeps the worktree, with an acceptance check."}
{"id": "D4", "action": "applied", "reason": "Task 8 wires the archive branch of _one_worktree to pass reason to archive_worktree under --apply only, and adds an archive --as abandoned --apply through main acceptance case."}
{"id": "D5", "action": "applied", "reason": "Task 9 now expects the branch kept as not fully merged while the bundle holds a local-only commit, and gone when there is none."}
{"id": "R2-01", "action": "applied", "reason": "Tasks 6 and 8 make an empty patch an explicit outcome (no file, none in the manifest, no apply --check) with acceptance cases for only local commits and only unstaged edits."}
{"id": "R2-02", "action": "applied", "reason": "Task 4 lists the four exact git apply write shapes, including --cached and --reverse --cached, each limited to a patch file in the evidence folder, with an acceptance case."}
{"id": "R2-03", "action": "applied", "reason": "Task 5 runs git fetch --prune origin only with --apply (a dry run reads the last fetched refs and says so), and Tasks 3 and 9 forbid any fetch in a dry run."}
{"id": "R2-07", "action": "applied", "reason": "Task 8's archive branch applies rule 6's process check (not the nested-checkout keep) under a reason, with an acceptance test using a fake proc root."}
{"id": "R2-08", "action": "applied", "reason": "Task 11's handover script prints archive <worktree> --as <label> --apply, and an acceptance check pins it."}
```
