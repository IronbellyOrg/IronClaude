# Task 11: full-suite failures compared with a clean origin/integration checkout

Full suite on this branch (artifacts/t11-full-suite.log): 3 failed, 44830 passed, 117 skipped, 8 xfailed.

| Failing test | On this branch | On clean origin/integration (2bdfdd859) |
|---|---|---|
| tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval | fails | fails |
| tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module | fails | fails |
| tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified | fails | fails |

All three fail on the base too, so none is caused by this change. The base run (artifacts/t11-base-suite.log) ran only the two test files that hold these failures (3 failed, 271 passed); it was not a repeat of the whole suite, because every failure of this branch's full run sits in those two files.
The base checkout was made with git worktree add under a mktemp -d path (/tmp/t11-base.jjsRCmbc/co).
