# Task 3 note

## Version search (2026-12-27)

Search of `tests/`, `src/` and `docs/` for a statement that 9 is the current guard version: none. The remaining mentions are history (architecture reference line 230, the design) and the new test row that expects a script stamped 9 to be refused (`tests/skills/test_issue_orca_worktree.py`).

## The installer test file

The launch guard refuses a worker command that names it. The coordinator ran it in this checkout (msg_76281be02538). Last line, as reported: `56 passed, 1 warning in 1.86s`. The output was not captured by the worker.

## The sync check

In this checkout `make verify-sync` fails on one leftover generated file that is not part of this change (`sc-coordinator-protocol/templates/entry.md` in the local mirror; its source was removed upstream). The coordinator did not remove it and asked that the check be recorded on a fresh copy of the sources, where it passes (`./artifacts/t3-checks.md`). The failed first run is `./artifacts/t3-checks-first.md`.

## The test folder run

`./artifacts/t3-tests.md`: 18636 passed, 26 skipped, 3 expected failures and 1 failure, `test_V1_clean_tree_exits_zero`. That test runs the sync check in the checkout and fails on the same leftover file. The same test file run on a fresh copy of the sources: 8 passed (`./artifacts/t3-tests-sync-fresh.md`). The 42 minute folder run was not repeated.
