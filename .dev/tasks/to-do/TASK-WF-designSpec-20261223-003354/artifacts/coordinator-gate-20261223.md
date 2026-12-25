# Regression gate: full suite in CI

Authorized by: the coordinator.
Date: 2026-12-23. Source: chat message to the worker session of issue 1402.

## Instruction, verbatim

> Coordinator: please stop your local full test run now (TaskStop). About six workers run the 80 minute suite on this machine at once, and each new merge into integration makes the result stale. From now on the full suite runs in CI (about 6 minutes, 7 parallel jobs); I accept that as the full-suite part of the regression gate. Locally run only the tests your change touches, make lint, make sync-dev and make verify-sync. Then commit, push and open the pull request; fix what CI finds. The gate file may say: full suite in CI, authorized by the coordinator 2026-12-23. A red test you did not touch: name it to me, do not repair it. This is for your regression gate later; do not interrupt your current task.

## What it changes

- No local full suite, Task 25's `make test` step included. Its record file says: full suite in CI, authorized by the coordinator 2026-12-23.
- At the regression gate: touched tests, `make lint`, `make sync-dev`, `make verify-sync`; then commit, push and open the pull request. This replaces the earlier "commit nothing and push nothing" for that stage.
- A red test this change did not touch is named to the coordinator, not repaired.
