# Codegraph grounding

## Run state

- index_state: stale (token graph:stale)
- access mode: Grep, Glob and Read floor; no codegraph lookup was used in this run
- note: the readiness check was done once earlier in this session and was not repeated

## Resolved symbols

Read in this run: the fixtures in tests/worktree_cleanup/conftest.py (wc, runner_cls, throwaway_repo, local_origin_repo, evidence_bare, never_run_runner, git_in), the local fixture case in tests/worktree_cleanup/test_archive.py, and Runner.run and Runner._execute in scripts/worktree_cleanup.py (standard input bytes are already supported). Other symbols are inherited from the previous packages.

## Dependents

Named per task in the plan (Acceptance criteria lists the callers and tests that must keep working).

## Pre-check

Not run as a separate step. The probe of git bundle create with a dash output could not run in this launched session (the launch guard blocks git commands with the words commit and push), so the plan keeps a stop-and-say rule if the installed git does not accept it.
