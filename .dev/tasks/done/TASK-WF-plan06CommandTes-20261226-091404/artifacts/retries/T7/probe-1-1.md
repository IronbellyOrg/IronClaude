369fefedc2d1736bc54530fa82d80e1423dafc2f
family: stale-test-prose
defect form: a comment or docstring in the file describes the end-to-end --no-mcp test as it was before this task (real suite, short-circuit already working, tests "above")
command: grep -n -i -e "short-circuits" -e "tests above" -e "end_to_end" -e "End-to-end" -- tests/cli/eval/test_no_mcp_skip.py
before:
28:The end-to-end CLI test ``test_eval_run_no_mcp_skips_mcp_evals_end_to_end``
33:per-branch contract tests above pin the outcome shape the connected
432:# End-to-end — eval run --no-mcp short-circuits MCP-tagged real-suite specs
490:def test_eval_run_no_mcp_skips_mcp_evals_end_to_end(
coupled sites: line 28 (names the test, true, stays); line 490 (the test itself, stays); lines 33 and 432 are the two flagged lines
after:
28:The end-to-end CLI test ``test_eval_run_no_mcp_skips_mcp_evals_end_to_end``
432:# End-to-end — eval run --no-mcp on a one-evaluation suite (strict expected failure)
490:def test_eval_run_no_mcp_skips_mcp_evals_end_to_end(
