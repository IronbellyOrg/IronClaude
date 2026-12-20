# Codegraph grounding for TASK-WF-remediationSourc-20261218-205846

This package replaces TASK-WF-remediationSourc-20261218-202752 (route surgical after the second reflect review; only the Constraints and the closing acceptance of Task 5 changed, no task body, symbol or file list). The readiness check of this run is not repeated; the record below is the one taken for the first package and carried over unchanged for the same checkout (the HEAD is unchanged at 611bec5ba and no tracked file has been edited).

## Run state

- index_state: fresh
- checked_at: 2026-12-18T19:45:39Z (status read: 0 added, 0 modified, 0 removed; latest file indexed 2026-12-18T19:41:50Z)
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1452
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1452
- access: mcp
- tokens: none for this run; the impact lookup of the troubleshoot run carries graph:ambiguous (to_json has several definitions) and graph:unresolved (hop 2 rows keep their definition line)

## Resolved symbols

Read and confirmed in the checkout (HEAD 611bec5ba):

- src/superclaude/cli/sweep/asks.py: `_strip_marker` line 254, `_first_line_key` line 259, `_norm_block` line 270, `_marker_asks` line 99 (id at line 128, later-reply skip at line 108), `_annotate` line 609 (format check at line 627, repair lookback `_REPAIR_LOOKBACK` line 606), `detect_asks` line 679; `_block_text` is called at line 627.
- src/superclaude/cli/sweep/ask_format.py: `_KEY_LINE` line 47 (column 0), `_scan` lines 198 to 246 (key line matched on the raw line at line 210).
- src/superclaude/cli/sweep/probes.py: `TRANSCRIPT_TAIL` at line 121 (4 MiB tail window), `_tail_from_bytes` call at line 951.
- src/superclaude/cli/asks/relay.py: `excluded_rows` line 126, `own_project_asks` line 171, `_scan` line 402, `check` line 426 (returns 0 at line 442 whenever the scan is incomplete or rows are pending), `send` line 447.
- src/superclaude/cli/asks/store.py: `_excluded` line 120, `observe` line 136 (closing rule lines 220 to 241), `pending_relays` line 246.
- src/superclaude/cli/asks/decision_ingest.py: `record_scan` line 316, `_all_asks` line 749, `ForwardReader._one` line 1016 (loop at line 1055, `held is None` at line 1061).
- Tests: tests/sweep/test_asks.py `test_a_later_independent_marker_with_the_same_words_is_still_an_ask` line 612 (reply between markers gives one ask), `_all_asks` helper line 1397, `test_a_repair_links_to_the_latest_of_many_identical_failing_asks` line 1609; tests/asks/test_decision_matching.py lines 296 and 1191 and tests/asks/test_decision_rollup.py line 902 already contain the word stale.

## Dependents

From the impact lookup of the troubleshoot run (.dev/issues/1452/worker-debug/troubleshoot/impact/impact.md):

- `detect_asks`: production callers `_tail_from_bytes` (sweep/probes.py line 923, call at line 951, verified) and `_all_asks` (asks/decision_ingest.py line 749, call at line 766, verified); six test callers. `_all_asks` feeds tests/asks/test_decision_matching.py, test_decision_rollup.py and test_decision_view.py, which Task 1 therefore runs.
- `own_project_asks`: `_scan` (call at line 416, verified) and `record_scan` (asks/decision_ingest.py line 316, call at line 333, verified); two test callers.
- `pending_relays`: `check` (call at line 437, verified) and `send` (call at line 489, verified); nine test callers; the new optional argument must not break the callers that pass two or three positional arguments.
- `to_json`: production callers in sweep/module.py (`output_step` line 93 and `output` line 285) and sweep/commands.py; test callers in tests/sweep/test_report.py, tests/sweep/test_terminal_ask.py and tests/sweep/test_classify.py among others.

## Pre-check

Advisory, read-only; nothing in the plan was changed by it. Five tasks checked:

- Files named by the tasks all exist: the six source files and six test files listed in the source.
- Symbols resolve: every symbol listed under Resolved symbols; `_marker_key`, `_first_copies`, `_is_expired`, `_ask_expired`, `expired_rows` and `ASK_EXPIRY_S` are new and named as such.
- Dependents of the touched symbols that no task names, all read-only consumers that need no edit: `AsksRelayModule.output` (src/superclaude/cli/asks/module.py line 199) reads the fixed summary keys and ignores `expired`; `relay_command` (src/superclaude/cli/asks/commands.py line 103) prints the whole summary, so `expired` appears in its JSON; the lifecycle conftest of tests/lifecycle reads a subset of the summary.
- Risks carried into the review: Task 4 depends on the `expired` key written by Task 2 and pinned by Task 3; Task 1's merge key now calls `ask_format.check`, so its cost per marker ask is one format check, as `_annotate` already pays.
