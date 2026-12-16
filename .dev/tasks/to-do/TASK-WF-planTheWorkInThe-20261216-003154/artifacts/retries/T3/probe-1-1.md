87cb20ce025b5fd3a7be303f1ede7a037174afd4
family t3-test-log: a log that an AC says holds "the test and its output" holds only the output.
command: grep -c -F jq .dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/t3-assignee-test.log
before: 0
coupled sites: only .dev/tasks/to-do/TASK-WF-planTheWorkInThe-20261216-003154/artifacts/t3-assignee-test.log (Task 3 is the only task whose AC saves a test and its output in one log; the logs of Tasks 5 to 12 are named by their own ACs and are checked when those tasks run).
