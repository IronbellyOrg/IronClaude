# Full suite result (2026-12-15)


-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================== short test summary info ============================
FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
FAILED tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
FAILED tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified
= 3 failed, 39774 passed, 112 skipped, 2 xfailed, 9 warnings in 2525.91s (0:42:05) =

Three failures, none caused by this change:
- tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval and ::test_ruff_passes_on_real_adapter_module: the venv python reports 'No module named ruff' (ruff runs only through uv run ruff here); no file of this change is ruff configuration or the adapter.
- tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified: git add of .claude/settings.local.json fails in the test's temporary repository; no file of this change touches the Orca worktree script or that test.
Rerun alone: the same 3 fail, 1.31s. The other 39774 tests pass.

Not reproduced on a clean origin/integration checkout (no second checkout was made); the claim rests on the failure causes above and on the fact that no changed file is related to them.
