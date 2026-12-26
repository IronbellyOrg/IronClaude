argv: env HOME=/tmp/tmp.h5GAHBGjZH UV_CACHE_DIR=/home/coder/.cache/uv uv run pytest tests/cli/eval/test_exit_codes.py tests/cli/eval/test_retention_policy.py tests/cli/eval/test_no_mcp_skip.py tests/cli/eval/test_single_command.py tests/cli/eval/test_no_pty_exclusion.py -rs -q
exit code: 0
result: fail
complete: yes
summary: kind=pytest kept=6 of=13 truncated=no
raw: .dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/t1-baseline-20261226T092759Z-f400b471.log sha256=f400b471ceef2f9c637ffe6a219e694a80b468a292f9df237adf4ffa3b435973 bytes=2017 lines=13 redactions=0
@@ raw 8-13 sha256=48d6150b419906d13b33e6d5f285305c6f27e656912631cc3ba3262ab129f359
=========================== short test summary info ============================
SKIPPED [1] tests/cli/eval/test_exit_codes.py:225: M5 expects-resolver (_build_expects_from_spec) not yet landed; _run_one_spec ships with expect_callables=() so this test cannot exercise the FAIL path. Un-skips when the resolver lands.
SKIPPED [1] tests/cli/eval/test_exit_codes.py:392: T04.10-followup-K002 production LifecycleExecutor (ClaudeProcessAdapter + PtyDriver) not yet landed; _NullLifecycleExecutor returns canned PASS instantly so this test cannot exercise the SIGINT cancellation path. Un-skips when the production executor replaces the null stub.
SKIPPED [1] tests/cli/eval/test_retention_policy.py:326: T04.10-followup-K002 production LifecycleExecutor (ClaudeProcessAdapter + PtyDriver) not yet landed; _NullLifecycleExecutor returns canned exit 0 instantly so the disk-budget poller cannot tick before the run completes. Un-skips when the production executor replaces the null stub.
SKIPPED [1] tests/cli/eval/test_no_mcp_skip.py:507: run_one closure does not yet honour --no-mcp (commands.py :1537-1548 currently short-circuits only --no-pty). Per-branch TEST-014 contract assertions above still pin the expected outcome shape; this end-to-end pin un-skips once the closure lands the capability_gate skip branch.
35 passed, 4 skipped, 1 warning in 4.41s
