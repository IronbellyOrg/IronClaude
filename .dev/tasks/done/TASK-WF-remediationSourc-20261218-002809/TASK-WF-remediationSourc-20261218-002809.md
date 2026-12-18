---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261218-002809
version: "1"
priority: Medium
created_date: "2026-12-17"
---

# Let the coordinator watcher seed when removed workers leave settled rows

Source: ./source.md
Goal: The coordinator's change watcher completes its first scan and seeds when the only unread rows are settled workers whose worktree was removed (or whose only unread signal is the exit note), while every row the sweep truly could not read, every active worker and every refused or untrusted source still keeps the scan incomplete, and a worker cleaned up after seeding sends no false class change wake.

## Constraints

- Edit only the files named in the tasks: `src/superclaude/cli/coord_watch/observation.py`, `tests/coord_watch/test_observation.py`, `tests/coord_watch/test_module.py`, `tests/sweep/test_watch_contract.py` and `tests/sweep/test_classify.py`. Do not edit `src/superclaude/cli/sweep/probes.py`, `classify.py`, `contract.py`, `models.py`, `src/superclaude/cli/coord_watch/changes.py`, `pending.py`, `module.py` or any documentation file in this change; the issue says to stop and ask first if another file is needed.
- Every exemption compares by exact equality: the lifecycle value `"settled"`, the note strings `NOTE_EXITED_UNREADABLE` and `NOTE_CONTRACT_UNREADABLE`, and the reason text `worktree removed: contract gone`. No prefix, substring or regular-expression match on a lifecycle, note or reason text in the new exemption code; exact equality only. Exact membership of a dispatch id in `gone_only`, `cut_shows`, `contract_gaps` or `cleaned`, and the unchanged `startswith(UNREAD_NOTES)` trigger, are allowed (MF-2).
- Do not change the rule for a transcript or `claude project` source, a worker-list source, a cut worker-show, `outside root`, `kept copy refused: ...`, or any other note; do not touch `ASK_SOURCE_PREFIXES`.
- Reading the Git state of a large worktree (the 8 MiB `check-attr` output limit in `probes.py`) is deferred: an unscanned `git status` source already does not block seeding, and the deferral is recorded in the pull request, not fixed here.
- Run Python and tests only through `uv run`. Task-owned evidence goes under `./artifacts/` in this package. The reduced live payload `./artifacts/live-payload-reduced.json`, the replay script `./artifacts/replay_tick.py` and the unfixed-code witness `./artifacts/hc1-negative-witness-unfixed.txt` already exist there.
- The review of the finished change (post-execution reflect and the pull request reviewers) must include every file listed in these tasks.

## Phase 1: Failing regression tests for the seeding fix

## Task 1: Add the settled-row test matrix to tests/coord_watch/test_observation.py

In `tests/coord_watch/test_observation.py`, give the `row()` helper an optional `lifecycle` keyword (default None, which leaves the key out of `detail.dimensions`; a given value is written to `detail.dimensions.lifecycle`). Add a small `gone(dispatch)` helper that returns the source `source(f"contract {dispatch}", "worktree removed: contract gone")`, and import `probes` from `superclaude.cli.sweep` for the equality pin. Add the cases below as separate tests, each building payloads with the existing `payload()` and `source()` helpers; the read cases fail on today's code and the unread cases pin behaviour that must not change.

Read cases (the row is not unread and `obs.complete` is True): a settled row with `NOTE_CONTRACT_UNREADABLE` plus a `contract <d>` source reading exactly `worktree removed: contract gone`; a settled row with `NOTE_EXITED_UNREADABLE` only; a settled row with both notes and the gone source; a settled terminal-ask row (rule `terminal_ask`) carrying the exit note, which stays out of the decision set; a live-shaped payload of 11 settled gone rows plus 2 settled exit-note rows plus 3 unscanned `git status <path>` sources (reason `worktree not readable`).

Unread cases (the row is unread and `obs.complete` is False): the same inputs with lifecycle `"running"`, `"unknown"`, absent, `5` and `"Settled"`; a settled row with the gone source plus a second source of the same dispatch reading `outside root`, `kept copy refused: hash mismatch` or `contract not readable` (mixed reasons); a settled row with `NOTE_CONTRACT_UNREADABLE` and no matching source; look-alike source names (`contract d10` for row `d1`, a double space, `Contract d1`, `contract d1 x`) and reason texts that differ by a trailing period, a zero-width space or a Cyrillic letter; a settled row with the exit note plus one of `NOTE_INCONSISTENT`, `NOTE_ORCA_NOT_OBSERVED`, `NOTE_ORIGIN_UNAVAILABLE` or `NOTE_TRANSCRIPT_UNREADABLE`; a settled row whose note is `NOTE_EXITED_UNREADABLE + ": extra"`; a settled row with `NOTE_CONTRACT_UNREADABLE`, the gone source and a cut `orca worker-show <d>` source (reason `SHOW_CAP_REASON`); a settled row with the plain `contract not readable` reason; the outside-root negative witness (a settled row whose only source reads `outside root`).

Keep-incomplete cases: an unscanned `transcript /x/y.jsonl` source, an unscanned `claude project x f.jsonl` source and an unscanned `orca worker-list` source each keep `obs.complete` False; an unscanned `git status /p` source alone keeps it True.

Equality pin: assert that the constant `observation.WORKTREE_GONE_REASON`, which Task 4 adds, equals `probes.WORKTREE_GONE_REASON`.

Acceptance criteria:
- The read cases and the equality pin fail on the unfixed code (complete is False or the attribute is missing) and the unread and keep-incomplete cases already pass, shown by running `uv run pytest tests/coord_watch/test_observation.py` before Task 4.
- Every case names its inputs explicitly in the test, so the transitions the matrix covers (lifecycle values, reason texts, notes, sources) are visible without reading the helper.
- The existing tests of the file, including the unread-note tests near lines 170 to 260 and the `diff_fields` tests near lines 291 to 326, are unchanged and still pass because the new `lifecycle` keyword defaults to absent.

## Task 2: Add the tick level cases to tests/coord_watch/test_module.py

Depends on: Task 1

In `tests/coord_watch/test_module.py`, extend the `scan()` helper with optional keyword arguments that keep every existing call valid: `lifecycle` (a mapping from row id to a lifecycle value written to `detail.dimensions.lifecycle`), `notes` (a mapping from row id to a notes list), `sources` (a list of source dicts) and `observed_at` (default unchanged). Add tests that use the existing `world` fixture and `world.go(...)`.

Cases: a live-shaped first scan (11 settled rows with the unread contract note and gone sources, 2 settled rows with the exit note, one of them rule `terminal_ask`, 3 unscanned `git status` sources) seeds, so `out.reason` is None, the state file exists and `world.calls == []`; running more than `STUCK_TICKS` further scans of the same payload, each with a later `observed_at`, keeps `out.reason` None and sends nothing; the outside-root negative witness (one settled row whose source reads `outside root`) gives `out.reason == "not_seeded"`, no state file and no send; the existing test `test_a_first_scan_that_is_read_but_not_complete_is_not_seeded_and_says_so` and the `stuck_partial` test stay unchanged.

Acceptance criteria:
- The live-shaped first-scan test fails on the unfixed code with `not_seeded` and passes after Task 4.
- The negative witness passes before and after Task 4, so it proves the fix does not seed over a row that must stay unread.
- Existing calls of `scan()` in the file are unchanged and the whole file passes with `uv run pytest tests/coord_watch/test_module.py`.

## Task 3: Pin the lifecycle field the watcher reads in tests/sweep/test_watch_contract.py and tests/sweep/test_classify.py

In `tests/sweep/test_watch_contract.py`, add a test that uses the existing `payload` fixture and the existing `locations`, `rename` and `missing_fields` helpers: every row of the real sweep payload carries `detail.dimensions.lifecycle` as one of `settled`, `running` or `unknown`, and renaming that path is reported by `missing_fields(mutated, ("rows[].detail.dimensions.lifecycle",))` as exactly that path. Do not edit `src/superclaude/cli/sweep/contract.py`: this local pin replaces adding the path to `WATCH_CONSUMED_FIELDS`, which would take a file outside the issue's allowed list.

In `tests/sweep/test_classify.py`, add a test that classifies Orca rows with outcomes `succeeded`, `partial`, `failed`, none and `in_progress`, passes each result through the production `to_json` and asserts the row's `detail.dimensions.lifecycle`: `settled` for the first three, `unknown` for none, `running` for `in_progress` (MF-1). Build it with `ctx = make_ctx(now)` and `report_module.to_json(run(sweep_input(now, orca_rows=[orca(outcome=o)]), ctx), ctx, "")`, where `report_module` is the already-imported `superclaude.cli.sweep.report`.

Acceptance criteria:
- Both new tests pass on the unfixed code (they pin producer behaviour the fix relies on) and are named so a reader sees they guard the watcher's lifecycle input.
- If the `to_json` assertion cannot be built with the existing helpers, stop and ask before dropping it (MF-1).
- `uv run pytest tests/sweep/test_watch_contract.py tests/sweep/test_classify.py` passes.

## Phase 2: The seeding fix in the watcher

## Task 4: Narrow the unread rule for settled rows in src/superclaude/cli/coord_watch/observation.py

Depends on: Task 1, Task 2, Task 3

In `src/superclaude/cli/coord_watch/observation.py`:

- Add the module constant `WORKTREE_GONE_REASON = "worktree removed: contract gone"` with a comment that it must equal `probes.WORKTREE_GONE_REASON` (the test of Task 1 pins this) and that `observation.py` does not import `probes`.
- In `_parse_row`, add `"lifecycle": dims.get("lifecycle")` to the returned field dict (use `None` when `dims` is not a dict); do not add it to the validity clause `ok`, to `Row.fields()` or to `FINGERPRINT_FIELDS`, so an absent or non-string value never makes the payload unusable.
- In `_unread_rows`, build `reasons`, a mapping from dispatch id to the set of unscanned texts of its `contract <dispatch>` sources, and `gone_only`, the dispatches whose set equals `{WORKTREE_GONE_REASON}`. For each row compute `settled = row.get("lifecycle") == "settled"`. Collect the trigger notes `[n for n in row["notes"] if n.startswith(UNREAD_NOTES)]`; when `settled`, drop the notes equal to `NOTE_EXITED_UNREADABLE`, and when also the dispatch is in `gone_only`, drop the notes equal to `NOTE_CONTRACT_UNREADABLE`. If trigger notes remain, the row is unread. Otherwise the row is unread when its dispatch is in `cut_shows`, or in `contract_gaps` unless it is `settled` and in `gone_only`; the `transcript:` rule is unchanged.
- Add a short comment above `UNREAD_NOTES` and a line in the module docstring recording that rule 1 of section 6.3 is narrowed for settled rows by exact text (issue 1443) and why: the sweep never fills in `fenced_evidence`, and a removed worktree's contract can never be read again.

Acceptance criteria:
- `uv run pytest tests/coord_watch tests/sweep/test_watch_contract.py tests/sweep/test_classify.py` passes, including the read cases of Task 1 and the tick cases of Task 2 that failed before.
- Replaying the reduced live payload with `uv run python replay_tick.py live-payload-reduced.json` (both files in `./artifacts/`) prints `complete = True` and `tick outcome = None`, and the unread count of the same payload is 0 of 23.
- `Row.fields()`, `FINGERPRINT_FIELDS`, the `Unusable` checks of `observe` and the `gap` rule (`orca worker-list` and `ASK_SOURCE_PREFIXES`) are byte-for-byte unchanged, and a grep of the diff shows no prefix, substring or regular-expression match on a lifecycle, note or reason text in the new exemption code; exact membership of a dispatch id in `gone_only`, `cut_shows`, `contract_gaps` or `cleaned` and the unchanged `startswith(UNREAD_NOTES)` trigger are allowed (MF-2).
- `uv run ruff check src/superclaude/cli/coord_watch/observation.py tests/coord_watch tests/sweep/test_watch_contract.py tests/sweep/test_classify.py` reports no new finding.

## Phase 3: No false wake for workers cleaned up after seeding

## Task 5: Add the cleaned-row tests for the change guard

Depends on: Task 4

In `tests/coord_watch/test_observation.py` add tests that call `diff_fields` and `fold` directly with a hand-built `Row` (the existing `Row(...)` construction at the `diff_fields` tests near lines 291 to 326 shows the keyword form, and `cleaned` is passed by keyword): a baseline record folded from a `finished` row compared with the same row turned into `could not determine / fallback / result unknown` and `cleaned=True` gives `[]`; the same comparison with `cleaned=False` still gives the changed fields; a baseline of class `working` against a cleaned row still reports its change; `Row.fields()` and `FINGERPRINT_FIELDS` are unchanged and a `Row(...)` built without `cleaned` stays valid; through `observe`, a settled row with the gone source gets `cleaned` True, a settled row with the exit note only gets `cleaned` False, and a row with any other blocker (a running lifecycle, an `outside root` reason, a cut worker-show) gets `cleaned` False.

In `tests/coord_watch/test_module.py` add the end to end cases with `scan(..., observed_at=...)`: a first scan seeds a `finished` row, then the same row with lifecycle `settled`, class `could not determine`, rule `fallback`, the exit note absent, the contract note and the gone source is scanned for more than `STUCK_TICKS` scans at least 300 seconds apart, and `out.reason` stays None with `world.calls == []`; the same sequence with the row first seen as `working` still sends its change once after the hysteresis; a cleaned row that then gains `waiting_kind` `a` still sends `new_decision`; a pending candidate on a cleaned `finished` row is dropped (an unread row keeps its candidate), pinned by a case in `test_observation.py` that calls `diff_fields` with and without `cleaned`.

Acceptance criteria:
- The guard cases fail on the code of Task 4 (a `class_changed` is sent or `cleaned` is missing) and the working-baseline and `new_decision` cases pass once Task 6 is done.
- Existing tests that build `Row(...)` in `tests/coord_watch/test_changes.py` and `tests/coord_watch/test_pending.py` are not edited and still pass.

## Task 6: Add the cleaned row state and the guard to src/superclaude/cli/coord_watch/observation.py

Depends on: Task 5

In `src/superclaude/cli/coord_watch/observation.py`: add `cleaned: bool = False` to `Row` after `unread` (not in `fields()` or `FINGERPRINT_FIELDS`); make `_unread_rows` return both the unread set and the cleaned set, where a row is cleaned only when it is settled, its dispatch is in `gone_only` (the removed-worktree exemption applied) and nothing else keeps it unread; the exit-note-only exemption never sets `cleaned`; make `observe` build each `Row` with `cleaned=row_id in cleaned` and keep `complete=not unread and not gap`; make `diff_fields(record, row)` return `[]` when `row.cleaned and record.get("class") == "finished"`, before building `now`. Add a comment that this mirrors how an unread row is skipped in `changes.detect` but pops the pending candidate instead of freezing it, and that `changes.py` is deliberately not edited.

Acceptance criteria:
- `uv run pytest tests/coord_watch tests/sweep/test_watch_contract.py tests/sweep/test_classify.py tests/sweep/test_probes_allowlist.py tests/sweep/test_report.py tests/sweep/test_relay_contract.py tests/asks tests/sweep/test_quiet_publication.py tests/engine/test_quiet_tick.py` passes.
- `diff_fields` still has the single production caller `detect` in `src/superclaude/cli/coord_watch/changes.py` (line 305) and `changes.py` is unchanged in the diff.
- `uv run ruff check` and `uv run ruff format --check` report no finding for the changed files, and `make lint` passes.

## Phase 4: Real payload witnesses for the hardening closure

## Task 7: Record the positive replay witnesses in ./artifacts/

Depends on: Task 6

From this package's `./artifacts/` folder, run the replay script on the reduced live payload with `uv run python replay_tick.py live-payload-reduced.json` and save the output to `./artifacts/hc1-positive-witness.txt`. Create `./artifacts/live-payload-outside-root.json` as a copy of the reduced payload in which one settled row's `contract <dispatch>` source reads `outside root` instead of the gone text (edit one `unscanned` value with `jq`, keeping everything else), replay it the same way and save the output to `./artifacts/hc1-negative-outside-root.txt`. Add `./artifacts/hc3-fixture-coverage.md` listing the thirteen sibling members of the unread rule (the two exempted notes, the five reason variants `worktree removed: contract gone`, `outside root`, `absent` (not a source), `contract not readable` and `kept copy refused: <phrase>`, the four notes that must stay unread, the cut worker-show and the transcript rule) each mapped to the test of Tasks 1, 2 and 5 that covers it.

Acceptance criteria:
- `./artifacts/hc1-positive-witness.txt` shows `observe -> Observation complete = True` and `tick outcome = None`, and `./artifacts/hc1-negative-witness-unfixed.txt` shows `tick outcome = not_seeded` for the same payload.
- `./artifacts/hc1-negative-outside-root.txt` shows `tick outcome = not_seeded` for the payload whose settled row has the `outside root` reason.
- `./artifacts/hc3-fixture-coverage.md` maps all thirteen members to a named test; any member without a test is added to the tests before this task is done.
- The reduced payload holds only the fields the watcher reads (no `evidence`, `summary` or `asks` text), so it may stay in this package.
