fa39b222e6d79f99aadbeb89aefc557556ba8b13
family: red-evidence (a saved failing run that does not belong to the current test file)
command: grep -nE '^(FAILED|=+ [0-9]+ failed)' .dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-140128/artifacts/t1-red.log
before: 12 FAILED lines and "12 failed, 20 passed" (written by weaker tests)
coupled sites: .dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-140128/artifacts/t1-green.log (the green run of the same tests; unchanged and still valid)
after: 40:FAILED tests/skills/test_release_testing_build_template.py::test_need_set_knows_the_three_coder_names
after: 41:========================= 27 failed, 5 passed in 0.47s =========================
