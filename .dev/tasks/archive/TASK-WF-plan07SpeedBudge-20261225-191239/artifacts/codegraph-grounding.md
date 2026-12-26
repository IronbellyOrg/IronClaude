# Codegraph grounding

## Run state

- index_state: fresh (0 added, 0 modified, 0 removed since index)
- access: mcp
- checked_at: 2026-12-25T19:12:45Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1763
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1763
- tokens: none. The files this plan touches are test files and one JSON file with no importers, so the lookups below were done with Read and `git grep` (the floor), which is normal evidence.

## Resolved symbols

- `tests/cli/eval/test_perf_home_setup.py`: read in full (288 lines). `test_home_setup_p50_p95_under_15_parallel(tmp_path)` at line 165; module constants `N_PARALLEL` (78), `N_ITERATIONS` (81), `BUDGET_SEC` (84), all read at call time inside the function and in `_run_one_iteration`; the `pytest.xfail` block at lines 254-265; the final `assert p50 <= BUDGET_SEC` at 267-269; the module docstring section "Budget assertion" at lines 39-47; the test docstring step 5 at lines 177-179.
- `tests/cli/eval/test_panel_slots.py`: imports `superclaude.cli.review.panel` (line 27); `ROOT = Path(__file__).resolve().parents[3]` (line 29), which is the repository root from `tests/cli/eval/` and also from `tests/cli/reflect/` (same depth). 31 tests pass today (`uv run pytest tests/cli/eval/test_panel_slots.py -q`: 31 passed).
- `tests/cli/reflect/`: exists, has `__init__.py` and `conftest.py`; no file named `test_panel_slots.py` there.
- `tests/ci_support/timings.json`: entry `"tests/cli/eval/test_panel_slots.py": {"items": 31, "seconds": 0.176}` at lines 644-647; `tests/cli/reflect/test_panel_engine.py` at line 852 and `tests/cli/reflect/test_preflight_phase_complete.py` at line 856.

## Dependents

- `git grep -n -F 'test_panel_slots' -- . ':!.dev' ':!.claude-audit'` gives one hit: `tests/ci_support/timings.json:644`.
- `git grep -n -F 'test_perf_home_setup' -- . ':!.dev' ':!.claude-audit'` gives one hit: `tests/ci_support/timings.json:660` (the entry stays; the file is not renamed).
- `tests/ci_support/timings.json` is read by `scripts/ci_selection.py` (`TIMINGS_PATH`, line 332) and hashed by `tests/ci_support/record.py:235`; `tests/docs/test_test_suite_and_ci_page.py:26` names the file path only.

## Pre-check

- Task 1: `tests/cli/eval/test_perf_home_setup.py` exists; `test_home_setup_p50_p95_under_15_parallel`, `BUDGET_SEC`, `N_ITERATIONS` and the `pytest.xfail` block resolve at the lines listed above. No other file imports this module (`git grep -n -F 'test_perf_home_setup'` gives only the timing entry, which stays).
- Task 2: source file exists, target folder exists, target file does not; the timing entry and its two neighbours in `tests/cli/reflect/` resolve. `tests/ci_support/timings.json` has 1080 file keys, all in sorted order (checked with a script), so the stated target place keeps the order.
- Dependents no task names: none found. Files named: 4 delivery files, all resolved; 0 missing.
