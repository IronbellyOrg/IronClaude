06168ad95d527467602e33d9f1e1bd47d30503ad
family=delivery-check-fail
defect form: a delivery check named by the AC (make test) is recorded as failed in the log
command: grep -n -E 'failed|Error|exit' .dev/tasks/to-do/TASK-WF-designSpec-20261204-185644/artifacts/t15-delivery.log
before:
3:## make sync-dev then make verify-sync (both exit 0)
9:## make test: 2 failed, not caused by this change (exit 2)
12:= 2 failed, 33808 passed, 70 skipped, 2 xfailed, 9 warnings in 2054.71s (0:34:14) =
13:make: *** [Makefile:15: test] Error 1
14:make-test-exit=2
coupled sites: the section heading '## make test: 2 failed, not caused by this change (exit 2)' and the 'Cause of the two failures' paragraph of the same log, both of which state the failure and must be replaced by the passing result
after:
3:## make sync-dev then make verify-sync (both exit 0)
9:## make test: PASS (third run, exit 0)
10:==== 33810 passed, 70 skipped, 2 xfailed, 9 warnings in 2069.44s (0:34:29) =====
11:make-test-exit=0
14:- Run 1: 2 failed (tests/cli/eval/test_claude_process_adapter.py, two ruff tests). Cause: the project .venv had no ruff module ("No module named ruff"). Fix: `make install` (the project's own setup
15:- Run 2: 2 failed (tests/cli/eval/test_pty_driver.py::test_real_claude_help_smoketest and tests/cli/eval/test_pty_lifecycle.py::test_real_claude_help_spawn_and_transcript). Both start the real clau
16:- Run 3: 0 failed, as shown above. None of the failing tests read a file of this change.
