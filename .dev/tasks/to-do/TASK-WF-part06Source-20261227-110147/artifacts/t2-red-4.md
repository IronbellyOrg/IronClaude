argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=12 of=13 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261227-110147/t2-red-4-20261227T113320Z-c4b7da7b.log sha256=c4b7da7b373f1b8eb87fd8ca93fb0a11f7311541a3574776c7ee1bd29d8d2539 bytes=1261 lines=13 redactions=0
@@ raw 2-13 sha256=6b4280990b28f5801bcc1f8a0ba2122db8a1d4e5258237f04546b2f476535504
=================================== FAILURES ===================================
_ test_a_name_the_task_adds_to_a_changed_module_is_expected_to_be_absent_while_loading _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:248: in test_a_name_the_task_adds_to_a_changed_module_is_expected_to_be_absent_while_loading
    assert run.check_env(folder, work=work) == 0
E   AssertionError: assert 1 == 0
E    +  where 1 = <function check_env at 0x74692a02cea0>(PosixPath('/tmp/pytest-of-coder/pytest-4501/test_a_name_the_task_adds_to_a0/folder'), work=PosixPath('/tmp/pytest-of-coder/pytest-4501/test_a_name_the_task_adds_to_a0/work'))
E    +    where <function check_env at 0x74692a02cea0> = run.check_env
----------------------------- Captured stdout call -----------------------------
cannot run: P/T1 on start: collection error: E   AttributeError: module 'superclaude.new' has no attribute 'NAMES'
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_name_the_task_adds_to_a_changed_module_is_expected_to_be_absent_while_loading
1 failed, 29 passed, 1 skipped in 4.89s
