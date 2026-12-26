argv: env HOME=/tmp/tmp.h5GAHBGjZH UV_CACHE_DIR=/home/coder/.cache/uv uv run pytest tests/cli/eval -q -rxs
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=3 of=29 truncated=no
raw: .dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/t8-eval-tests-20261226T100040Z-5cef3f65.log sha256=5cef3f6539ac23726cf6706f4dc7451f8330e5072db62d4a0631f06a4e032f69 bytes=2530 lines=29 redactions=0
@@ raw 27-29 sha256=b089de2336a084cb09b5d3267ea8bfac2923cf4c71103f114a1595c8cdf55d70
=========================== short test summary info ============================
XFAIL tests/cli/eval/test_no_mcp_skip.py::test_eval_run_no_mcp_skips_mcp_evals_end_to_end - --no-mcp is not connected to eval run: the evaluation runs instead of being skipped (audit finding C-0421, recorded in issue 1703)
1418 passed, 1 xfailed, 1 warning in 27.70s
