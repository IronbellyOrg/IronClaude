argv: env HOME=/tmp/tmp.h5GAHBGjZH UV_CACHE_DIR=/home/coder/.cache/uv uv run pytest tests/cli/eval/test_no_mcp_skip.py -rxs -q
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=3 of=10 truncated=no
raw: .dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/t7-xfail-final-20261226T095832Z-72ca7d17.log sha256=72ca7d1720e3b1b79e602fce8e885713002843a011a7759628ab2ddd455925d1 bytes=1007 lines=10 redactions=0
@@ raw 8-10 sha256=1c63828e7f85a85aaa430b2c5ad4ec420c89cad69862fcaf8f38036e9fed26f2
=========================== short test summary info ============================
XFAIL tests/cli/eval/test_no_mcp_skip.py::test_eval_run_no_mcp_skips_mcp_evals_end_to_end - --no-mcp is not connected to eval run: the evaluation runs instead of being skipped (audit finding C-0421, recorded in issue 1703)
11 passed, 1 xfailed, 1 warning in 1.01s
