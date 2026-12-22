review: 3 of 4

# Re-review of the revised plan TASK-WF-designSpec-20261221-214508 (re-review 2)

## Step 1. Evidence block

Roles were checked with fixed-string searches. The quoted BEFORE text is in BASELINE (`/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/tasks/archive/TASK-WF-designSpec-20261221-210348/TASK-WF-designSpec-20261221-210348.md`) and not in CANDIDATE. The quoted AFTER text is in CANDIDATE (`/home/coder/workspaces/worktrees/IronClaude/issue-1347-2/.dev/tasks/to-do/TASK-WF-designSpec-20261221-214508/TASK-WF-designSpec-20261221-214508.md`) and not in BASELINE. Roles are not swapped. The diff's baseline line numbers differ from candidate line numbers because the candidate gained lines. Each hunk is headed by the diff's baseline line locator.

BEFORE (baseline), lines starting `<`:

```
6c6
< slug: TASK-WF-designSpec-20261221-210348
95c95
< A source that is added after the first seed, or that fails to read, must not block seeding and must never read as "the item disappeared". In `src/superclaude/cli/coord_watch/changes.py`, `DetectorState` (line 62) gains `sources: dict[str, str]` (source name to the observed-at of its first complete read). A source whose first complete read comes after the seed joins the baseline silently; a failed or partial read never sets the marker and never produces `row_gone`; `row_gone` for a row of a source needs that source scanned complete in the same observation. In `src/superclaude/cli/coord_watch/observation.py`, `Observation` (line 116) gains the set of sources scanned complete, filled by `observe`.
99c99
< First tick after the upgrade. With an empty `sources` mapping every existing source would count as "first complete read after the seed", which would silence a genuinely new worker row that appears in that first tick. The marker is therefore set for every source present in the stored baseline when an old file is loaded, so only a source that is absent from the baseline joins silently. A test covers a new worker row appearing in the first tick after loading an old file: it is announced.
102c102
< - New tests in `tests/coord_watch/test_changes.py`: `test_late_source_seeds_silently`, `test_source_failure_does_not_block_seed`, a partial-read-never-row_gone case, and `test_new_row_in_first_tick_after_upgrade_is_announced`; a state round trip with and without `sources`, and loading an old `watch.json` that lacks the key, in `tests/coord_watch/test_state.py`.
115c115
< The coordinator reports that each newly started worker transcript wakes it as a `new_row` classed "could not determine". Add a grace hold in `src/superclaude/cli/coord_watch/changes.py`. In `detect`, a row with no baseline record (`prev is None`, lines 286 to 295) is announced at once today, except a row in a terminal ask (stored frozen, lines 287 to 291; keep that freeze, because the ask relay already delivers asks). That branch serves every row kind, so the class rule below applies to worker rows only: a row whose id starts with `pr:` or `inbox:` (added by Tasks 11 and 12) is exempt, is announced as its own kind (`pr_new`, `inbox_new`) when first seen after its source has joined the baseline, and never goes through the hold. Add constants `GRACE_S = 600` and `WAKE_NOW_CLASSES = ("waiting on a person", "finished", "stalled (proved)")` (class names are `CLASSES` in `src/superclaude/cli/sweep/models.py` lines 117 to 126), then for worker rows:
122c122
< Where the record lives. Write the held record into both `baseline` and `snapshot`, as the frozen ask row is (`changes.py` line 291). `_accept` (`src/superclaude/cli/coord_watch/pending.py` lines 163 to 175) replaces the baseline with the slot snapshot, and `detect` starts its snapshot as a copy of the stored baseline (`changes.py` lines 246 to 247), so a record written to the baseline only is lost when it is first written in the same tick as an accepted wake or while a send slot retries (`pending.py` lines 349 to 358); the row is then held again with a new start time and its 600 s promise slips by one hold period. The same rule applies to a row that joins silently when a late source first reads complete (Task 4).
124c124
< Existing tests that this task changes. Search `tests/engine/test_quiet_tick.py`, `tests/engine/fake_modules.py` and `tests/coord_watch/test_changes.py` for every fixture row of class "working", "waiting" or "idle" that expects a wake, and list each one in `./artifacts/t5-fixture-moves.md` before editing. Known ones: `NEW_ROW` and `ASKING` (`tests/engine/test_quiet_tick.py` lines 37 to 39), the single-wake tests at lines 199 to 241, the decision-silence test that adds row `d3` (lines 300 to 314), the process-allowlist test (lines 342 to 353), and `row()` with its default class (`tests/coord_watch/test_changes.py` line 38) with the immediate-`new_row` tests at lines 84 to 124. The stand-in passes class strings through verbatim (`tests/engine/fake_modules.py` lines 310 to 321), so move each such fixture to an exact wake-now name from `CLASSES`; the constants test at `tests/coord_watch/test_changes.py` line 651 pins four names and is left alone. Keep every decision-silence assertion, and keep the assertions that one send happens and no model process starts.
126c126,128
< Tests in `tests/coord_watch/test_changes.py`: `test_startup_actionable_transitions` (one case per wake-now class), `test_unknown_599_600_and_restart` (no wake at 599 s, one wake at 600 s, same result across a state save and load), `test_working_then_idle_silent` (a new working worker stays silent), `test_grace_vanish_and_quiet_seed`, `test_held_record_survives_an_accepted_wake` (a row held at t=0 and another row's wake accepted at t=300 still announces at t=600), `test_hold_written_in_the_same_tick_as_an_accepted_wake` and `test_hold_written_while_a_send_slot_retries` (the record is kept), and `test_pr_and_inbox_rows_skip_the_class_rule` (a `pr:` row with the default fixture class is not held and not silenced once its source has joined).
131c133
< - `uv run pytest tests/coord_watch tests/engine/test_quiet_tick.py -q` passes.
149c151
< - The kind ordering is applied by `_sorted` in `src/superclaude/cli/coord_watch/changes.py` (line 128, used with `KIND_ORDER`); the urgent-first order for the wire copy is added in `pending.py` or beside `_sorted` without changing the stored order, and the ordering tests in `tests/coord_watch/test_changes.py` pass unchanged.
161c163
< The watcher never deletes or resets `watch.json` or `fault.json` to make its health read green: a `not_seeded` or failed tick leaves both files as they are (the second half of design invariant I5), and a test shows it.
164c166
< - `test_not_seeded_notice_replay_across_restart` in `tests/engine/test_quiet_tick.py`, run through `run_tick`, passes for: three failing ticks send exactly one notice; an uncertain send is retried unchanged after a restart; a seeded tick closes the episode and no second notice is sent. `test_failed_tick_never_resets_state_files` passes for a failed tick with both files present.
180c182
< - The one dependent, `status_command` (`engine/cli.py` line 181), and the existing status tests in `tests/engine/test_cli.py` (the test at line 471 pins three module rows) pass unchanged; the added `age_s` key does not change that count. `uv run pytest tests/engine/test_cli.py -q` passes.
223c225
< Register the source in the sweep module (`src/superclaude/cli/sweep/module.py`, `SPEC` at line 388, allowlist `gh` tuple from Task 10). Rows are `pr:<number>`; the compared field is membership only (opened, closed or merged), title and branch are display text and never compared, so a push or a comment never wakes. `_parse_row` (`src/superclaude/cli/coord_watch/observation.py` lines 154 to 170) requires a class on every row: read how `class_name` is validated and give each `pr:` row a fixed class string that passes. The source reads once with `PR_LIST_LIMIT` rows and a per-call deadline taken from the sweep's time budget. A result with exactly `PR_LIST_LIMIT` rows, a failed call, failed authentication, a rate limit, a timeout or malformed output records the source as unscanned with a reason (unknown coverage), never as the item disappearing, and never blocks the first seed (Task 4). A repository with exactly that many open pull requests is also recorded unscanned; that is accepted and written in the runbook note of Task 15. In `src/superclaude/cli/coord_watch/observation.py` accept `pr:` row ids and the source's completeness; in `src/superclaude/cli/coord_watch/changes.py` add kinds `pr_new` and `pr_gone` to `KIND_ORDER` (lines 48 to 57) as urgent kinds, emitted only for a source scanned complete in that observation, and exempt `pr:` rows from the class rule of Task 5.
239c241
< If the peek can be scoped: add `src/superclaude/cli/sweep/inbox_source.py` with its own allowlist tuple (peek only, never a consuming read), rows `inbox:<message id>` that are add-only (a message leaving the inbox by acknowledgement is never a change), messages whose sender is `coord-watch` or `ask-relay` excluded (the wake is itself an inbox message), a new kind `inbox_new` as the last urgent kind (rows with the `inbox:` prefix are exempt from the class rule of Task 5), a one-line body per message, and the same unknown-coverage and no-seed-block rules as Task 11.
```

AFTER (candidate), lines starting `>`:

```
6c6
> slug: TASK-WF-designSpec-20261221-214508
95c95
> A source that is added after the first seed, or that fails to read, must not block seeding and must never read as "the item disappeared". In `src/superclaude/cli/coord_watch/changes.py`, `DetectorState` (line 62) gains `sources: dict[str, str]` (source name to the observed-at of its first complete read). A source whose first complete read comes after the seed joins the baseline silently; a failed or partial read never sets the marker and never produces `row_gone`; `row_gone` for a row of a source needs that source scanned complete in the same observation. Row-to-source mapping (F1), because a `Row` and a baseline record carry no source field: an id with the prefix `pr:` belongs to source `pr`, `inbox:` to source `inbox`, every other row to source `workers`, whose completeness is `obs.complete` (never read from payload source names, which the stand-in does not list). In `src/superclaude/cli/coord_watch/observation.py`, `Observation` (line 116) gains the set of those three keys scanned complete, filled by `observe`.
99c99
> First tick after the upgrade. With an empty `sources` mapping every existing source would count as "first complete read after the seed", which would silence a genuinely new worker row that appears in that first tick. The `workers` marker is therefore set in `_seed` and for every old file when it loads in `state.py`, whatever the stored baseline holds (F1; it may be empty or hold only workers, so a missing stored row is never proof that a source is new); `detect` reads a seeded state with no `workers` marker as set, so a bare `DetectorState(seeded=True)` in the tests still announces a new row at once. The `pr` and `inbox` markers are never set for an old file, so only those sources join silently on their first complete read. A test covers a new worker row appearing in the first tick after loading an old file: it is announced.
102c102
> - New tests in `tests/coord_watch/test_changes.py`: `test_late_source_seeds_silently`, `test_source_failure_does_not_block_seed`, a partial-read-never-row_gone case, `test_new_row_in_first_tick_after_upgrade_is_announced`, and (F1) the same announcement from an empty old baseline and from an old baseline that holds only workers; a state round trip with and without `sources`, and loading an old `watch.json` that lacks the key, in `tests/coord_watch/test_state.py`.
115c115
> The coordinator reports that each newly started worker transcript wakes it as a `new_row` classed "could not determine". Add a grace hold in `src/superclaude/cli/coord_watch/changes.py`. In `detect`, a row with no baseline record (`prev is None`, lines 286 to 295) is announced at once today, except a row in a terminal ask (stored frozen, lines 287 to 291; keep that freeze, because the ask relay already delivers asks). That branch serves every row kind, so the class rule below applies to worker rows only: a row whose id starts with `pr:` or `inbox:` (added by Tasks 11 and 12) is exempt, is announced as its own kind (`pr_new`, `inbox_new`) when first seen after its source has joined the baseline, and never goes through the hold. This task adds `pr_new`, `pr_gone` and `inbox_new` to `KIND_ORDER` (`changes.py` lines 48 to 57) as urgent kinds (F5), because `_sorted` (line 128) raises on a kind missing from the tuple; Tasks 11 and 12 use these kinds and do not add them again. Add constants `GRACE_S = 600` and `WAKE_NOW_CLASSES = ("waiting on a person", "finished", "stalled (proved)")` (class names are `CLASSES` in `src/superclaude/cli/sweep/models.py` lines 117 to 126), then for worker rows:
122c122
> Where the record lives. Write the held record into both `baseline` and `snapshot`, as the frozen ask row is (`changes.py` line 291). `_accept` (`src/superclaude/cli/coord_watch/pending.py` lines 163 to 175) replaces the baseline with the slot snapshot, and `detect` starts its snapshot as a copy of the stored baseline (`changes.py` lines 246 to 247), so a record written to the baseline only is lost when it is first written in the same tick as an accepted wake or while a send slot retries (`pending.py` lines 349 to 358); the row is then held again with a new start time and its 600 s promise slips by one hold period. The same rule applies to a row that joins silently when a late source first reads complete (Task 4); such a record carries `joined_at = obs.observed_at`, kept out of `FINGERPRINT_FIELDS` like `held_at` (F2).
124c124
> The two-map write does not cover an older pending slot (F2). `deliver` (`pending.py` line 329) resends that slot first, and when the resend is accepted `_accept` sets the baseline to the old slot's snapshot, which lacks this tick's records. So Task 5 also edits `_accept` and `deliver` in `src/superclaude/cli/coord_watch/pending.py`: on an accepted resend, carry over from the live baseline into the new baseline only the records that carry `held_at` or `joined_at` and are missing from the slot's snapshot; never every missing key, and never a row removed by a delivered `row_gone`. Without this the consequence is a slipped timer or a re-hold, not a silent loss.
126c126,128
> Existing tests that this task changes. Search all of `tests/coord_watch` and `tests/engine` (F4), including `tests/coord_watch/test_pending.py` (its `row()` defaults to class "working"), `tests/coord_watch/test_send.py`, `tests/coord_watch/test_module.py` (its `ASKING` adds a "waiting" row) and `tests/engine/test_cli.py` (its `ASKING` and `refused` fixtures), for every fixture row of class "working", "waiting" or "idle" that expects a wake, and list each one in `./artifacts/t5-fixture-moves.md` before editing. Known ones: `NEW_ROW` and `ASKING` (`tests/engine/test_quiet_tick.py` lines 37 to 39), the single-wake tests at lines 199 to 241, the decision-silence test that adds row `d3` (lines 300 to 314), the process-allowlist test (lines 342 to 353), and `row()` with its default class (`tests/coord_watch/test_changes.py` line 38) with the immediate-`new_row` tests at lines 84 to 124 and `test_changes_are_sorted_by_kind_order_then_row_id` (line 336, F4). The stand-in passes class strings through verbatim (`tests/engine/fake_modules.py` lines 310 to 321), so move each such fixture to an exact wake-now name from `CLASSES`; the constants test at `tests/coord_watch/test_changes.py` line 651 pins four names and is left alone. Keep every decision-silence assertion, and keep the assertions that one send happens and no model process starts.
>
> Tests in `tests/coord_watch/test_changes.py`: `test_startup_actionable_transitions` (one case per wake-now class), `test_unknown_599_600_and_restart` (no wake at 599 s, one wake at 600 s, same result across a state save and load), `test_working_then_idle_silent` (a new working worker stays silent), `test_grace_vanish_and_quiet_seed`, `test_held_record_survives_an_accepted_wake` (a row held at t=0 and another row's wake accepted at t=300 still announces at t=600), `test_hold_written_in_the_same_tick_as_an_accepted_wake` and `test_hold_written_while_a_send_slot_retries` (the record is kept while the resend fails), `test_accepted_resend_keeps_held_and_late_join_records` (F2, through `deliver`: an older pending wake, a new held row and a new late-join row, the resend accepted, the state saved and reloaded; the original timer and the silent admission survive), `test_accepted_resend_does_not_resurrect_a_delivered_row_gone` (F2), and `test_pr_and_inbox_rows_skip_the_class_rule` (a `pr:` row with the default fixture class is not held and not silenced once its source has joined).
131c133
> - `uv run pytest tests/coord_watch tests/engine -q` passes, so the moved `tests/engine/test_cli.py` fixtures are checked in this task (F4).
149c151
> - The kind ordering is applied by `_sorted` in `src/superclaude/cli/coord_watch/changes.py` (line 128, used with `KIND_ORDER`); the urgent-first order for the wire copy is added in `pending.py` or beside `_sorted` without changing the stored order, and the ordering tests in `tests/coord_watch/test_changes.py` pass after the Task 5 fixture move (F4).
161c163
> The watcher never deletes or resets `watch.json` or `fault.json` to make its health read green: after a `not_seeded` or failed tick both files are never deleted and never reset to a clean value; the unreadable counter and the fault `count` may rise (F3; the second half of design invariant I5), and a test with planted state shows it.
164c166
> - `test_not_seeded_notice_replay_across_restart` in `tests/engine/test_quiet_tick.py`, run through `run_tick`, passes for: three failing ticks send exactly one notice; an uncertain send is retried unchanged after a restart; a seeded tick closes the episode and no second notice is sent. `test_failed_tick_never_resets_state_files` passes for a failed tick with both files planted (a nonzero unreadable counter, a fault `count` and a notice): neither file is deleted, nothing is reset to a clean value, and the counters may rise (F3).
180c182
> - The one dependent, `status_command` (`engine/cli.py` line 181), and the existing status tests in `tests/engine/test_cli.py` (the test at line 471 pins three module rows) pass after the Task 5 fixture moves (F4); the added `age_s` key does not change that count. `uv run pytest tests/engine/test_cli.py -q` passes.
223c225
> Register the source in the sweep module (`src/superclaude/cli/sweep/module.py`, `SPEC` at line 388, allowlist `gh` tuple from Task 10). Rows are `pr:<number>`; the compared field is membership only (opened, closed or merged), title and branch are display text and never compared, so a push or a comment never wakes. `_parse_row` (`src/superclaude/cli/coord_watch/observation.py` lines 154 to 170) requires a class on every row: read how `class_name` is validated and give each `pr:` row a fixed class string that passes. The source reads once with `PR_LIST_LIMIT` rows and a per-call deadline taken from the sweep's time budget. A result with exactly `PR_LIST_LIMIT` rows, a failed call, failed authentication, a rate limit, a timeout or malformed output records the source as unscanned with a reason (unknown coverage), never as the item disappearing, and never blocks the first seed (Task 4). A repository with exactly that many open pull requests is also recorded unscanned; that is accepted and written in the runbook note of Task 15. In `src/superclaude/cli/coord_watch/observation.py` accept `pr:` row ids and the source's completeness; in `src/superclaude/cli/coord_watch/changes.py` emit the kinds `pr_new` and `pr_gone`, which Task 5 already added to `KIND_ORDER` as urgent kinds (do not add them again, F5), only for a source scanned complete in that observation, and exempt `pr:` rows from the class rule of Task 5.
239c241
> If the peek can be scoped: add `src/superclaude/cli/sweep/inbox_source.py` with its own allowlist tuple (peek only, never a consuming read), rows `inbox:<message id>` that are add-only (a message leaving the inbox by acknowledgement is never a change), messages whose sender is `coord-watch` or `ask-relay` excluded (the wake is itself an inbox message), the kind `inbox_new`, which Task 5 already added to `KIND_ORDER` as an urgent kind (do not add it again, F5) (rows with the `inbox:` prefix are exempt from the class rule of Task 5), a one-line body per message, and the same unknown-coverage and no-seed-block rules as Task 11.
```

## Step 2. Re-check of the prior blocking findings (against the AFTER text only)

**F1 (Task 4 marker rule): resolved.**
- The AFTER text now maps rows to sources: `pr:` goes to `pr`, `inbox:` to `inbox`, and everything else to `workers`, whose completeness is `obs.complete`. `Row` has no source field (`observation.py` lines 78 to 93), and `Observation` has `complete` (lines 116 to 127), so this mapping can be computed.
- The `workers` marker is set in `_seed` and for every old file at load, "whatever the stored baseline holds". An empty or workers-only old baseline therefore no longer silences a new worker row.
- `detect` treats a seeded state with no `workers` marker as set. A bare `DetectorState(seeded=True)` therefore still announces a new row at once. That keeps the existing helper `seeded()` and the immediate-`new_row` tests (`test_changes.py` lines 62 to 65, 84 to 93) passing, which closes the third cause the prior report found.
- The acceptance line now adds the empty-old-baseline and workers-only-old-baseline tests.
- I found no wrong outcome in these hunks. Two smaller points are in the follow-up list.

**F2 (Task 5, accepted resend of an older pending slot): resolved.**
- The AFTER text names `_accept` and `deliver`. This matches the code: `deliver` resends the old slot first (`pending.py` line 349), and `_accept` sets `baseline=slot["snapshot"]` (lines 163 to 176).
- The carry-over is limited to records with `held_at` or `joined_at` that are missing from the slot's snapshot. It excludes "every missing key" and excludes a row removed by a delivered `row_gone`.
- It is implementable. In the resend branch, `s.baseline` is already the detector's live baseline, because `s.with_detector(d.state())` runs at line 346.
- The two delivery-level tests (resend keeps the records, and no resurrection) are present. The stated consequence ("a slipped timer or a re-hold, not a silent loss") matches the code.
- One gap remains (G1, Medium): the guard names only `row_gone`.

**F3 (Task 7 sentence contradicting a rising `count`): resolved.**
- The sentence now reads "never deleted and never reset to a clean value; the unreadable counter and the fault `count` may rise".
- The acceptance test plants both files and allows the counters to rise. A failed tick with `watch.json` present goes through `_health_only`, which adds one to the unreadable counter, so the test can pass.
- Closing an episode on a seeded tick is outside the sentence's "after a `not_seeded` or failed tick" scope.

**F4 (Task 5 fixture search too narrow): resolved.**
- The search now covers all of `tests/coord_watch` and `tests/engine`. It names `test_pending.py`, `test_send.py`, `test_module.py` and `tests/engine/test_cli.py`, and adds the sort test.
- I checked the names in the code: `row()` defaults to `"working"` at `test_pending.py` line 40, `ASKING` with a `"waiting"` row is at `test_module.py` line 42 and `test_cli.py` line 565, and the sort test is at `test_changes.py` line 336.
- The Task 5 run command is now `tests/coord_watch tests/engine`.
- The "pass unchanged" claims in Task 6 and Task 8 were changed to "after the Task 5 fixture move(s)".
- The other "pass unchanged" lines (Task 3 line 85, Task 10 line 211, Task 11 line 229) cover files that Task 5 does not move, so they stay correct.

**F5 (Task 5 uses kinds that Tasks 11 and 12 add): resolved for the failure the prior report named.**
- Task 5 now adds `pr_new`, `pr_gone` and `inbox_new` to `KIND_ORDER` as urgent kinds, and says why. `_sorted` calls `KIND_ORDER.index` at `changes.py` line 130, so a missing kind would raise `ValueError`.
- Tasks 11 and 12 now say "already added, do not add them again", so the names cannot be added twice.
- No test pins the length or contents of `KIND_ORDER`. Only `KIND_ORDER[0] == "bootstrap"` is pinned (`test_changes.py` line 652), so adding three names breaks nothing.
- Task 5's `pr_and_inbox` test depends on Task 4's marker, and Task 5 depends on Task 4, so the order is sound.
- If Task 12 takes the blocked branch, `inbox_new` is an unused kind in the tuple. That is harmless.

## The reviser's open point: `pr_gone` and `OBLIGATION_KINDS` / the `row_gone` literal

I checked the code.
- `OBLIGATION_KINDS` includes the literal `"row_gone"` (`pending.py` lines 48 to 55).
- `_combined_snapshot` removes a gone row only for the literal kind `"row_gone"` (`pending.py` lines 289 to 291).
- `detect` emits only `row_gone` for a gone row today (`changes.py` lines 346 to 350).

The consequences if `pr_gone` is left out of both places:
- When a retrying slot is rebuilt, the `pr_gone` fact is not kept. The row is then detected again after the 240 s hysteresis, so the wake is delayed.
- If `pr_gone` is kept but not removed from the snapshot, the pr row comes back from the old snapshot after acceptance. `pr_gone` is then announced a second time.

The consequence is a delayed or repeated wake of one PR-gone message. No data is lost and no safety boundary is touched.

Nothing named rests on it. The source only requires the kinds to be in `KIND_ORDER` (`source.md` line 124), and no acceptance line pins retry behaviour for `pr_gone`. By the consequence rule this is Medium, not blocking, and it stays an item for the Medium pass (G1).

## Findings of this pass

**G1. origin=changed, Medium (not blocking).** The Task 5 carry-over guard and the kind-literal places are written for `row_gone` only, but the plan's own `pr:` rows are the ones that carry a persistent `joined_at`.
- Task 11 emits `pr_gone` for a gone `pr:` row. The Task 5 text says a `joined_at` record is carried over when it is missing from the slot's snapshot, and it only excludes rows "removed by a delivered `row_gone`".
- Only `pr:` and `inbox:` rows ever carry `joined_at`, and `inbox` rows are add-only. So the one row that can be wrongly carried over after a delivered removal is a `pr:` row removed by `pr_gone`. A literal guard on `row_gone` would bring it back into the baseline, and a second `pr_gone` would follow after 240 s.
- The test named for this guard, `test_accepted_resend_does_not_resurrect_a_delivered_row_gone`, can pass with a worker row, so a `pr_gone` miss would not show.
- Correction for the Medium pass: make the carry-over guard cover every gone kind (`row_gone` and `pr_gone`). Add `pr_gone` to the `row_gone` checks in `OBLIGATION_KINDS` and `_combined_snapshot`, or state that `pr_gone` deliberately differs. Add one `pr_gone` case to the test.

**G2. origin=changed, Medium (not blocking).** The Task 4 text sets only the `workers` marker in `_seed`. It does not say whether the `pr` and `inbox` markers are set when those sources read complete at the very first seed.
- If they are not set, the first complete read after the seed counts as a late join. A PR opened in that first tick is then absorbed silently, with no `pr_new`.
- The effect is one missed announcement in one tick. Nothing named rests on it. State in Task 4 or Task 11 that a source scanned complete at the seed gets its marker at the seed.

## Notes on unchanged text

I found no origin=unchanged finding that depends on a changed line.

## What I covered

- All changed hunks in the supplied diff (62 lines).
- The five prior blockers F1 to F5, checked against the AFTER text and the code: `changes.py` (`KIND_ORDER`, `_sorted`, `detect`, `_seed`, `fields_of`), `pending.py` (`_accept`, `deliver`, `_combined_snapshot`, `_obligations`, `OBLIGATION_KINDS`), `observation.py` (`Row`, `Observation`, `_parse_row`, `observe`) and the named test fixtures.
- The reviser's open point on `pr_gone`.
- I did not re-grade F6 to F13 or N1 to N6.
- Nothing was run. Runtime effects are read from the code, not executed.

## Verdict

PASS. All five prior blocking findings are resolved. No blocking finding is open.

scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

counts: blocking=0 medium=2 note=0

Coordinator note: the reviewer graded G1 and G2 as Medium in its text ("Medium (not blocking)") but wrote severity MINOR in its findings block. The remediation script reads a Medium finding as severity MAJOR with blocking false, so the coordinator changed those two severity values to MAJOR and nothing else; the reviewer's text, anchors and claims are unchanged.

## Findings block

```findings-v1
{"id": "G1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "never every missing key, and never a row removed by a delivered `row_gone`", "anchor2": "emit the kinds `pr_new` and `pr_gone`, which Task 5 already added to `KIND_ORDER`", "refs": ["REQ-1347002", "Task 5", "Task 11"], "claim": "The carry-over guard and the kind-literal places name only row_gone, so a joined pr row removed by a delivered pr_gone can be resurrected and its pr_gone announced a second time after a retry (a repeated or delayed wake, no data loss)."}
{"id": "G2", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "The `workers` marker is therefore set in `_seed` and for every old file when it loads in `state.py`", "refs": ["REQ-1347002", "Task 4"], "claim": "The text does not say whether the pr and inbox markers are set at the first seed when those sources read complete, so a PR opened in the first tick after the seed can be absorbed silently without a pr_new."}
{"prior": "F1", "status": "resolved"}
{"prior": "F2", "status": "resolved"}
{"prior": "F3", "status": "resolved"}
{"prior": "F4", "status": "resolved"}
{"prior": "F5", "status": "resolved"}
```
