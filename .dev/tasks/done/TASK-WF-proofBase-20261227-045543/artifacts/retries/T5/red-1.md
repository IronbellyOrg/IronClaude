argv: uv run pytest .dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=27 of=28 truncated=no
raw: .dev/evidence/TASK-WF-proofBase-20261227-045543/red-1-20261227T050121Z-cfc04de4.log sha256=cfc04de45f387af7429846c04d135165a0b3e53404b9765b7b060fa9f94230db bytes=1902 lines=28 redactions=0
@@ raw 2-28 sha256=50b25d023176d6b5e8e663d71b674736ac14905a7cca4ec87b23e1ada0d359f0
=================================== FAILURES ===================================
_________________ test_a_test_inside_a_block_is_found[if A:-] __________________
.dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py:59: in test_a_test_inside_a_block_is_found
    assert ([t["name"] for t in result["tests"]], result["helper_changed"]) == (["test_c"], False)
E   AssertionError: assert ([], True) == (['test_c'], False)
E     
E     At index 0 diff: [] != ['test_c']
E     Use -v to get more diff
______________ test_a_test_inside_a_block_is_found[with ctx():-] _______________
.dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py:59: in test_a_test_inside_a_block_is_found
    assert ([t["name"] for t in result["tests"]], result["helper_changed"]) == (["test_c"], False)
E   AssertionError: assert ([], True) == (['test_c'], False)
E     
E     At index 0 diff: [] != ['test_c']
E     Use -v to get more diff
_______ test_a_test_inside_a_block_is_found[try:-except E:\n    pass\n] ________
.dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py:59: in test_a_test_inside_a_block_is_found
    assert ([t["name"] for t in result["tests"]], result["helper_changed"]) == (["test_c"], False)
E   AssertionError: assert ([], True) == (['test_c'], False)
E     
E     At index 0 diff: [] != ['test_c']
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py::test_a_test_inside_a_block_is_found[if A:-]
FAILED .dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py::test_a_test_inside_a_block_is_found[with ctx():-]
FAILED .dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py::test_a_test_inside_a_block_is_found[try:-except E:\n    pass\n]
3 failed, 16 passed in 0.10s
