Issue 1674 part 08 (Refs IronbellyOrg/IronClaude#1674, the finding follow-ups experiment in `.dev/eval-workspaces/exp-finding-followups`), on branch `ironbelly/issue-1674-p08` cut from `origin/integration`.

Coordinator message, 2026-12-27: "PR 1986 is merged (6505f1c45), and 42c95942a9 is in integration. Start part 08. Condition of the merge: before any real or scored run, fix or test the write-through-a-link pattern on the .part writes (steps.py, collect.py, possibly score.py, issues.py, drafts.py). If a fix touches a frozen file, freeze again before any scored call and say so. Paid runs are authorized once the plan is approved. Plan it first and send the plan for approval before building. Work in this worktree on a new branch from origin/integration. File no follow-up issues. No local full test run: the hosted checks are the full gate. If your guard refuses a push, commit locally and send me the id. Never stage .claude or .dev/issues."

Requirements:
- Fix, test first, or test as safe, the write-through-a-link pattern on the `.part` writes of `steps.py`, `collect.py`, `score.py`, `issues.py` and `drafts.py`.
- Freeze again before any scored call, and say so.
- Then run the scored run and the result: Tasks 10, 11 and 12 of the approved plan `.dev/tasks/to-do/TASK-WF-planSource0708-20261227-064227/`, unchanged.
- Size budget: 2,104 of 2,200 counted lines. No installed command, skill, agent or hook changes. No follow-up issues. No local full test run. Commit locally when the guard refuses a push. Never stage `.claude` or `.dev/issues`. The experiment posts nothing to GitHub. Helpers are started without a session name. No Fable or Opus model is named.
