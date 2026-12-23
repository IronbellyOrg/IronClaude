# Codegraph grounding

## Run state

- index_state: fresh (status answer: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-22T18:46:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1332
- access: mcp (status only called; lookups used the floor)
- token: graph:stale (the status answer warns of 286991 unresolved references from an interrupted index run, so caller and impact edges are incomplete)

## Resolved symbols

The plan changes no symbol. Files and symbols it names were resolved with Grep and Read:

- tests/paid/test_terminal_asks_real.py: pytestmark, suite fixture, case(), delivered_within_limit(), test_c0_pilot to test_c6_two_asks_crash_and_concurrency; cases opened with `case(suite, "C0")` to `case(suite, "C6")`
- tests/paid/harness.py: BASE_REF = "origin/integration" (line 46), RELAY_EVERY_S (line 56), Suite.setup, Suite.save (evidence `<case>.json`, relay-messages.txt, overlay-hashes.json)
- tests/paid/budget.py: CAP_USD, ADMIT_USD, CAP_CALLS, ADMIT_CALLS, MAX_FAILED_CASES, the five ENV_* override names, limit()
- tests/paid/overlay.py: listing(), sync_dev_files() (runs `make sync-dev`)
- tests/conftest.py: `--paid-run` option and the skip of `paid_real` cases
- docs/developer-guide/paid-tests.md: the documented paid and free commands

## Dependents

Floor (Grep), not graph rows. Nothing is edited, so no dependent needs updating. Readers of the evidence folder: `Suite.save` writers and the plan's Task 4 only.

## Pre-check

Floor lookups (Grep, Read), advisory, run after Wave 3:

- Task 1: BASE_REF (harness.py:46), listing() (overlay.py:62), Suite.setup, class Orca, `docs/developer-guide/paid-tests.md` all exist. No unresolved name.
- Task 2: `Suite.save` writes `<case>.json`, relay-messages.txt, overlay-hashes.json, titles/, sweeps/, screens/, transcripts/ (harness.py:406-858). The five ENV_* names exist (budget.py:45-49). The paid run belongs to the coordinator (worker contract WC-9), so Task 2 hands it over and stops blocked until the evidence is present.
- Task 3: `pytest_collection_modifyitems` in tests/conftest.py (line ~92) skips paid_real cases without both switches; test_harness.py, test_budget.py, test_gate_canary.py exist.
- Task 4: `delivered_within_limit` and DELIVERY_LIMIT_S = 600 exist; docstring lines 3 to 8 of test_terminal_asks_real.py state delivery to the mailbox, not that a person saw it.
- Dependents of touched symbols that no task names: none (nothing is edited).
- Counts: 4 tasks, 0 unresolved names.
