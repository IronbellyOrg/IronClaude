# Codegraph grounding: TASK-WF-regenSource-20261225-051525

## Run state

- This package is the regeneration of `TASK-WF-issueSummary-20261225-041739` in the same run. The run's one readiness check was made for that package (see its `artifacts/codegraph-grounding.md` in the archive); it is not repeated here.
- index_state: not usable for this package. The branch moved from `46dd933c7` to `62c0bbaaf` after the check, so the index is treated as stale (`graph:stale`). Every lookup below used Grep and Read on the working tree at `62c0bbaaf`.
- worktree_root: the checkout of branch `ironbelly/issue-1646`.

## Resolved symbols

| Symbol or text | Where (read at 62c0bbaaf) |
|---|---|
| `build_command` | `src/superclaude/cli/asks/decide_commands.py:282-335` |
| `_read_json` | `src/superclaude/cli/asks/decide_commands.py:165-181` |
| `_finish` (reports `LockTimeout` as `lock_timeout`) | `src/superclaude/cli/asks/decide_commands.py:224-247` |
| `_worktree_path` call inside `build_command` | `src/superclaude/cli/asks/decide_commands.py:305` |
| `_built` (trial folder scan) | `src/superclaude/cli/asks/decide_commands.py:1085-1095` |
| `locked` (opens `Path(path).parent / lock_name`, plain append open) | `src/superclaude/cli/engine/state.py:32-62` |
| `make_run_id` | `src/superclaude/cli/asks/decision_decide.py:211-213` |
| `build_refusal` (`already_decided`) | `src/superclaude/cli/asks/decision_decide.py:175-205` |
| row code set by the fold | `src/superclaude/cli/asks/decision_fold.py:456` |
| house link guard | `src/superclaude/cli/asks/decision_store.py:390` |
| `write_run_clock` (`run-clock.json`) | `src/superclaude/cli/review/decide/contract.py:685-694` |
| coordinator Decide step: build, refusal, subagent, never twice | `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:25, 26, 34` |
| `PINNED` dictionary | `tests/skills/test_coordinator_decide_step.py:26-73` |
| `test_build_never_follows_an_existing_run_folder` | `tests/asks/test_decision_decide_commands.py:440` |
| test helpers `build`, `write_result`, `build_at`, `route_at`, `result_at`, `as_shipped` | `tests/asks/test_decision_decide_commands.py:132, 137, 939, 943, 947, 1235` |
| `build` row of the reference | `docs/reference/decision-ledger.md:155` |

## Dependents

- Callers of `build_command`: the click group only (`decide_group`), reached as `superclaude asks decide build`. The coordinator's instructions (`refs/watch.md:25`) are the one documented caller of the command line.
- Readers of the build output keys `run_dir`, `worktree`, `request`: the tests of `tests/asks/test_decision_decide_commands.py` and the coordinator instructions. No Python code reads `reused` or `result_present`; Task 4 makes the instructions read `result_present`.
- `locked` has other callers (the run ledger and the ask ledger); the plan does not change it.
- No open pull request changes `decide_commands.py` or `refs/watch.md` (checked with the GitHub command line on 2026-12-25).

## Pre-check

- Files named by the tasks exist: 5 of 5 (`decide_commands.py`, `test_decision_decide_commands.py`, `refs/watch.md`, `test_coordinator_decide_step.py`, `decision-ledger.md`); `tests/skills/test_coordinator_decide_depth.py` and `tests/asks/test_decision_decide_docs.py` (run only) exist.
- Symbols resolve: all rows of the table above were read at the cited lines.
- Dependents no task names: none found.
