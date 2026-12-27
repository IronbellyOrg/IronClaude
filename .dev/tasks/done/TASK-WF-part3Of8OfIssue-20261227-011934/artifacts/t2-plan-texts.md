# Task 2: plan_texts before and after, long dash, older fingerprints

## collect.plan_texts

Command: `uv run --no-project python /tmp/ic1673/p6/t2-texts.py`. It writes the plan.md of the last commit
(`git show HEAD:.dev/eval-workspaces/exp-claim-preflight/plan.md`) into a temporary folder, calls `collect.plan_texts` on it and on the changed plan.md, and compares.

```
type of the value: dict
repr length, plan.md of the last commit: 2619
repr length, changed plan.md: 2619
equal: True
exit code: 0
```

## Long dash

Lines of plan.md that hold U+2014 or U+2013: 0

## Older fingerprints named by the status paragraph

sha256 of the plan.md of the last commit (the text before this change): 4195e8ec75df0d511f6330db01c605d738aaf1872c2d294a124251da9eb7b164
.dev/tasks/done/TASK-WF-amendTheFrozenPl-20261226-223033/artifacts/plan.sha256: 4195e8ec75df0d511f6330db01c605d738aaf1872c2d294a124251da9eb7b164  .dev/eval-workspaces/exp-claim-preflight/plan.md
.dev/tasks/done/TASK-WF-subIssue1855Part-20261225-155530/artifacts/plan.sha256: b535e15be2703fc62e33cd682828a5fdf3aa3d2e396f77b258d01ac1b6fb2cce  .dev/eval-workspaces/exp-claim-preflight/plan.md

Date of the new entry and of the bracket in the status paragraph:
```
15:the entry of 2026-12-27 below
21:- 2026-12-25, one change
28:- 2026-12-26, one change
43:- 2026-12-27, one change
```
