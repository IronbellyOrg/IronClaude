# Tier 1 reflection card (UC-1, pre)

Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-092429/source.md
Tasklist: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-092429/TASK-WF-issueSummary-20261203-092429.md
Executor class: sonnet slot (claude-gw-tier1b), source log-heuristic (the session that wrote the plan)
Codegraph: index_state stale (graph:stale), floor in use

## Coverage / acceptance

Coverage matrix: .dev/reflect/pre-issueSummary-20261203093237/coverage-matrix.yaml (11 inferred rows, 0 parsed, union coverage 0.91). Every row maps to a task except INF-010 (conditional, no change planned). INF-007 is partial: Task 10 prepares handover text, it does not change IronbellyOrg/run-evidence.

## Root cause / deviation candidates (self-found, unverified by a second reader)

- C1 ordering: Task 4 (`_rule3` replacement) reads the count of commits on no remote, but the allowlisted command for that (`git rev-list --count HEAD --not --remotes`) is only added in Task 5, which depends on Task 4.
- C2 mechanism guess: Task 2 decides whether an unreadable process is inside the worktree from `/proc/<pid>/cmdline`. Nothing was verified about what the `chrome-sandbox` entry exposes. The task records it as a shortcut.
- C3 unverified code fact: Task 6 assumes `git status --untracked-files=all` lists a nested repo as one directory path and that `classify_status` receives it as such.
- C4 unverified code fact: Task 7 builds the folder name from `folder_name`'s existing convention. That function was only partly read (the part after its first lines was not read).
- C5 option (a) is built although the decision is open; the plan states it as a constraint, which is correct, but Task 9 leaves `src/superclaude/core/WORKER-CONTRACT.md` unchanged.

## Structural / tech debt

- Task 8 carries the largest blast radius (remove_worktree step 3, `_apply_removal`, `_run_verb`), and holds three behaviours (reason removal, restore step, command-log scan test).
- Task 5 adds four new allowlist shapes in one task.

## Calibration

Calibrated by `confidence-calibrator` after this card is written (see reviewer-cards/t1-calibration.md).
