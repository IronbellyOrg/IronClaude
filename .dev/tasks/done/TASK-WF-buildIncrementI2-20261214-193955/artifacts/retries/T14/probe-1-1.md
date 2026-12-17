1ec02b4f73cbea9b81cbfd21bd3abe4ee7dddf55
family: missing-ac-evidence
defect form: an acceptance criterion names a run whose log is not saved in artifacts.
command: ls .dev/tasks/to-do/TASK-WF-buildIncrementI2-20261214-193955/artifacts/t14-*.log
before: t14-lint.log t14-test.log (the two files of AC1 only)
coupled sites: the notes file of the task.
after (missing-ac-evidence): artifacts/t14-ac3.log holds the AC3 run (untrusted sites and worker contract).
