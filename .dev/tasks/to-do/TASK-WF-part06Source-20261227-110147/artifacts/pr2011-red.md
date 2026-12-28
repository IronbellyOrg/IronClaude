argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=48 of=50 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261227-110147/pr2011-red-20261227T121254Z-e3a15de8.log sha256=e3a15de8cbb0fdd8bfef29fff272b170b9953348d5581bcd8b2365867e1ef1fa bytes=4831 lines=50 redactions=0
@@ raw 3-50 sha256=a052d564f422b39b411b8fa04d36f3fbbb40f91c8d39f7c902d90dcc1b1bf4e9
=================================== FAILURES ===================================
_ test_a_missing_name_the_task_does_not_add_rejects_the_start_too[outside module] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:264: in test_a_missing_name_the_task_does_not_add_rejects_the_start_too
    assert run.check_env(folder, work=work) == 1
E   AssertionError: assert 0 == 1
E    +  where 0 = <function check_env at 0x738290480180>(PosixPath('/tmp/pytest-of-coder/pytest-4541/test_a_missing_name_the_task_d0/folder'), work=PosixPath('/tmp/pytest-of-coder/pytest-4541/test_a_missing_name_the_task_d0/work'))
E    +    where <function check_env at 0x738290480180> = run.check_env
_ test_a_missing_name_the_task_does_not_add_rejects_the_start_too[unchanged module of the tree] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:264: in test_a_missing_name_the_task_does_not_add_rejects_the_start_too
    assert run.check_env(folder, work=work) == 1
E   AssertionError: assert 0 == 1
E    +  where 0 = <function check_env at 0x738290480180>(PosixPath('/tmp/pytest-of-coder/pytest-4541/test_a_missing_name_the_task_d1/folder'), work=PosixPath('/tmp/pytest-of-coder/pytest-4541/test_a_missing_name_the_task_d1/work'))
E    +    where <function check_env at 0x738290480180> = run.check_env
_ test_a_missing_name_the_task_does_not_add_rejects_the_start_too[unchanged attribute] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:264: in test_a_missing_name_the_task_does_not_add_rejects_the_start_too
    assert run.check_env(folder, work=work) == 1
E   AssertionError: assert 0 == 1
E    +  where 0 = <function check_env at 0x738290480180>(PosixPath('/tmp/pytest-of-coder/pytest-4541/test_a_missing_name_the_task_d2/folder'), work=PosixPath('/tmp/pytest-of-coder/pytest-4541/test_a_missing_name_the_task_d2/work'))
E    +    where <function check_env at 0x738290480180> = run.check_env
___ test_the_launcher_reports_a_name_missing_while_a_test_runs[missing name] ___
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:272: in test_the_launcher_reports_a_name_missing_while_a_test_runs
    assert said in launched(tmp_path, f"def test_a():\n    {body}\n")["errors"][0]
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   IndexError: list index out of range
_ test_the_launcher_reports_a_name_missing_while_a_test_runs[missing attribute] _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:272: in test_the_launcher_reports_a_name_missing_while_a_test_runs
    assert said in launched(tmp_path, f"def test_a():\n    {body}\n")["errors"][0]
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   IndexError: list index out of range
________ test_a_finding_counts_only_for_a_criterion_the_case_has[C3-0] _________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:531: in test_a_finding_counts_only_for_a_criterion_the_case_has
    assert len(judged(court, answer)["findings"]) == counted
E   AssertionError: assert 1 == 0
E    +  where 1 = len([{'criterion': 'C3', 'file': 'a.py', 'line': 5, 'quote': 'return 2'}])
_______ test_a_finding_counts_only_for_a_criterion_the_case_has[C999-0] ________
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:531: in test_a_finding_counts_only_for_a_criterion_the_case_has
    assert len(judged(court, answer)["findings"]) == counted
E   AssertionError: assert 1 == 0
E    +  where 1 = len([{'criterion': 'C999', 'file': 'a.py', 'line': 5, 'quote': 'return 2'}])
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_missing_name_the_task_does_not_add_rejects_the_start_too[outside module]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_missing_name_the_task_does_not_add_rejects_the_start_too[unchanged module of the tree]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_missing_name_the_task_does_not_add_rejects_the_start_too[unchanged attribute]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_the_launcher_reports_a_name_missing_while_a_test_runs[missing name]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_the_launcher_reports_a_name_missing_while_a_test_runs[missing attribute]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_finding_counts_only_for_a_criterion_the_case_has[C3-0]
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_finding_counts_only_for_a_criterion_the_case_has[C999-0]
7 failed, 86 passed, 1 skipped in 14.46s
