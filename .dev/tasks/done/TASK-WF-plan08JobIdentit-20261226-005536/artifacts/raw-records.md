# Records kept out of git, and the gate record of the full run

## Log kept out of git (over 1000 lines)

- `.dev/eval-runs/issue-1775/plan08/full-run.log` (2028 lines; `make test`, run once, started 2026-12-26 05:23:45 UTC, ended 06:49:15 UTC, on HEAD c6977b1fd35b62ee72b5c94028dba50591541b1e plus the uncommitted changes of this part), sha256 `3eec85879f046d260d83f41c5edcb4b9e1778c65d9bac14b9d16f0a5d0937d80`. The plan names this log `./artifacts/full-run.log`; it is kept in the ignored folder because of its length.

## Result of the full run

Result line (log line 2026): 54787 passed, 93 skipped, 10 xfailed, 45 warnings, in 5120 s (1 h 25 min). No failed and no error line. `make test` ended with status 0.

The tree holds 704c96b4938420119ce33e05de650079d93b6001 (the repair of the nine session-settings tests), so no failure is accepted on this run and none occurred. No Ruling line is used.

## Other gate checks, same tree

- `./artifacts/pre-commit-sync.log`: `make sync-dev` status 0, `make verify-sync` status 0, `cmp` of the plugin copy of launch-job-identity.sh against the source status 0 (05:23 UTC, before the full run).
- `./artifacts/pre-commit-lint.log`: `make lint` status 0, "All checks passed!" (after the full run).

## Not run by the worker

- The plugin equality test and the installer test file: the launch guard refuses those commands in the worker session. They are part of `make test` and passed there. The coordinator's separate results after the plugin copy are in `./artifacts/t4-run-note.md`.
