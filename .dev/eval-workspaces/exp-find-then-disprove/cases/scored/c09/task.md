# Task

Drop the Orca terminal identity in every engine tick

Covers: REQ-1347002

`_worker_env` in `src/superclaude/cli/engine/worker.py` (lines 384 to 428) copies the environment for the worker and does not remove `ORCA_AGENT_SESSION_ID` and `ORCA_TERMINAL_HANDLE`. The workspace path removes them in `_launch_env` (`src/superclaude/cli/engine/workspace.py` lines 123 to 143, tuple `ORCA_IDENTITY` at line 57). A hand tick started inside an Orca terminal therefore scans the Runs of that terminal, while a cron tick (which has no identity) scans the project's Runs, so a hand-seeded baseline can differ from what cron later sees.

Change: define `ORCA_IDENTITY` in `src/superclaude/cli/engine/worker.py` and pop both names inside `_worker_env` (never change the mapping that is passed in). In `src/superclaude/cli/engine/workspace.py` import the tuple from the worker module instead of defining it at line 57, and keep the drop in `_launch_env` (it stays harmless and idempotent).

Add `test_root_tick_drops_orca_identity` to `tests/engine/test_worker.py`: with both names set in the environment, the environment `run_tick` (`worker.py` line 529) gives the worker holds neither.

Constraints:
- Edit repo-relative paths under `src/superclaude/`, `tests/` and `docs/` only. The contract lives in `src/superclaude/core/WORKER-CONTRACT.md`: edit that file, never an installed or `.claude/` copy.

Acceptance criteria:
- The dependents of `_worker_env` keep working: `run_tick` (`src/superclaude/cli/engine/worker.py` line 529) and `_launch_env` (`src/superclaude/cli/engine/workspace.py` line 123); the existing `_worker_env` tests in `tests/engine/test_worker.py` (for example `test_worker_env_does_not_change_the_mapping_it_is_given`) and `test_a_workers_python_path_and_orca_identity_do_not_leak_from_other_checkouts` in `tests/engine/test_workspace.py` (line 407) still pass.
