start=9ecdfbbbdedd5e34cc749aa61bcdfa8a9f05ef70
family=whole-plan-pytest-result-missing
Defect form: whole-repository test execution has no recorded result, only collection and scoped swarm execution.
Command: grep -n -F -e 'repository-wide' .dev/tasks/to-do/TASK-WF-planOnlyTheRepai-20261208-165943/artifacts/reference-guards.log
before: artifacts/probe-T4-before.log is empty; the required execution result was absent.
Coupled sites: reference-guards.log (required results), full-execution.log (new raw run), source/resource hashes (restoration proof). The authorized fix is a repository-wide execution with paid/live acceptance paths excluded, no dependency synchronization and stop on first failure; unrelated failures are recorded, never repaired.
after: artifacts/probe-T4-after.log records the repository-wide command, exit 1 and restoration exit 0. artifacts/full-execution.log:44-46 records the existing missing .claude agent mirror failure with 411 passed and 3 skipped; no unrelated repair was attempted.
