# Regression gate: how it is met (coordinator message, 2026-12-23, received about 05:30 UTC)

The coordinator's words:

> "please stop your local full test run now (TaskStop). About six workers run the 80 minute suite on
> this machine at once, and each new merge into integration makes the result stale. From now on the
> full suite runs in CI (about 6 minutes, 7 parallel jobs); I accept that as the full-suite part of
> the regression gate. Locally run only the tests your change touches, make lint, make sync-dev and
> make verify-sync. Then commit, push and open the pull request; fix what CI finds. The gate file may
> say: full suite in CI, authorized by the coordinator 2026-12-23. A red test you did not touch: name
> it to me, do not repair it. This is for your regression gate later; do not interrupt your current
> task."

Gate line for the gate file: full suite in CI, authorized by the coordinator 2026-12-23.

State when it arrived: no full-suite run was active in this checkout (the last broad run had
finished; only the Decide tests were running), so nothing was stopped.

## Local results before the commit (2026-12-23, about 20:40 UTC, branch at 2c5b87743 plus this work)

- `uv run pytest tests/skills tests/commands tests/core tests/identity tests/agents tests/docs tests/unit tests/asks tests/worktree_cleanup -q`: 15763 passed, 25 skipped, 3 xfailed, 0 failed.
- `uv run pytest tests/review/decide -q`: 1729 passed.
- `scripts/ruff.sh check src/ tests/`, `scripts/ruff.sh format --check src/ tests/`, `make lint`, `make sync-dev`, `make verify-sync`: all passed.
- To be run again after `integration` is merged in.
