# Codegraph grounding

## Run state

- index_state: stale (token graph:stale)
- access mode: Grep, Glob and Read floor; no codegraph lookup was used in this run
- note: this run is a regenerate of an already grounded package; the readiness check was done once earlier in the session and was not repeated

## Resolved symbols

Inherited from the previous package (TASK-WF-regenerateSource-20261203-121217), read from scripts/worktree_cleanup.py before the plan was written: classify_status, scan_processes, Runner.check_allowed, _check_git, archive_worktree, remove_worktree, _one_worktree, assess, RuleInputs, decide, first_secret, SECRET_CONTENT_RES, SECRET_NAME_RE.

## Dependents

Named per task in the plan (Acceptance criteria lists the callers and tests that must keep working).

## Pre-check

Not run as a separate step; the six open blockers of the previous review were fixed in the source (Revision 4) and carried into the plan.
