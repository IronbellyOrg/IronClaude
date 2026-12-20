# Revision 1 log

- old package: TASK-WF-remediationSourc-20261219-224742
- new package: TASK-WF-remediationSourc-20261219-233253
- old plan sha256: 2d16c331de46e535db294cfc825f6d2d206befb09f778032f32350f67db68fa3
- review report: /home/coder/workspaces/worktrees/IronClaude/issue-1552/.dev/reflect/pre-remediationSourc-20261219225528/REPORT.md
- finding_counts: {"blocking": 2, "label_high": 0, "medium": 2, "note": 1}

## Fix map

```fixmap-v1
{"id": "F1", "action": "applied", "reason": "Edited the `- Final regression commands` bullet in `## Constraints` so `make sync-dev` runs before the first test command and the trailing 'needs make sync-dev first' note on `make verify-sync` is removed."}
{"id": "F2", "action": "applied", "reason": "Replaced Task 3's `git diff --name-only` acceptance bullet with a `git status --porcelain` check that lists `.claude/settings.json` and, filtered to the four allowed files plus `.dev/` paths, prints nothing, so it works whether or not the file is staged."}
```
