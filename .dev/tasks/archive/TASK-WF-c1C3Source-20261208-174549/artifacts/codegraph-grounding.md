# Codegraph grounding (plan TASK-WF-c1C3Source-20261208-174549)

## Run state

index_state=fresh access=mcp checked_at=2026-12-08T17:49:06Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1142 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1142
codegraph_status: 5284 files, 74255 nodes, 0 added, 0 modified, 0 removed since the index (Latest file indexed 2026-12-08T17:22:45Z). The branch was switched to ironbelly/issue-1142-c1c3 (origin/integration) before this check.

## Resolved symbols

All read before they are named (Read/Grep, graph rows are leads):
- src/superclaude/cli/sweep/probes.py: TRANSCRIPT_TAIL (line 114, 256 * 1024), _transcript (read() at the TRANSCRIPT_TAIL seek), _tail_from_bytes (ask_coverage_unknown = readable and not complete and not saw_reply), read_transcript_tail, _read_transcripts.
- src/superclaude/cli/sweep/models.py: TranscriptTail.first_record_ts comment ("256 KiB"), tail_complete, ask_coverage_unknown.
- src/superclaude/cli/sweep/classify.py: _join_path_b (reads tail_complete and first_record_ts), copies ask_coverage_unknown.
- src/superclaude/cli/asks/relay.py: _scan, coverage_unknown, send (summary["scan"]); src/superclaude/cli/asks/store.py: observe (closes a pending row only when coverage_complete); src/superclaude/cli/asks/commands.py: relay_command.
- tests/paid/harness.py: Suite.relay_pass, Suite.relay_pass_summary, parse_relay_summary; tests/paid/test_terminal_asks_real.py: the C1 case (two suite.relay_pass() calls), c3_pass_clean, sender_summary.

## Dependents

- read_transcript_tail callers (codegraph, 15): tests/sweep/test_classify.py (truncated and OSError tests), test_probes_allowlist.py (tail boundary, first_record_ts tests, symlink test), test_asks.py (_tail, cut-tail test), test_terminal_ask.py (_run, fixtures test).
- _transcript callers: _read_transcripts (probes.py), read_transcript_tail.
- parse_relay_summary callers: Suite.relay_pass_summary, sender_summary, two tests in tests/paid/test_harness.py.
- relay_pass_summary callers: the C3 case and two tests in tests/paid/test_harness.py; c3_pass_clean callers: C3 case and two tests in tests/paid/test_harness.py.
- send callers: relay_command, tests/asks/test_asks.py (6 tests), one_pass in tests/paid/test_terminal_asks_real.py.
- Fake suites with relay_pass in tests/paid/test_harness.py (two classes and two lambdas) need relay_pass_summary for the C1 flow.

## Pre-check

Read-only check of the six tasks against the checkout (Grep and Read; no new readiness check): every file a task names exists; every function and test a task names resolves (_join_path_b, _read_transcripts, _transcript, read_transcript_tail, relay_command, parse_relay_summary, sender_summary, c3_pass_clean, relay_pass_summary, and the nine named tests, each found in the file the plan gives). Occurrences of the old value in tests: tests/sweep/test_probes_allowlist.py (the pin, the boundary test at 256 * KIB + delta, the over-256k test), all three named by Task 1; the two other hits (tests/issue_watch/test_audit_reader.py, tests/pipeline/test_process_stdin.py, tests/unit/test_ccsession_tag.py) are unrelated 256 KiB values. Dependents of the touched symbols that no task names: none found. 6 tasks, 0 unresolved references.
