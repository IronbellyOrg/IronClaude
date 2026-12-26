# Codegraph grounding

Carried over from the replaced package (`.dev/tasks/archive/TASK-WF-plan04UniqueIdsJ-20261225-154135/artifacts/codegraph-grounding.md`). The one readiness check of this run was made there; the Medium repair added one test case and named no new file or symbol, so no lookup was repeated.

## Run state

- index_state: fresh (codegraph_status: 0 added, 0 modified, 0 removed since index)
- checked_at: 2026-12-25T15:41Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1763
- projectPath: session default (the worktree root)
- access: mcp
- graph tokens: none

## Resolved symbols

- `SuiteLoader.load`: src/superclaude/cli/eval/loader.py:494 (written-id loop 533-534, capability loop 539-540, expansion loop 545-547)
- `SuiteLoader._check_capabilities`: src/superclaude/cli/eval/loader.py:564
- `SuiteLoader._expand_entry`: src/superclaude/cli/eval/loader.py:572
- `SchemaError`, `_Violation`: src/superclaude/cli/eval/loader.py:179, 169
- `SuiteLoaderError` tuple: src/superclaude/cli/eval/loader.py:379
- `render_junit_xml`: src/superclaude/cli/eval/run_report.py:259 (attributes `failures` 284, `errors` 285)
- `RunTotals`: src/superclaude/cli/eval/models.py:795
- Test helpers: `_RecordingResolver` tests/cli/eval/test_suite_loader.py:55; `_pass_outcome`, `_skipped_outcome`, `_fail_outcome`, `_summary` tests/cli/eval/test_run_report.py:54-138
- Shipped suites: 18 `*.yaml` files in src/superclaude/cli/eval/suites/ (`SCHEMA_PATH` is exported by that package)

## Dependents

- `SuiteLoader.load` (codegraph_callers, 17 rows; rows under `.dev/eval-workspaces/` are fixtures and left out): `eval_run` src/superclaude/cli/eval/commands.py:1779 (call site read: `except SuiteLoaderError` then exit 2), `describe_suite` commands.py:1130, `resolve_suite_manifest` commands.py:1091; tests in tests/cli/eval/test_suite_loader.py, tests/cli/eval/test_schema_id_rejection.py, tests/cli/eval/test_path_traversal.py.
- More test files that call the loader, found by the first review (Note F1), covered by the run of the whole `tests/cli/eval` folder: tests/cli/eval/test_describe.py:83, tests/cli/eval/test_handoff_suite.py:28, tests/cli/eval/test_no_pty_exclusion.py:154.
- `render_junit_xml` (codegraph_callers, 11 rows): `to_junit` src/superclaude/cli/eval/reporter.py:151; tests in tests/cli/eval/test_run_report.py, tests/cli/eval/test_reporter.py:368, tests/cli/eval/test_reporter_contract.py:284.
- Other places that state the `failures` total: only tests/cli/eval/test_run_report.py:412 (a summary with no TIMEOUT row, expects 1; unaffected). No file under docs/eval names the total (Grep for `failures`).

## Pre-check

- Task 1: both named files exist; `load`, `_validate_manifest_dict`, `_RecordingResolver`, `SCHEMA_PATH` resolve; the cited call site commands.py:1780 is the `except SuiteLoaderError` line. Dependents named: commands.py (not edited), the two other test files that call `load`.
- Task 2: both named files exist; `render_junit_xml` and the four test helpers resolve. Dependents named: reporter.py `to_junit` and the three test files.
- Dependents of touched symbols that no task names: the three test files listed under Note F1 above.
- Count: 2 tasks checked, 0 missing files, 0 unresolved symbols, 3 unnamed dependents (tests only).
