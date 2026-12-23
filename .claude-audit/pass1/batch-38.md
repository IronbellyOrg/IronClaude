# Batch 38 Audit (Pass 1)
**Status**: Complete
**Files audited**: 50 / 50
**Date**: 2026-12-23

## Safe to Delete
- none

## Need Decision
- none

## Keep (verified legitimate)
- `tests/issue_watch/test_runner.py`: pytest-discovered test, pyproject.toml:103
- `tests/issue_watch/test_security_invariants.py`: pytest-discovered test, pyproject.toml:103
- `tests/issue_watch/test_shadow_acceptance.py`: pytest-discovered test, pyproject.toml:103
- `tests/issue_watch/test_slo_helper.py`: pytest-discovered test, pyproject.toml:103
- `tests/lifecycle/__init__.py`: empty package marker, imported through at tests/lifecycle/conftest.py:30
- `tests/lifecycle/conftest.py`: shared test setup, imported at tests/lifecycle/test_launch_paths.py:22
- `tests/lifecycle/fake_orca.py`: fake Orca command line, used at tests/lifecycle/conftest.py:35
- `tests/lifecycle/jobs.py`: job reader helper, imported at tests/lifecycle/conftest.py:30
- `tests/lifecycle/launch_superclaude.py`: test launcher script, used at tests/lifecycle/conftest.py:34
- `tests/lifecycle/test_fake_orca.py`: pytest-discovered test, pyproject.toml:103
- `tests/lifecycle/test_jobs.py`: pytest-discovered test, pyproject.toml:103
- `tests/lifecycle/test_launch_paths.py`: pytest-discovered test, pyproject.toml:103
- `tests/merged_pr_log/__init__.py`: package marker beside test_merged_pr_log.py, under test path pyproject.toml:103
- `tests/merged_pr_log/test_merged_pr_log.py`: pytest-discovered test of scripts/merged_pr_log.py, pyproject.toml:103
- `tests/observe/__init__.py`: empty package marker, imported through at tests/observe/test_golden_contract.py:19
- `tests/observe/conftest.py`: shared test setup, imported at tests/observe/live_child.py:22
- `tests/observe/live_child.py`: terminal test child process, used at tests/observe/test_live_screen_pty.py:19
- `tests/observe/record_golden.py`: sample recorder tool, imported at tests/observe/test_golden_contract.py:19
- `tests/observe/record_golden_questions.py`: sample builder tool, imported at tests/observe/test_golden_contract.py:369
- `tests/observe/release1_surface.py`: first-release comparison helper, imported at tests/observe/test_render.py:659
- `tests/observe/spike_child.py`: keyboard test child process, used at tests/observe/test_keys_spike.py:21
- `tests/observe/test_adapter.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_cancel.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_collector.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_commands.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_decision_adapter.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_deep_nesting.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_export.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_fixtures.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_golden_contract.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_height_budget.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_inspector_scroll.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_keys_spike.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_linkoff_screen_reference.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_live_screen_pty.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_parse.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_progress_floor.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_progress_read.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_progress_render.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_progress_screen.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_progress_view.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_question_cap.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_question_quiet_scope.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_questions.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_registration.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_render.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_sanitize.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_scale_grid.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_session.py`: pytest-discovered test, pyproject.toml:103
- `tests/observe/test_snapshot_schema.py`: pytest-discovered test, pyproject.toml:103

## Add to .gitignore
- none

## Remaining / Not Audited
- none (only the opening lines of each file were read, and no tests were run)

## Summary
- DELETE: 0 | REVIEW: 0 | KEEP: 50 | .gitignore: 0
