0b62d5f94e937519c4f6ee8e40abf331139113b2
family runbook-runall-guard (F1.1)
defect form: a runbook sentence says a guard reports the failure by cron mail, but the documented cron entry writes to a log
command: grep -n -F -e "cron mail" -- docs/designs/issue-watcher-setup.md
before: 606:- Under `run-all`, the sweep writes no `cycle` line for some repositories, and only the age rule covers them, at the ... (one hit, the sentence to fix; the same line holds the coupled killed-child and `_report` sentence)
coupled sites: the sentence "A child that is killed during a sweep (dispatch.py lines 486 to 487) is covered by the exit code of `run-all` as well" in the same bullet
family gate-make-test (F1.2)
defect form: an acceptance gate (`make test`) has no passing run on record
command: grep -n -E -e "failed|Error" -- .dev/tasks/to-do/TASK-WF-designReport-20261201-122746/artifacts/t7-checks.log
before: 15:= 18 failed, 28535 passed, 58 skipped, 2 xfailed, 9 warnings, 11 errors in 1656.96s (0:27:36) = / 16:make: *** [Makefile:15: test] Error 1
coupled sites: the `uv run ruff format --check src/ tests/` result, which the log does not show
after (runbook-runall-guard): grep -n -F -e "cron mail" -- docs/designs/issue-watcher-setup.md prints no line (0 hits)
