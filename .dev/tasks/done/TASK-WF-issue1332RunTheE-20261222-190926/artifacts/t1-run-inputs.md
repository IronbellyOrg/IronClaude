ready

# Run inputs for the paid relay suite (Task 1)

Recorded 2026-12-22 after `git fetch origin`. The base ref of the scratch worktree is `BASE_REF = "origin/integration"` (`tests/paid/harness.py` line 46); `changed_files()` in `tests/paid/overlay.py` copies only the difference from the merge-base, so this record proves the run is on current integration.

## Commit outputs

- `git rev-parse HEAD`: f7c1963696a890f0533447002aa50a54882effb0
- `git rev-parse origin/integration`: f7c1963696a890f0533447002aa50a54882effb0
- `git rev-list --count HEAD..origin/integration`: 0 (this checkout holds every commit of `origin/integration`)

## Difference outputs

- `git diff --stat origin/integration -- src tests`: empty
- `git status --short -- src tests`: empty

## Evidence folder

- Folder: `.dev/eval-runs/issue-1332-paid-run/` (git-ignored by `.gitignore` line 246, checked with `git check-ignore -v`)
- Entries in the folder: 0

## Inherited variables (the Task 2 command removes all seven anyway)

- IRONCLAUDE_PAID_CAP_USD: not set
- IRONCLAUDE_PAID_CAP_CALLS: not set
- IRONCLAUDE_PAID_ADMIT_USD: not set
- IRONCLAUDE_PAID_ADMIT_CALLS: not set
- IRONCLAUDE_PAID_MAX_FAILED_CASES: not set
- IRONCLAUDE_PAID_SPENT_USD: not set
- IRONCLAUDE_PAID_SPENT_CALLS: not set

## Host tools (`command -v superclaude uv make`)

- /usr/local/bin/superclaude
- /usr/local/bin/uv
- /usr/bin/make

## Not probed here

The session launchers and Orca are not probed by this task (the executing session's launch guard blocks those words); the coordinator's pre-run checks in `./artifacts/t2-run-command.md` do it. A missing Orca makes the suite fixture error, which Task 5 records as `error`.
