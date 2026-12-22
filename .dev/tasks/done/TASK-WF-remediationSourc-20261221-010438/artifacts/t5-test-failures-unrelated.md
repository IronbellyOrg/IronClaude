# make test: the seven failures of ./t5-make-test.log and why they do not come from this change

`make test` ended with `7 failed, 42968 passed, 89 skipped, 8 xfailed` (t5-make-test.log, line with `= 7 failed`). The five files this task set changes (`validate_related_issues.py`, `merge_related_issues.py`, `refs/create.md`, `tests/skills/test_issue_build_shortlist.py`, `tests/skills/test_issue_post_guards.py`) are the only modified tracked files of the checkout, and none of the failing tests reads them. A second run of six of the seven failing tests alone (the synthetic-import ruff test was not part of it) gave 5 failed and 4 passed: the timing test did not repeat.

| Test | Result on the second run | Cause seen in its own error text |
|---|---|---|
| tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module | fails | the test runs `.venv/bin/python -m ruff` and the venv holds no `ruff` module (`No module named ruff`); `uv run ruff` is what `make lint` uses and it passes |
| tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval | not re-run | the same missing `ruff` module is the likely cause; not verified |
| tests/hooks/test_ask_format_check.py::test_the_script_is_executable_and_stored_as_755 | fails | the checked-out script has mode 0700 (`33216`), the test wants 0755 (`493`); the index holds mode 100755; the checkout was made under a restrictive umask |
| tests/hooks/test_ask_format_check_registration.py::test_the_script_is_a_file_with_mode_755 | fails | same 0700 against 0755 |
| tests/skills/test_release_testing_build_template.py::test_the_script_is_a_bash_script_with_mode_755_and_passes_bash_n | fails | same 0700 against 0755 for `build-template.sh` |
| tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified | fails | its own temporary repository: `git add .claude/settings.local.json` returned exit status 1 |
| tests/hooks/test_launch_level_guard.py::test_speed_large_commands[git-status-lines-64KB] | passes alone, failed under the full run | a timing test that ran while the full suite loaded the machine |

## The same tests with the five changed files at their HEAD content (F1.1 of review r1-1)

`./t5-baseline-failures.log`: the five changed files were put back to their HEAD content (`git show HEAD:<path>`), the six tests above that fail on the second run (the five persistent ones and the synthetic-import ruff test) were run, and the files were restored afterwards (the log's first line reports 0 modified tracked files during the run). Result: `6 failed in 50.55s` (log line 8), the same six tests, so these failures exist without this change, in this checkout. The timing test `test_speed_large_commands[git-status-lines-64KB]` passed when run alone with the changed files in place and is a load-dependent test; it was not part of the baseline run.

So `make test` of this checkout is red for six reasons that do not come from the issue 1051 change (a venv without the `ruff` module, three scripts checked out with mode 0700 instead of the 0755 in the index, a temporary-repository `git add` of an ignored path) plus one timing test. Nothing was installed and no file mode was changed to make them pass; they are reported as they are. Acceptance of the red full suite as a scoped gap is the owner's decision (Ruling), not this log's.
