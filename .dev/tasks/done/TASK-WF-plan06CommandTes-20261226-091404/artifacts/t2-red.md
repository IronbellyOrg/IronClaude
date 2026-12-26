argv: env HOME=/tmp/tmp.h5GAHBGjZH UV_CACHE_DIR=/home/coder/.cache/uv uv run pytest tests/cli/eval/test_exit_codes.py -q -k exit_code_1
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=364 of=371 truncated=no
raw: .dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/t2-red-20261226T093301Z-a6804376.log sha256=a680437680560be1e97eb9aa60c4256ff0a11605b947f1a55bf3c63197e90890 bytes=12833 lines=371 redactions=0
@@ raw 2-358 sha256=7191a023d9e4ceeeb2cd023ee86efd547670e77140fb44aa06446f65b085ff29
=================================== FAILURES ===================================
______________________ test_exit_code_1_failing_run[fail] ______________________
tests/cli/eval/test_exit_codes.py:302: in test_exit_code_1_failing_run
    assert result.exit_code == RUN_FAILURES_EXIT_CODE == 1, (
E   AssertionError: failing run must exit 1, got 0
E     --- stdout ---
E     {
E       "run_id": "093301Z-94677b7e",
E       "started_at": "2026-12-26T09:33:01Z",
E       "finished_at": "2026-12-26T09:33:01Z",
E       "duration_sec": 0.0016057349275797606,
E       "suite": "/home/coder/workspaces/worktrees/IronClaude/issue-1763/src/superclaude/cli/eval/suites/eval_smoke.yaml",
E       "manifest_version": "1.0",
E       "parallel": 1,
E       "counts": {
E         "manifest_n": 3,
E         "expanded_n_prime": 3,
E         "kept_k": 3,
E         "skipped_s": 0,
E         "kept_plus_skipped_equals_n_prime": true
E       },
E       "totals": {
E         "passed": 0,
E         "failed": 3,
E         "skipped": 0,
E         "errored": 0,
E         "interrupted": 0,
E         "timeout": 0
E       },
E       "evals": [
E         {
E           "eval_id": "ES1",
E           "title": "eval doctor --json --no-mcp reports capabilities",
E           "status": "FAIL",
E           "duration_sec": 0.0,
E           "expects": [],
E           "skip_reason": null,
E           "skip_flag_triggered": null,
E           "artifacts": {},
E           "error_class": null
E         },
E         {
E           "eval_id": "ES2",
E           "title": "eval list --json enumerates suite manifests",
E           "status": "FAIL",
E           "duration_sec": 0.0,
E           "expects": [],
E           "skip_reason": null,
E           "skip_flag_triggered": null,
E           "artifacts": {},
E           "error_class": null
E         },
E         {
E           "eval_id": "ES3",
E           "title": "eval run --suite real --no-pty skips all 15 real evals and emits artifacts",
E           "status": "FAIL",
E           "duration_sec": 0.0,
E           "expects": [],
E           "skip_reason": null,
E           "skip_flag_triggered": null,
E           "artifacts": {},
E           "error_class": null
E         }
E       ],
E       "artifacts": {}
E     }
E     
E     --- stderr ---
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
____________________ test_exit_code_1_failing_run[errored] _____________________
tests/cli/eval/test_exit_codes.py:302: in test_exit_code_1_failing_run
    assert result.exit_code == RUN_FAILURES_EXIT_CODE == 1, (
E   AssertionError: failing run must exit 1, got 0
E     --- stdout ---
E     {
E       "run_id": "093301Z-94677b7e",
E       "started_at": "2026-12-26T09:33:01Z",
E       "finished_at": "2026-12-26T09:33:01Z",
E       "duration_sec": 0.001149988966062665,
E       "suite": "/home/coder/workspaces/worktrees/IronClaude/issue-1763/src/superclaude/cli/eval/suites/eval_smoke.yaml",
E       "manifest_version": "1.0",
E       "parallel": 1,
E       "counts": {
E         "manifest_n": 3,
E         "expanded_n_prime": 3,
E         "kept_k": 3,
E         "skipped_s": 0,
E         "kept_plus_skipped_equals_n_prime": true
E       },
E       "totals": {
E         "passed": 0,
E         "failed": 0,
E         "skipped": 0,
E         "errored": 3,
E         "interrupted": 0,
E         "timeout": 0
E       },
E       "evals": [
E         {
E           "eval_id": "ES1",
E           "title": "eval doctor --json --no-mcp reports capabilities",
E           "status": "ERRORED",
E           "duration_sec": 0.0,
E           "expects": [],
E           "skip_reason": null,
E           "skip_flag_triggered": null,
E           "artifacts": {},
E           "error_class": null
E         },
E         {
E           "eval_id": "ES2",
E           "title": "eval list --json enumerates suite manifests",
E           "status": "ERRORED",
E           "duration_sec": 0.0,
E           "expects": [],
E           "skip_reason": null,
E           "skip_flag_triggered": null,
E           "artifacts": {},
E           "error_class": null
E         },
E         {
E           "eval_id": "ES3",
E           "title": "eval run --suite real --no-pty skips all 15 real evals and emits artifacts",
E           "status": "ERRORED",
E           "duration_sec": 0.0,
E           "expects": [],
E           "skip_reason": null,
E           "skip_flag_triggered": null,
E           "artifacts": {},
E           "error_class": null
E         }
E       ],
E       "artifacts": {}
E     }
E     
E     --- stderr ---
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
____________________ test_exit_code_1_failing_run[timeout] _____________________
tests/cli/eval/test_exit_codes.py:302: in test_exit_code_1_failing_run
    assert result.exit_code == RUN_FAILURES_EXIT_CODE == 1, (
E   AssertionError: failing run must exit 1, got 0
E     --- stdout ---
E     {
E       "run_id": "093301Z-94677b7e",
E       "started_at": "2026-12-26T09:33:01Z",
E       "finished_at": "2026-12-26T09:33:01Z",
E       "duration_sec": 0.001185316126793623,
E       "suite": "/home/coder/workspaces/worktrees/IronClaude/issue-1763/src/superclaude/cli/eval/suites/eval_smoke.yaml",
E       "manifest_version": "1.0",
E       "parallel": 1,
E       "counts": {
E         "manifest_n": 3,
E         "expanded_n_prime": 3,
E         "kept_k": 3,
E         "skipped_s": 0,
E         "kept_plus_skipped_equals_n_prime": true
E       },
E       "totals": {
E         "passed": 0,
E         "failed": 0,
E         "skipped": 0,
E         "errored": 0,
E         "interrupted": 0,
E         "timeout": 3
E       },
E       "evals": [
E         {
E           "eval_id": "ES1",
E           "title": "eval doctor --json --no-mcp reports capabilities",
E           "status": "TIMEOUT",
E           "duration_sec": 0.0,
E           "expects": [],
E           "skip_reason": null,
E           "skip_flag_triggered": null,
E           "artifacts": {},
E           "error_class": null
E         },
E         {
E           "eval_id": "ES2",
E           "title": "eval list --json enumerates suite manifests",
E           "status": "TIMEOUT",
E           "duration_sec": 0.0,
E           "expects": [],
E           "skip_reason": null,
E           "skip_flag_triggered": null,
E           "artifacts": {},
E           "error_class": null
E         },
E         {
E           "eval_id": "ES3",
E           "title": "eval run --suite real --no-pty skips all 15 real evals and emits artifacts",
E           "status": "TIMEOUT",
E           "duration_sec": 0.0,
E           "expects": [],
E           "skip_reason": null,
E           "skip_flag_triggered": null,
E           "artifacts": {},
E           "error_class": null
E         }
E       ],
E       "artifacts": {}
E     }
E     
E     --- stderr ---
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
_____________________ test_exit_code_1_failing_run[xpass] ______________________
tests/cli/eval/test_exit_codes.py:302: in test_exit_code_1_failing_run
    assert result.exit_code == RUN_FAILURES_EXIT_CODE == 1, (
E   AssertionError: failing run must exit 1, got 0
E     --- stdout ---
E     {
E       "run_id": "093301Z-94677b7e",
E       "started_at": "2026-12-26T09:33:01Z",
E       "finished_at": "2026-12-26T09:33:01Z",
E       "duration_sec": 0.001434609992429614,
E       "suite": "/home/coder/workspaces/worktrees/IronClaude/issue-1763/src/superclaude/cli/eval/suites/eval_smoke.yaml",
E       "manifest_version": "1.0",
E       "parallel": 1,
E       "counts": {
E         "manifest_n": 3,
E         "expanded_n_prime": 3,
E         "kept_k": 3,
E         "skipped_s": 0,
E         "kept_plus_skipped_equals_n_prime": true
E       },
E       "totals": {
E         "passed": 0,
E         "failed": 3,
E         "skipped": 0,
E         "errored": 0,
E         "interrupted": 0,
E         "timeout": 0
E       },
E       "evals": [
E         {
E           "eval_id": "ES1",
E           "title": "eval doctor --json --no-mcp reports capabilities",
E           "status": "XPASS",
E           "duration_sec": 0.0,
E           "expects": [],
E           "skip_reason": null,
E           "skip_flag_triggered": null,
E           "artifacts": {},
E           "error_class": null
E         },
E         {
E           "eval_id": "ES2",
E           "title": "eval list --json enumerates suite manifests",
E           "status": "XPASS",
E           "duration_sec": 0.0,
E           "expects": [],
E           "skip_reason": null,
E           "skip_flag_triggered": null,
E           "artifacts": {},
E           "error_class": null
E         },
E         {
E           "eval_id": "ES3",
E           "title": "eval run --suite real --no-pty skips all 15 real evals and emits artifacts",
E           "status": "XPASS",
E           "duration_sec": 0.0,
E           "expects": [],
E           "skip_reason": null,
E           "skip_flag_triggered": null,
E           "artifacts": {},
E           "error_class": null
E         }
E       ],
E       "artifacts": {}
E     }
E     
E     --- stderr ---
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
________________ test_exit_code_1_failing_run[executor-raises] _________________
tests/cli/eval/test_exit_codes.py:302: in test_exit_code_1_failing_run
    assert result.exit_code == RUN_FAILURES_EXIT_CODE == 1, (
E   AssertionError: failing run must exit 1, got 0
E     --- stdout ---
E     {
E       "run_id": "093301Z-94677b7e",
E       "started_at": "2026-12-26T09:33:01Z",
E       "finished_at": "2026-12-26T09:33:01Z",
E       "duration_sec": 0.02881948696449399,
E       "suite": "/home/coder/workspaces/worktrees/IronClaude/issue-1763/src/superclaude/cli/eval/suites/eval_smoke.yaml",
E       "manifest_version": "1.0",
E       "parallel": 1,
E       "counts": {
E         "manifest_n": 3,
E         "expanded_n_prime": 3,
E         "kept_k": 3,
E         "skipped_s": 0,
E         "kept_plus_skipped_equals_n_prime": true
E       },
E       "totals": {
E         "passed": 0,
E         "failed": 0,
E         "skipped": 0,
E         "errored": 3,
E         "interrupted": 0,
E         "timeout": 0
E       },
E       "evals": [
E         {
E           "eval_id": "ES1",
E           "title": "eval doctor --json --no-mcp reports capabilities",
E           "status": "ERRORED",
E           "duration_sec": 0.0,
E           "expects": [],
E           "skip_reason": null,
E           "skip_flag_triggered": null,
E           "artifacts": {
E             "logs.jsonl": "per-eval/ES1/logs.jsonl"
E           },
E           "error_class": "builtins.RuntimeError"
E         },
E         {
E           "eval_id": "ES2",
E           "title": "eval list --json enumerates suite manifests",
E           "status": "ERRORED",
E           "duration_sec": 0.0,
E           "expects": [],
E           "skip_reason": null,
E           "skip_flag_triggered": null,
E           "artifacts": {
E             "logs.jsonl": "per-eval/ES2/logs.jsonl"
E           },
E           "error_class": "builtins.RuntimeError"
E         },
E         {
E           "eval_id": "ES3",
E           "title": "eval run --suite real --no-pty skips all 15 real evals and emits artifacts",
E           "status": "ERRORED",
E           "duration_sec": 0.0,
E           "expects": [],
E           "skip_reason": null,
E           "skip_flag_triggered": null,
E           "artifacts": {
E             "logs.jsonl": "per-eval/ES3/logs.jsonl"
E           },
E           "error_class": "builtins.RuntimeError"
E         }
E       ],
E       "artifacts": {}
E     }
E     
E     --- stderr ---
E     
E   assert 0 == 1
E    +  where 0 = <Result okay>.exit_code
@@ raw 365-371 sha256=fcfa8b4bd027f06e53c1852b1a33fd009bb9e62ef914d512b2dcc1ca701178df
=========================== short test summary info ============================
FAILED tests/cli/eval/test_exit_codes.py::test_exit_code_1_failing_run[fail]
FAILED tests/cli/eval/test_exit_codes.py::test_exit_code_1_failing_run[errored]
FAILED tests/cli/eval/test_exit_codes.py::test_exit_code_1_failing_run[timeout]
FAILED tests/cli/eval/test_exit_codes.py::test_exit_code_1_failing_run[xpass]
FAILED tests/cli/eval/test_exit_codes.py::test_exit_code_1_failing_run[executor-raises]
5 failed, 5 deselected, 1 warning in 1.00s
