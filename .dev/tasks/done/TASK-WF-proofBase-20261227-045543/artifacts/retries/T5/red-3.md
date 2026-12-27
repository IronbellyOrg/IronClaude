argv: uv run pytest .dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=19 of=20 truncated=no
raw: .dev/evidence/TASK-WF-proofBase-20261227-045543/red-3-20261227T050520Z-7a0231ae.log sha256=7a0231ae0141fb6dde9e5450ee152509290b207eb108735ff0a4b09a20f69ec6 bytes=1457 lines=20 redactions=0
@@ raw 2-20 sha256=2be610f4f8f7ac2229ca430bbb868c5bdc78bb7b33e3ab9b50fa9edffd98c71b
=================================== FAILURES ===================================
_ test_a_moved_condition_or_a_repeated_class_line_is_reported[try:\n    pass\nexcept E as e:\n    pass\n-as e-as f] _
.dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py:84: in test_a_moved_condition_or_a_repeated_class_line_is_reported
    assert names_and_flag(before, before.replace(old, new)) == ([], True)
E   assert ([], False) == ([], True)
E     
E     At index 1 diff: False != True
E     Use -v to get more diff
_ test_a_moved_condition_or_a_repeated_class_line_is_reported[class T[A]:\n    pass\n-[A]-[B]] _
.dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py:84: in test_a_moved_condition_or_a_repeated_class_line_is_reported
    assert names_and_flag(before, before.replace(old, new)) == ([], True)
E   assert ([], False) == ([], True)
E     
E     At index 1 diff: False != True
E     Use -v to get more diff
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py::test_a_moved_condition_or_a_repeated_class_line_is_reported[try:\n    pass\nexcept E as e:\n    pass\n-as e-as f]
FAILED .dev/eval-workspaces/exp-proof-checks/tests/test_testdiff.py::test_a_moved_condition_or_a_repeated_class_line_is_reported[class T[A]:\n    pass\n-[A]-[B]]
2 failed, 24 passed in 0.10s
