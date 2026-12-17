# Revision 1 log

- old package: TASK-WF-designSpecRegen-20261210-192102
- new package: TASK-WF-designSpecRegen-20261210-192803
- old plan sha256: cf850cb013f8ab0ffafd170d3a793dfc747a6a6b52061385f633355804acdc62
- review report: /home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/tasks/archive/TASK-WF-designSpecRegen-20261210-192102/artifacts/re-review-1.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 6, "note": 1}

## Fix map

# Fix map (workflow-reviser, fix cycle 1)

Reviser report: R1 added 147 bytes, deleted 0; R2 added 1, deleted 29 (counted by hand; the reviser has no shell). Medium and Note findings R3 to R9 left alone.

## Fix map

```fixmap-v1
{"id": "R1", "action": "applied", "reason": "Edited two Task 11 hunks, the final-leak-gate acceptance line and the 'table rows with command' procedure clause, so both write the canary token as `<canary prefix>` in the record and the gate's grep over $E can pass."}
{"id": "R2", "action": "applied", "reason": "Edited the last Task 11 acceptance line by deleting the `git status --porcelain` clause, leaving only the NFR-007 `git diff --name-only origin/integration...HEAD` check, which untracked `.dev/reflect/` folders no longer break."}
```
