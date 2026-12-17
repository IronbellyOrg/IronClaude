50d6600da153b5fd32ab249b9555006b7fbf1ef6
family ac4-env-fail (review r1-1)
defect form: the full-suite gate log shows failed tests
command: grep -n -E '^= .*(failed|passed)|exit=' .dev/tasks/to-do/TASK-WF-designSpec-20261211-194345/artifacts/t13-full.log
coupled sites: .dev/tasks/to-do/TASK-WF-designSpec-20261211-194345/artifacts/t13-full.log (outcome line); the Task 13 ledger line when it is written
before:
1336:= 3 failed, 34845 passed, 70 skipped, 2 xfailed, 9 warnings in 2016.49s (0:33:36) =
1337:pytest exit=1
after:
1317:==== 34848 passed, 70 skipped, 2 xfailed, 9 warnings in 1957.81s (0:32:37) =====
1318:pytest exit=0
