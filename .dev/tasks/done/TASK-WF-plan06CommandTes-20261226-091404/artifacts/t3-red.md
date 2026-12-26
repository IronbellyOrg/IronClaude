argv: env HOME=/tmp/tmp.h5GAHBGjZH UV_CACHE_DIR=/home/coder/.cache/uv uv run pytest tests/cli/eval/test_exit_codes.py -v -rfEp
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=98 of=117 truncated=no
raw: .dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/t3-red-20261226T093831Z-1e82240a.log sha256=1e82240af2b40121d91c27b22468c8337f3f0ca2d7bd3508bc214fff1df9227b bytes=5680 lines=117 redactions=0
@@ raw 1-8 sha256=2dd8037673931146f7a4799a7d7605477f13ba7b0a8daea9bbade6f4db64ad5b
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1763/.venv/bin/python
cachedir: .pytest_cache
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1763
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 11 items
@@ raw 22-98 sha256=0b9abe76d273425c733b735db2b34ba7cb66505a9c738672b1483622ebdb1cc3
=================================== FAILURES ===================================
_______________________ test_exit_code_3_interrupted_run _______________________
tests/cli/eval/test_exit_codes.py:493: in test_exit_code_3_interrupted_run
    assert result.exit_code == RUN_INTERRUPTED_EXIT_CODE == EXIT_INTERRUPTED == 3, (
E   AssertionError: an interrupted run must exit 3, got 0
E     --- stdout ---
E     {
E       "run_id": "093826Z-7bac7f37",
E       "started_at": "2026-12-26T09:38:26Z",
E       "finished_at": "2026-12-26T09:38:26Z",
E       "duration_sec": 0.010529435006901622,
E       "suite": "/home/coder/workspaces/worktrees/IronClaude/issue-1763/src/superclaude/cli/eval/suites/eval_smoke.yaml",
E       "manifest_version": "1.0",
E       "parallel": 1,
E       "counts": {
E         "manifest_n": 3,
E         "expanded_n_prime": 3,
E         "kept_k": 1,
E         "skipped_s": 2,
E         "kept_plus_skipped_equals_n_prime": true
E       },
E       "totals": {
E         "passed": 1,
E         "failed": 0,
E         "skipped": 0,
E         "errored": 0,
E         "interrupted": 2,
E         "timeout": 0
E       },
E       "evals": [
E         {
E           "eval_id": "ES1",
E           "title": "eval doctor --json --no-mcp reports capabilities",
E           "status": "PASS",
E           "duration_sec": 0.0,
E           "expects": [],
E           "skip_reason": null,
E           "skip_flag_triggered": null,
E           "artifacts": {
E             "logs.jsonl": "per-eval/ES1/logs.jsonl"
E           },
E           "error_class": null
E         },
E         {
E           "eval_id": "ES2",
E           "title": "eval list --json enumerates suite manifests",
E           "status": "INTERRUPTED",
E           "duration_sec": 0.0,
E           "expects": [],
E           "skip_reason": null,
E           "skip_flag_triggered": null,
E           "artifacts": {
E             "logs.jsonl": "per-eval/ES2/logs.jsonl"
E           },
E           "error_class": null
E         },
E         {
E           "eval_id": "ES3",
E           "title": "eval run --suite real --no-pty skips all 15 real evals and emits artifacts",
E           "status": "INTERRUPTED",
E           "duration_sec": 0.0,
E           "expects": [],
E           "skip_reason": null,
E           "skip_flag_triggered": null,
E           "artifacts": {
E             "logs.jsonl": "per-eval/ES3/logs.jsonl"
E           },
E           "error_class": null
E         }
E       ],
E       "artifacts": {}
E     }
E     
E     --- stderr ---
E     
E   assert 0 == 3
E    +  where 0 = <Result okay>.exit_code
@@ raw 105-117 sha256=d0c234731ec6c9815c956c57a93ce15f6e533e4ef695682bb761664242d65d74
=========================== short test summary info ============================
FAILED tests/cli/eval/test_exit_codes.py::test_exit_code_3_interrupted_run - ...
PASSED tests/cli/eval/test_exit_codes.py::test_run_eval_cli_skips_only_its_user_without_the_program
PASSED tests/cli/eval/test_exit_codes.py::test_exit_code_0_clean_run
PASSED tests/cli/eval/test_exit_codes.py::test_exit_code_1_failing_run[fail]
PASSED tests/cli/eval/test_exit_codes.py::test_exit_code_1_failing_run[errored]
PASSED tests/cli/eval/test_exit_codes.py::test_exit_code_1_failing_run[timeout]
PASSED tests/cli/eval/test_exit_codes.py::test_exit_code_1_failing_run[xpass]
PASSED tests/cli/eval/test_exit_codes.py::test_exit_code_1_failing_run[executor-raises]
PASSED tests/cli/eval/test_exit_codes.py::test_exit_code_2_harness_error
PASSED tests/cli/eval/test_exit_codes.py::test_interrupt_executor_sends_nothing_without_the_harness_handler
PASSED tests/cli/eval/test_exit_codes.py::test_no_magic_exit_code_literals_in_eval_module
=================== 1 failed, 10 passed, 1 warning in 7.47s ====================
