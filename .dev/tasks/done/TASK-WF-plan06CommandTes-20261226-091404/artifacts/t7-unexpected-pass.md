argv: env HOME=/tmp/tmp.h5GAHBGjZH UV_CACHE_DIR=/home/coder/.cache/uv uv run pytest tests/cli/eval/test_no_mcp_skip.py -rxs -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=4 of=11 truncated=no
raw: .dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/t7-unexpected-pass-20261226T095547Z-9efa0bd7.log sha256=9efa0bd7d4602aaa3a41bd8b12f05e23ff85d7a51ef4a942dd3ea266a1446e74 bytes=1011 lines=11 redactions=0
@@ raw 2-4 sha256=3edae91995cf2745548d34f1898a0b8d46cc17c50775eba221c14e9944619ab8
=================================== FAILURES ===================================
_______________ test_eval_run_no_mcp_skips_mcp_evals_end_to_end ________________
[XPASS(strict)] --no-mcp is not connected to eval run: the evaluation runs instead of being skipped (audit finding C-0421, recorded in issue 1703)
@@ raw 11-11 sha256=8c4e4874aab2465a21a0947b81e16c5af375c1b8ffee1cb4105db1e41a24bc8d
1 failed, 11 passed, 1 warning in 0.92s
