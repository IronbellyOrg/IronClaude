# T9: the five failing tests of tests/cli are red without this branch's change

Run 1 (t9-cli.log:8): 5 failed, 2613 passed. The five tests:

- tests/cli/eval/test_claude_process_adapter.py::test_ruff_flags_synthetic_anthropic_import_under_cli_eval
- tests/cli/eval/test_claude_process_adapter.py::test_ruff_passes_on_real_adapter_module
  cause: the test runs `<venv python> -m ruff`, and the venv has no ruff module ("No module named ruff").
- tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero, test_V2_missing_claude_hook_detected, test_V7_regression_to_master
  cause: `make verify-sync` reports drift because the project copies of the primitives were never synced in this worktree.

Baseline (t9-baseline.log:last line): the same five fail with the same causes in a copy of the worktree from which the new package, its tests and its registration were removed ("5 failed, 16 passed").

The roster test passes with the new command registered (t9-roster.log). The one failure of the first tests/engine run (a timed group-kill test) did not repeat: tests/engine/test_worker.py alone passed, 101 passed, and the whole folder passed on rerun, 449 passed (t9-engine-rerun.log:6).
