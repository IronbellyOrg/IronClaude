argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=12 of=13 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261227-110147/t2-red-3-20261227T113020Z-bf515d35.log sha256=bf515d35ecd0318d46bca380d9df74cf410713cc72f0ca760578a46551c73e5e bytes=1269 lines=13 redactions=0
@@ raw 2-13 sha256=7bb0faf6d4f028b367dbd255d6703a92f9f526df8cec5dd4f71d298f6cc1b225
=================================== FAILURES ===================================
_ test_a_module_of_the_task_started_with_python_m_is_named_without_quotes_and_is_expected _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:239: in test_a_module_of_the_task_started_with_python_m_is_named_without_quotes_and_is_expected
    assert run.check_env(folder, work=work) == 0
E   AssertionError: assert 1 == 0
E    +  where 1 = <function check_env at 0x7df6bb008e00>(PosixPath('/tmp/pytest-of-coder/pytest-4497/test_a_module_of_the_task_star0/folder'), work=PosixPath('/tmp/pytest-of-coder/pytest-4497/test_a_module_of_the_task_star0/work'))
E    +    where <function check_env at 0x7df6bb008e00> = run.check_env
----------------------------- Captured stdout call -----------------------------
cannot run: P/T1 on start: collection error: E   AssertionError: /usr/bin/python: No module named superclaude.new
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_module_of_the_task_started_with_python_m_is_named_without_quotes_and_is_expected
1 failed, 28 passed, 1 skipped in 4.47s
