# Revision 1 log

- old package: TASK-WF-remediationSourc-20261221-002142
- new package: TASK-WF-remediationSourc-20261221-012341
- old plan sha256: 4fcf6640214c894f9940ab2fe4ed94d7e1eb3eca26e5a46798da010896c14257
- review report: /home/coder/workspaces/worktrees/IronClaude/issue-1348/.dev/reflect/pre-TASK-WF-remediationSourc-20261221-002142-20261221002551/REPORT.md
- finding_counts: {"blocking": 0, "label_high": 0, "medium": 3, "note": 8}
- route: medium

## Fix map

```fixmap-v1
R1:F1 applied: added one Task 6 acceptance bullet that lists only the five source files in `git status --short`, ignoring `.dev/`, caches, `.claude/` copies and the test log.
R1:F2 applied: added one Task 6 acceptance bullet that runs `uv run mypy` on the three changed test files and checks only lines `git diff -U0` shows as added.
R1:F3 applied: added a prose `## Pull request note` section after Task 6, outside every acceptance block, that gives the partial-report sentence for the submit step.
```
