a849c8912acbfd7d6b9b34f11030da0a5c6bab39
family failing-first-evidence
defect form: a task's tN-before.log is missing although the Constraints bullet asks for one
search command: grep -n -F -e "-before.log" -- .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-222014/TASK-WF-remediationSourc-20261222-222014.md
before-output: the Constraints bullet and the later tasks name their own tN-before.log; the artifacts folder held only t1-after.log for Task 1
coupled sites: the Constraints bullet "Failing-first evidence" (plan line 23); every later task's acceptance bullet that names a before-log
after: ./artifacts/t1-before.log now exists (new test run with the fixture moved aside: FileNotFoundError, 1 failed); every later task writes its before-log before its edit
