6ac2f3b49bf262ad43016f6b42ad8d369fb09e03
family: cli-suite-red
defect form: the saved evidence log of a suite run that an AC names shows failures and no baseline row says they predate the change
command: grep -n -E -e "failed|passed" .dev/tasks/to-do/TASK-WF-planSource-20261215-190732/artifacts/t9-cli.log
before: line 8 of t9-cli.log holds "5 failed, 2613 passed"
coupled sites: .dev/tasks/to-do/TASK-WF-planSource-20261215-190732/artifacts/t9-baseline.log (new), the T9 evidence token on the ledger line
family: engine-suite-red
defect form: same, for the tests/engine run
command: grep -n -E -e "failed|passed" .dev/tasks/to-do/TASK-WF-planSource-20261215-190732/artifacts/t9-test.log
before: t9-test.log holds "1 failed, 448 passed"
coupled sites: .dev/tasks/to-do/TASK-WF-planSource-20261215-190732/artifacts/t9-engine-rerun.log (written during the first review), the T9 evidence token on the ledger line
after: t9-cli.log:8 still holds the first run; the evidence note .dev/tasks/to-do/TASK-WF-planSource-20261215-190732/artifacts/t9-unrelated-red.md and t9-baseline.log (12: 5 failed, 16 passed on a copy without the change) were added
after: t9-test.log:7 still holds the first run; t9-engine-rerun.log:6 holds 449 passed
