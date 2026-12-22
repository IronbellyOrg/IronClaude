# Base gate summary (untouched tree, branch head 7efa22639)

Summary and failure lines only. Environment commands run first: `make sync-dev`.

## 1. First run (before the environment fix)

- `make sync-dev`: completed (hooks 21 files, templates 52 files, output styles 2 files).
- `make verify-sync`: `✅ All components in sync.`
- `make lint`: `All checks passed!` (architecture policy: `✅ PASS — architecture policy compliant (5 warning(s))`)
- `make test` (full, alone, background): `= 5 failed, 44628 passed, 91 skipped, 8 xfailed, 9 warnings in 3276.14s (0:54:36) =`
  Failures:
  - `tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval`
  - `tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module`
  - `tests/hooks/test_ask_format_check.py::test_the_script_is_executable_and_stored_as_755`
  - `tests/hooks/test_ask_format_check_registration.py::test_the_script_is_a_file_with_mode_755`
  - `tests/skills/test_release_testing_build_template.py::test_the_script_is_a_bash_script_with_mode_755_and_passes_bash_n`

## 2. Environment fault and fix (as the owner's rule says)

- The three mode tests failed because scripts that git records as 755 were mode 700 in this worktree (`assert 448 == 493`). Fix: `chmod 755` on every tracked file git records as 100755.
- The two ruff tests failed with `No module named ruff` in the worktree venv. Fix: `uv sync --extra dev` (ruff 0.15.20 installed).
- No tracked file changed by these fixes (`git status` lists only untracked paths; modes are not tracked changes here).

## 3. Second full run (after the environment fix)

- `make test` (full, alone, background): `==== 44633 passed, 91 skipped, 8 xfailed, 9 warnings in 3250.39s (0:54:10) =====` and `rc=0`.
- No failure remains, so no failure needed the clean-copy comparison.

## 4. The two files that build the constants (both pass on the untouched tree)

- `uv run pytest tests/review/test_review_verify_citations.py -q`: `9 passed in 1.72s`
- `uv run pytest tests/review/test_review_manifest.py -q`: `60 passed in 2.01s`
