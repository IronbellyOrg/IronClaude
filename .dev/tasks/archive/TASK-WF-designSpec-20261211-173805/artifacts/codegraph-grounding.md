# Codegraph grounding for TASK-WF-designSpec-20261211-173805

## Run state

- index_state: fresh
- checked_at: 2026-12-11T17:39:20Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1062
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1062
- access: mcp (lookup tools listed)
- degraded tokens: none. `codegraph_status` answered "Changes since index: 0 added, 0 modified, 0 removed". `SUPERCLAUDE_CODEGRAPH_PRIMITIVES` is unset; no `codegraph` init or index process was running (`pgrep`).
- Every row below is a lead; each file range was read with the Read tool before a task names it.

## Resolved symbols

| Symbol | Location (read) | Used by task |
|---|---|---|
| `PendingContext` | `src/superclaude/cli/issue_watch/record.py:112` | Task 4 |
| `_ORCA_ID` | `record.py:524` | Task 1, Task 4 |
| `mark_pending` | `record.py:632` | Task 4 |
| `mark_unknown` | `record.py:693` | Task 2 |
| `retry_due` | `record.py:714` | Task 4 |
| `mark_spawn_error` | `record.py:794` | Task 2 |
| `sweep` | `record.py:801` | Task 7 (unchanged, pinned) |
| `OPERATION_ID_PATTERN`, `OP_UNKNOWN_TEXT`, `LAUNCH_DETAILS` | `launch.py:108`, `:121`, `:150` | Task 5 |
| `LaunchOutcome` | `launch.py:396` | Task 5 |
| `Launcher`, `OrcaLauncher.launch`, `outcome_of`, `retry_argv`, `launch_argv` | `launch.py:442`, `:572`, `:502`, `:255`, `:231` | Task 5 |
| `Deadline.launch_allowed`, `Deps`, `_launch` | `cycle.py:834`, `:840`, `:1864` | Task 6, 7, 8 |
| `LAUNCH_TIMEOUT_S`, `DEADLINE_TOTAL_S`, `LAUNCH_CUTOFF_S` | `cycle.py:40`, `:41`, `:43` | Task 8 |
| status retry print | `cli.py:191-209` | Task 9 |
| `FakeLauncher`, `make_deps`, `launched_outcome`, `unknown_outcome` | `tests/issue_watch/conftest.py:256`, `:478`, `:455`, `:461` | Task 6 |

## Dependents

- `launch_argv` (26 rows from codegraph, `shown/total` 26/26; the caller rows are the callers' definition lines): `retry_argv` (`launch.py:255`), `OrcaLauncher.launch` (`launch.py:572`), `FakeLauncher.launch` (`conftest.py:294`), and tests in `test_launch.py`, `test_security_invariants.py:526, 783, 1045`, `test_no_text.py:489` (`_orca_reply`), `test_cli.py:973`. Task 5 and Task 7 keep every one of them working: `launch_argv` stays 12 elements.
- `outcome_of` (23 rows, 23/23): `OrcaLauncher.launch` and the tests of `test_launch.py`, the helpers `launched_outcome`, `unknown_outcome`, `spawn_error_outcome` in `conftest.py:455-471`, and `_UNKNOWN_OUTCOMES` in `test_cycle.py:4156`. The new `sent_id` keyword is optional, so these calls are unchanged.
- `PendingContext` (impact: 12 symbols; constructed at `cycle.py:1892`, `test_crash_injection.py:396`, `test_cycle.py:2661, 3108, 7431, 8519`, `test_dispatch.py:230`, `test_first_run.py:348`, `test_record.py:968`, `test_security_invariants.py:1226`): the new field has a default, so every constructor keeps working (Task 4).
- `mark_unknown` (12 callers: `_launch` plus tests) and `mark_spawn_error` (4 callers: `_launch`, `test_record.py:1182`, `test_cycle.py:3118`, the `ACTIONS` table at `test_record.py:1350`).
- `retry_due` callers: `status_report` (`cycle.py:2366`), `_recover_unknown` (`cycle.py:1945`) and the tests of `test_record.py:2688-2723`, `test_cycle.py`, `test_security_invariants.py:1362-1402`.
- `Launcher.launch` callers: `_launch` (`cycle.py:1864`), `test_cli.py:973`, `test_launch.py:1017`, `test_security_invariants.py:526`. `cycle.Deps(` is built at `cli.py:69`, `conftest.py:496` and `test_first_run.py:124`.
- Module boundary (read, not graph): `tests/issue_watch/test_module_boundaries.py:51-71` lets `launch` import only `runner` and `install_user_setup`, and lets `record` import from `predicates`. So `launch.py` cannot import `predicates`; Task 5 gives `launch.py` its own strict pattern and a test pins it equal to the one in `predicates.py` (this corrects design finding G-7).
- Fixture ids dated far from the test clock (read): `test_record.py:2656` (`1764662400000-...`, clock `RETRY_NOW` 2026-11-07), `test_cycle.py:7401-7406` (`_op`), `test_cycle.py:7667`, `:8282`, `test_crash_injection.py:390`, `test_security_invariants.py:1213`, `test_cli.py:1419` (`1700000000000-...`). The new `retry_due` age rule makes each of them `retry_too_old`; Task 3 re-times them first, before Task 4 changes the rule.

## Pre-check

Run 2026-12-11, after the gate passed, read-only (Grep, Read, `codegraph_*` lookups; no second readiness check).

- Files named by the tasks exist: `predicates.py`, `record.py`, `launch.py`, `cycle.py`, `cli.py`, `tests/issue_watch/{conftest,test_predicates,test_record,test_launch,test_cycle,test_cli,test_cli_e2e,test_security_invariants,test_no_text,test_crash_injection,test_first_run,test_module_boundaries,test_auto_retry_gate}.py`, `tests/issue_watch/fixtures/_assumed_shape/`, `docs/designs/issue-watcher.md` (lines 636, 684 and 920 carry the 12-element text), `docs/designs/issue-watcher-live-test.md`, and the `verify-sync` target in `Makefile:166`.
- Symbols resolve: `set_seen_status` (`record.py:918`), `valid_operation_id` (`predicates.py:76`), `_Skip` (`cycle.py:898`), `_Stop` (`cycle.py:932`), `_remember_prompt` (`cycle.py:2278`), `format_utc` (`predicates.py:53`), and every symbol of the Resolved symbols table above. Test helpers named in the tasks exist: `_op` (`test_cycle.py:7401`), `_retryable` (`test_cli.py:1423`), `assert_pending` (`test_crash_injection.py:170`), `_assert_swept_by_first_rerun` (`test_crash_injection.py:204`), `run_world` (`test_security_invariants.py:399`), `_orca_reply` (`test_no_text.py:489`).
- Corrected during the pre-check: the status-test helper at `tests/issue_watch/test_cli.py:248` is named `retry_argv`, not `_retry_argv` (the design spec had the wrong name); Task 9 now says `retry_argv`.
- Dependents of the touched symbols that no task names explicitly, all handled by "found by running the suite" in Task 7 or by an unchanged default: tests in `test_shadow_acceptance.py`, `test_audit.py`, `test_concurrency.py` and `test_dispatch.py` that seed `pending` or `unknown` entries (the id field has a default; seeded entries without an id still behave as before), and `test_cycle.py:2785` and `:2853` (they index the 4-tuples of `FakeLauncher.calls`, which stay 4-tuples).
- Design correction recorded in the plan: the design spec's finding G-7 puts the strict pattern in `predicates.py` for `launch.py` to import. `tests/issue_watch/test_module_boundaries.py:62-66` forbids that import, so Task 5 gives `launch.py` its own copy of the pattern and a test pins the two equal.
- Design gap recorded in the plan: the age rule of FR-15 makes every fixture id dated far from its test clock `retry_too_old` (`test_record.py:2656`, `test_cycle.py:7401`, `test_crash_injection.py:390`, `test_security_invariants.py:1213`, `test_cli.py:1419` and others); Task 3 re-times them before Task 4 changes the rule.
