# Codegraph grounding: TASK-WF-part06Source-20261226-084437

## Run state

- index_state: fresh (6905 files, 0 changes since the index was built, no index job running)
- access: mcp
- checked_at: 2026-12-26T08:45Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
- commit read: 14e7011bc
- graph tokens: none

## Resolved symbols

Every range below was Read at commit 14e7011bc after the graph located it.

- `src/superclaude/cli/swarm/tmux.py`: `is_tmux_available` 93 to 105; `session_name` 108 to 121; `has_session` 124 to 135 (the `-t` argument on line 130, from `target` on line 128); `launch_detached` 138 to 175 (`-s name` on line 169, calls `has_session` on line 165); `attach` 178 to 197 (`-t` on line 195); `kill` 200 to 216 (raises `TmuxUnavailableError("tmux is not installed; cannot kill swarm session")` on line 209, `-t` on line 213); `list_swarm_sessions` 219 to 240. No `_exact_target` exists.
- `src/superclaude/cli/swarm/commands.py`: comment block above the kill command, exit codes on lines 4341 to 4347 ("tmux not installed / nested tmux session" on line 4345); `kill_cmd` 4454, its `--output` help 4445 to 4452, docstring exit codes 4464 to 4472, the check to delete 4488 to 4495, the `TmuxUnavailableError` handler 4497 to 4502 with the comment on line 4500; `attach_cmd` check on line 4280; `_launch_detached_run` check on line 1469.
- `src/superclaude/cli/swarm/reduce.py`: `_reducer_normalize_merge` 247 to 265 (hands `list(worker_results)` to the merge on line 265); `_MODE_DISPATCH` 268; `select_mode` 275; `_default_merge` 312 to 325; `reduce_wave3` 536, calls `select_mode` on line 663; the result file takes `output_files=list(worker_results)` on line 709.
- `src/superclaude/cli/swarm/merge.py`: `mechanical_merge` 50 to 57; prints the heading and an empty body when `final_path` is empty or names no file. Not changed by this plan.
- `src/superclaude/cli/swarm/models.py`: `WorkerStatus` line 69 (`success`, `timeout`, `parse_error`, `proxy_error`); `WorkerResult` fields 1117 to 1128.
- `src/superclaude/cli/swarm/transports/openai_compat.py`: `TransportEnvError` 152 to 169 (its message holds variable names only); `without_skipped_models` 201 to 203; `read_env_for_pool` 206 to 271; `read_env` 274 to 301.
- `scripts/swarm_env_readiness.sh` (163 lines): slot constants 38 to 40; `check_dep` 76 to 90; own reading of the variables 103 to 148; summary 150 to 163.
- Documents: `docs/swarm/command-reference.md` 251 to 252 (kill exit line) and 270 (`merged.md` row); `docs/swarm/operator-runbook.md` 254 to 255; `docs/swarm/env-readiness.md` 154 to 157.

## Dependents

- `has_session`: 14 callers. In `src/`: `attach`, `kill`, `launch_detached` (`tmux.py`) and `attach_cmd` (`commands.py`). In tests: `tests/swarm/test_tmux_detached.py`, `tests/swarm/test_non_claude_caller.py`, `tests/swarm/test_contract_surface.py`. No test in `tests/swarm` pins a `-t` value today (Grep for `"-t"` and for the three session subcommands found none outside the docstring of `test_attach_cmd.py`).
- `is_tmux_available`: called in `commands.py` on lines 1469 (launch), 4280 (attach) and 4488 (kill, deleted by this plan). Tests that patch it for kill: `tests/swarm/test_kill_cmd.py` lines 106, 121, 139, 155 and 305. `src/superclaude/cli/reflect/commands.py` has its own `_is_tmux_available` (line 507) and is not touched.
- `_reducer_normalize_merge`: reached only through `_MODE_DISPATCH` and `select_mode`; `select_mode` is called by `reduce_wave3` (line 663) and by tests in `tests/swarm/test_amalgamation_modes.py`. `reduce_wave3` with `mode="normalize+merge"` is also called by `src/superclaude/cli/reflect/ensemble.py` line 405. Tests that use the merge step: `tests/swarm/test_reduce.py`, `tests/swarm/test_amalgamation_modes.py`, `tests/swarm/test_resume_regenerates_merge.py`, `tests/swarm/test_merge_mechanical_only.py`, `tests/cli/reflect`.
- `scripts/swarm_env_readiness.sh`: named only by `docs/swarm/env-readiness.md` and `docs/designs/sc-release-testing.md`; no test, Makefile target or workflow runs it today.
- Markers: none of `tests/swarm/test_kill_cmd.py`, `test_attach_cmd.py`, `test_reduce.py`, `test_t2_env_contract.py` carries an `imm` or `inv` marker, so a new test there is collected by one lane only.

## Pre-check

Checked on 2026-12-26 against the gated plan, with Grep, Glob and Read (no new readiness check).

- Task 1: `src/superclaude/cli/swarm/tmux.py`, `tests/swarm/test_kill_cmd.py`, `tests/swarm/test_attach_cmd.py` exist; `session_name`, `has_session`, `attach`, `kill`, `launch_detached`, `list_swarm_sessions` resolve at the lines named; `requires_tmux` is at `test_kill_cmd.py` lines 57 to 60. The six dependent test files named exist.
- Task 2: `kill_cmd` and the lines named resolve; the five patches of `is_tmux_available` in `test_kill_cmd.py` are at lines 106, 121, 139, 155 and 305.
- Task 3: `_reducer_normalize_merge`, `reduce_wave3`, `mechanical_merge` resolve; `_capturing_merge` is at `tests/swarm/test_reduce.py` line 89; the six dependent test files and `tests/cli/reflect` exist; `src/superclaude/cli/reflect/ensemble.py` line 405 is the reflect caller.
- Task 4: `scripts/swarm_env_readiness.sh`, `read_env`, `TransportEnvError`, `without_skipped_models` resolve; `tests/swarm/test_t2_env_contract.py` exists and runs no script today.
- Task 5: the four passages are at the lines named; `tests/swarm/test_e2e_user_guide.py` exists.
- Task 6: `tests/ci_support/ledger.yaml` and `tests/ci_support/test_selection_check.py` exist; the Makefile has the `ci-check` target.
- Dependents no task names: `docs/designs/sc-release-testing.md` names the readiness script (a design document outside `docs/swarm`; it states nothing about the script's own counting rule, so no task edits it).
- Count: 6 tasks checked, 0 missing files, 0 unresolved symbols, 1 unnamed dependent (advisory).

