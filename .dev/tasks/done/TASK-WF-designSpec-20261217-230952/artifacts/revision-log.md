# Revision 1 log

- old package: TASK-WF-designSpec-20261217-221551
- new package: TASK-WF-designSpec-20261217-230952
- old plan sha256: 5c0088622cdfa4b2ab3c7db205328155f94924921c012ea173259dc35baf56a7
- review report: /home/coder/workspaces/worktrees/IronClaude/issue-1298/.dev/tasks/archive/TASK-WF-designSpec-20261217-221551/artifacts/reflect-pre/REPORT.md
- finding_counts: {"blocking": 3, "label_high": 1, "medium": 0, "note": 3}

## Fix map

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Hunks edited in Task 1 (row format, read-only wording, rows criterion, prefix-hash recompute criterion), Task 2 (extractor body, two criteria), Task 3 (80-line reading, open or answered as of the boundary, settlement, new settled-label criterion), Task 4 (recompute sentence, blocked criterion) and Task 30 (frozen-prefix clause); no criterion in Tasks 1 to 4 depends on an unchanged session-log folder or a whole-file hash of a growing log."}
{"id": "F2", "action": "applied", "reason": "Hunks edited in the Task 30 body (commit-plan.md paragraph: three commits, hunk split, five-path last commit, git show check, revert set, message rule) and the Task 30 criteria (new commit-plan.md partition bullet)."}
{"id": "F3", "action": "applied", "reason": "Hunks edited in the Task 29 body (listing commands now include git diff --cached --name-only), the Task 29 changed-path criterion (changed or untracked path, .dev/issues/ and .dev/brainstorms/ allowed) and a new Task 29 bullet (the submit step reruns the listing after staging against the list plus .dev/tasks)."}
```
