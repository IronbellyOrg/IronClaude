argv: env HOME=/tmp/tmp.h5GAHBGjZH UV_CACHE_DIR=/home/coder/.cache/uv uv run pytest tests/cli/eval/test_no_mcp_skip.py -rxs -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=11 of=18 truncated=no
raw: .dev/evidence/TASK-WF-plan06CommandTes-20261226-091404/t7-bad-flag-20261226T095543Z-ff979897.log sha256=ff9798979145782278271a0c8f6b077f50ac506d10d2ff228acec4d168f99654 bytes=1189 lines=18 redactions=0
@@ raw 2-11 sha256=7fcdd25c20116d59ad28f6a855298bebfc13f1b57a4cc59ee1b3e38ee78132b5
=================================== FAILURES ===================================
_______________ test_eval_run_no_mcp_skips_mcp_evals_end_to_end ________________
tests/cli/eval/test_no_mcp_skip.py:532: in test_eval_run_no_mcp_skips_mcp_evals_end_to_end
    pytest.fail(
E   Failed: eval run --no-mcp exit_code=2
E   stderr:
E   Usage: eval run [OPTIONS]
E   Try 'eval run --help' for help.
E   
E   Error: No such option '--suites-dir'. (Did you mean one of: '--output-dir', '--suite'?)
@@ raw 18-18 sha256=cdf2aa1a79ec6d4c5c9e8a91ef0b210666f1b6a10488c79842e3427cf9a3e0a4
1 failed, 11 passed, 1 warning in 0.97s
