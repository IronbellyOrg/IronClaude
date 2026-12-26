# Code grounding for the plan of issue 1763, part 05

## Run state

- index_state: fresh (6738 files, 0 changes since the index was built)
- checked_at: 2026-12-26T01:56Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1763
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1763
- access: mcp
- graph tokens: none
- Checkout: `55fb75f1d` (integration with part 01 merged).

Every row below was confirmed by reading the file range; graph rows were used as leads only.

## Resolved symbols

| Symbol | File and line | What it is today |
|---|---|---|
| `_format_coverage_summary(result)` | `src/superclaude/cli/eval/commands.py:629` | Returns `coverage gate: no in-scope matchers (passed)` whenever `result.matchers` is empty, also when `result.parse_error` is set |
| `_format_coverage_missing_roster(result, command)` | `src/superclaude/cli/eval/commands.py:644` | First line `<command>: coverage gate FAILED — uncovered matcher patterns:`, then one line per `result.missing`; never prints `parse_error` |
| `doctor` | `src/superclaude/cli/eval/commands.py:826` | Prints the summary on standard output at line 902 (not under `--json`); at lines 924-929 prints the roster on stderr and exits with `COVERAGE_GATE_FAILED_EXIT_CODE` |
| `eval_run` | `src/superclaude/cli/eval/commands.py:1709` | Lines 1890-1897: runs `coverage_gate`, prints the roster on stderr and exits with `COVERAGE_GATE_FAILED_EXIT_CODE` |
| `_run_one_spec` | `src/superclaude/cli/eval/commands.py:1452` | Line 1500 allocates `paths` (with `paths.logs_jsonl`); lines 1517-1530 build `EvalRunner` without a log path |
| `CoverageResult.parse_error`, `coverage_gate` | `src/superclaude/cli/eval/coverage.py:153`, `:308-319` | `parse_error` is the text of `OSError`, `UnicodeDecodeError` or `JSONDecodeError`, or `settings.json top-level is <type>, expected Mapping`; `passed` is false when it is set. Not changed by this plan |
| `run_eval` | `src/superclaude/cli/eval/runner.py:179` | Keyword-only arguments; `on_teardown_error` is the model for the new callback; six calls of `state.record_harness_failure` (steps setup, deploy_hooks, spawn, inject, observe, assert) |
| `_LifecycleState.record_harness_failure` | `src/superclaude/cli/eval/runner.py:395` | Stores the step and the exception, nothing else |
| `_classify_outcome` | `src/superclaude/cli/eval/runner.py:400` | A harness exception gives ERRORED with the class name only |
| `_JsonlLog.write_to` | `src/superclaude/cli/eval/runner.py:573` | Creates the parent folder, overwrites the file, swallows `OSError` |
| `EvalRunner` | `src/superclaude/cli/eval/runner.py:712` | `LOG_DIR_RELPATH = Path(".eval-logs")` at 729; event constants at 744-762; `__init__` at 764; `run` at 833; `_execute_once` at 880; `_handle_timeout` at 1026; `_make_interrupted_outcome` at 1152; `_flush_log` at 1220; `_resolve_home_path` at 1241 |
| `HomeIsolation.teardown` | `src/superclaude/cli/eval/isolation.py:660` | Always clears `_home_path` (line 693), also with `keep=True`; this is why `_flush_log` finds no HOME after a timeout or an interrupt |
| `LOGS_JSONL_NAME`, `PerEvalPaths.logs_jsonl` | `src/superclaude/cli/eval/artifact_layout.py:85`, `:226`, `:272` | `logs.jsonl` in `per-eval/<id>/`; `artifact_layout.py` imports nothing from `runner.py` |
| `EvalOutcome.artifacts` | `src/superclaude/cli/eval/models.py:344` | Frozen dataclass field, mapping of name to path text; the summary schema allows any string values |
| `render` of the failures section | `src/superclaude/cli/eval/run_report.py:204-207` | `summary.md` lists the artifacts only of failed rows; `summary.json` carries `artifacts` on every row |
| Fixture `inject_executor` | `tests/cli/eval/conftest.py:66` | Installs an untagged executor factory |
| Fixture `clean_host`, helper `_stage_settings` | `tests/cli/eval/test_coverage_gate_integration.py:65`, `:91` | Points `Path.home` at a temporary folder with a `.claude` folder |
| `FakeHome`, `RecordingExecutor`, `make_runner`, `read_jsonl` | `tests/cli/eval/test_runner_class.py:47`, `:110`, `:187`, `:230` | Test helpers of the runner class |

## Dependents

| Symbol | Dependents (call site confirmed by reading) |
|---|---|
| `_format_coverage_summary` | `doctor` (`commands.py:902`) only |
| `_format_coverage_missing_roster` | `doctor` (`commands.py:926`), `eval_run` (`commands.py:1896`) |
| First roster line | Pinned by `tests/cli/eval/test_coverage_gate_integration.py:163-165`, `:267-271` and `tests/cli/eval/test_coverage_gate.py:406`; the text after `uncovered matcher patterns:` is read at `test_coverage_gate_integration.py:193` |
| Summary line | `tests/cli/eval/test_doctor.py:426` expects `coverage gate` in the output of a host without a settings file |
| `record_harness_failure` | `run_eval` only (`runner.py:232`, `249`, `278`, `292`, `306`, `343`) |
| `run_eval` | `EvalRunner._execute_once` (`runner.py:938`); `tests/cli/eval/test_eval_lifecycle.py:240` calls it without the new argument |
| `_flush_log` | `_execute_once` (`runner.py:989`, `1004`), `_handle_timeout` (`runner.py:1100`), `_make_interrupted_outcome` (`runner.py:1217`) |
| `EvalRunner(...)` | `_run_one_spec` (`commands.py:1517`); test helpers in `tests/cli/eval/test_runner_class.py`, `tests/cli/eval/test_signal_handling.py`, `tests/cli/eval/test_pty_lifecycle.py` and others, all without a log path |
| Log at `<HOME>/.eval-logs/<id>.jsonl` | Read by `tests/cli/eval/test_runner_class.py` (lines 296, 333, 360, 381, 462, 511, 521), `tests/cli/eval/test_signal_handling.py` (491, 560, 595, 636), `tests/cli/eval/test_pty_lifecycle.py:533`; all build the runner without a log path. No file under `docs/` names `.eval-logs` |
| `_run_one_spec` | `run_one` in `eval_run` (`commands.py:1969`); replaced or reached by tests in `tests/cli/eval/test_eval_run.py`, `test_no_pty_exclusion.py`, `test_orchestrator.py`, `test_exit_codes.py`, `test_retention_policy.py`, `test_single_command.py`, `test_home_isolation_extend.py` |
| `logs.jsonl` as an artifact name | `tests/cli/eval/test_artifact_reproducibility.py:250` builds the run-relative form `per-eval/<id>/logs.jsonl`; `docs/eval/retention.md:194` already names `per-eval/<eval-id>/logs.jsonl` |

No test pins the exact list of events in a log (checked with a search for comparisons of an event list in the three test files that read logs).

## Pre-check

Checked on 2026-12-26 with Grep and Read, using the run state above (no new readiness check).

| Task | Files it names exist | Symbols resolve | Listed dependents are real |
|---|---|---|---|
| Task 1 | yes (`commands.py`, `coverage.py`, `test_coverage_gate_integration.py`, `test_coverage_gate.py`, `test_doctor.py`) | yes (`_format_coverage_summary` 629, `_format_coverage_missing_roster` 644, `doctor` 826, `eval_run` 1709, `coverage_gate`, `clean_host`, `SUITE_FIXTURE`, `COVERAGE_GATE_FAILED_EXIT_CODE`) | yes |
| Task 2 | yes (`runner.py`, `isolation.py`, `artifact_layout.py`, `test_runner_class.py`, `test_signal_handling.py`, `test_pty_lifecycle.py`, `test_eval_lifecycle.py`, `test_mcp_retry_once.py`, `test_retry_policy.py`, `test_artifact_reproducibility.py`) | yes (`EvalRunner` 712, `_flush_log` 1220, `_execute_once` 880, `_handle_timeout` 1026, `_make_interrupted_outcome` 1152, `LOGS_JSONL_NAME`, `make_runner` 187, `FakeHome.setup_impl`, `RecordingExecutor.observe_blocker`) | yes |
| Task 3 | yes | yes (`run_eval` 179, `_LifecycleState.record_harness_failure` 395, `_classify_outcome` 400, `_safe_teardown` 476) | yes |
| Task 4 | yes (`commands.py`, `test_eval_run.py`, `conftest.py`) | yes (`_run_one_spec` 1452, `allocate_per_eval_paths`, `paths.logs_jsonl`, `inject_executor`, `_find_run_dir` 66, `RUN_CLEAN_EXIT_CODE`, `RUN_FAILURES_EXIT_CODE`) | yes |

Dependents of the touched symbols that no task names one by one: the other test files of `tests/cli/eval/` that build `EvalRunner` or run `eval run` (for example `test_suite_runtime.py`, `test_no_shared_state.py`, `test_parallel_15.py`, `test_home_isolation_extend.py`, `test_orchestrator.py`, `test_exit_codes.py`, `test_retention_policy.py`, `test_single_command.py`, `test_summary_schema.py`). They pass no log path or do not read the `artifacts` of a row that ran; the full run of `tests/cli/eval` in Task 4 covers them.

Count: 4 tasks checked, 0 missing files, 0 unresolved symbols, 0 false dependents.
