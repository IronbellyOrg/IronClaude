argv: env PYTHONPATH=/tmp/ic1776-old.PkIZMw PYTHONDONTWRITEBYTECODE=1 uv run pytest tests/unit/test_execution_parallel.py -q -p no:cacheprovider
exit code: 1
result: fail
complete: yes
summary: kind=pytest kept=42 of=49 truncated=no
raw: .dev/evidence/TASK-WF-issueSummary-20261227-183824/t2-test-before-20261227T184640Z-883eeb31.log sha256=883eeb313fa0cd7c0075a648f2cbed29790385276f84017e1368282b17c9debf bytes=3748 lines=49 redactions=0
@@ raw 2-36 sha256=e56b96c93e39bee872205faeabe8b73aaeb7089b6e690bf2d830dbabed9b9f3f
=================================== FAILURES ===================================
_________________ test_dependents_of_a_failed_task_are_skipped _________________
tests/unit/test_execution_parallel.py:31: in test_dependents_of_a_failed_task_are_skipped
    assert called == []
E   AssertionError: assert ['b', 'c'] == []
E     
E     Left contains 2 more items, first extra item: 'b'
E     Use -v to get more diff
__________________ test_second_run_does_not_inherit_the_first __________________
tests/unit/test_execution_parallel.py:67: in test_second_run_does_not_inherit_the_first
    assert task.error is None
E   AssertionError: assert ValueError('first') is None
E    +  where ValueError('first') = Task(id='first', description='first', execute=<function test_second_run_does_not_inherit_the_first.<locals>.step.<loca... 0x7dbaed2e7880>, depends_on=[], status=<TaskStatus.COMPLETED: 'completed'>, result='first', error=ValueError('first')).error
__________________ test_zero_run_time_does_not_divide_by_zero __________________
tests/unit/test_execution_parallel.py:77: in test_zero_run_time_does_not_divide_by_zero
    results = executor.execute(executor.plan([Task("a", "a", lambda: 1, [])]))
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
/tmp/ic1776-old.PkIZMw/superclaude/execution/parallel.py:203: in execute
    actual_speedup = plan.sequential_time_estimate / total_time
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   ZeroDivisionError: float division by zero
_ test_plan_names_what_is_wrong_with_the_ids[tasks0-Duplicate task ids: \\['a'\\]] _
tests/unit/test_execution_parallel.py:93: in test_plan_names_what_is_wrong_with_the_ids
    with pytest.raises(ValueError, match=message):
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   AssertionError: Regex pattern did not match.
E     Expected regex: "Duplicate task ids: \\['a'\\]"
E     Actual message: 'Circular dependency detected: []'
_ test_plan_names_what_is_wrong_with_the_ids[tasks1-Task 'a' depends on unknown ids: \\['gone'\\]] _
tests/unit/test_execution_parallel.py:93: in test_plan_names_what_is_wrong_with_the_ids
    with pytest.raises(ValueError, match=message):
         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E   AssertionError: Regex pattern did not match.
E     Expected regex: "Task 'a' depends on unknown ids: \\['gone'\\]"
E     Actual message: "Circular dependency detected: ['a']"
@@ raw 43-49 sha256=f19a7e2f61de52ca591d78f128aea357860610bb66da1b68f18ff81d4bbc94d9
=========================== short test summary info ============================
FAILED tests/unit/test_execution_parallel.py::test_dependents_of_a_failed_task_are_skipped
FAILED tests/unit/test_execution_parallel.py::test_second_run_does_not_inherit_the_first
FAILED tests/unit/test_execution_parallel.py::test_zero_run_time_does_not_divide_by_zero
FAILED tests/unit/test_execution_parallel.py::test_plan_names_what_is_wrong_with_the_ids[tasks0-Duplicate task ids: \\['a'\\]]
FAILED tests/unit/test_execution_parallel.py::test_plan_names_what_is_wrong_with_the_ids[tasks1-Task 'a' depends on unknown ids: \\['gone'\\]]
5 failed, 1 passed, 1 warning in 0.96s
