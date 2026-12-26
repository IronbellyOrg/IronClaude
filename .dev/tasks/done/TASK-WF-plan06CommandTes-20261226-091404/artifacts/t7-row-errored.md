argv: env HOME=/tmp/tmp.h5GAHBGjZH UV_CACHE_DIR=/home/coder/.cache/uv uv run pytest tests/cli/eval/test_no_mcp_skip.py -rxs -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=6 of=13 truncated=no
raw: .dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/t7-row-errored-20261226T095545Z-ef8f16cb.log sha256=ef8f16cb4e974352d4e1585a4d25d41f7ab01d89188213a803399aeda5ef27d2 bytes=1045 lines=13 redactions=0
@@ raw 2-6 sha256=dc6e456a4e8fb9e9b2036f98a223a727883210777493d5f7d8e7583efd959a5e
=================================== FAILURES ===================================
_______________ test_eval_run_no_mcp_skips_mcp_evals_end_to_end ________________
tests/cli/eval/test_no_mcp_skip.py:551: in test_eval_run_no_mcp_skips_mcp_evals_end_to_end
    pytest.fail(
E   Failed: row M1 is in an unexpected state: status='ERRORED' reason=''
@@ raw 13-13 sha256=673ae47f05d4fa350c6e3068e93e2768b8156ad8a276ebcbf206134535ddccd0
1 failed, 11 passed, 1 warning in 1.02s
