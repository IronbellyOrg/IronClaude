argv: env HOME=/tmp/tmp.h5GAHBGjZH UV_CACHE_DIR=/home/coder/.cache/uv uv run pytest tests/cli/eval/test_no_mcp_skip.py -rxs -q
exit code: 0
result: pass
complete: yes
summary: kind=pytest kept=3 of=10 truncated=no
raw: .dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/t7-xfail-20261226T095540Z-15fbaf65.log sha256=15fbaf658a4abc6c21164f12cd8de30fae7c1fb3641c5512dfdad321c1baff09 bytes=1007 lines=10 redactions=0
@@ raw 8-10 sha256=cfe0c3c68608bd549b36154c5fd96f56526cd84208a0cf8316df7cc3d4dcf52d
=========================== short test summary info ============================
XFAIL tests/cli/eval/test_no_mcp_skip.py::test_eval_run_no_mcp_skips_mcp_evals_end_to_end - --no-mcp is not connected to eval run: the evaluation runs instead of being skipped (audit finding C-0421, recorded in issue 1703)
11 passed, 1 xfailed, 1 warning in 1.20s
