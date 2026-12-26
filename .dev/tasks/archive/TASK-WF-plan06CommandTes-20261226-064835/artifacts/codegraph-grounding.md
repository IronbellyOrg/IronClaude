# Codegraph grounding: TASK-WF-plan06CommandTes-20261226-064835

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-26T06:47:03Z)
- checked_at: 2026-12-26T06:52:00Z (one `codegraph_status` call, Wave 1 step 0)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1763
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1763
- access: mcp (lookup tools listed)
- graph tokens: none

## Resolved symbols

Every row was read in the file (Read tool) after the graph or Grep located it.

| Name in the source | Where it is | What it is today |
|---|---|---|
| `allowlisted_output_dir` | `tests/cli/eval/conftest.py:33` | Fixture: makes `/tmp/eval-runs/pytest-<12 hex>/` and removes it after the test |
| `clean_claude_home` | `tests/cli/eval/conftest.py:51` | Fixture: points `Path.home()` at `tmp_path` |
| `inject_executor` | `tests/cli/eval/conftest.py:66` | Fixture: replaces `commands._resolve_executor_factory` with an untagged factory; needs `clean_claude_home` |
| `run_eval_cli` | not present | To be added to `tests/cli/eval/conftest.py` |
| `_resolve_superclaude_bin`, `SUPERCLAUDE_BIN`, `_run_eval` | `tests/cli/eval/test_exit_codes.py:61,84,131` and `tests/cli/eval/test_retention_policy.py:64,81,111` | Two copies; the lookup runs at import and calls `pytest.skip` outside a test |
| `_t0410_missing`, `_skip_unless_t0410_landed` | `tests/cli/eval/test_exit_codes.py:92,115`; `tests/cli/eval/test_retention_policy.py:84,100` | Guards that wait for names which all exist in `commands.py` |
| The same guard, written inline | `tests/cli/eval/test_no_mcp_skip.py:488-504`; `tests/cli/eval/test_no_pty_exclusion.py:309-325` | Inline `forward_deps` blocks |
| `_eval_run_body_incomplete` and its row in `_SKIP_REASONS` | `tests/cli/eval/test_single_command.py:133-179` | The same guard for the smoke test |
| `_no_mcp_runtime_wired` | `tests/cli/eval/test_no_mcp_skip.py:438` | Probe that reads the source text of `eval_run` for `capability_gate:` |
| Smoke test's own folder | `tests/cli/eval/test_single_command.py:224-225` | `/tmp/eval-runs/t04_11_<pid>_<id>`, never removed (125 such folders are on this machine) |
| Exit code 3 line (source: `commands.py` line 2001) | `src/superclaude/cli/eval/commands.py:2072-2073` | `if token.is_cancelled(): sys.exit(RUN_INTERRUPTED_EXIT_CODE)` |
| Disk budget lines (source: line 2012) | `src/superclaude/cli/eval/commands.py:2074-2084` | `click.echo(DISK_BUDGET_RETENTION_ADVICE, err=True)` then `sys.exit(DISK_BUDGET_EXCEEDED_EXIT_CODE)` |
| Exit code 1 line (source: line 2014) | `src/superclaude/cli/eval/commands.py:2085-2086` | `if totals.failed > 0 or totals.errored > 0 or totals.timeout > 0: sys.exit(RUN_FAILURES_EXIT_CODE)` |
| `_run_one_spec` | `src/superclaude/cli/eval/commands.py:1468` | Called by `run_one` (`commands.py:1989`) only when the factory has no `produces_null_executor` tag |
| `_resolve_executor_factory` | `src/superclaude/cli/eval/commands.py:1431` | Returns the tagged stand-in factory |
| `DiskBudgetPoller` | `src/superclaude/cli/eval/disk_budget.py:216`; built at `commands.py:1936` on the run folder | Keyword `tick_sec`, default 5.0 seconds; writes `disk_budget_exceeded.json` into the watched folder |
| `SignalHandlerInstaller` | `src/superclaude/cli/eval/signal_handler.py:136`; used at `commands.py:2018-2020` | Installs `_handler` (made in `_make_handler`, line 238) for SIGINT and SIGTERM, main thread only; the handler only cancels the token; `restore` puts the previous handler back |
| `_can_install_signal_handler` | `src/superclaude/cli/eval/commands.py:1384` | True only on the main thread |
| `CancellationToken` | `src/superclaude/cli/eval/signal_handler.py`, used at `commands.py:1941` | `wait(timeout)` and `is_cancelled()` |
| `ExecutorContext.run_dir` | `src/superclaude/cli/eval/runner.py:90-110` | The run folder, the one the disk watcher watches |
| `FAILED_STATUSES` | `src/superclaude/cli/eval/models.py:71` | `{"FAIL", "XPASS"}`; `_compute_run_stats` (`commands.py:1555`) counts XPASS as failed |
| `resolve_suite_manifest` | `src/superclaude/cli/eval/commands.py:1109` | A `--suite` value that is an existing file path is used as the manifest |
| Suite `eval_smoke` | `src/superclaude/cli/eval/suites/eval_smoke.yaml` | Three evaluations ES1, ES2, ES3, no `no_pty` tag, no optional capability |
| In-process pattern to follow | `tests/cli/eval/test_eval_run.py:1019-1053` and `1095-1108` | `_PassingExecutor`, `_SpawnFailsExecutor`, `CliRunner().invoke(eval_group, ["run", "--suite", "eval_smoke", "--output-dir", ..., "--parallel", "1", "--json"], catch_exceptions=False)` |

## Dependents

| Symbol or file | Dependents (checked) | Effect of this plan |
|---|---|---|
| `tests/cli/eval/conftest.py` fixtures | `test_coverage_gate_integration.py`, `test_eval_run.py`, `test_exit_codes.py`, `test_home_isolation_extend.py`, `test_no_mcp_skip.py`, `test_no_pty_exclusion.py`, `test_retention_policy.py`, `test_scratch_root_policy.py`, `test_scratch_snapshot_race.py` (all under `tests/cli/eval/`) | One fixture is added; no existing fixture changes |
| `_run_eval`, `SUPERCLAUDE_BIN` | Only the two files that define them (`codegraph_search`: 2 definitions; Grep: no other user) | Both copies are removed with every use |
| `_resolve_executor_factory` | `codegraph_callers`: `eval_run` (`commands.py`), `test_exit_code_3_interrupted_run`, `test_cli_emits_retention_advice_on_disk_budget_breach`, and one copy under `.dev/eval-workspaces/` that is not product code | The two tests stop reading it; the product function is not changed |
| Test name `test_exit_code_3_interrupted_run` | `docs/eval/retry.md:174` names it | The name is kept |
| File name `tests/cli/eval/test_exit_codes.py` | `docs/user-guide/eval-pipeline.md:198,414` ("process-boundary exit-code contract"), `src/superclaude/cli/eval/exit_codes.py:13`, `src/superclaude/cli/eval/commands.py:572` | Kept; the user guide sentence becomes less exact (codes 1 and 3 are then tested in process); that file is outside the allowed files, so it is a follow-up line |
| File name `tests/cli/eval/test_retention_policy.py` | `docs/eval/retention.md:146`, `src/superclaude/cli/eval/disk_budget.py:137` (both about the advice text test, which is not touched) | None |
| `tests/cli/eval/test_single_command.py` | `src/superclaude/cli/eval/commands.py:1366` says this file asserts that `_new_run_id` can be imported | Untrue once the guard is removed; `commands.py` is not changed by this plan, so it is a follow-up line |
| `test_single_command_contract_is_documented` | Reads the module docstring of `test_single_command.py` for `make dev`, `summary.md`, `summary.json` | The docstring keeps these three texts |
| `tests/ci_support/timings.json` | Holds one entry per test file (lines 560, 628, 632, 684, 732) | File names do not change; not edited |

## Pre-check

Checked on 2026-12-26 with Grep and Read on the run state above (no new readiness check).

- Files the tasks change: 6 of 6 exist (`tests/cli/eval/conftest.py`, `test_exit_codes.py`, `test_retention_policy.py`, `test_no_mcp_skip.py`, `test_no_pty_exclusion.py`, `test_single_command.py`).
- Files the tasks read and do not edit: `src/superclaude/cli/eval/commands.py`, `signal_handler.py`, `disk_budget.py`, `runner.py`, `models.py`, `suites/eval_smoke.yaml`, `suites/real.yaml`, `tests/cli/eval/test_eval_run.py`, `test_signal_handling.py`, `docs/eval/retry.md`: all exist.
- Symbols the tasks name: all resolve (table "Resolved symbols"), except the ones the plan adds (`run_eval_cli` and `REPO_ROOT` in `conftest.py`, the new tests and the substitute executor classes).
- Names replaced through the `commands` module (`CancellationToken`, `DiskBudgetPoller`, `_run_one_spec`): each is a module-level name of `commands.py` that `eval_run` looks up when it runs, so `monkeypatch.setattr` on the module reaches it.
- Dependents of touched symbols that no task names: none found. Two texts become less exact (`docs/user-guide/eval-pipeline.md` lines 198 and 414; the docstring at `commands.py:1366`); both files are outside the allowed files and are follow-up lines in Task 8.
- Count: 8 tasks, 6 files to change, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
