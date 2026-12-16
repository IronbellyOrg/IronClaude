# Full-suite failures compared with a clean `origin/integration` (issue 1388)

Written 2026-12-15, after the final run. The order of the owner was: run the full suite and compare any failure with a clean `origin/integration`.

## Result

The three tests that fail in the full suite on this machine fail in the same way on a clean `origin/integration`, with none of the changes of issue 1388 in the tree. They are not caused by this work. Every other test (40249) passes.

| Test | On clean `origin/integration` (`f718c22af`) | On the final branch (full suite) | Cause seen |
|---|---|---|---|
| `tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval` | fails | fails | the project's virtual environment has no `ruff` module (`No module named ruff`); `ruff` is reachable only through `uv run ruff` here |
| `tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module` | fails | fails | same |
| `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` | fails | fails | `git add .claude/settings.local.json` returns a non-zero exit in the test's temporary repository (the file is ignored by `.gitignore:127`, `.claude/*`) |

## How it was measured

1. Baseline: a branch `clayphi/issue-1388-final` was cut from `origin/integration` at `f718c22af` (which holds the merged pull request 1393). Before any change was made on it, the three tests were run alone: `uv run pytest -q -p no:cacheprovider <the three test ids>`. Result: `3 failed in 1.58s`.
2. Final: after the last change, the local `.claude/` mirror was refreshed with `make sync-dev` (`make verify-sync`: All components in sync), then the whole suite was run: `uv run pytest -q -p no:cacheprovider`. Result: `3 failed, 40249 passed, 112 skipped, 2 xfailed, 9 warnings in 3095.56s (0:51:35)`.
3. The failing set is identical in both runs.

## Earlier results of this fix (pull request 1393, merged)

The same three tests failed in the full suite run before pull request 1393 was opened (39774 passed, 3 failed). In CI for that pull request, one different test (`tests/hooks/test_launch_level_pre_push.py::test_t16a_killed_supervisor_orphaned[main]`, a process-kill test) failed once and passed on a re-run of the failed job with no code change; the last six `Tests` runs on `integration` were green and the test passes locally.

## What is not claimed

These three failures are not fixed here. They are environment problems of this machine (and of any checkout whose virtual environment has no `ruff` module), outside the findings of issue 1388. The CI of the repository runs the suite in its own environment and was green on `integration`.
