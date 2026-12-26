ead221f2f9ee528180c67f4e0d00ba6f92becb3a
family: make-test-run-twice
defect form: a repository check of Task 6 whose saved run does not exit 0, or that was run more than once inside one attempt
command: grep -n -e '^exit code:' -- .dev/tasks/to-do/TASK-WF-plan1873CRequest-20261226-071349/artifacts/t6-make-test.md .dev/tasks/to-do/TASK-WF-plan1873CRequest-20261226-071349/artifacts/t6-make-lint.md .dev/tasks/to-do/TASK-WF-plan1873CRequest-20261226-071349/artifacts/t6-make-verify-sync.md
before (the records of attempt 1, as the first review saw them):
.dev/tasks/to-do/TASK-WF-plan1873CRequest-20261226-071349/artifacts/t6-make-test.md:2:exit code: 2
.dev/tasks/to-do/TASK-WF-plan1873CRequest-20261226-071349/artifacts/t6-make-lint.md:2:exit code: 0
.dev/tasks/to-do/TASK-WF-plan1873CRequest-20261226-071349/artifacts/t6-make-verify-sync.md:2:exit code: 0
coupled sites: the records of the same three checks in attempt 2; raw-records.md and t6-attempts.md, which name both attempts; no product file (no fix pass can change a past run, so the fix is a new attempt of the three checks on the unchanged tree, ordered by the coordinator)
after (the same search over the records of attempt 2: grep -n -e '^exit code:' -- .dev/tasks/to-do/TASK-WF-plan1873CRequest-20261226-071349/artifacts/t6-make-test-2.md .dev/tasks/to-do/TASK-WF-plan1873CRequest-20261226-071349/artifacts/t6-make-lint-2.md .dev/tasks/to-do/TASK-WF-plan1873CRequest-20261226-071349/artifacts/t6-make-verify-sync-2.md):
.dev/tasks/to-do/TASK-WF-plan1873CRequest-20261226-071349/artifacts/t6-make-test-2.md:2:exit code: 0
.dev/tasks/to-do/TASK-WF-plan1873CRequest-20261226-071349/artifacts/t6-make-lint-2.md:2:exit code: 0
.dev/tasks/to-do/TASK-WF-plan1873CRequest-20261226-071349/artifacts/t6-make-verify-sync-2.md:2:exit code: 0
