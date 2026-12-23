0b72d79a4cb820305eafae2428847f8699cc49c8
family ac3-test-evidence-missing
defect form: a pass claim for a test run in an acceptance criterion has no evidence file with the run's summary line
command: grep -n -e passed .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-181606/artifacts/t9-test.log
before: grep: .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-181606/artifacts/t9-test.log: No such file or directory
coupled sites: the evidence tokens of the T9 complete line in .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-181606/progress.md; the other tasks name their logs t1-test.log to t8-test.log in the same folder, which exist
after: 4:= 2 failed, 46784 passed, 93 skipped, 8 xfailed, 16 warnings in 4321.66s (1:12:01) = 7:================== 102 passed, 1 warning in 158.82s (0:02:38) ================== 
