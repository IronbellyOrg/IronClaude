# Rebase follow-up (after the package was archived)

The unpushed commit was rebased onto `origin/integration` (126 newer commits; no file changed on both sides). The regression gate on the rebased tree (`./artifacts/rebase-gate-run1.log`, lines 299-303) gave 2 failures:

1. `tests/coord_watch/test_module.py::test_a_cleaned_row_that_gains_a_waiting_kind_still_sends_a_new_decision`: a test added on `integration` after the plan's base. It pinned that the watcher sends a `new_decision` change, which Task 23 mutes by design (requirements 8.7, FR-027). The test was renamed to `test_a_cleaned_row_that_gains_a_waiting_kind_sends_no_decision_change` and now asserts that nothing is sent and the module stays healthy. This is a test-only change, in the scope of Task 23 ("check tests/coord_watch").
2. `tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero`: it passes on its own after the gate's `make sync-dev` step. The gate runs `make test` before `make sync-dev`, and the test runs `make verify-sync` itself, so the `.claude/` copies were still those of the tree before the rebase. This is the most likely cause and was not proven (the failure text was cut off by the gate's `tail`); the second full run, made with the copies already synced, is the evidence for the final tree.

None of the plan's delivery files changed.
