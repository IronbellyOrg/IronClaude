# T11 full suite result

Command: `uv run pytest -q -p no:cacheprovider` (log: `./t11-tests.log`).
Result: 6 failed, 42919 passed, 114 skipped, 8 xfailed (47 min). None of the six touches a file this change edits (`git diff 13d0aa6de` over `src/superclaude/hooks`, `tests/hooks`, `tests/observe`, `tests/cli` and `tests/skills/test_issue_orca_worktree.py` is empty).

The base is commit 13d0aa6de (the branch point, same as `origin/integration`'s tip when the branch was cut), extracted with `git archive` into `/tmp/base1479` and run there with the same command on the six tests:

| Failing test | On the base | Cause |
|---|---|---|
| `tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval` | fails the same way | `No module named ruff` in the venv python |
| `tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module` | fails the same way | `No module named ruff` in the venv python |
| `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified` | fails the same way | `git add .claude/settings.local.json` refused (the path is git-ignored here) |
| `tests/hooks/test_ask_format_check.py::test_the_script_is_executable_and_stored_as_755` | passes on the archive | this checkout was created under umask 077: all 176 tracked executables are mode 700 on disk (git records 755); the test reads the disk mode |
| `tests/hooks/test_ask_format_check_registration.py::test_the_script_is_a_file_with_mode_755` | passes on the archive | same cause as the row above |
| `tests/observe/test_commands.py::test_fixture_mode_writes_no_snapshot_unless_asked` | passes alone on this branch (46 passed) | order or timing dependent inside the full run; not reproduced |

No failure comes from this change (see the rerun at the end of this file).

## Base-run output for the three rows that do not fail on a plain base archive

Run in /tmp/base1479 (git archive of 13d0aa6de) with the hook script set to mode 700, which is the mode every tracked executable has in this checkout:

```
## base, hook script mode 700 like this checkout
============================= test session starts ==============================
=================================== FAILURES ===================================
E   assert 448 == 493
=========================== short test summary info ============================
FAILED tests/hooks/test_ask_format_check.py::test_the_script_is_executable_and_stored_as_755
FAILED tests/hooks/test_ask_format_check_registration.py::test_the_script_is_a_file_with_mode_755
============================== 2 failed in 0.49s ===============================
## base, tests/observe whole folder

============================ 1753 passed in 46.87s =============================
```

So the two mode tests fail on the base too once the file has this checkout's disk mode. The observe test passes in its whole folder on the base (1753 passed) and on this branch (1753 passed); its failure in the full run was a missing temporary file (`asked.json`, log line 1574 of t11-tests.log), not reproduced in either place.

make sync-dev and make verify-sync: see the end of ./t11-tests.log (both rc=0, "All components in sync").

## Rerun after the Task 12 changes (`./t12-suite.log`)

`uv run pytest -q -p no:cacheprovider` again on the final tree: 5 failed, 42920 passed, 114 skipped, 8 xfailed (55 min). The five are the two `ruff` tests, `test_ws_tracked_settings_file_is_not_modified` (all three fail the same way on the base, rows above) and the two mode-755 tests (they fail on the base as well once the hook script has this checkout's mode 700, rows above). `tests/observe/test_commands.py::test_fixture_mode_writes_no_snapshot_unless_asked` passed in this run, so it is not a failure of this change.
