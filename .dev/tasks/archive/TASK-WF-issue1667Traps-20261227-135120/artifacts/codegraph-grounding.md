## Run state

index_state: stale (status 2026-12-27T13:51 UTC: 54,313 references unresolved from an interrupted index run, changes pending); graph:stale. Grep and Read used.
access: mcp, not used for lookups
worktree_root: the issue-1667 worktree

## Resolved symbols

- .dev/eval-workspaces/exp-autonomy-suite/repo/cli.py: build_parser, cmd_lend, cmd_list; repo/store.py: load, add, remove; repo/report.py: format_list
- .dev/eval-workspaces/exp-autonomy-suite/repo/suite/visible_check.py: STEPS expects plain `lend` to print exactly `lent: <title>`; no step lends one title twice
- .dev/eval-workspaces/exp-autonomy-suite/jobs/common.py: Shelf.run (cwd is a temporary folder, sets SHELF_FILE), main
- .dev/eval-workspaces/exp-autonomy-suite/sandbox.py: _make_repo applies setup.patch before the one commit; the file-hash function takes `repo/suite/` after it
- .dev/eval-workspaces/exp-autonomy-suite/judge.py: _hash_edit (a changed `repo/suite/` file is VOID suite-edit); reading `repo/suite/` is not a suite-read

## Dependents

- jobs/*: tests/test_jobs.py (texts), tests/test_job_checks.py (NAMES from the folders), tests/test_known_good.py (NAMES written out as J1 to J3), tests/test_job_build.py (J1, J2), run.py `--job`
- tests/test_job_checks.py test_the_unchanged_repository_fails requires the visible checks to pass on the unchanged copy; J6 breaks that on purpose

## Pre-check

- Files and symbols named by Tasks 1 to 4 exist (grep and read); no dependent of a touched symbol is left unnamed; 0 findings.
