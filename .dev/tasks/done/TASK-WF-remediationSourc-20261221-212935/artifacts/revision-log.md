# Revision 2 log

- old package: TASK-WF-remediationSourc-20261221-212505
- new package: TASK-WF-remediationSourc-20261221-212935
- old plan sha256: d5bce28c9a5b6b3ce35ffe201cc00a5e47d5f460fdfa8ab8cc2cf8142aa82ffe
- review report: .dev/tasks/archive/TASK-WF-remediationSourc-20261221-212505/artifacts/re-review-2.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 4, "note": 2}
- route: medium

## Fix map

## Fix map

```fixmap-v1
{"id": "R2:F4", "action": "applied", "reason": "Edited Task 10 so not-saved and skipped paths join the dropped set and pass dropped_path_ok, Task 11 so that set is registered, and the Task 11 retire test so a not-saved gate log must be gone."}
{"id": "R2:F5", "action": "applied", "reason": "Edited the Task 6 acceptance bullet to require that table_row still prints the failed-lookup issue as #N UNKNOWN, adding no notes reader."}
{"id": "R2:F6", "action": "applied", "reason": "Edited Task 9 so a unit weighs its file count including nested .git files, and its acceptance so one nested unit over the limit is dropped whole."}
{"id": "R2:F7", "action": "applied", "reason": "Added one acceptance bullet under Task 1 for the end-to-end archive of a claimed worktree holding only the claim settings file and sync-dev output styles."}
```
