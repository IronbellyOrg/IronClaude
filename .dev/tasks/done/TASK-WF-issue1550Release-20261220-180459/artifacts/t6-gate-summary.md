# Regression gate of issue 1550 (Task 6), 2026-12-20

Logs next to this file: `t6-gate-targeted.log`, `t6-gate-full.log`, `t6-lint-sync.log`.

| Step | Result | Evidence |
|---|---|---|
| `uv run pytest tests/skills/test_release_testing_*.py tests/commands/test_release_testing_command.py tests/release_prep/ -v` | 1463 passed, 1 failed | `t6-gate-targeted.log` last lines (the failure is the mode test of `build-template.sh` below) |
| `uv run pytest` (whole suite) | 42911 passed, 6 failed, 114 skipped, 8 xfailed | `t6-gate-full.log` line 41 |
| `make lint` | architecture policy PASS (0 errors, 5 warnings), `ruff check .` all checks passed | `t6-lint-sync.log` lines 13 and 16 |
| `make verify-sync` | all components in sync | `t6-lint-sync.log` line 21 |

The 6 failed tests, and why none comes from this change (the diff touches none of the files they read):

- `tests/skills/test_release_testing_build_template.py::test_the_script_is_a_bash_script_with_mode_755_and_passes_bash_n`, `tests/hooks/test_ask_format_check.py::test_the_script_is_executable_and_stored_as_755` and `tests/hooks/test_ask_format_check_registration.py::test_the_script_is_a_file_with_mode_755`: they require file mode 755, and the files of this worktree checkout have mode 700 on disk (the git index records 100755 and the diff has no mode change). Environment of this checkout.
- `tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval` and `::test_ruff_passes_on_real_adapter_module`: the test runs `python -m ruff`, and this venv answers `No module named ruff` (stderr read by rerunning the second test alone). Environment.
- `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`: its scratch repository fails on `git add .claude/settings.local.json` (an ignored file); read by rerunning the test alone. Environment.

A fresh checkout in CI is where these are decided; the pull request names them.
