# Codegraph grounding

## Run state

- index_state: fresh (status answer: 0 added, 0 modified, 0 removed), checked once at the start of the first generation of this package family
- checked_at: 2026-12-22T18:46:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1332
- access: mcp (status only); lookups used the floor
- token: graph:stale (the status answer warned of unresolved references from an interrupted index run, so caller and impact edges are incomplete)

## Resolved symbols

The plan changes one docstring and no symbol. Files and symbols it names were resolved with Grep and Read:

- tests/paid/test_terminal_asks_real.py: module docstring (lines 1 to 19), `suite` fixture (reads `IRONCLAUDE_PAID_EVIDENCE`), `case()`, `delivered_within_limit()` (assertions at lines 165 to 169), cases C0 to C6
- tests/paid/harness.py: BASE_REF (line 46), DELIVERY_LIMIT_S (lines 52 to 53), Suite.setup, Suite.check_budget (reads the two SPENT variables, lines 812 to 815), Suite.save (lines 835 to 856)
- tests/paid/budget.py: the five ENV_* override names (lines 45 to 49), limit()
- tests/paid/overlay.py: changed_files() (merge-base diff, lines 39 to 44), listing(), sync_dev_files()
- tests/conftest.py: `--paid-run` option and the skip of `paid_real` cases
- docs/developer-guide/paid-tests.md: the documented paid and free commands

## Dependents

Floor (Grep), not graph rows. The docstring edit has no dependents. Readers of the evidence folder are `Suite.save` (writer) and Task 5 only.

## Pre-check

Floor lookups, advisory, run after Wave 3:

- Task 1: BASE_REF, changed_files() and the `git` outputs it records exist; no unresolved name.
- Task 2: the seven variable names exist (budget.py lines 45 to 49; harness.py lines 813 to 814); `IRONCLAUDE_PAID_EVIDENCE` is read in the suite fixture.
- Task 3: the docstring lines 3 to 8 lack the "not the model's own behaviour" statement (harness.py line 115 holds a comment with that meaning).
- Task 4: `pytest_collection_modifyitems` in tests/conftest.py skips paid_real cases without both switches.
- Task 5: `delivered_within_limit` keys `mailbox_seconds`, `relay_message_ids`, `delivery_seconds`, `limit_seconds` exist (test_terminal_asks_real.py lines 137 to 159).
- Dependents of touched symbols that no task names: none.
- Counts: 5 tasks, 0 unresolved names.
