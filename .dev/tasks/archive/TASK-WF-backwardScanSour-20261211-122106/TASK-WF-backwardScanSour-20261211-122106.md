---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-backwardScanSour-20261211-122106
version: "1"
priority: Medium
created_date: "2026-12-11"
---

# Sweep: read a transcript backward in chunks to the last human reply (issue 1142, third follow-up)

Source: ./source.md
Goal: A session transcript of any size is certified "ask coverage known" as soon as the sweep has read back to the last person's reply, within a named byte cap and the sweep's time budget; a bound that is hit is a named outcome and never reads as complete. No model call, no paid run, no parallel agents.

## Constraints

- Scope: `src/superclaude/cli/sweep/probes.py`, one comment in `src/superclaude/cli/sweep/models.py`, `tests/sweep/`, `docs/user-guide/commands.md`, and this package's `./artifacts/`. Not `.claude/`, not `src/superclaude/core/WORKER-CONTRACT.md`, not `src/superclaude/cli/asks/` (the relay already reads `ask_coverage.complete` and `unknown_rows`).
- The ask rules do not change: `detect_asks`, `has_human_reply`, `_tail_from_bytes` and its `ask_coverage_unknown` formula stay as they are. Only how many bytes are read, and what is said when a bound stops the read, changes.
- Proposed values, to be measured and not promised: chunk 1 MiB, per-file byte cap 32 MiB. The existing 90 s sweep time budget (`Budget`) is not changed.
- Optional per-file cache keyed by path, size and mtime: recommendation is not to build it in this change; build it only if the after-measurement of Task 6 shows the 90 s budget is missed. The owner decides; no cache code is written here.
- No paid run. The owner's order for issue 1142 is that no more paid cases run. The gates are free: `uv run pytest tests/sweep tests/asks tests/paid -q`, `make lint`, `uv run ruff format --check src/ tests/`, `make test`, and the read-only sweep of Task 6.
- Delivery is outside this plan's tasks: a separate branch from `origin/integration` named under the worktree rules, a pull request only through `/sc:pr-submit --monitor 3` into `integration` on IronbellyOrg/IronClaude (never SuperClaude-Org), no merge by the agent, no issue close, `.dev/tasks` staged, nothing under `.claude/`. This plan opens no pull request.
- Found, not changed here: ask coverage counts every transcript row the sweep read, not only the project's own asks, so another project's long transcript can still make a scan unknown. Narrowing that is a separate decision for the owner.
- UNVERIFIED until Task 6 measures it: how many of the 345 transcripts over 4 MiB on this host (of 1,847 measured on 2026-12-11) become known, and the wall time.

## Phase 1: Prove the cause and record the before-state

## Task 1: Record the before-state of the transcript read cost and of one read-only sweep

Run the read-only sweep once on the unchanged code and measure the transcript read cost without any Orca call, and write both to `./artifacts/t1-before.md`. The sweep command is `uv run superclaude sweep run --output <this checkout>/.dev/sweeps/probe-backward-before` (read-only, the folder is ignored by git); time it with `date +%s%N` around the whole command, and read `ask_coverage.complete`, `unknown_rows`, `unscanned_sources` and `summary.counts` from the report JSON it prints. The read cost is measured with a short `uv run python` loop that calls `superclaude.cli.sweep.probes.read_transcript_tail` over the transcripts of the project folders with IronClaude in the name under `~/.claude/projects/` and over those modified in the last 6 hours (three rounds each), reporting the files read, the bytes read and the seconds, and the count of files whose result has `ask_coverage_unknown` True. Use `./artifacts/t1-before.md` of this package as the only output; change no source file.

Acceptance criteria:
- `./artifacts/t1-before.md` exists and names the command, the start time in UTC, the wall time in seconds, `ask_coverage.complete`, the `unknown_rows` count, the `unscanned_sources` count and `summary.counts` of the sweep, plus the loop's files, bytes, seconds and unknown count.
- The file states that the host load average was read during the runs (`cat /proc/loadavg`), because earlier runs on this host ranged from 52 s to 89 s with the same window.
- `git status` shows no change under `src/` or `tests/`.

## Task 2: Add the two fixtures that fail today: a reply far before the end, with and without an open ask

In `tests/sweep/test_asks.py`, next to `test_a_short_session_behind_a_huge_fixed_record_is_known`, add two tests that use the file's own helpers (`_text`, `_tail`) and build a transcript with sizes written as literal bytes, not from any constant of `probes.py`, so they do not depend on the names Task 3 changes. The first test writes a human record, then assistant and tool-result records totalling about 5 MiB (more than the 4 MiB the code reads today), and asserts through `read_transcript_tail` that `ask_coverage_unknown` is False and `tail_complete` is False. The second test writes the same shape with a human record, then about 5 MiB of records, then a final assistant record whose text has a line that starts `DECISION NEEDED:`, and asserts that exactly that ask is in `asks`. Both must fail on the unchanged code; save the failing run to `./artifacts/t2-red.log`.

Acceptance criteria:
- Two new test functions exist in `tests/sweep/test_asks.py`, named for the behavior (a reply more than 4 MiB before the end reads as known; an open ask after such a reply is found).
- `./artifacts/t2-red.log` shows both tests failing on the unchanged `probes.py` with an assertion about `ask_coverage_unknown` or `asks`, and the existing tests of that file still pass in the same run.
- No sizes in the new tests are taken from `TRANSCRIPT_TAIL`.

## Phase 2: Build the backward chunked read and its bounds

## Task 3: Replace the single fixed tail read in `_transcript` by a backward chunked read

Depends on: Task 2

In `src/superclaude/cli/sweep/probes.py`, replace the constant `TRANSCRIPT_TAIL` by two constants kept with the other byte limits and marked proposed in the same way: `TRANSCRIPT_CHUNK = 1 * 1024 * 1024` and `TRANSCRIPT_SCAN_CAP = 32 * 1024 * 1024`. Replace the inner `read()` of `_transcript` (the single `seek(size - TRANSCRIPT_TAIL)` and `read`) by a loop that reads the file from the end in `TRANSCRIPT_CHUNK` pieces, carries the partial line at the start of a piece into the next earlier piece so a record is never split, and after each piece parses the lines read so far with the same JSON rule as `_tail_from_bytes` and asks `superclaude.cli.sweep.asks.has_human_reply` of the parsed records; it stops at the first of a human reply found, the start of the file, or `TRANSCRIPT_SCAN_CAP` bytes read. It returns the bytes joined in file order and `complete` True only when the read reached byte 0, so `_tail_from_bytes`, `detect_asks`, `last_record_ts` and the `ask_coverage_unknown` formula are untouched, and the first partial line is dropped exactly as today when the read did not reach byte 0. The read stays inside `_stable` and `_check_inside`. Update the `read_transcript_tail` docstring ("the last 4 MiB") and the comment on `first_record_ts` in `src/superclaude/cli/sweep/models.py`, and move every test pin of the old constant: in `tests/sweep/test_probes_allowlist.py`, `test_byte_limits_are_pinned` (pin the two new constants), `test_transcript_tail_boundary` (rebuild the boundary around the cap and the chunk), and `test_read_transcript_tail_first_record_ts_over_the_window`; in `tests/sweep/test_asks.py`, the import, the pad of the marker test, `test_a_cut_tail_is_known_only_when_a_person_replied_in_it` and `test_a_short_session_behind_a_huge_fixed_record_is_known`. Re-grep for `TRANSCRIPT_TAIL` before editing; the callers of `read_transcript_tail` in `tests/sweep/test_classify.py` and `tests/sweep/test_terminal_ask.py` must keep passing unchanged.

Acceptance criteria:
- `grep -rn TRANSCRIPT_TAIL src tests` finds nothing.
- The two tests of Task 2 now pass, and a transcript whose last chunk holds a human reply is read in exactly one chunk (a test that counts the bytes read, for example by wrapping `open`, asserts one piece of `TRANSCRIPT_CHUNK` bytes or fewer).
- A test with a record that straddles a chunk boundary (a record of about 1.5 MiB placed so the boundary falls inside it) shows that record parsed whole: its ask or its timestamp is present in the result.
- `uv run pytest tests/sweep tests/asks -q` passes, including `tests/sweep/test_classify.py` and `tests/sweep/test_terminal_ask.py` unchanged.
- A cut read still has `tail_complete` False, so `classify._join_path_b` keeps its "tail only" note for it, and a file read to byte 0 has `tail_complete` True.

## Task 4: Make a hit bound a named outcome: the byte cap and the time budget

Depends on: Task 3

In `src/superclaude/cli/sweep/probes.py`, handle the two bounds so neither reads as complete. Byte cap: when the loop of Task 3 reaches `TRANSCRIPT_SCAN_CAP` with no human reply, `_transcript` returns the tail as it does now (`ask_coverage_unknown` True, fail closed), and `_read_transcripts` adds a source row whose name starts with `claude project ` and names the file, with `SourceCoverage` status `unscanned` and a reason that says "scan cap" and the bytes read. It must not be named `transcript <path>`: `_source_flags` in `src/superclaude/cli/sweep/classify.py` turns an `unscanned` row of that name into NOTE_TRANSCRIPT_UNREADABLE and would change that session's classification, and `ASK_SOURCE_PREFIXES` in `src/superclaude/cli/sweep/report.py` already lists `claude project ` as an ask source. Time budget: pass the `Budget` into the loop and test `budget.spent()` between chunks; when it is spent, return the same unreadable tail the `ReadFailed` path returns (`unreadable(mtime, reason)` with `budget.budget_reason()`), which `_read_transcripts` already records as an `unscanned` `transcript <path>` row. The budget stop must not re-run the full read: today the `except ReadFailed` branch of `_transcript` calls `read()` once more to keep the last data, so give the budget stop its own return before that branch. Add tests in `tests/sweep/test_probes_allowlist.py` with the `FakeClock` and `clock` fixtures used by the PR 1259 tests (`test_a_spent_time_budget_skips_every_transcript_and_records_each_as_unscanned` is the model): a file larger than `TRANSCRIPT_SCAN_CAP` with no human record reads as unknown and produces the `claude project ` source row, and a clock that runs out after the first chunk produces the budget reason and no second read.

Acceptance criteria:
- A test shows that a file larger than the cap with no human reply anywhere gives `ask_coverage_unknown` True and a source row starting `claude project ` whose reason contains "scan cap", and that the row's session classification notes are the same as for a file read in full (no NOTE_TRANSCRIPT_UNREADABLE added).
- A test shows that when the budget is spent after the first chunk, `_read_transcripts` records an `unscanned` `transcript <path>` row carrying the budget reason, the file is read once, and `report._ask_coverage` returns `complete` False.
- `uv run pytest tests/sweep tests/asks -q` passes.

## Phase 3: Cover the edges

## Task 5: Add the edge tests: a dispatch prompt, a growing file, a tool-result-only stretch

Depends on: Task 4

In `tests/sweep/test_asks.py` and `tests/sweep/test_probes_allowlist.py`, add the three edge cases the source names. First, a worker transcript whose only human record is the dispatch prompt at the start of the file, followed by about 5 MiB of assistant and tool-result records: `_is_human_reply` in `src/superclaude/cli/sweep/asks.py` counts that prompt as a reply, so the backward read stops at it and reads to byte 0, and the test records that the result is `tail_complete` True and `ask_coverage_unknown` False, and that its cost is the file size up to the cap. Second, a file that grows while it is read: the existing `_stable` check must still raise the "conflict: inconsistent observation" outcome with the chunked read (a test that appends to the file between chunks). Third, a human reply inside a stretch of tool-result-only user records: a tool result is not a human reply, so the read continues past it to the earlier real reply. Name each test for its behavior.

Acceptance criteria:
- Three new tests exist and pass, each with a name that states its behavior.
- The first test's docstring or comment states in one line that the dispatch prompt counts as the person's reply and that the cost for such a worker file is bounded by `TRANSCRIPT_SCAN_CAP`.
- `uv run pytest tests/sweep tests/asks tests/paid -q` passes.

## Phase 4: Measure the cost and align the documentation

## Task 6: Measure the after-state and write the comparison with the before-state

Depends on: Task 5

Repeat Task 1's measurements on the changed code and write `./artifacts/t6-after.md` with the two states side by side: the same read-only `uv run superclaude sweep run --output <this checkout>/.dev/sweeps/probe-backward-after` (wall time timed with `date +%s%N`, `ask_coverage.complete`, `unknown_rows`, `unscanned_sources`, `summary.counts`), the same `read_transcript_tail` loop (files, bytes read, seconds, unknown count) and the load average. State how many of the transcripts over 4 MiB became known and how many still hit the byte cap. If the sweep exceeded the 90 s budget or showed a time-budget `unscanned` row, report the numbers, pick the largest `TRANSCRIPT_SCAN_CAP` that fits, change the constant in `src/superclaude/cli/sweep/probes.py` and its pin in `tests/sweep/test_probes_allowlist.py` together, and rerun. Restate the cache recommendation of the Constraints in the light of these numbers.

Acceptance criteria:
- `./artifacts/t6-after.md` exists and compares before and after for every item of `./artifacts/t1-before.md`, reports any change in `summary.counts` and describes it rather than hiding it, and does not promise a result the numbers do not show.
- The final sweep run stayed under 90 s and has no time-budget `unscanned` row; if it did not, the file says so plainly and names the cap that was chosen.
- The file ends with one line: cache recommended or not, and why.

## Task 7: Update the documentation and record the checks of the other documents

Depends on: Task 6

Change `docs/user-guide/commands.md` (the size-limits line that says "4 MiB of a transcript tail") to describe the backward read: it reads back from the end in 1 MiB pieces to the last person's reply, at most 32 MiB per file (use the values the final code holds), and a file that hits the cap is listed in `unknown_rows` and as an unscanned ask source. Search `src/superclaude/core/WORKER-CONTRACT.md` for any statement of a window size or of the cut-tail rule and record the result in `./artifacts/t7-docs-check.md`; the expected result is that S14 names no size and stays unchanged. Record in the same file the decision for `docs/designs/orchestrator-mode.md` and `docs/designs/orchestrator-mode-review-3.md`: they are dated design records that already say 256 KiB although the code has read 4 MiB since PR 1259, so they stay unchanged and are named in the file as history. Run the free gates last.

Acceptance criteria:
- `docs/user-guide/commands.md` states the chunk size, the byte cap and the two named outcomes with the values the code holds; `grep -n "4 MiB of a transcript tail" docs/user-guide/commands.md` finds nothing.
- `./artifacts/t7-docs-check.md` records the WORKER-CONTRACT.md search (the command and its result) and the decision on the two design documents.
- `uv run pytest tests/sweep tests/asks tests/paid -q`, `make lint` and `uv run ruff format --check src/ tests/` pass, and `make test` passes or its only failures are named in the file as unrelated to this change.
- `git status` shows nothing staged or changed under `.claude/`.
