---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: deep
slug: TASK-WF-issue821Stage2Bo-20261222-193357
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Implementation workflow: durable completion record for the issue watcher's dispatch store (issue 821, stage 2)

Source: ./source.md
Goal: When the saved `dispatch.json` is above 1,048,576 bytes and a complete discovery read is available, the watcher's final commit also shrinks the store by turning two kinds of finished entry into small rows of a new `completed` map (schema 4): the `attempts_exhausted` tombstone, and a `claimed` entry whose issue has left discovery and that is 30 days old. A row is never dropped: it refuses a second launch exactly as the full entry did, because the cycle turns the row back into its full entry the moment its issue is examined again, and the coordinator's listing, its result and stage file scan and the `status` counts read rows as the entries they stand for, so no claimed work becomes invisible. The day-cap count, re-arm, the unknown-outcome replay and the dry run behave as before, `reset` can still remove a tombstone, and the design record and a pull request body draft state plainly which rules are chosen defaults for the owner to review.

## Constraints

- Scope is the watcher store, its cycle and the coordinator reader: `src/superclaude/cli/issue_watch/record.py`, `cycle.py`, `audit.py`, `src/superclaude/cli/issue_pipeline/discover.py`, their tests, and the two design documents `docs/designs/issue-watcher.md` and `docs/designs/issue-watcher-setup.md`. Production code of `src/superclaude/cli/issue_watch/dispatch.py` and `cli.py` is not changed. Out of scope: the state-folder filesystem check, the runbook rewrite, per-issue audit lines, a throttle for the warning, a `status` key, an in-flight cap, and any rule that removes or compacts a `pending`, `launched`, `unknown` or `failed` entry, or an `abandoned` entry that has `pending_at`.
- Chosen defaults, owner-reviewable (the pull request body says so in these words): `docs/designs/issue-watcher.md:906` says the rule for when a claimed entry or tombstone is finished needs an owner decision, and this plan makes it conservatively so the pull request can be reviewed. First, the completion record lives inside `dispatch.json` as schema 4, not in a separate file. Second, a tombstone is finished at once (it carries no launch history). Third, a `claimed` entry is finished when its issue is absent from a complete discovery read and `now - updated_at` is at least `COMPACT_CLAIMED_AGE` (30 days). Fourth, a row is never dropped, so the file can still pass 1 MiB with rows alone; the `store_size_limit` warning then keeps reporting it. The age is a constant and a test names it. Compaction runs only while the saved file is above `STORE_SIZE_LIMIT`.
- Invariants every task keeps, each pinned by a test: an issue number is a key of at most one of `entries` and `completed`; `day_cap_count(doc, now)` is equal before and after every compaction; the new record functions are pure (no I/O, no clock, no mutation of their input, the same object back when nothing changes); a dry run never saves the store and never compacts, and a row turned back into an entry during a dry run stays in memory; a compact tombstone makes the cycle decide exactly as the full tombstone did; `reset N --forfeit-guarantee` removes a compact tombstone and refuses a compact claimed row, as it refuses a claimed entry today; no row is ever removed except by `reset` of a tombstone row or by a transition that writes the full entry back.
- Known lost evidence, to be documented and tested, not hidden: the entry turned back from a `claimed` row carries no launch folder, launch prompt, operation id or launch times; it keeps the approval event id, the claim time and the re-arm floor. Seen by the coordinator it is listed as a `report` row (word `level-unknown`), or as `governed` or `unadopted` when a kept prompt line exists for the issue.
- Tests seed their own stores in temporary folders. Nothing reads, trims or writes the live store under `~/.local/state/superclaude/issue-watch`. Test names carry the suffix `__w13s2`.
- Python runs through `uv run`. Nothing under `.claude/` is edited.
- Gates belong to the executor: `uv run pytest tests/issue_watch tests/issue_pipeline -v`, then `make lint` and `make test`, must pass before the work is called done, and a failure that remains must be shown to fail identically on a clean copy of `origin/integration` (M-1). One existing test, `tests/issue_pipeline/test_approval_record.py::test_the_watcher_record_module_is_not_edited` (lines 299-315), runs `git diff --stat HEAD` on `record.py` and so fails in any working tree where that file is edited and not yet saved in a commit. The acceptance runs of Tasks 1 to 11 therefore name that test in a `--deselect`, and the final gate runs it in a scratch copy that holds the change in a commit, with both results recorded by the executor.

## Phase 1: The completion record in the store

## Task 1: Add the `completed` map, schema 4 and its migration

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/record.py` add the frozen dataclass `Completed` with the fields `kind: str`, `since: datetime`, `floor: datetime` and `approval_event_id: int | None = None`, and the constant `COMPLETED_KINDS = frozenset({"claimed", "exhausted"})`. Add `completed: Mapping[int, Completed] = field(default_factory=dict)` as the last field of `StoreDoc` (`record.py:101-113`), so the two direct keyword constructions in `tests/issue_pipeline/test_discover.py:60` and `tests/issue_watch/test_slo_helper.py:118` keep working without an edit. Set `SCHEMA_VERSION = 4` (`record.py:33`) and add `"completed"` to `_STORE_KEYS` (`record.py:134-146`). In `validate` (`record.py:245-282`) convert `raw["completed"]`: a dict whose keys pass `_issue_key` and whose values are objects with exactly the keys `kind`, `since`, `floor` and `approval_event_id`, with `kind` in `COMPLETED_KINDS`, both times read through `_time`, and `approval_event_id` null or read as an entry's `approval_event_id` is read; any other shape, and any issue that is a key of both `entries` and `completed`, raises `StoreError("store_invalid")`. Write the map in `_to_raw` (`record.py:373-388`) as `{"<issue>": {"kind": ..., "since": <UTC>, "floor": <UTC>, "approval_event_id": <int or null>}}`. Pass `completed={}` in `init_state` (`record.py:1093-1103`). Add `_migrate_3_to_4(doc)`, which returns `{**doc, "schema_version": 4, "completed": {}}`, and register it as `MIGRATIONS[3]` (`record.py:320-323`). See `./source.md`, the issue summary sections "What the issue asks for" and "Relevant files and systems".

In `tests/issue_watch/test_record.py` update every pin of the old version, one by one, and keep every parametrized case: `TOP_KEYS` (`:45-55`) gains `"completed"` and so `test_schema_key_lists_match_the_module` (`:205`) holds; `store_raw` (`:133`, its `"schema_version": 3` at `:136`) becomes version 4 with `"completed": {}`; `:185` expects 4; the `4` case of `test_ac22_bad_schema_version_is_store_invalid__nfr011` (`:424`) becomes 5, because 4 is now valid; `V0_STEPS` (`:459`) gains `3: record.MIGRATIONS[3]`, and its checks at `:467`, `:566` expect 4; `test_migrations_ship_the_v1_step_and_default_has_no_step_for_v0` (`:482`) expects the steps `{1, 2, 3}`; the "higher than current" case `{"schema_version": 4}` of `test_ac22_migrate_refuses_unusable_input__nfr011` (`:516`) becomes 5; `test_ac17_init_state_writes_an_empty_store_stamped_with_now__fr026` (`:1823-1832`) expects version 4 and `"completed": {}`; `:2464`, `:2469` and `:2499` expect 4; `test_a_version_4_store_is_still_refused` (`:2475`) uses 5. In `tests/issue_watch/test_cycle.py` the helper `_v0_store` (`:5965-5986`) gains `3: record.MIGRATIONS[3]` in its migrations dict, `test_a_real_cycle_saves_a_migrated_store_at_the_current_version__df17_c9` (`:6000`) expects `record.SCHEMA_VERSION == 4`, and `test_a_real_cycle_saves_a_schema_2_store_migrated_to_3` (`:6044-6057`) is renamed `..._migrated_to_4`, expects version 4 and `written["completed"] == {}`. Any other test of the six test files named below that the bump turns red is fixed the same way, by changing the version or the key list and nothing else. Add `test_migration_3_to_4_adds_an_empty_completed_map__w13s2`, `test_a_store_with_completed_rows_round_trips__w13s2`, `test_validate_rejects_a_malformed_completed_row__w13s2` (parametrized: unknown kind, extra key, missing key, a time that is not `YYYY-MM-DDTHH:MM:SSZ`, a key that is not a decimal issue number, a boolean `approval_event_id`) and `test_validate_rejects_an_issue_in_both_maps__w13s2`, reusing `entry_raw` (`:88`), `store_raw` (`:133`) and `doc_of` (`:1017`).

Acceptance criteria:
- A schema 3 file loads through `FileStore.load` as a `StoreDoc` whose `completed` is empty with `store.migrated` true, and a schema 4 file holding rows of both kinds loads and saves back byte-identical.
- `validate` raises `store_invalid` for each malformed row and for an issue present in both `entries` and `completed`; a store with an empty `completed` and every earlier test input still validates.
- `init_state` writes `"schema_version": 4` and `"completed": {}`; `record.SCHEMA_VERSION` is 4; every parametrized case of the pins above still exists.
- The dependents of `StoreDoc` still work: `uv run pytest tests/issue_watch/test_record.py tests/issue_watch/test_cycle.py tests/issue_watch/test_cli.py tests/issue_watch/test_first_run.py tests/issue_watch/test_slo_helper.py tests/issue_watch/test_dispatch.py tests/issue_pipeline -q --deselect tests/issue_pipeline/test_approval_record.py::test_the_watcher_record_module_is_not_edited` passes, which covers `validate`, `init_state`, `src/superclaude/cli/issue_pipeline/discover.py`, `src/superclaude/cli/issue_watch/dispatch.py` and `src/superclaude/cli/issue_watch/cli.py` as importers of `record`.

## Task 2: Keep each issue in one place, turn a row back into its entry, and let `reset` remove a compact tombstone

Depends on: Task 1

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/record.py` change `_with_entry` (`record.py:569-572`, called by `fail`, `mark_pending`, `_pending_to`, `mark_claimed`, `mark_retry_closed` and `mark_retry_outcome`) so it also removes `doc.completed[entry.issue]`: every transition that writes an entry leaves the issue in one map only. Change `_state_of` (`record.py:564-566`) so it returns the word `completed` for an issue that is a key of `doc.completed` and not of `doc.entries` (R2-1): every verb that checks `_state_of` then refuses a row-only issue through `_refuse`, and no verb builds a new entry over a row. Add `rehydrate(doc, n) -> StoreDoc`: when `n` is a key of `doc.completed` and not of `doc.entries`, it returns a document without that row and with an `Entry` built from it; otherwise it returns `doc` itself. A row of kind `claimed` becomes `state="claimed"`, `attempts=0`, `launches=0`, `approval_event_id=row.approval_event_id`, `pending_at=row.floor`, `created_at=updated_at=row.since`, `last_reason="claimed"`, and every other field None. This keeps the re-arm floor the cycle computes at `cycle.py:1566` (`max(t for t in (e.pending_at or e.updated_at, e.retry_at) if t)`) equal to the floor the full entry had. A row of kind `exhausted` becomes `state="abandoned"`, `attempts=MAX_ATTEMPTS`, `launches=0`, `last_reason="attempts_exhausted"`, `created_at=updated_at=row.since`, and every other field None, which is the tombstone `fail` writes (`record.py:626-635`). Add `expand_completed(doc) -> StoreDoc`, the read-only form for readers: it returns a document in which every row has been turned into its entry exactly as `rehydrate` does and `completed` is empty, and the same object when there is no row; no reader saves the result. Change `reset_entry` (`record.py:977-991`): with no entry for `n` and a row of kind `exhausted`, it removes the row and returns the document with `consumed_log` pruned; a row of kind `claimed`, or no entry and no row, still raises `TransitionError` through `_refuse`, so `_reset_locked` (`src/superclaude/cli/issue_watch/cli.py:409-427`) maps it to `reset_refused` as today. Add the transition rows to `./docs/designs/issue-watcher.md` in the documentation task, not here.

In `tests/issue_watch/test_record.py` add `test_a_transition_that_writes_an_entry_drops_the_issue_row__w13s2` (a hand-built document that holds a row for an issue and, as a test-only case that `validate` would refuse, also an entry in the state each verb needs: `mark_claimed` from `launched`, `mark_retry_closed` from `unknown`, `fail` and `mark_pending` from a failed entry; after each verb the issue has an entry and no row and the input document is unchanged), `test_every_writing_verb_refuses_a_row_only_issue__w13s2` (R2-1: on a document that holds a row and no entry, `fail`, `mark_pending`, `mark_claimed`, `mark_retry_closed`, `mark_retry_outcome`, `rearm`, `mark_launched`, `mark_unknown` and `mark_spawn_error` each raise `TransitionError` and the document is unchanged), `test_rehydrate_builds_the_full_entry_of_each_kind__w13s2` (the built entry validates and round-trips, and for kind `exhausted` equals the entry `fail` produces after three failures apart from its times), `test_rehydrate_returns_the_same_document_when_there_is_nothing_to_do__w13s2`, `test_rehydrate_keeps_the_rearm_floor__w13s2`, `test_expand_completed_turns_every_row_into_its_entry_and_changes_nothing_else__w13s2` and `test_reset_entry_removes_a_compact_tombstone_and_refuses_a_compact_claimed_row__w13s2`; the table tests `test_every_allowed_pair_runs_without_transition_error__nfr005` (`:1401`) and `test_every_transition_returns_a_new_document_and_leaves_its_input__nfr005` (`:1493`) must keep passing unchanged.

Acceptance criteria:
- After `mark_claimed`, `fail`, `mark_pending` or `mark_retry_closed` on a hand-built document that holds a row and the entry that verb accepts, the issue has an entry and no row; no input document is changed. On a document that has a row and no entry, every writing verb (`fail`, `mark_pending`, `mark_claimed`, `mark_retry_closed`, `mark_retry_outcome`, `rearm`, `mark_launched`, `mark_unknown`, `mark_spawn_error`) raises `TransitionError` and leaves the document unchanged (R2-1).
- `rehydrate` of a `claimed` row gives an entry whose cycle re-arm floor equals the original's and whose `approval_event_id` is the row's, and of an `exhausted` row gives the tombstone; a second `rehydrate` of the result returns the same object; `expand_completed` of a document with two rows gives a document with both entries, no row, and every other field equal.
- `reset_entry` of an issue with an `exhausted` row returns a document without the row and with an equal `day_cap_count`; with a `claimed` row it raises `TransitionError`.
- Start state: none, reads no runtime id at start: src/superclaude/cli/issue_watch/cli.py:409-427
- `uv run pytest tests/issue_watch/test_record.py -q` passes.

## Phase 2: Compaction as a pure function

## Task 3: Add `compact_eligible` and `compact_store`

Depends on: Task 1, Task 2

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/record.py`, after `trim_store` (`record.py:948-974`), add the constant `COMPACT_CLAIMED_AGE = timedelta(days=30)`, the function `compact_eligible(entry, discovered, now) -> str | None` and the function `compact_store(doc, discovered, now, limit=STORE_SIZE_LIMIT) -> tuple[StoreDoc, tuple[int, ...], int]`, which returns the document, the compacted issue numbers ascending and the byte length of the returned document. There is no retention constant and no function that removes a row: a row is never dropped. `compact_eligible` returns None unless `discovered` is not None and the issue is not in it (a successful read with zero results is complete, as in `trim_eligible`, `record.py:923-945`); then it returns `"exhausted"` for a tombstone (state `abandoned`, `last_reason` `attempts_exhausted`, `launches` 0, and `consumed_at`, `pending_at` and `operation_id` None), `"claimed"` for a `claimed` entry whose `now - updated_at` is at least `COMPACT_CLAIMED_AGE`, and None for every other entry. `compact_store` returns `(doc, (), size)` with the same object when `len(serialize_store(doc))` is at most `limit` or `discovered` is None. Otherwise it replaces each eligible entry (ascending issue order) by `Completed(kind, since=entry.updated_at, floor=max(t for t in (entry.pending_at or entry.updated_at, entry.retry_at) if t), approval_event_id=entry.approval_event_id)`, and when `entry.consumed_at` is not None and inside the day-cap window (`_in_window`, `record.py:906`) it appends that time to `consumed_log` first, so `day_cap_count` (`record.py:916-920`) is unchanged. The function reads no clock and does no I/O. See `./source.md`, the issue summary "What the issue asks for".

In `tests/issue_watch/test_record.py` add, reusing `W13_T0` (`:3061`) and `W13_LATER` (`:3064`) of pull request 1611 and a new builder `compactable_store(extra_bytes)` that holds one compactable tombstone, aged claimed entries and the protected kinds (the existing `sized_store`, `:3067`, holds nothing compactable, so it is not used for the threshold test): `test_compact_eligible_by_state_and_fields__w13s2` (every state; the tombstone; every `abandoned` entry that has `pending_at`; `spawn_error`; a `claimed` entry at 29 days 23 hours 59 minutes 59 seconds and at exactly 30 days; each protecting field; a discovered issue; `discovered` None; an empty frozenset counts as complete), `test_compact_store_threshold_is_strict__w13s2` (built with `compactable_store` at 1,048,575, 1,048,576 and 1,048,577 bytes: at the first two the same object comes back, at the third the result is smaller), `test_compact_store_keeps_every_protected_entry__w13s2` (a mixed store with about 1,500 aged `claimed`, 300 tombstones and 50 of each protected kind), `test_compact_store_keeps_the_day_cap_count__w13s2` (a `claimed` entry whose `consumed_at` is inside the window at the 24 hour boundary, one second before, with repeated `consumed_log` times), `test_compact_store_never_drops_a_row_and_never_loses_an_issue__w13s2` (a store that already holds rows and stays above the limit: every row and every issue of the input is still present in the result), `test_compact_store_is_pure_idempotent_and_deterministic__w13s2` and `test_a_compacted_store_validates_loads_and_is_smaller__w13s2`, which also asserts that the bytes a row adds to the saved file are less than a third of the bytes its full entry added (the documentation task states that ratio and quotes no byte count).

Acceptance criteria:
- A store above the limit with finished entries absent from a complete read comes back smaller, and the saved result passes `validate` and `FileStore.load`.
- No entry of state `pending`, `launched`, `unknown` or `failed`, and no `abandoned` entry with `pending_at`, is compacted, whatever its age; a `claimed` entry younger than 30 days or present in `discovered` stays.
- `day_cap_count(result, now)` equals `day_cap_count(doc, now)` at `now`, one second before the window edge, and one second after.
- Running `compact_store` twice gives the same result as once, the input document is not changed, and no row of the input is missing from the result.
- At 1,048,577 bytes the threshold test sees a smaller result and at 1,048,576 the same object, so a `>` written as `>=` makes it fail.
- The size test asserts that a row adds less than a third of the bytes its full entry added.
- `uv run pytest tests/issue_watch/test_record.py -q` passes.

## Phase 3: Audit registry

## Task 4: Give the `store_size_limit` warning one more integer key

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/audit.py` add the optional integer key `compacted_entries` to the `store_size_limit` warning, beside `store_bytes` and `trimmed_entries` added by pull request 1611: the warning key list (`audit.py:407-408`), the type table (`audit.py:440-441`, `(int, False)`), the rule table (`audit.py:521-522`, `lambda v: v >= 0`) and the parameters of `warning_line` (`audit.py:663-664`) with their pass-through into the optional fields (`audit.py:683-684`). No new reason is added: `REASON_TABLE` keeps its 80 names, and `store_size_limit` (`audit.py:127`) stays `("warning", 0)`. In `tests/issue_watch/test_audit.py` extend the pull request 1611 test `test_store_trim_warnings_are_closed_reasons_with_int_fields__w13` or add `test_store_size_limit_accepts_the_compaction_count__w13s2`: valid values, a negative value, a string, `True` and `None` for the new key, and a line that omits it.

Acceptance criteria:
- `warning_line(..., reason="store_size_limit", store_bytes=5, trimmed_entries=0, compacted_entries=2)` passes the audit checks, and the same call with a negative, string or boolean count is rejected.
- The count of reason names and the exit code of `store_size_limit` are unchanged; `uv run pytest tests/issue_watch/test_audit.py tests/issue_watch/test_audit_reader.py -q` passes.

## Phase 4: The cycle

## Task 5: Turn a row back into its entry before an issue is examined

Depends on: Task 2

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/cycle.py`, `_candidates` (`cycle.py:1341-1365`) builds `_Cand(n, by_number[n], self.doc.entries.get(n))` at `cycle.py:1348`. Immediately before that line add: when `n` is a key of `self.doc.completed`, call `self._set(record.rehydrate(self.doc, n))`, so the examined issue has its full entry and every existing branch of `_examine` (`cycle.py:1605-1692`: the `claimed` branch with `_rearm`, the tombstone branch with `_reclaim`) runs unchanged. `_set` (`cycle.py:1041-1043`) only marks the document dirty, so a dry run keeps the turned-back entry in memory and writes nothing, and a real cycle saves it. An issue that is discovered but not examined (past `MAX_CANDIDATES`) keeps its row. No other cycle code changes in this task; the replay pass (`cycle.py:1999-2007`) reads `unknown` entries only. Compaction is wired into the commit point only in Task 6, after this code exists.

In `tests/issue_watch/test_cycle.py` add `test_an_examined_issue_with_a_row_gets_its_entry_back__w13s2` (both kinds; the rows are made with `record.compact_store(doc, frozenset(), CYCLE_NOW, 0)` on a store whose claimed entry is 40 days old, and the test asserts before the cycle that the store holds `completed[n]` and no entry n; the saved store after the cycle holds the entry and no row), `test_an_unexamined_discovered_row_stays__w13s2` (more than `MAX_CANDIDATES` discovered issues, one with a row past the cut), `test_a_dry_run_turns_the_row_back_in_memory_and_writes_nothing__w13s2` (store bytes unchanged) and `test_the_unknown_replay_still_runs_with_rows_present__w13s2` (reuse the `gate_open` fixture, `:8418`, and `_seed_unknown`, `:8431`).

Acceptance criteria:
- After one real cycle in which issue N is examined, the saved store has an entry for N and no row for N; in a dry run the file is byte-identical.
- An issue with a row that is not among the examined candidates keeps its row.
- `git diff` shows no change in `_launch` (`cycle.py:1864-1894`) or in the replay pass.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cycle.py:1864-1894
- `uv run pytest tests/issue_watch/test_cycle.py -q` passes.

## Task 6: Call `compact_store` at the commit point and report its count

Depends on: Task 3, Task 4, Task 5

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/cycle.py`, `_commit_store` (`cycle.py:2150-2179`) keeps its steps and calls `compact_store` once more. After `doc, removed, size = record.trim_store(doc, keep, now)` (`cycle.py:2172`) add `doc, compacted, size = record.compact_store(doc, keep, now)` with the same `keep` frozenset of discovered issue numbers (None when discovery failed, so nothing is compacted then). The warning after the save fires when anything was removed or compacted or the final size is above `record.STORE_SIZE_LIMIT`, and carries `store_bytes=size` (the saved size), `trimmed_entries=len(removed)` and `compacted_entries=len(compacted)`. The save stays before the warning, so a failed save writes no warning, and a dry run (`_commit_shadow`, `cycle.py:2181`) still never trims or compacts.

In `tests/issue_watch/test_cycle.py` first rewrite one pull request 1611 test: `test_a_protected_only_store_over_the_limit_warns_and_exits_as_before__w13` (`:10656-10669`) seeds a tombstone with `exhausted=(600,)` and the file one byte over the limit, and the new compaction turns that tombstone into a row, so the file drops under the limit and its assertions `saved > record.STORE_SIZE_LIMIT` (`:10667`) and `entries == before` (`:10669`) fail. Change its seed to `_w13_seed(tmp_state, claimed=(500,), in_backoff=(600,), over=1)` (a claimed entry written two days ago and a failed entry in backoff: both are protected, nothing can go) and keep the rest of the test as it is; every other pull request 1611 test stays unchanged. Then add, reusing `_run` (`:1883`), `_lines_of` (`:3097`), `_warnings_of` (`:9586`), `_w13_seed` and `_w13_file` (`:10559`, `:10597`; extend `_w13_seed` with a `claimed_age_days` parameter, default 2, where needed): `test_a_cycle_over_the_limit_compacts_and_reports_the_count__w13s2`, `test_a_tombstone_only_store_over_the_limit_is_compacted_to_a_row__w13s2` (the case moved out of the rewritten test: file one byte over the limit, tombstone 600 absent from discovery; after one cycle the file is under the limit, `completed` holds 600 and `compacted_entries` is 1), `test_a_seeded_store_over_one_mib_is_trimmed_without_losing_a_blocker__w13s2` (about 1,500 claimed entries last updated 40 days before the cycle, 300 tombstones and protected entries of every kind, over 1 MiB, every issue absent from discovery: after one cycle the file is at most 1,048,576 bytes and every issue that had a tombstone or a claimed entry has the entry or a row), `test_a_protected_only_store_over_the_limit_reports_zero_counts__w13s2`, `test_a_cycle_with_failed_discovery_compacts_nothing__w13s2`, `test_a_dry_run_over_the_limit_compacts_and_writes_nothing__w13s2` and `test_a_failed_save_logs_no_compaction_warning__w13s2` (use `FailingStore(tmp_state, fail_saves=(1,))` as `test_a_failed_save_before_the_replace_keeps_the_old_file_and_logs_no_warning__w13` does at `:10681`, and assert on `res.lines`, because `audit.jsonl` is empty on that path).

Acceptance criteria:
- A cycle that saves a store above the limit with aged claimed entries and tombstones absent from discovery writes a smaller file and exactly one `store_size_limit` line that holds the three integer keys and is followed by the cycle line.
- The seeded mixed store of about 1,500 claimed entries aged 40 days ends at most 1,048,576 bytes with every blocking issue still represented, and `day_cap_count` equal before and after the cycle.
- With discovery failed, in a dry run, and when the save fails, nothing is compacted, no store is written and no warning is logged; the failed-save check names `res.lines`.
- Exactly one pull request 1611 test is changed (the protected-only one above), and every other test of its `__w13` family passes unchanged.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cycle.py:1864-1894
- `uv run pytest tests/issue_watch/test_cycle.py -q` passes.

## Task 7: Count rows in `status`

Depends on: Task 2

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/cycle.py`, `status_report` (`cycle.py:2512`) reads the store with `doc = _read_store_doc(store)` (`cycle.py:2544`). Change that line to `doc = record.expand_completed(_read_store_doc(store))`, so the `counts` object (`cycle.py:2547-2549`) counts a claimed row as `claimed` and a tombstone row as `abandoned`, and the stale and retry lists, which look at `unknown` entries and `abandoned` entries with `pending_orphan` only, are unchanged. `slo_report` (`cycle.py:2848`, `stale_count` at `cycle.py:2818`) is not changed: a row is never stale. No `status` key is added.

In `tests/issue_watch/test_cycle.py` add `test_status_counts_rows_as_the_entries_they_stand_for__w13s2` (a store compacted with `record.compact_store(doc, frozenset(), CYCLE_NOW, 0)`: `counts` equals the counts of the same store before compaction, and nothing else in the report differs) and `test_slo_stale_count_ignores_rows__w13s2`.

Acceptance criteria:
- `status` of a store before and after compaction prints equal `counts`, and equal reports otherwise.
- `uv run pytest tests/issue_watch/test_cycle.py -q` passes.
- Start state: none, reads no runtime id at start: src/superclaude/cli/issue_watch/cycle.py:2544

## Phase 5: The coordinator reader

## Task 8: Let the coordinator listing and file scan see compact rows

Depends on: Task 2

Covers: REQ-821001

In `src/superclaude/cli/issue_pipeline/discover.py`, `build` (`discover.py:370-422`) reads `dispatch.json` once at `discover.py:396`. Right after that read (inside the `try` that maps `StoreError` to a refusal, after it) add `doc = record.expand_completed(doc)`, so `claims` (`discover.py:201-228`), the `claimed` set that feeds `scan_files` (`discover.py:402-403`) and `counts["claimed"]` all see a compacted claim as the entry it stands for. The store is still never saved. A claimed entry turned back this way has no launch folder, so `_resolve` (`discover.py:121-147`) answers from a kept prompt line when there is one and otherwise the claim becomes a `report` row with the word `level-unknown`; it is never missing from the list and its `result.md` and `stage.md` are still found.

In `tests/issue_pipeline/test_discover.py`, reusing `entry` (`:33`), `doc_of` (`:59`), `store` (`:693`), `put` (`:698`), `listing` (`:706`) and `World` (`:77`, with `keep`, `:101`), and building the compacted store with `record.compact_store(doc_of(...), frozenset(), NOW, 0)` on entries whose `updated_at` is 40 days before `NOW`, add `test_a_compacted_claimed_entry_stays_in_the_listing_and_its_files_are_found__w13s2` (two claimed entries 9 and 12, 9 compacted and 12 young; a `result.md` put for each; `counts["claimed"]` is 2 and the `files` rows of 9 are the rows of the same store before compaction), `test_a_turned_back_claim_without_a_kept_line_is_a_report_row__w13s2` (the `report` list holds issue 9 with word `discover.LEVEL_UNKNOWN`), `test_a_turned_back_claim_with_a_kept_line_is_listed_by_it__w13s2` (with `world.keep(n9=...)` for a level above `none` the claim is a `governed` row with `level_source` `kept-line`; for level `none` and stage `plan` it is an `unadopted` row whose `approval_event_id` is the row's and whose `ready` is False) and `test_build_never_saves_the_store_it_expands__w13s2` (bytes and mtime of `dispatch.json` equal before and after). The first test also asserts that an unrelated claimed entry's rows and files are byte-equal before and after the compaction of its neighbour.

Acceptance criteria:
- The coordinator listing holds the same claimed issues, the same `files` rows and the same `counts["claimed"]` before and after a compaction; a compacted claim differs only in its classification evidence as the Constraints state.
- Without a kept prompt line the compacted claim is a `report` row, and with one it is `governed` or `unadopted` as the kept line says, never missing.
- Start state: none, reads no runtime id at start: src/superclaude/cli/issue_pipeline/discover.py:395-401
- `uv run pytest tests/issue_pipeline/test_discover.py -q` passes.

## Phase 6: Behaviour that must not change

## Task 9: Prove that a compact row refuses and re-arms like the full entry

Depends on: Task 5, Task 6

Covers: REQ-821001

In `tests/issue_watch/test_cycle.py`, with paired stores and a fixed clock (the shape of `_w13_failed_for_9` and `_w13_paired`, `:10715` and `:10744`; one store keeps the full entry, the other holds the row made by `record.compact_store(doc, frozenset(), CYCLE_NOW, 0)`), add a helper `_aged_claimed_run(tmp_state, days=40)` modeled on `_claimed_run` (`:6336-6343`) whose claim is made `days` days before `CYCLE_NOW` (`_seed(tmp_state, 9, "launched", CYCLE_NOW - timedelta(days=days))`, then `record.mark_claimed` one minute later, then the seen status as in `_claimed_run`) and tests that assert, before the cycle, that the compacted store has `completed[9]` and no entry 9 and that the full store has the entry. Add `test_a_compacted_tombstone_refuses_like_the_full_one__w13s2` (same decision lines and reasons, no launcher call, and the tombstone entry is back with the same `state`, `attempts` and `last_reason`), `test_a_compacted_claimed_entry_is_not_launched_again__w13s2` (an issue approved and fully eligible: both stores answer `already_dispatched` and make no launcher call), `test_the_rearm_after_a_compaction_launches_once_with_the_same_floor__w13s2` (reuse `_world`, `_status` and `_claimed_run`, `:6320-6345`: an Implement move re-arms, launches once, `rearmed` and `day_cap_count` equal in both stores) and `test_a_reset_tombstone_row_lets_the_issue_launch_again__w13s2` (after `record.reset_entry` removed the row, a cycle treats the issue as new).

Acceptance criteria:
- For each paired test the decision lines, the launcher calls, `rearmed` and `day_cap_count` of the compacted store equal those of the full store, and the compacted claimed store really holds a row before the cycle.
- A second launch of an issue that had a claimed entry or a tombstone is refused when its entry was compacted, and is allowed only after `reset` removed the tombstone row.
- With the `_candidates` change of Task 5 removed in a scratch copy, the two claimed tests and the tombstone test fail.
- `uv run pytest tests/issue_watch/test_cycle.py -q` passes.

## Task 10: Cover `reset` of a compact tombstone through the command

Depends on: Task 2

Covers: REQ-821001

In `tests/issue_watch/test_cli.py`, reusing `reset_env`, `config_file`, `reset`, `seed_reset_store` (`:2568`), `one_line` (`:2525`), `ISSUE_FLAGS` (`:2444`) and the shape of `test_reset_removes_the_entry_and_keeps_the_day_cap_count__df03` (`:2818`), add `test_reset_removes_a_compact_tombstone__w13s2` (seed the store, then save it again with `completed={9: Completed("exhausted", ...)}` and no entry 9: exit 0, output `issue 9 may now be launched a second time`, the row gone, entry 10 equal, `day_cap_count` equal, one `operator_reset` decision line) and `test_reset_refuses_a_compact_claimed_row__w13s2` (exit 2, the same refusal text as `:2793-2796`, the store bytes and mtime unchanged, one `reset_refused` warning line).

Acceptance criteria:
- `reset 9 --forfeit-guarantee` on a store with an `exhausted` row for issue 9 exits 0, removes the row and writes one `operator_reset` line; on a `claimed` row it exits 2 and changes nothing.
- `uv run pytest tests/issue_watch/test_cli.py -q` passes.

## Phase 7: Design record and delivery text

## Task 11: Update the two design documents

Depends on: Task 3, Task 4, Task 6, Task 7, Task 8, Task 10

Covers: REQ-821001

In `docs/designs/issue-watcher.md`: change the heading and the block of section 7.2 (`:417-429`) to schema 4 with the key `"completed": { "<issue>": { "kind": "claimed" | "exhausted", "since": "<UTC>", "floor": "<UTC>", "approval_event_id": <int or null> } }`, and extend the validation paragraph (`:455`) and the migration paragraph (`:457`) with the new step 3 to 4, the rule that an issue is in at most one map, and that a store above version 4 is refused so a schema 3 binary stops on a migrated store (downgrade needs the file saved before the upgrade). In the transitions table of section 7.4 add rows after T-16 (`:509`): T-17 (a `claimed` entry or tombstone to a row at the commit point, above 1,048,576 bytes, with a complete read lacking the issue and, for `claimed`, an age of at least 30 days; function `record.compact_store`) and T-18 (a row back to its entry when the issue is examined, or read as that entry by `discover` and `status`; functions `record.rehydrate` and `record.expand_completed`); extend the T-13 row (`:506`) with the removal of a compact tombstone by `reset`. Update the lines that say a claimed entry is terminal or that only `reset` removes an `abandoned` entry: the section 7.3 diagram and its "claimed: terminal" line (`:469-488`, `:487`) get the row and the return, and the reset text at `:125` and `:486` names the compact tombstone. Replace the FU-11 row text (`:906`) with: built by issue 821 in two parts, launch-free `failed` entries trimmed (pull request 1611) and finished tombstones and aged claimed entries compacted into rows that are never dropped; unbounded: `launched`, `unknown`, `pending`, `abandoned` with `pending_at`, `failed` in backoff, any claimed entry younger than 30 days or still discovered, and the rows themselves; the 30 day rule and the place of the record are chosen defaults the owner may change. In `docs/designs/issue-watcher-setup.md` extend the `store_size_limit` reason row (`:623`) with the key `compacted_entries` and say where the line is read (`audit.jsonl`; `status` does not show it), update the growth estimate row FU-11 (`:1054`) to say a compact row is less than a third of a full entry's size (the Task 3 size test asserts it; no byte count is quoted), and add one short sentence near the reset text that `reset` also clears a compact tombstone. No other line of either document changes.

Acceptance criteria:
- `docs/designs/issue-watcher.md` section 7.2 shows schema 4 and the `completed` map, section 7.4 holds T-17 and T-18 with the columns of the neighbouring rows, the diagram and reset lines no longer contradict them, and FU-11 names what stays unbounded and the owner-reviewable defaults.
- `docs/designs/issue-watcher-setup.md` lists the three keys of `store_size_limit`, the new growth estimate (the one-third ratio), and the reset sentence; the count sentence at `:576` (80 names, table lists 79) is unchanged.
- `make lint` passes and `uv run pytest tests/issue_watch tests/issue_pipeline -q --deselect tests/issue_pipeline/test_approval_record.py::test_the_watcher_record_module_is_not_edited` passes.

## Task 12: Write the pull request body draft

Depends on: Task 8, Task 9, Task 10, Task 11

Covers: REQ-821002, REQ-821003

Write `./artifacts/pr-body.md`, the body the pull request will carry. It names the issue on exactly one line as `Refs IronbellyOrg/IronClaude#821`, and the file contains none of the words close, closes, closed, fix, fixes, fixed, resolve, resolves or resolved. It says in plain words what the change does: above 1 MiB the watcher turns finished tombstones and aged claimed entries into small rows, never drops a row, turns a row back into its entry when its issue is examined again, and shows a row to the coordinator and to `status` as the entry it stands for. It lists the owner-visible decisions and limits: four chosen defaults are open to the owner's review (the completion record lives inside `dispatch.json` as schema 4; a tombstone is finished at once; a claimed entry is finished after 30 days and absence from discovery; rows are never dropped, so the file can still pass 1 MiB with rows alone and the warning keeps saying so); the entry turned back from a claimed row carries no launch folder or prompt, so the coordinator lists it as a `report` row unless a kept prompt line exists; a schema 4 file is refused by a schema 3 binary; the audit line carries counts, not issue numbers; no in-flight cap exists in the code today, and a future cap must say whether a compact row counts. It says that the issue body also holds two sibling items that this change does not deliver, the check that refuses a state folder that is not on a local disk and the owner runbook update after the live test, and that they stay with their own work. It names, without filing, the follow-ups that are still open: per-issue audit lines if the owner wants them and a different finished-evidence rule if the owner chooses one. It states no test result: the delivering session adds the gate results after the final gates ran. See `./source.md`, the issue summary "What the issue asks for".

Acceptance criteria:
- `./artifacts/pr-body.md` holds the `Refs` line, the plain-words description, the four defaults, the limits and the two undelivered sibling items.
- The file states that the per-issue audit lines and a different finished-evidence rule are named and not filed, and that no in-flight cap exists in the code today.
- `./artifacts/pr-body.md` names issue 821 on exactly one line, the `Refs IronbellyOrg/IronClaude#821` line, so `grep -c 821 ./artifacts/pr-body.md` prints 1.
- `./artifacts/pr-body.md` contains none of the nine words close, closes, closed, fix, fixes, fixed, resolve, resolves, resolved as whole words in any letter case, so `grep -ciw -e close -e closes -e closed -e fix -e fixes -e fixed -e resolve -e resolves -e resolved ./artifacts/pr-body.md` prints 0.
