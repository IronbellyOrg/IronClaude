# Codegraph grounding: TASK-WF-backwardScanSour-20261211-122106

## Run state

- index_state: fresh (MCP `codegraph_status` with projectPath: "Changes since index: 0 added, 0 modified, 0 removed")
- checked_at: 2026-12-11T12:22Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1142
- projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1142
- access: MCP
- graph tokens: none
- No `codegraph init/index/sync` is running (`pgrep -f 'codegraph\.js (init|index)'` printed nothing).

## Resolved symbols

Read from source before naming (line numbers as read on 2026-12-11; the plan never cites them).

- `src/superclaude/cli/sweep/probes.py`: `TRANSCRIPT_TAIL` (4 MiB, comment "proposed (DESIGN 17 open item 19)"), `_tail_from_bytes` (sets `ask_coverage_unknown = readable and not complete and not saw_reply`), `_transcript` (inner `read()` does one `seek(size - TRANSCRIPT_TAIL)` and one `read`, returns `(bytes, complete)`; runs it through `_stable`, `_check_inside`), `read_transcript_tail` (docstring says "last 4 MiB"), `_read_transcripts` (loop with the `budget.spent()` check from PR 1259; a non-None `reason` from `_transcript` becomes an `unscanned` source row named `transcript <path>`), `_stable`, `_unscanned`, `Budget` (`spent`, `budget_reason`, 90 s total).
- `src/superclaude/cli/sweep/asks.py`: `has_human_reply(parsed)`, `_is_human_reply(record)` (a user record that is not a tool result, not `isMeta`, not an injected prefix, not a nudge: a dispatch prompt counts as a human reply), `detect_asks`.
- `src/superclaude/cli/sweep/models.py`: `TranscriptTail` (comment on `first_record_ts`: "for a file over the window this is not the session start"; `tail_complete`; `ask_coverage_unknown`).
- `src/superclaude/cli/sweep/classify.py`: `_join_path_b` (uses `tail.tail_complete` and `tail.first_record_ts`), `_source_flags` (an `unscanned` source row named `transcript <path>` adds NOTE_TRANSCRIPT_UNREADABLE to that session's row).
- `src/superclaude/cli/sweep/report.py`: `ASK_SOURCE_PREFIXES = ("claude project ", "transcript ")`, `_ask_coverage` (unknown rows and unscanned ask sources make the scan incomplete).
- `docs/user-guide/commands.md`: the size-limits line names "4 MiB of a transcript tail".

## Dependents

- `TRANSCRIPT_TAIL`: `tests/sweep/test_asks.py` (import, the pad of the marker test, `test_a_cut_tail_is_known_only_when_a_person_replied_in_it`, `test_a_short_session_behind_a_huge_fixed_record_is_known`) and `tests/sweep/test_probes_allowlist.py` (`test_byte_limits_are_pinned`, `test_transcript_tail_boundary`, `test_read_transcript_tail_first_record_ts_over_the_window`). No source file outside `probes.py` names it. `docs/designs/orchestrator-mode.md` and `orchestrator-mode-review-3.md` still say 256 KiB (dated design records).
- `_transcript`: `read_transcript_tail`, `_read_transcripts`, and one test (`test_the_budget_running_out_mid_loop_keeps_the_files_already_read` in `tests/sweep/test_probes_allowlist.py`).
- `read_transcript_tail`: 16 callers, all tests: `tests/sweep/test_classify.py`, `tests/sweep/test_asks.py`, `tests/sweep/test_terminal_ask.py`, `tests/sweep/test_probes_allowlist.py`.
- `_tail_from_bytes`: called only by `_transcript`.
- Unchanged consumers that must keep working: `classify._join_path_b`, `classify._source_flags`, `report._ask_coverage`, `src/superclaude/cli/asks/relay.py` and `store.py` (they read `ask_coverage.complete` and `unknown_rows`).

## Pre-check

Run 2026-12-11 after the plan passed the gate (grep and file reads; codegraph callers for `_transcript` and `read_transcript_tail`).

- Files named by tasks exist: `src/superclaude/cli/sweep/probes.py`, `models.py`, `classify.py`, `report.py`, `asks.py`, `tests/sweep/test_asks.py`, `test_probes_allowlist.py`, `test_classify.py`, `test_terminal_ask.py`, `docs/user-guide/commands.md`, `src/superclaude/core/WORKER-CONTRACT.md`, the two design documents.
- Symbols and tests named by tasks resolve: `_transcript` (with its inner `unreadable`), `_stable`, `_read_transcripts`, `has_human_reply`, `_source_flags`, `NOTE_TRANSCRIPT_UNREADABLE`, `ASK_SOURCE_PREFIXES`, `FakeClock`, the `clock` fixture, `sweep_root`, `test_byte_limits_are_pinned`, `test_transcript_tail_boundary`, `test_read_transcript_tail_first_record_ts_over_the_window`, `test_a_spent_time_budget_skips_every_transcript_and_records_each_as_unscanned`, `test_a_cut_tail_is_known_only_when_a_person_replied_in_it`, `test_a_short_session_behind_a_huge_fixed_record_is_known`, the `_text` and `_tail` helpers; `make lint` and `make test` targets exist.
- Dependents of the touched symbols that no task names: none beyond the unchanged callers of `read_transcript_tail` in `tests/sweep/test_classify.py` and `tests/sweep/test_terminal_ask.py`, which Task 3 names as must-keep-passing.
- Count: 7 tasks checked, 0 unresolved.
