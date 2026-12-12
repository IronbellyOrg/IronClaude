---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-backwardScanSour-20261211-133632
version: "1"
priority: Medium
created_date: "2026-12-11"
---

# Sweep: read a large transcript backward in chunks to the last person's reply (issue 1142, third follow-up, revision 2)

Source: ./source.md
Goal: A session transcript above 4 MiB is certified "ask coverage known" as soon as the sweep has read back to the last person's reply, within a named byte cap and the sweep's time budget; a transcript up to 4 MiB reads exactly as it does today; a bound that is hit is a named outcome and never reads as complete. No model call, no paid run, no parallel agents.

## Constraints

- Scope: `src/superclaude/cli/sweep/probes.py`, one comment in `src/superclaude/cli/sweep/models.py`, `tests/sweep/`, `docs/user-guide/commands.md`, and this package's `./artifacts/`. Not `.claude/`, not `src/superclaude/core/WORKER-CONTRACT.md`, not `src/superclaude/cli/asks/`.
- The ask rules do not change: `detect_asks`, `has_human_reply`, `_tail_from_bytes` and its `ask_coverage_unknown` formula stay as they are. Only how many bytes are read above 4 MiB, and what is said when a bound stops the read, changes.
- A file up to `TRANSCRIPT_TAIL` (4 MiB, value unchanged) is read whole as PR 1259 does (decision D1 of the source): its `tail_complete` and `first_record_ts` do not change.
- Proposed values, to be measured and not promised: chunk 1 MiB, per-file byte cap 32 MiB. The 90 s sweep time budget (`Budget`) does not change.
- Tasks 2 to 7 edit files under `src/`, `tests/` or `docs/` and wait for the owner's go through COORD-IronClaude; Task 1 is read-only.
- Large-file tests patch the limits small with `monkeypatch.setattr(probes, ..., raising=False)` (for example `TRANSCRIPT_TAIL` 64 KiB, `TRANSCRIPT_CHUNK` 16 KiB, `TRANSCRIPT_SCAN_CAP` 256 KiB) so no test writes a file over a few hundred KiB; the real limits are pinned by `test_byte_limits_are_pinned`.
- Optional per-file cache keyed by path, size and mtime: not built here; the owner decides after Task 6 (recommended only if the 90 s budget is missed).
- No paid run. Gates: `uv run pytest tests/sweep tests/asks tests/paid -q`, `make lint`, `uv run ruff format --check src/ tests/`, `make test`, and the read-only sweep of Task 6.
- Delivery is outside the tasks: a separate branch from `origin/integration` named under the worktree rules, a pull request only through `/sc:pr-submit --monitor 3` into `integration` on IronbellyOrg/IronClaude (never SuperClaude-Org), no merge by the agent, no issue close, `.dev/tasks` staged, nothing under `.claude/`.
- The goal is per file: the scan-wide `ask_coverage.complete` stays False while any file is unknown or unscanned, whatever the cause, and this plan does not promise it becomes True. Found, not changed: coverage also counts other projects' transcripts (a separate decision for the owner).
- UNVERIFIED until Task 6 measures it: how many of the 345 transcripts over 4 MiB on this host (of 1,847 measured on 2026-12-11) become known, and the wall time.

## Phase 1: Prove the cause and record the before-state

## Task 1: Record the before-state of the transcript read cost and of one read-only sweep

Run the read-only sweep once on the unchanged code and measure the transcript read cost without any Orca call; write both to `./artifacts/t1-before.md`. The sweep command is `uv run superclaude sweep run --output <this checkout>/.dev/sweeps/probe-backward-before` (read-only, the folder is ignored by git), timed with `date +%s%N` around the whole command; read `ask_coverage.complete`, `unknown_rows`, `unscanned_sources` and `summary.counts` from the JSON it prints. The read cost is measured by a short `uv run python` loop that replaces `builtins.open` with a wrapper that adds up the bytes each `read` returns, calls `superclaude.cli.sweep.probes.read_transcript_tail` over the transcripts of the project folders with IronClaude in the name under `~/.claude/projects/` and over those modified in the last 6 hours (three rounds each), and reports files read, bytes read, seconds and the count of results with `ask_coverage_unknown` True. Task 6 repeats exactly this loop, so keep the loop text in the artifact. Change no source file.

Acceptance criteria:
- `./artifacts/t1-before.md` names the sweep command, its UTC start time, wall time in seconds, `ask_coverage.complete`, the `unknown_rows` count, the `unscanned_sources` count and `summary.counts`, plus the loop text and its files, bytes read, seconds and unknown count.
- It records the host load average (`cat /proc/loadavg`) read during the runs, because earlier runs on this host ranged from 52 s to 89 s with the same window.
- `git status` shows no change under `src/` or `tests/`.

## Task 2: Add the two fixtures that fail today: a person's reply far before the end, with and without an open ask

In `tests/sweep/test_asks.py`, next to `test_a_short_session_behind_a_huge_fixed_record_is_known`, add two tests that use the file's helpers (`_text`, `_tail`, whose `pad` argument appends that many 1 KB filler records after the listed records) and patch the limits small (`TRANSCRIPT_TAIL` 64 KiB; `TRANSCRIPT_CHUNK` and `TRANSCRIPT_SCAN_CAP` with `raising=False` because they do not exist yet). Layout of both: first a fixed record of about 40 KiB (so the person's record is not at byte 0 and at least two chunks of earlier content remain), then a person's record, then `pad=100` (each filler record is a little over 1000 bytes, so about 110,000 bytes, which is more than the patched TAIL of 65,536 and less than the patched cap of 262,144; N6), so the person's record lies beyond the patched tail window and within the patched cap. The first test asserts through `read_transcript_tail` that `ask_coverage_unknown` is False and `tail_complete` is False. The second test places a `DECISION NEEDED:` assistant record right after the person's record and before the filler, and asserts that exactly that ask is in `asks` and `ask_coverage_unknown` is False. Both must fail on the unchanged code (the person's record, and in the second test the ask, lie outside the patched 64 KiB window, so today `ask_coverage_unknown` is True and `asks` is empty); save the failing run to `./artifacts/t2-red.log`.

Acceptance criteria:
- Two new test functions exist in `tests/sweep/test_asks.py`, named for the behavior (a reply far before the end reads as known; an open ask right after such a reply is found).
- `./artifacts/t2-red.log` shows both tests failing on the unchanged `probes.py` with an assertion on `ask_coverage_unknown` or on `asks` (not an `AttributeError`), and the other tests of that file still pass in the same run.
- No fixture in the two tests is longer than a few hundred KiB.

## Phase 2: Build the backward chunked read and its bounds

## Task 3: Read a file above `TRANSCRIPT_TAIL` backward in chunks, and move the tests that pin the old rule

Depends on: Task 2

In `src/superclaude/cli/sweep/probes.py`, keep `TRANSCRIPT_TAIL` (4 MiB; its comment now says a file up to this size is read whole) and add `TRANSCRIPT_CHUNK = 1 * 1024 * 1024` and `TRANSCRIPT_SCAN_CAP = 32 * 1024 * 1024`, marked proposed like the other byte limits. In `_transcript`, a file up to `TRANSCRIPT_TAIL` keeps the existing whole-file read. For a larger file the inner `read()` goes back from the end one chunk at a time: the partial line at a chunk's start is carried into the next earlier chunk and never parsed alone; only the new chunk's whole lines are parsed each time (never the lines of earlier chunks again), split with the same rule as `_tail_from_bytes` (decode, then `str.splitlines()`), not on newline bytes (INV-002); after the first partial line is dropped (the same drop as today when the read did not reach byte 0) it asks `superclaude.cli.sweep.asks.has_human_reply` of the new chunk's records only (earlier chunks are already known to hold no reply; INV-003) and stops at the first of a person's reply found, byte 0, or `TRANSCRIPT_SCAN_CAP` bytes read; the last chunk is clipped so no more than the cap is read. It returns the bytes joined in file order and `complete` True only when the read reached byte 0, so `_tail_from_bytes`, `detect_asks`, `last_record_ts` and the `ask_coverage_unknown` formula are untouched. The read stays inside `_stable` and `_check_inside`. Update the `read_transcript_tail` docstring and the stale comment on `first_record_ts` in `src/superclaude/cli/sweep/models.py` ("for a file over the window this is not the session start"; leave the `tail_complete` comment, which stays true). Move the tests that pin the old rule, re-grepping `TRANSCRIPT_TAIL` before editing: in `tests/sweep/test_asks.py` `test_a_cut_tail_is_known_only_when_a_person_replied_in_it`, `test_a_short_session_behind_a_huge_fixed_record_is_known` (its over-the-window case now reaches byte 0 and reads as complete and known) and `test_ask_cut_off_by_the_first_line_drop_yields_no_ask_and_keeps_tail_incomplete` (patch the limits small so its pad exceeds the cap); in `tests/sweep/test_probes_allowlist.py` `test_byte_limits_are_pinned` (pin the three limits), `test_transcript_tail_boundary` and `test_read_transcript_tail_first_record_ts_over_the_window`. Callers of `read_transcript_tail` in `tests/sweep/test_classify.py` and `tests/sweep/test_terminal_ask.py` must keep passing unchanged.

Acceptance criteria:
- The two tests of Task 2 pass, and a file above `TRANSCRIPT_TAIL` whose last chunk holds a person's reply is read in exactly one chunk (a test that counts bytes with an `open` wrapper asserts one chunk).
- A file up to `TRANSCRIPT_TAIL` whose last chunk holds a person's reply is still read whole, with `tail_complete` True and the same `first_record_ts` as before the change (a regression guard for decision D1).
- A record larger than one chunk placed across a chunk boundary is parsed whole: its ask or timestamp is present in the result.
- The number of JSON parses, counted by a test that patches `probes._json_or_none` (the loop parses with it too, like `_tail_from_bytes`) over a file read in at least four chunks, is at most 2 x the lines read plus the number of chunks (once in the loop, once in the final parse), so a loop that parsed earlier chunks again would exceed it (N1).
- A person's record that is the first complete line after a chunk boundary is not lost by the first-line drop: the stop test and the final parse give the same answer (a fixture that places the reply at a boundary).
- A fixture with a person's reply holding a raw U+2028 inside its JSON string gives the same answer in the loop's stop test and in the final parse (no false "scan cap" row) (INV-002).
- A test that patches `probes.has_human_reply` (the loop must call the name imported into `probes.py`, so the patch sees every call) and counts the records passed to it, over the same file of at least four chunks, finds at most 2 x the number of records in the file (once in the loop, once in the final parse), so a loop that asked of all records read so far on every chunk would exceed it (INV-003).
- Edge fixtures pass: an empty file (`tail_complete` True, no records), a file of exactly one chunk, a one-record file.
- `grep -rn "TRANSCRIPT_TAIL" tests` finds only uses that mean "read whole up to this size", and `uv run pytest tests/sweep tests/asks -q` passes.

## Task 4: Make a hit bound a named outcome: the byte cap and the time budget

Depends on: Task 3

In `src/superclaude/cli/sweep/probes.py`, handle the two bounds so neither reads as complete. Byte cap: when the loop reaches `TRANSCRIPT_SCAN_CAP` without a person's reply, `_transcript` returns the tail as it does today (`ask_coverage_unknown` True when the tail is readable); for a file above `TRANSCRIPT_TAIL` with no budget reason the cap is the only bound that can stop the read before byte 0, so `_read_transcripts` (the loop that records `transcript <path>` rows) adds, for a tail that is unknown or (N2) not readable and not complete (a last record larger than the cap leaves no readable record, so `ask_coverage_unknown` is False), an `unscanned` `SourceCoverage` whose name starts with `claude project ` and names the file, with a reason that says "scan cap" and the bytes read. It must not be named `transcript <path>`: `_source_flags` in `src/superclaude/cli/sweep/classify.py` turns an `unscanned` row of that name into NOTE_TRANSCRIPT_UNREADABLE and would change that session's classification, while `ASK_SOURCE_PREFIXES` in `src/superclaude/cli/sweep/report.py` already lists `claude project ` as an ask source. Time budget: the loop tests `budget.spent()` between chunks, only when a budget was given (`read_transcript_tail` passes none). A spent budget ends the read with a private exception that is caught inside `_transcript` in both places the read runs, the `_stable` call and the re-read of the `except ReadFailed` branch, and returns `unreadable(mtime, _unscanned(budget.budget_reason()))`, the same text as the skipped-file row (the "unscanned: " prefix stripped once; N5); so a budget stop is never raised out of that branch, and a file that changes on every read is read three times (two tries in `_stable`, one more in the `except ReadFailed` branch), so the bound is per file: at most 3 x the cap, and the budget (INV-001). Add tests in `tests/sweep/test_probes_allowlist.py` with the `FakeClock` and `clock` fixtures used by `test_a_spent_time_budget_skips_every_transcript_and_records_each_as_unscanned`.

Acceptance criteria:
- A test shows that a file larger than the cap with no person's reply gives `ask_coverage_unknown` True and a source row starting `claude project ` whose reason contains "scan cap", that `classify._source_flags` returns no note for that transcript, and that `report` treats the scan as incomplete.
- A file of exactly `TRANSCRIPT_SCAN_CAP` bytes with no reply reaches byte 0 (`tail_complete` True, no cap row), and a file of cap plus one byte gives the cap row; the last chunk never makes the bytes read pass the cap.
- A test with a file above the patched `TRANSCRIPT_TAIL` whose last record is larger than the patched `TRANSCRIPT_SCAN_CAP` gives the cap row and `complete` False (N2).
- A test shows that when the budget is spent after the first chunk, `_read_transcripts` records an `unscanned` `transcript <path>` row whose reason equals the skipped-file row's reason exactly (N5), the file is read once, and the scan is incomplete.
- A test shows that when a file changes during the read and the budget is already spent, `_transcript` returns the unreadable tail with the budget reason instead of raising, and the file is read at most twice (one try in `_stable`, which does not retry on a spent budget, plus the re-read of the `except ReadFailed` branch) with at most 2 x the cap in all; the three-read, 3 x the cap bound holds only when no budget is spent (Task 5) (INV-001, F1).
- `read_transcript_tail` on a file above `TRANSCRIPT_TAIL` works with no budget (no attribute error), and `uv run pytest tests/sweep tests/asks -q` passes.

## Phase 3: Cover the edges

## Task 5: Add the edge tests: dispatch prompts, a growing file, a stretch of tool results

Depends on: Task 4

In `tests/sweep/test_asks.py` and `tests/sweep/test_probes_allowlist.py`, with the limits patched small, add the edge cases the source names. First, a worker transcript whose only person's record is a plain-text dispatch prompt at the start of the file and which is followed by records totalling more than `TRANSCRIPT_TAIL` and less than the cap: `_is_human_reply` in `src/superclaude/cli/sweep/asks.py` counts the plain-text prompt as a reply, so the read goes back to byte 0 (`tail_complete` True, `ask_coverage_unknown` False). Second, the same shape whose first user record starts with `<command-message>` (a slash-command start): `_is_human_reply` returns False for it (it excludes text starting `<command-`), so the read does not stop there; under the cap the file reads to byte 0 and is known, and over the cap it stays unknown with the cap row of Task 4. Third, a file that grows while it is read: the "conflict: inconsistent observation" outcome stays and a file that changes on every read is read three times, and the `open` wrapper counts three reads and at most 3 x the cap in bytes (INV-001). Fourth, a person's reply earlier than a stretch of tool-result user records: a tool result is not a reply, so the read goes on past the stretch to the earlier reply. Name each test for its behavior.

Acceptance criteria:
- Four new tests exist and pass, each named for what it shows; the first two together state in a comment that a plain-text dispatch prompt counts as a person's reply and a `<command-message>` start does not.
- `uv run pytest tests/sweep tests/asks tests/paid -q` passes.

## Phase 4: Measure the cost and align the documentation

## Task 6: Measure the after-state and write the comparison with the before-state

Depends on: Task 5

Repeat the measurements of Task 1 on the changed code, with the same sweep command (`--output <this checkout>/.dev/sweeps/probe-backward-after`), the same timing and the same byte-counting loop text from `./artifacts/t1-before.md`, and write `./artifacts/t6-after.md` with the two states side by side. State how many transcripts above 4 MiB became known and how many still hit the byte cap, report the load average, and add `ask_coverage.complete` with, for every unknown row and every `claude project ` unscanned source left, its cause (a cap hit, a budget skip, or a row of another project). If the sweep exceeded 90 s or showed a time-budget `unscanned` row, first count the JSON parses of one capped file with the same `_json_or_none` counter as Task 3 and report it, then report the numbers and pick the largest `TRANSCRIPT_SCAN_CAP` that fits (change that constant in `src/superclaude/cli/sweep/probes.py` and its pin in `tests/sweep/test_probes_allowlist.py` together) and rerun. Restate the cache recommendation of the Constraints in the light of these numbers.

Acceptance criteria:
- `./artifacts/t6-after.md` compares before and after for every item of `./artifacts/t1-before.md` (sweep time, `complete`, unknown rows, unscanned sources, counts, files, bytes read, seconds), reports any change in `summary.counts` and describes it rather than hiding it, and does not promise a result the numbers do not show.
- The file names the cause of every remaining unknown row and unscanned ask source, or says it could not be established.
- It lists every file the time budget skipped with its modification time, and says whether a session modified in the last 6 hours was skipped; if one was, it recommends reading newest files first as a separate decision for the owner (the read order in this plan does not change) (INV-010).
- The final sweep run stayed under 90 s with no time-budget `unscanned` row; if it did not, the file says so plainly and names the cap chosen. It ends with one line: cache recommended or not, and why.

## Task 7: Update the documentation and run the free gates

Depends on: Task 6

Change `docs/user-guide/commands.md` (the size-limits line that says "4 MiB of a transcript tail") to describe the read rule: a transcript up to 4 MiB is read whole; a larger one is read back from the end in 1 MiB chunks to the last person's reply, at most 32 MiB per file (use the values the code holds); a file that hits the cap is listed in `unknown_rows` and as an unscanned ask source. Search `src/superclaude/core/WORKER-CONTRACT.md` for any statement of a window size or of the cut-tail rule and record the command and result in `./artifacts/t7-docs-check.md` (the expected result is that S14 names no size and stays unchanged). Record in the same file that `docs/designs/orchestrator-mode.md` and `docs/designs/orchestrator-mode-review-3.md` stay unchanged as dated design records that already say 256 KiB. Run the gates last: `uv run pytest tests/sweep tests/asks tests/paid -q`, `make lint`, `uv run ruff format --check src/ tests/` and `make test`.

Acceptance criteria:
- `docs/user-guide/commands.md` states the whole-read limit, the chunk size, the byte cap and the two named outcomes with the values the code holds; `grep -n "4 MiB of a transcript tail" docs/user-guide/commands.md` finds nothing.
- `./artifacts/t7-docs-check.md` records the WORKER-CONTRACT.md search (command and result) and the decision on the two design documents.
- The three pytest and lint gates pass; `make test` passes, or its only failure is `tests/cli/test_verify_sync_hooks.py` on a stale gitignored `.claude/` copy (repaired by `make sync-dev`, which stages nothing), named with that cause in the file; any other failure is a failure of this task.
- `git status` shows nothing staged or changed under `.claude/`.
