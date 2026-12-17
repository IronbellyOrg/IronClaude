# Revision 2 log

- old package: TASK-WF-designSpecRegen-20261210-192803
- new package: TASK-WF-designSpecRegen-20261210-193051
- old plan sha256: 4475f17eaf43a5e2be38148f93dbbe54d643f20abcf08326724b29981039425a
- review report: /home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/tasks/archive/TASK-WF-designSpecRegen-20261210-192803/artifacts/re-review-2.md
- finding_counts: {"blocking": 1, "label_high": 0, "medium": 7, "note": 2}

## Fix map

# Fix map (workflow-reviser, fix cycle 2)

Reviser report: N1 added 206 bytes, deleted 39 (counted by hand; the reviser has no shell). Medium and Note findings left alone.

## Fix map

```fixmap-v1
{"id": "N1", "action": "applied", "reason": "Constraints line 19 now sets E to .dev/tasks/to-do/<slug>/artifacts/evidence, the artifacts/evidence folder inside the directory that holds this plan file with <slug> its frontmatter slug, so no literal package id can go stale; the Task 1 setup sentence now checks that the directory two levels above $E holds this plan file before creating $E."}
```
