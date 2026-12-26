# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since the index; latest file indexed 2026-12-25T19:40:36Z)
- checked_at: 2026-12-25T20:42:30Z
- access: mcp
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1763
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1763
- graph tokens: none

## Resolved symbols

All confirmed by Read or Grep of the file after the graph row.

| Symbol or place | File | Line (2026-12-25, head 7396fbb49) |
|---|---|---|
| `_NullLifecycleExecutor` (class) | `src/superclaude/cli/eval/commands.py` | 1383 |
| `_resolve_executor_factory` (sets `produces_null_executor = True` at 1430) | `src/superclaude/cli/eval/commands.py` | 1412 |
| `_run_one_spec` | `src/superclaude/cli/eval/commands.py` | 1434 |
| `_compute_run_stats` | `src/superclaude/cli/eval/commands.py` | 1507 |
| `eval_run` | `src/superclaude/cli/eval/commands.py` | 1681 |
| `home_root = resolved_run_dir / "homes"`, `home_root.mkdir(...)` | `src/superclaude/cli/eval/commands.py` | 1820, 1846 |
| `executor_factory = _resolve_executor_factory()` | `src/superclaude/cli/eval/commands.py` | 1893 |
| warning condition `... and not as_json` and its comment block | `src/superclaude/cli/eval/commands.py` | 1914, 1895-1913 |
| `run_one` closure, `--no-pty` branch | `src/superclaude/cli/eval/commands.py` | 1922, 1929-1940 |
| exit code from totals | `src/superclaude/cli/eval/commands.py` | 2037-2039 |
| `EvalOutcome` (defaults: `expects=()`, `skip_reason=None`, `skip_flag_triggered=None`, `artifacts={}`, `error_class=None`) | `src/superclaude/cli/eval/models.py` | 293, 339-347 |
| `load_summary_schema` | `src/superclaude/cli/eval/schemas/__init__.py` | 30 |
| reason shown per row (`skip_reason`, `error_class`) | `src/superclaude/cli/eval/run_report.py` | 133-137, 307, 325 |
| fixture `clean_claude_home` | `tests/cli/eval/test_eval_run.py` | 122-134 |
| `test_run_emits_warning_when_null_lifecycle_executor_active` | `tests/cli/eval/test_eval_run.py` | 824 |
| `json.loads(result.output)` to correct | `tests/cli/eval/test_no_pty_exclusion.py` | 367 |
| fixtures `allowlisted_output_dir`, `scratch_snapshot` | `tests/cli/eval/conftest.py` | 31, 77 |
| suite `eval_smoke`, ids ES1, ES2, ES3 | `src/superclaude/cli/eval/suites/eval_smoke.yaml` | 48, 69, 91 |
| warning section | `docs/eval/runtime.md` | 50-64 |
| contract sentence, table row 4, section 2.4, acceptance row, B2 impact, closure path | `docs/eval/validation-commands.md` | 13, 20, 91-105, 128, 159, 165 |

## Dependents

- `_resolve_executor_factory`: called by `eval_run` (`src/superclaude/cli/eval/commands.py:1893`, call site read) and read by two tests that only inspect the class name of the stand-in and then skip (`tests/cli/eval/test_exit_codes.py:390`, `tests/cli/eval/test_retention_policy.py`, the line that builds `_executor_sample`). Both keep working: the function and its tag are unchanged. A third graph row is a copy under `.dev/eval-workspaces/` (a fixture of another skill, not code of this package).
- `_run_one_spec`: called by `run_one` (`src/superclaude/cli/eval/commands.py:1941`) and by one test directly (`tests/cli/eval/test_orchestrator.py:378`), which does not go through `run_one`. Two tests replace it with `unittest.mock.patch`: `tests/cli/eval/test_no_pty_exclusion.py:339` (must never be called; still true) and `tests/cli/eval/test_no_mcp_skip.py:539` (inside a test that is skipped today by `pytest.skip` at lines 499 and 507).
- `clean_claude_home`: used only in `tests/cli/eval/test_eval_run.py` (Grep: 21 hits in that file, none elsewhere; the graph returns no caller rows for a fixture, which is not evidence of no users).
- In-process runs of `eval run` in `tests/cli/eval` (Grep for the argument `"run"`): `test_eval_run.py` (20), `test_coverage_gate_integration.py` (2, stop at the coverage check), `test_scratch_root_policy.py` (2, stop at the allowlist), `test_home_isolation_extend.py` (1, uses `--no-pty`), `test_no_pty_exclusion.py` (1, `--no-pty --json`), `test_no_mcp_skip.py` (1, skipped today), `test_exit_codes.py` and `test_retention_policy.py` (skipped today), `test_single_command.py` (subprocess, expects exit code 0 and the summary files). None of them expects a PASS row from the stand-in executor.
- Tests that parse `result.output` of `eval run --json`: `tests/cli/eval/test_no_pty_exclusion.py:367` (runs today) and `tests/cli/eval/test_no_mcp_skip.py:564` (skipped today; rewritten in part 6).
- Texts outside the allowed files that name the warning: `docs/user-guide/eval-pipeline.md`, `src/superclaude/agents/eval-run-reporter.md`, `src/superclaude/skills/sc-cli-eval-protocol/` (three files), `docs/designs/sc-release-testing.md`, `docs/testing/**`. Not changed by this plan.

## Pre-check

Checked with Read and Grep (no new readiness check).

- Files: the 6 delivery files the 5 tasks name all exist.
- Symbols: every named symbol resolves at the lines listed under Resolved symbols. `_NOT_RUN`, `inject_executor` and the four new tests do not exist yet, as the plan intends.
- Dependents: every dependent listed above is real; no dependent of a touched symbol is left unnamed by the tasks.

5 tasks, 6 delivery files, 0 missing files, 0 unresolved symbols, 0 unnamed dependents.
