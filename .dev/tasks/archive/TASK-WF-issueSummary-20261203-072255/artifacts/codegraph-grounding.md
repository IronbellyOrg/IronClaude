# Codegraph grounding

## Run state

- index_state: not fresh (`codegraph_status` reported 46360 unresolved references from an interrupted index run, so caller and impact edges are incomplete)
- checked_at: 2026-12-03T07:23Z
- worktree_root: this worktree (issue-1118)
- access: codegraph_status via MCP; no lookups used
- token: graph:stale (floor used: Grep, Glob, Read)

## Resolved symbols

- `detect_asks` and its inner `is_copy`, `_strip_marker`: src/superclaude/cli/sweep/asks.py (lines 234, 341)
- `outstanding_bash`, `mailbox_arrival`, `records`, `_text`, `parse_time` import: tests/paid/timing.py
- `COORDINATOR_BRIEF`, `install_real_net`, `adopt_automation_sessions`, `net_installed_at`, `wait_relay`: tests/paid/harness.py
- `delivered_within_limit`, `test_c5_real_automation_with_coordinator_busy`: tests/paid/test_terminal_asks_real.py
- `CAP_USD`, `CAP_CALLS`: tests/paid/budget.py

## Dependents

- `outstanding_bash`: callers are tests/paid/test_terminal_asks_real.py (C5) and tests/paid/test_harness.py (Grep, word-boundary).
- `detect_asks`: one production caller, src/superclaude/cli/sweep/probes.py line 898 (import at line 27); tests in tests/sweep/test_asks.py and tests/sweep/test_terminal_ask.py.
- `net_installed_at`: only harness.py lines 234, 454, 470 and tests/paid/test_harness.py line 366.

## Pre-check

8 tasks checked. Files named by the tasks exist (asks.py, timing.py, harness.py, budget.py, the three test files). Symbols resolve at the cited lines. Dependents of touched symbols: all named in tasks except probes.py (the sole caller of `detect_asks`), which Task 1 now names. Unnamed dependents: none found.
