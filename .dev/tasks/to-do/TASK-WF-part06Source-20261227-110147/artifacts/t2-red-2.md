argv: uv run pytest .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py -q
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=21 of=22 truncated=no
raw: .dev/evidence/TASK-WF-part06Source-20261227-110147/t2-red-2-20261227T112300Z-7e912420.log sha256=7e91242059dfcbdb80601e438ab2a4125fa0913369e2a88d8c252e84438f681a bytes=1915 lines=22 redactions=0
@@ raw 2-22 sha256=d15334d1d5c767534f7115a620c09f0132731ec7d19035327025a5f1c7dfc305
=================================== FAILURES ===================================
_ test_a_module_the_task_adds_outside_src_is_expected_to_be_missing_at_the_start _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:232: in test_a_module_the_task_adds_outside_src_is_expected_to_be_missing_at_the_start
    assert run.check_env(folder, work=work) == 0
E   AssertionError: assert 1 == 0
E    +  where 1 = <function check_env at 0x76dfb7720e00>(PosixPath('/tmp/pytest-of-coder/pytest-4484/test_a_module_the_task_adds_ou0/folder'), work=PosixPath('/tmp/pytest-of-coder/pytest-4484/test_a_module_the_task_adds_ou0/work'))
E    +    where <function check_env at 0x76dfb7720e00> = run.check_env
----------------------------- Captured stdout call -----------------------------
cannot run: P/T1 on start: collection error: ModuleNotFoundError: No module named 'test_new'
_ test_the_launcher_reports_the_package_it_imported_and_a_module_missing_while_a_test_runs _
.dev/eval-workspaces/exp-subtract-first/tests/test_checks.py:249: in test_the_launcher_reports_the_package_it_imported_and_a_module_missing_while_a_test_runs
    assert seen["tests"] == {"test_a.py::test_a": "failed"} and "not_installed_anywhere" in seen["errors"][0]
E   AssertionError: assert ({} == {'test_a.py::..._a': 'failed'}
E     
E     Right contains 1 more item:
E     {'test_a.py::test_a': 'failed'}
E     Use -v to get more diff)
=========================== short test summary info ============================
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_a_module_the_task_adds_outside_src_is_expected_to_be_missing_at_the_start
FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_checks.py::test_the_launcher_reports_the_package_it_imported_and_a_module_missing_while_a_test_runs
2 failed, 26 passed, 1 skipped in 4.40s
