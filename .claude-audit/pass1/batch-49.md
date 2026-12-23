# Batch 49 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- [ ] `tests/troubleshoot/backtest/conftest.py`: auto-loaded by pytest, but no test uses its two fixtures (`replay_scratch_root`, `catch_rate_output_dir`).

## Keep (verified legitimate)
- `tests/sweep/test_coordinator_prefix.py`: pytest-discovered, pyproject.toml:103
- `tests/sweep/test_git_config_hole.py`: pytest-discovered, pyproject.toml:103
- `tests/sweep/test_inbox_source.py`: pytest-discovered, pyproject.toml:103
- `tests/sweep/test_ledger_input.py`: pytest-discovered, pyproject.toml:103
- `tests/sweep/test_live_fixture.py`: pytest-discovered, pyproject.toml:103
- `tests/sweep/test_module_stages.py`: tests/sweep/test_quiet_publication.py:22
- `tests/sweep/test_pr_source.py`: pytest-discovered, pyproject.toml:103
- `tests/sweep/test_probes_allowlist.py`: pytest-discovered, pyproject.toml:103
- `tests/sweep/test_project_folder.py`: pytest-discovered, pyproject.toml:103
- `tests/sweep/test_project_scope.py`: pytest-discovered, pyproject.toml:103
- `tests/sweep/test_quiet_publication.py`: pytest-discovered, pyproject.toml:103
- `tests/sweep/test_readonly.py`: pytest-discovered, pyproject.toml:103
- `tests/sweep/test_relay_contract.py`: pytest-discovered, pyproject.toml:103
- `tests/sweep/test_report.py`: pytest-discovered, pyproject.toml:103
- `tests/sweep/test_scope.py`: pytest-discovered, pyproject.toml:103
- `tests/sweep/test_terminal_ask.py`: pytest-discovered, pyproject.toml:103
- `tests/sweep/test_transcript_backward.py`: pytest-discovered, pyproject.toml:103
- `tests/sweep/test_trim_tracked.py`: pytest-discovered, pyproject.toml:103
- `tests/sweep/test_trim_tracked_real_git.py`: pytest-discovered, pyproject.toml:103
- `tests/sweep/test_watch_contract.py`: pytest-discovered, pyproject.toml:103
- `tests/test_precommit_evidence_exclusions.py`: pytest-discovered, pyproject.toml:103
- `tests/test_progress.py`: pytest-discovered, pyproject.toml:103
- `tests/troubleshoot/__init__.py`: package marker for the import at tests/troubleshoot/_assertions.py:13
- `tests/troubleshoot/_assertions.py`: tests/troubleshoot/test_behaviour_definition_row.py:9
- `tests/troubleshoot/_procedures.py`: tests/troubleshoot/_assertions.py:13
- `tests/troubleshoot/backtest/__init__.py`: package marker for the import at tests/troubleshoot/backtest/test_path_resolution.py:7
- `tests/troubleshoot/backtest/_impl_guard.py`: tests/troubleshoot/backtest/test_backtest_e1.py:15
- `tests/troubleshoot/backtest/catch_rate.py`: tests/troubleshoot/backtest/catch_rate_report.py:25
- `tests/troubleshoot/backtest/catch_rate_report.py`: tests/troubleshoot/backtest/test_catch_rate_aggregation.py:35
- `tests/troubleshoot/backtest/git_replay.py`: tests/troubleshoot/backtest/replay_executor.py:37
- `tests/troubleshoot/backtest/replay_executor.py`: tests/troubleshoot/backtest/test_backtest_e1.py:22
- `tests/troubleshoot/backtest/schemas/__init__.py`: tests/troubleshoot/backtest/test_catch_rate_schema.py:32
- `tests/troubleshoot/backtest/test_backtest_e1.py`: pytest-discovered, pyproject.toml:103
- `tests/troubleshoot/backtest/test_backtest_e2.py`: pytest-discovered, pyproject.toml:103
- `tests/troubleshoot/backtest/test_backtest_e3.py`: pytest-discovered, pyproject.toml:103
- `tests/troubleshoot/backtest/test_backtest_e4.py`: pytest-discovered, pyproject.toml:103
- `tests/troubleshoot/backtest/test_backtest_e5.py`: pytest-discovered, pyproject.toml:103
- `tests/troubleshoot/backtest/test_backtest_status_separation.py`: pytest-discovered, pyproject.toml:103
- `tests/troubleshoot/backtest/test_catch_rate_aggregation.py`: pytest-discovered, pyproject.toml:103
- `tests/troubleshoot/backtest/test_catch_rate_schema.py`: pytest-discovered, pyproject.toml:103
- `tests/troubleshoot/backtest/test_git_replay_integration.py`: pytest-discovered, pyproject.toml:103
- `tests/troubleshoot/backtest/test_git_replay_unit.py`: pytest-discovered, pyproject.toml:103
- `tests/troubleshoot/backtest/test_path_resolution.py`: pytest-discovered, pyproject.toml:103
- `tests/troubleshoot/backtest/test_replay_executor.py`: pytest-discovered, pyproject.toml:103
- `tests/troubleshoot/backtest/test_waiver_regreen.py`: pytest-discovered, pyproject.toml:103
- `tests/troubleshoot/fixtures/procedures/producers/nonio.py`: tests/troubleshoot/test_producers_enumeration.py:25
- `tests/troubleshoot/test_behaviour_definition_row.py`: pytest-discovered, pyproject.toml:103
- `tests/troubleshoot/test_calibrator_assertions.py`: pytest-discovered, pyproject.toml:103
- `tests/troubleshoot/test_calibrator_eval_cases.py`: pytest-discovered, pyproject.toml:103

## Add to .gitignore
- none

## Remaining / Not Audited
- none (only the opening lines of most files were read, and no tests were run)

## Summary
- DELETE: 0 | REVIEW: 1 | KEEP: 49 | .gitignore: 0
