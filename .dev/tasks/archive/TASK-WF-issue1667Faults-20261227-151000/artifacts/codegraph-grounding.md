## Run state

index_state: stale (interrupted index run); graph:stale. Grep and Read used.

## Resolved symbols

- .dev/eval-workspaces/exp-autonomy-suite/sandbox.py `_install_workflow`: exports src/superclaude at one commit, applies at most one patch there, refuses two with E-PATCH; `build`
- .dev/eval-workspaces/exp-autonomy-suite/run.py `main`, `job --patch` (one value; a second silently replaces the first), `run_job`
- .dev/eval-workspaces/exp-autonomy-suite/judge.py `_fault_loaded` (searches session files for the `marker` of fault.json), `REASONS`
- .dev/eval-workspaces/exp-autonomy-suite/tests/test_workflow_copy.py: a patch that does not apply, a second patch
- plugins/superclaude/: no tracked file on integration (commit 6f1f7e73ba retired the plugin copy)

## Dependents

- tests/test_standin.py, test_steps.py, test_limits.py, test_known_good.py call run_job or main; test_sandbox.py and test_workflow_copy.py call build

## Pre-check

- Files and symbols named by Tasks 1 to 3 exist (grep and read), apart from the new ones they add.
