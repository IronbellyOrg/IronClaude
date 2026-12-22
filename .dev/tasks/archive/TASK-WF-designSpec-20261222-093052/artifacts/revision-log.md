# Revision 1 log

- old package: TASK-WF-designSpec-20261222-082824
- new package: TASK-WF-designSpec-20261222-093052
- old plan sha256: 8caed80c4584dbf40673303ddd819fa47206cfbe1b265189b8a18642ec1caa3f
- review report: /home/coder/workspaces/worktrees/IronClaude/issue-1301/.dev/tasks/archive/TASK-WF-designSpec-20261222-082824/artifacts/reflect-pre/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 3, "note": 10}

## Fix map

# Fix map (blocking pass, reviser output)

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Changed the Constraints layout-contract hunk, the Task 1 `headings after Priority` message hunk, and the Task 7 and Task 8 `Pick-up note` acceptance bullets so the closing set counts non-wrapper level-2 (`##`) headings only, leaving out `###` headings and full-line bold labels while bold labels stay in criteria-source detection."}
{"id": "F3", "action": "applied", "reason": "Changed the Task 13 acceptance bullet from `git diff --name-only origin/integration...HEAD` to `git diff --name-only origin/integration` plus `git status --short`, so the scope gate checks the working tree and untracked files and can fail."}
```

Bytes: F1 +349 added, 0 deleted; F3 +179 added, 7 deleted; net +528 (ASCII, reported by the reviser; no size measured before or after).
Checks made by the coordinator after the reviser returned: ids in the fix map equal the brief's ids (F1, F3); sha256 of the original plan and of the review report unchanged; checkout content digest unchanged (the submodule part of the digest could not be run: the launch guard blocks the submodule subcommand, so only tracked and untracked files were hashed).
