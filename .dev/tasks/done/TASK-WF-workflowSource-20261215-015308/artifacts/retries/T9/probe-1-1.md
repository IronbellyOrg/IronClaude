13a3f11c4042721bc8f61bfb5aa885be73ca1070
family=gate-run-has-failure
defect form: a saved gate run that ends with a failed test
search: grep -n -E "failed|rc=" .dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/final-gate.log
before:
16:====== 1 failed, 8389 passed, 18 skipped, 2 xfailed in 754.30s (0:12:34) =======
17:rc=1
19:baseline check: the one failing test, tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_
30:rc=0
33:rc=0
45:rc=0
coupled sites: .dev/issues/1379/progress.md milestone at 8:25 PM and artifacts/pr-body.md "Evidence" section (both repeat the gate result)
after:
13:=========== 8390 passed, 18 skipped, 2 xfailed in 750.76s (0:12:30) ============
14:rc=0
16:note: a first run of the same command, without the git setting below, ended with 1 failed, 8389 passed (kept as retri
27:rc=0
30:rc=0
42:rc=0
