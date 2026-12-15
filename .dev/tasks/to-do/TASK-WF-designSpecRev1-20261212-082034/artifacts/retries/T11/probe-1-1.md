7dcb9b11d143a573ea9a0398855f5cb0809763d2
family module-absent (F1.1)
defect form: the new test module and its fixture folder do not exist because the owner scope go is not recorded
search command: grep -n -F -e test_launch_contexts .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/TASK-WF-designSpecRev1-20261212-082034.md
before-output:
  20:- Owner scope go (O-1): NOT RECORDED. The go is recorded before the first task starts: 
  194:Create `tests/skills/test_launch_contexts.py` and `tests/skills/fixtures/launch_contex
  197:- `uv run pytest tests/skills/test_launch_contexts.py -q` passes, and each wording pin
  198:- The replay cases reject the historical 980 artifacts, 755 Task 2 and 1094 Task 3 and
coupled sites: plan Constraints line 20 (the go) and the task 11 body (line 194); neither can change during the run (E-PLAN-CHANGED)
family sync-not-run (F1.2)
defect form: the sync command was not run and verify-sync reports drift
search command: grep -n -F -e verify-sync .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/t11-sync.log
before-output:
  13:make: *** [Makefile:178: verify-sync] Error 1
  14:verify-sync-exit=2
coupled sites: the project dev copies of the primitives (never synced in this checkout); the launch guard refuses the sync command
family full-suite-red (F1.3)
defect form: the full suite ends red and the log shows no baseline
search command: grep -n -F -e failed .dev/tasks/to-do/TASK-WF-designSpecRev1-20261212-082034/artifacts/t11-full.log
before-output:
  1889:= 17 failed, 35670 passed, 72 skipped, 2 xfailed, 9 warnings, 11 errors in 1979.37s (0:32:59) =
coupled sites: the mirror-parity tests under tests/audit, tests/cli/test_verify_sync_hooks.py, two tests in tests/cli/eval
