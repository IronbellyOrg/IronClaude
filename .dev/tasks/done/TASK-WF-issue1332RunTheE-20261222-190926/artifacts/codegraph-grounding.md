# Codegraph grounding

## Run state

- index_state: fresh (status answer: 0 added, 0 modified, 0 removed), checked once at the start of the first generation of this package family
- checked_at: 2026-12-22T18:46:00Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1332
- access: mcp (status only); lookups used the floor
- token: graph:stale (the status answer warned of unresolved references from an interrupted index run, so caller and impact edges are incomplete)

## Resolved symbols

Resolved with Grep and Read (no graph rows cited): the module docstring, `suite` fixture, `case()` and `delivered_within_limit()` of tests/paid/test_terminal_asks_real.py; BASE_REF, DELIVERY_LIMIT_S, Suite.setup, Suite.check_budget and Suite.save of tests/paid/harness.py; the ENV_* names and limit() of tests/paid/budget.py; changed_files() of tests/paid/overlay.py; the paid_real skip of tests/conftest.py; the guard test `test_the_module_docstring_states_what_a_pass_proves_and_the_tail_is_gone` of tests/paid/test_harness.py (lines 2067 to 2074).

## Dependents

Floor (Grep). The one edit (a docstring sentence, Task 3) has one dependent: the guard test above, which asserts two docstring phrases; Task 3 names it.

## Pre-check

Floor lookups run for the first generation and re-read by the reviewers of each later cycle; no unresolved name was reported by any of the five reviews. Counts: 5 tasks, 0 unresolved names.
