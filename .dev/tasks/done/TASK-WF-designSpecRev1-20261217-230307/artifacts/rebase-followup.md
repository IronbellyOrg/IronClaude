# Rebase follow-up (after the package was archived)

The branch was rebased twice onto `origin/integration` before it was pushed (the project rule for a pull request against the fork's integration branch). This note records what each rebase changed. None of the plan's delivery files was changed by the first rebase; the second one changed one test the plan delivered (item 3).

## First rebase (126 newer commits; no file changed on both sides)

The regression gate on the rebased tree (`./artifacts/rebase-gate-run1.log`, lines 299-303) gave 2 failures:

1. `tests/coord_watch/test_module.py::test_a_cleaned_row_that_gains_a_waiting_kind_still_sends_a_new_decision`: a test added on `integration` after the plan's base. It pinned that the watcher sends a `new_decision` change, which Task 23 mutes by design (requirements 8.7, FR-027). The test was renamed to `test_a_cleaned_row_that_gains_a_waiting_kind_sends_no_decision_change` and now asserts that nothing is sent and the module stays healthy. This is a test-only change, in the scope of Task 23 ("check tests/coord_watch").
2. `tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero`: it passes on its own after the gate's `make sync-dev` step. The gate runs `make test` before `make sync-dev`, and the test runs `make verify-sync` itself, so the `.claude/` copies were still those of the tree before the rebase. This is the most likely cause and was not proven (the failure text was cut off by the gate's `tail`).

## Second rebase (9 newer commits, pull request 1449 of issue 1298; 8 conflict blocks in 5 files)

Issue 1298 added the `asks check` command, three fields (`source_path`, `repairs`, `quality`) on every ask row, a `File:` line in the relay body and a change to `pragmatic.md` and `WORKER-CONTRACT.md`. The conflicts were resolved by keeping both sides:

- `src/superclaude/cli/asks/commands.py`: the `check` command (1298) and the ledger command registrations (989), both kept.
- `src/superclaude/cli/asks/relay.py`: `format_body(row, code=None)` keeps the 1298 structure (the `File:` line, `Quality:`, `Repair of:`) and appends `  Code: <code>` to the `Kind:` line as Task 14 says.
- `tests/asks/test_asks.py`, `tests/engine/test_import_boundaries.py`, `tests/sweep/test_asks.py`: the command-list pins list all nine commands (check, answer, decided, net-status, outstanding, relay, repair, retire-copy, retire-net); the allowed-import list names both `sweep.ask_format` (1298) and `sweep.asks` (989); both sides' tests are kept.
- The auto-merged `pragmatic.md` still has the fifth sub-bullet and six renamed qualifiers; the anchors of the held patch in `WORKER-CONTRACT.md` (lines 49, 157, 158, 165, 167, 183, 198, 390) are unchanged.
3. `tests/asks/test_asks.py::test_a_successful_receipt_still_suppresses_a_second_send_and_adds_no_key` (a test of Task 13) pinned the exact key set of an ask row; issue 1298 added the three row fields, so the expected set names them and says issue 989 adds none.

The regression gate on the final tree (`./artifacts/rebase2-gate.log`, lines 299-378) gave 45765 passed and 1 failed (`test_V1_clean_tree_exits_zero` again, for the same reason as above: the second rebase changed `src` after the last `make sync-dev`), with `make lint`, `make sync-dev` and `make verify-sync` all rc=0. The whole `tests/cli/test_verify_sync_hooks.py` file passes after the sync (8 passed). `make test` alone on the same tree with the copies synced (`./artifacts/rebase2-make-test.log`, line 301-302): 45766 passed, 100 skipped, 8 xfailed, rc=0.
