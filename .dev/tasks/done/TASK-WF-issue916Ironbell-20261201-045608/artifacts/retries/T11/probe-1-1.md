2fe4189b028f3f8dc5e88c68de4fd162db4d8d86
family ac1-pytest-failure: defect form: the recorded run of the AC1 pytest command shows a failure
search: grep -n -F -e 'failed' -- .dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-045608/artifacts/t11-pytest.log
before: 7:======= 1 failed, 3399 passed, 2 skipped, 2 xfailed in 215.90s (0:03:35) =======|
coupled sites: none (the failure is in tests/skills/test_issue_orca_worktree.py, outside this task; no file is edited)
after: 1 matches in t11-pytest-clean-env.log; its outcome line is '3400 passed, 2 skipped, 2 xfailed' (line 4)
