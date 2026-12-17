306a5ef20d39d35b9e21371bbad4c033511fd5f8 tree=fae4b8b26fb4c6df328da598298935f2f3dff8da
T2.AC1 met tests/skills/test_release_testing_protocol.py:337-342; .dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/regression-before.log:50 lists the offenders by file and line.
T2.AC2 not yet due (after Task 7; regression-after.log does not exist yet).
T2.AC3 met tests/skills/test_release_testing_protocol.py:31,275-361 only added lines.
F1.1 sev=blocking trigger=B4 ac=scope at=tests/skills/test_release_testing_protocol.py:345 anchor="Add one test, `test_release_and_prep_tests_assert_no_size_ceiling`, to `tests/skills/test_release_testing_protocol.py`" chk=n,n,n,y family=extra-test fix=delete test_size_ceiling_detector_flags_each_shape_and_only_those first=start origin=new: the diff adds a second test, test_size_ceiling_detector_flags_each_shape_and_only_those, but the task asks for exactly one new test.
