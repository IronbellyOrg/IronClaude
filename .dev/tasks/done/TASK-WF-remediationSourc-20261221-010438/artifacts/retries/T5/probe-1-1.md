3664fc50577de817e71f7da7cf8c7c7d15b81e82
family: ac6-full-suite-red
defect form: the evidence for the AC "full suite passes" is a saved log that ends in failures, with no run that shows the failures also occur without this change.
command: grep -n -F -e "= 7 failed" -e "rc=" -- .dev/tasks/to-do/TASK-WF-remediationSourc-20261221-010438/artifacts/t5-make-test.log
before-output: t5-make-test.log:43224 `= 7 failed, 42968 passed, 89 skipped, 8 xfailed in 3060.11s (0:51:00) =` and t5-make-test.log:43226 `rc=2`
coupled sites: T5.AC6 only (the AC names make test, make lint and make verify-sync; the lint and verify-sync logs t5-lint.log and t5-verify-sync.log end in rc=0); the note ./artifacts/t5-test-failures-unrelated.md states the cause of each failure and must agree with the new baseline log
after: the same grep over t5-make-test.log gives the same two lines (the log is not changed); the new log ./artifacts/t5-baseline-failures.log holds `6 failed in 50.55s` at line 8 for the same tests with the five files at HEAD content, and ./artifacts/t5-test-failures-unrelated.md section "The same tests with the five changed files at their HEAD content" cites it
