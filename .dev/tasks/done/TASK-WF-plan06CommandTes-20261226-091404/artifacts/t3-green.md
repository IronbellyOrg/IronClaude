argv: env HOME=/tmp/tmp.h5GAHBGjZH UV_CACHE_DIR=/home/coder/.cache/uv uv run pytest tests/cli/eval/test_exit_codes.py -v -rfEp
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=21 of=40 truncated=no
raw: .dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/t3-green-20261226T093850Z-20c7ccb5.log sha256=20c7ccb50c714a55f3f2bb2cdf4fd6f71f37ca9edd7ec1421c2615201e1c3ac4 bytes=3089 lines=40 redactions=0
@@ raw 1-8 sha256=2dd8037673931146f7a4799a7d7605477f13ba7b0a8daea9bbade6f4db64ad5b
============================= test session starts ==============================
platform linux -- Python 3.11.15, pytest-9.2.0, pluggy-1.7.0 -- /home/coder/workspaces/worktrees/IronClaude/issue-1763/.venv/bin/python
cachedir: .pytest_cache
SuperClaude: 6.5.0
rootdir: /home/coder/workspaces/worktrees/IronClaude/issue-1763
configfile: pyproject.toml
plugins: superclaude-6.5.0, anyio-4.16.0
collecting ... collected 11 items
@@ raw 28-40 sha256=18ff64da77ff76610d57c9396619dbaae99089877fa2aebb46d5ec6794e5647e
=========================== short test summary info ============================
PASSED tests/cli/eval/test_exit_codes.py::test_run_eval_cli_skips_only_its_user_without_the_program
PASSED tests/cli/eval/test_exit_codes.py::test_exit_code_0_clean_run
PASSED tests/cli/eval/test_exit_codes.py::test_exit_code_1_failing_run[fail]
PASSED tests/cli/eval/test_exit_codes.py::test_exit_code_1_failing_run[errored]
PASSED tests/cli/eval/test_exit_codes.py::test_exit_code_1_failing_run[timeout]
PASSED tests/cli/eval/test_exit_codes.py::test_exit_code_1_failing_run[xpass]
PASSED tests/cli/eval/test_exit_codes.py::test_exit_code_1_failing_run[executor-raises]
PASSED tests/cli/eval/test_exit_codes.py::test_exit_code_2_harness_error
PASSED tests/cli/eval/test_exit_codes.py::test_exit_code_3_interrupted_run
PASSED tests/cli/eval/test_exit_codes.py::test_interrupt_executor_sends_nothing_without_the_harness_handler
PASSED tests/cli/eval/test_exit_codes.py::test_no_magic_exit_code_literals_in_eval_module
======================== 11 passed, 1 warning in 2.55s =========================
