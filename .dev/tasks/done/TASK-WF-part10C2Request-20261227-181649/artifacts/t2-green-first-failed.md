argv: uv run pytest .dev/eval-workspaces/exp-find-then-disprove/ -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=11 of=29 truncated=no
raw: .dev/evidence/TASK-WF-part10C2Request-20261227-181649/t2-green-20261227T183212Z-310da0a0.log sha256=310da0a0ab2349123a25423fd97428a644346ce1fb374cf7232d7804f81c99d3 bytes=2225 lines=29 redactions=0
@@ raw 19-29 sha256=2e4ac72a092506628e8fbd59e288a7463db027fa3d1b4b17029ee0b22216d645
=================================== FAILURES ===================================
_______ test_an_outside_fault_lists_no_call_and_counts_its_tokens_apart ________
.dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py:87: in test_an_outside_fault_lists_no_call_and_counts_its_tokens_apart
    assert (row["calls"], row["invalid_attempt_tokens"], ids) == ([], 5009, {"m1"})
E   AssertionError: assert ([], 15027, {'m1'}) == ([], 5009, {'m1'})
E     
E     At index 1 diff: 15027 != 5009
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-find-then-disprove/tests/test_rows_review.py::test_an_outside_fault_lists_no_call_and_counts_its_tokens_apart
1 failed, 1261 passed in 44.75s
