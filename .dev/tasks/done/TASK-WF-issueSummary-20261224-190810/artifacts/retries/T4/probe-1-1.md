112ce2d99f3b76829b7f80cb3fd5f859981b350a
family: missing-test-evidence
defect form: a required test run has no saved log that shows its command
command: grep -n -E "Command|passed|failed" .dev/tasks/to-do/TASK-WF-issueSummary-20261224-190810/artifacts/t4-test.log
before: 8:46 passed, 1 warning in 0.34s
coupled sites: none (the log is the only place that states the result)
