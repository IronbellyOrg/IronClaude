argv: uv run pytest .dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=43 of=44 truncated=no
raw: .dev/evidence/TASK-WF-proofBase-20261227-045543/red-2-20261227T050338Z-24154dcf.log sha256=24154dcffc70d713d10019b61842676cbdb4663123a5e34bea840e472bfb321c bytes=3067 lines=44 redactions=0
@@ raw 2-44 sha256=72e1dab7f8e84153f8828434dcd1450bf95573e3e983dea49f4e447df5469159
=================================== FAILURES ===================================
______________ test_a_test_inside_a_block_is_found[for x in y:-] _______________
.dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py:66: in test_a_test_inside_a_block_is_found
    assert names_and_flag(before, before.replace("assert 1", "assert 2")) == (["test_c"], False)
E   AssertionError: assert ([], True) == (['test_c'], False)
E     
E     At index 0 diff: [] != ['test_c']
E     Use -v to get more diff
________________ test_a_test_inside_a_block_is_found[while A:-] ________________
.dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py:66: in test_a_test_inside_a_block_is_found
    assert names_and_flag(before, before.replace("assert 1", "assert 2")) == (["test_c"], False)
E   AssertionError: assert ([], True) == (['test_c'], False)
E     
E     At index 0 diff: [] != ['test_c']
E     Use -v to get more diff
_________ test_a_test_inside_a_block_is_found[match x:\n    case 1:-] __________
.dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py:66: in test_a_test_inside_a_block_is_found
    assert names_and_flag(before, before.replace("assert 1", "assert 2")) == (["test_c"], False)
E   AssertionError: assert ([], True) == (['test_c'], False)
E     
E     At index 0 diff: [] != ['test_c']
E     Use -v to get more diff
__________ test_each_branch_of_a_repeated_test_is_compared[assert 1] ___________
.dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py:74: in test_each_branch_of_a_repeated_test_is_compared
    assert names_and_flag(TWICE, TWICE.replace(old, "assert 3")) == (["test_c"], False)
E   AssertionError: assert ([], True) == (['test_c'], False)
E     
E     At index 0 diff: [] != ['test_c']
E     Use -v to get more diff
_ test_a_moved_condition_or_a_repeated_class_line_is_reported[@skip\nclass T:\n    pass\nclass T:\n    pass\n-@skip\n-] _
.dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py:82: in test_a_moved_condition_or_a_repeated_class_line_is_reported
    assert names_and_flag(before, before.replace(old, new)) == ([], True)
E   assert ([], False) == ([], True)
E     
E     At index 1 diff: False != True
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py::test_a_test_inside_a_block_is_found[for x in y:-]
FAILED .dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py::test_a_test_inside_a_block_is_found[while A:-]
FAILED .dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py::test_a_test_inside_a_block_is_found[match x:\n    case 1:-]
FAILED .dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py::test_each_branch_of_a_repeated_test_is_compared[assert 1]
FAILED .dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py::test_a_moved_condition_or_a_repeated_class_line_is_reported[@skip\nclass T:\n    pass\nclass T:\n    pass\n-@skip\n-]
5 failed, 19 passed in 0.09s
