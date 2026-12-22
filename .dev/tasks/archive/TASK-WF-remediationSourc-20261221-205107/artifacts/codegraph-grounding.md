# Codegraph grounding (/sc:workflow, Wave 1 to 4)

## Run state

- index_state: fresh (codegraph_status: 0 added, 0 modified, 0 removed)
- checked_at: 2026-12-21T20:49:49Z (readiness of the `/sc:impact` run made earlier in this session; this run does not run a second check)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1451
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1451
- access: mcp; cli_version 1.6.2 equals the pin; tokens: none

## Resolved symbols

- `_dedupe_announcements`: src/superclaude/cli/sweep/asks.py:558-608 (codegraph_node, then Read of asks.py:480-710)
- `detect_asks`: src/superclaude/cli/sweep/asks.py:709, calls `_dedupe_announcements` at asks.py:758 (Grep, call site confirmed)
- test file: tests/sweep/test_asks.py with fixtures `FILE_BLOCK` (line 1204), `HOLD_PATH`, `BLOCK_NAMING_THE_FILE` (line 1380), `HOLD_FILE`, helpers `_bash`, `_write`, `_result`, `_text`, `_tail`, `_all_asks` (line 1397), existing scale test at lines 1428 to 1450

## Dependents

From the `/sc:impact` run (.dev/troubleshoot/bug-sweep-ask-matching-compares-every-20261221201346/impact/impact.md): one production direct caller (`detect_asks`), two transitive production symbols (`_tail_from_bytes` in src/superclaude/cli/sweep/probes.py:950, `_all_asks` in src/superclaude/cli/asks/decision_ingest.py:751), ten test symbols in tests/sweep/test_asks.py, tests/asks/test_asks.py, tests/asks/test_decision_cursor.py and tests/paid/test_harness.py. The signature and return value of `_dedupe_announcements` do not change, so no dependent needs an edit; the tests of the dependents must keep passing.

## Pre-check

Run after the plan was written, 2026-12-21: files named by the tasks exist (src/superclaude/cli/sweep/asks.py, tests/sweep/test_asks.py, tests/asks/, tests/paid/test_harness.py); symbols resolve (`_dedupe_announcements` asks.py:558, `detect_asks` asks.py:709, `_any_between` asks.py:630, `_norm_block`, `_strip_marker`, `_norm_path`, `_merge_ids`, `_is_human_reply` in asks.py, `AskEvidence` models.py:212); listed dependents are real (impact report). Dependents of the touched symbol that no task names by edit: `_tail_from_bytes` (probes.py:950) and `_all_asks` (decision_ingest.py:751): none needs an edit because the signature and return value do not change; they are covered by Task 1's `tests/asks` run. Notes: no graph token. Count: 5 tasks, 0 missing files, 0 unresolved symbols, 2 unnamed dependents (no edit needed).
