---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261222-090414
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Implementation workflow: size bound for the issue watcher's dispatch store (issue 821, W13)

Source: ./source.md
Goal: When the saved `dispatch.json` is above 1,048,576 bytes, the watcher's final commit removes only launch-free `failed` entries that are past their backoff and absent from a complete discovery read, keeps every other entry, and writes one `store_size_limit` audit warning in a cycle that saves, whenever it removed something or the file is still above the limit; the design record and a pull request body draft state plainly that launched and claimed entries stay unbounded.

## Constraints

- Scope is the watcher only: `src/superclaude/cli/issue_watch/record.py`, `cycle.py`, `audit.py`, their tests, `tests/issue_pipeline/test_discover.py` and two design documents. No schema change, no new entry field, no compaction, no `status` key, no stored throttle, no per-issue audit line, no in-flight cap, no state-folder filesystem check and no runbook rewrite.
- The removable class is exactly: state `failed`, `launches` 0, `consumed_at`, `pending_at` and `operation_id` null, `record.backoff_elapsed` true, a complete discovery read, and the issue absent from it. The `attempts_exhausted` tombstone and every other `abandoned` entry, and every `pending`, `launched`, `unknown` and `claimed` entry, stay. The state is checked before `backoff_elapsed`, which raises for any other state.
- Tests seed their own stores in temporary folders. Nothing reads, trims or writes the live store under `~/.local/state/superclaude/issue-watch`.
- Python runs through `uv run`. Nothing under `.claude/` is edited.
- Requirement numbers 001 to 021 in the tables of `./source.md` are the merged requirements of the brainstorm; test names carry the suffix `__w13`.
- Gates: `uv run pytest tests/issue_watch tests/issue_pipeline -v`, then `make lint` and `make test`, must pass before the work is called done; a failure that remains must be shown to fail identically on a clean copy of `origin/integration` (`./source.md` section 7.3) (M-1).

## Phase 1: Store model in record.py

## Task 1: Add `STORE_SIZE_LIMIT` and `serialize_store`, and make `FileStore.save` use it

In `src/superclaude/cli/issue_watch/record.py` add the module constant `STORE_SIZE_LIMIT = 1_048_576` and the function `serialize_store(doc: StoreDoc) -> bytes`, which returns exactly the bytes `FileStore.save` writes today: `json.dumps(_to_raw(doc), sort_keys=True, indent=2, ensure_ascii=True)` encoded, plus a final newline (`record.py:452-454`). Change `FileStore.save` (`record.py:448-456`) to call it. Keep the write order `write_prepared_bytes`, then `os.chmod(path, 0o600)`, then `_fsync_dir`. See `./source.md` section 3.2. In `tests/issue_watch/test_record.py` add `test_serialize_store_is_the_exact_saved_bytes__w13` and `test_store_size_limit_is_one_mib__w13`, reusing `entry_raw` (line 88), `store_raw` (line 133), `doc_of` (line 1017) and the `tmp_state` fixture (`tests/issue_watch/conftest.py:250`).

Acceptance criteria:
- After `FileStore.save(doc)` the bytes of `dispatch.json` equal `serialize_store(doc)`, checked for the `store_raw()` document and for a document whose entry holds a non-ASCII `launch_login`, so the escaping is covered.
- `STORE_SIZE_LIMIT` equals 1,048,576 and is pinned by a test.
- `FileStore.save` keeps its signature and its write order; the `Store` Protocol (`record.py:396-409`) is unchanged.
- The existing dependents of `FileStore.save` still pass without edits: `init_state` (`record.py:1019`), the `reset` helper `_save` (`src/superclaude/cli/issue_watch/cli.py:401`), the write-ahead `_save` (`cycle.py:1045`) and `_commit_store` (`cycle.py:2150`); `uv run pytest tests/issue_watch/test_record.py tests/issue_watch/test_cli.py tests/issue_watch/test_first_run.py -q` passes.

## Task 2: Add `trim_eligible` and `trim_store` with their store-level tests

Depends on: Task 1

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/record.py` add `trim_eligible(entry, discovered, now)` and `trim_store(doc, discovered, now, limit=STORE_SIZE_LIMIT)` exactly as `./source.md` section 3.2 specifies. `trim_eligible` evaluates in order: state is `failed`; `launches` is 0 and `consumed_at`, `pending_at`, `operation_id` are all `None`; `backoff_elapsed(entry, now)` (`record.py:628-635`); `discovered is not None` and the issue is not in it. `trim_store` measures `len(serialize_store(doc))`; at or below `limit`, or with `discovered is None`, it returns `(doc, (), size)` with the same object; otherwise it removes every eligible entry in one step and returns the new document, the removed issue numbers ascending, and the re-measured size. It is pure, reads no clock, changes only `entries`, and uses `dataclasses.replace` like the other transitions. In `tests/issue_watch/test_record.py` add a helper that builds a store of an exact byte size by lengthening the absolute `launch_cwd` of a protected entry with ASCII characters (a `failed` entry has `launch_cwd` null and cannot carry the padding; `failed_entry_raw` is at line 114), and these tests: `test_trim_threshold_is_strict_at_byte_exact_stores__w13`, `test_trim_eligible_by_state_and_fields__w13`, `test_trim_backoff_boundary__w13`, `test_trim_discovery_guard__w13`, `test_trim_over_a_mixed_store_keeps_every_protected_entry__w13`, `test_trim_is_pure_idempotent_and_deterministic__w13`, `test_trim_changes_only_entries__w13`, `test_trim_over_a_store_with_nothing_eligible_returns_it_whole__w13`, `test_trim_keeps_the_day_cap_count_at_the_24_h_boundary__w13` and `test_a_trimmed_store_validates_and_loads__w13`.

Acceptance criteria:
- A store above 1,048,576 bytes seeded with launch-free past-backoff `failed` entries and protected entries is trimmed: the saved size drops, and every `pending`, `launched`, `unknown`, `claimed` and `abandoned` entry, the tombstone included, survives field for field (the mixed-store test seeds about 1,200 `claimed`, 50 of each other protected kind and 600 eligible entries and asserts the result is under the limit).
- Stores of exactly 1,048,575, 1,048,576 and 1,048,577 bytes, each holding at least one otherwise-eligible entry and loaded through `FileStore.load` first, show that only the last is trimmed.
- The eligibility test covers every state, every `abandoned` reason, the tombstone, an in-backoff `failed` entry, a `failed` entry with 3 attempts, each protecting field set in turn, and a discovered issue; no case raises `TransitionError`.
- The backoff test keeps an entry one second before `updated_at` plus 10 minutes and removes it exactly at that time.
- `discovered=None` removes nothing; an empty `frozenset` counts as a complete read and removes only the eligible entries.
- `day_cap_count(doc, now)` is equal before and after, at `now` exactly 24 hours after a `consumed_at`, one second before, and with repeated `consumed_log` times; `considered`, `consumed_log`, `seen_status`, `rearmed` and the scalar fields are equal; a second call removes nothing; the input document is not mutated; the same object is returned when nothing is removed.
- The trimmed document passes `validate(_to_raw(doc))` and round-trips through `FileStore.load`.
- `uv run pytest tests/issue_watch/test_record.py -q` passes (M-1).

## Phase 2: Audit registry

## Task 3: Register the `store_size_limit` warning in audit.py and update its pins

In `src/superclaude/cli/issue_watch/audit.py` add, following the pattern issue 900 used for `approvers_stale` and `approvers_age_s`: the `REASON_TABLE` row `"store_size_limit": ("warning", 0)` directly after `approvers_stale` (`audit.py:121-126`); `store_bytes` and `trimmed_entries` in the warning key set `_KEYS["warning"]` (`audit.py:395-408`); `"store_bytes": (int, False)` and `"trimmed_entries": (int, False)` in `_TYPES` (`audit.py:412-437`); rules `lambda v: v >= 0` for both in `_RULES` (`audit.py:497-516`); and two keyword parameters `store_bytes: int | None = None` and `trimmed_entries: int | None = None` on `warning_line` (`audit.py:641-675`), passed into its `_optional(...)` call. Without the signature change `Cycle._warn` (`cycle.py:1052-1062`) would raise `TypeError`. See `./source.md` section 3.4. In `tests/issue_watch/test_audit.py` add `store_size_limit` to `EXPECTED_NAMES` after `approvers_stale` (around line 121) and to `EXPECTED_TABLE` (around line 204), change the reason count from 79 to 80 at lines 42, 259, 260 and 263, and add `test_store_trim_warnings_are_closed_reasons_with_int_fields__w13`, modelled on `test_warning_line_approvers_stale__issue900` (line 967).

Acceptance criteria:
- `REASON_TABLE["store_size_limit"] == ("warning", 0)`, `len(REASON_TABLE) == 80`, and the order of `REASON_TABLE` equals `EXPECTED_NAMES`.
- A warning line built with `store_bytes` and `trimmed_entries` as integers validates; negative values, strings, `True` and `None` for either key are rejected by `audit.line`; a line built without either key carries neither key.
- The 27 existing callers of `warning_line` (tests under `tests/issue_watch/` and `_write_reset` in `cli.py:432`) need no edit; `uv run pytest tests/issue_watch/test_audit.py tests/issue_watch/test_audit_reader.py -q` passes.

## Phase 3: Commit point

## Task 4: Call `trim_store` from `_commit_store` and append the warning after the save

Depends on: Task 2, Task 3

Covers: REQ-821001

In `src/superclaude/cli/issue_watch/cycle.py` change `_commit_store` (`cycle.py:2150-2166`), inside `if changed:` and directly after `record.prune_consumed_log`, as `./source.md` section 3.3 specifies. Build `keep` as `None` when `self.discovered is None`, else `frozenset(i.number for i in self.discovered)` (`self.discovered` is a tuple of `DiscoveredIssue` objects, `cycle.py:1002`, set at `cycle.py:1333`; the file already converts it this way at `cycle.py:2157` and `2178`). First assign `doc = record.prune_consumed_log(doc, now)` (B-1: today that result goes straight to `self.doc` and the local `doc` stays unpruned), then call `doc, removed, size = record.trim_store(doc, keep, now)`, assign `self.doc = doc`, call `self.deps.store.save(self.doc)`, set `self.dirty = False`, and only after `save` returns call `self._warn("store_size_limit", store_bytes=size, trimmed_entries=len(removed))` when `removed` is non-empty or `size > record.STORE_SIZE_LIMIT`. Leave `_commit_shadow` (`cycle.py:2168`), `_examine` (`cycle.py:1605-1692`), `_rearm` (`cycle.py:1527`), the replay pass and every other save untouched. The order given in this Task 4 text replaces the order in `./source.md` section 3.3 step 2 (B-1).

Acceptance criteria:
- The argument to `trim_store` is numbers or `None`, never `DiscoveredIssue` objects, so a discovered issue that was not examined this cycle (one past `MAX_CANDIDATES`, `cycle.py:34`) keeps its entry.
- The trim runs only in `_commit_store`, under the existing store lock, after `prune_consumed_log` and before `save`; a dry run goes to `_commit_shadow` and the real `dispatch.json` stays byte-identical.
- The warning is appended after `save` returns, so a save that fails before the file replace logs no warning; the line precedes the cycle line in `audit.jsonl`, and the exit code is unchanged.
- `_commit_store` has one caller, `_commit` (`cycle.py:2138`), and the existing cycle tests still pass: `uv run pytest tests/issue_watch/test_cycle.py -q`, including `-k prunes_the_consumed_log`, which fails if the trim runs on the unpruned `doc` (B-1).
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cycle.py:1605-1692

## Task 5: Add the commit-point tests for the trim and the warning

Depends on: Task 4

Covers: REQ-821001

In `tests/issue_watch/test_cycle.py` add, with the helpers `_run` (line 1882), `_seed_doc` (line 3108), `_warnings_of` (line 9585) and the byte-exact store builder of Task 2: `test_a_cycle_over_the_limit_trims_and_warns_once__w13`, `test_a_discovered_past_backoff_failed_entry_survives_a_trim__w13`, `test_an_empty_discovery_read_trims_eligible_entries__w13`, `test_a_protected_only_store_over_the_limit_warns_and_exits_as_before__w13`, `test_a_dry_run_over_the_limit_writes_no_store__w13` and `test_a_failed_save_before_the_replace_keeps_the_old_file_and_logs_no_warning__w13`; and add `exit_for("store_size_limit") == 0` to the exit-code checks beside line 1219. The existing lock test `test_lock_held_is_exit_75_with_zero_calls_and_one_line__fr017_fr020` (line 2170) already covers the lock; add no new lock test.

Acceptance criteria:
- `uv run pytest tests/issue_watch/test_cycle.py -q` passes with the six new tests (M-1).
- A cycle over the limit saves a smaller store and `audit.jsonl` holds exactly one valid `store_size_limit` line with `store_bytes` and `trimmed_entries`, followed by the cycle line. A cycle with failed discovery and a clean store saves nothing and so writes no warning (M-6).
- A discovered, past-backoff `failed` entry that was not examined survives the trim; a successful read with zero results trims eligible entries and keeps every protected entry.
- A store above the limit with nothing eligible is saved intact, writes one line with `trimmed_entries` 0 and returns the same exit code as the untrimmed store.
- A dry run over the limit leaves the real `dispatch.json` byte-identical and writes no `store_size_limit` line.
- A write that fails before the atomic replace (patch `write_prepared_bytes` to raise) keeps the old bytes, ends with `state_dir_unwritable` and logs no warning, checked as `_warnings_of(res.lines, "store_size_limit") == []` because `audit.jsonl` is empty on this path (M-2); the test does not claim rollback for a later `chmod` or directory-sync failure.

## Task 6: Add the launch-safety, re-arm, replay and coordinator tests

Depends on: Task 4

Covers: REQ-821001

In `tests/issue_watch/test_cycle.py` add `test_a_trim_launches_nothing_for_protected_entries__w13`, `test_the_first_returning_cycle_makes_the_same_launcher_calls__w13`, `test_the_attempt_count_restart_is_the_documented_difference__w13`, `test_a_clock_rollback_after_a_trim_pins_the_documented_behaviour__w13`, `test_the_rearm_still_works_after_a_trim__w13` (reuse `_claimed_run`, line 6335) and `test_the_unknown_replay_still_runs_after_a_trim__w13` (reuse the `gate_open` fixture, line 8417). In `tests/issue_pipeline/test_discover.py` add `test_claims_are_identical_before_and_after_a_trim__w13`. See `./source.md` sections 5 and 7.

Acceptance criteria:
- With discovered `claimed`, `launched`, `unknown`, tombstone and `pending_orphan` entries plus many eligible ones, the trimmed cycle makes no launcher call and every reason stays `already_dispatched`.
- With a fixed clock, a removed issue that returns makes the same launcher calls in its first returning cycle as the untrimmed store; the test claims no more than that first cycle.
- A `failed` entry with 2 attempts is trimmed, the issue returns and fails once more: the result is attempts 1, not the tombstone, and the test asserts that documented difference.
- Removal at 10:10 and rediscovery with the clock at 10:09 asserts the documented first launch inside what would have been the backoff, and does not assert equality with the untrimmed store.
- An Implement move still re-arms and launches once with the day-cap count unchanged; the `unknown` entry is still replayed; coordinator discovery (`discover.py:216-219`, `396-403`) lists the same `claimed` entries before and after a trim.
- `uv run pytest tests/issue_watch tests/issue_pipeline -v` passes (M-1).

## Phase 4: Design record and delivery text

## Task 7: Update the design documents

Depends on: Task 2, Task 3, Task 6

In `docs/designs/issue-watcher.md` add row T-16 to the transitions table of section 7.4 (the table ends with T-15 at line 508): from a `failed` entry with `launches` 0 and the null launch fields; trigger: the cycle's final commit with the saved size above 1,048,576 bytes, backoff elapsed and a complete discovery read lacking the issue; to: no entry; effects: only `entries` changes, `consumed_log` is untouched, the attempt count is lost; function `record.trim_store(doc, discovered, now, limit)`. Replace the FU-11 row text at line 905 with: partly built by issue 821, launch-free `failed` entries trimmed above 1 MiB, every other state unbounded pending a durable completion record, which needs an owner decision. In `docs/designs/issue-watcher-setup.md` add a row for `store_size_limit` to the reason table beside `approvers_stale` (line 622), with exit code 0, kind warning, and a description of the line and its two keys `store_bytes` and `trimmed_entries`. See `./source.md` section 3.5. In `docs/designs/issue-watcher-setup.md` the sentence at line 576 changes "79 names" to "80 names" and "lists 78" to "lists 79" (M-5).

Acceptance criteria:
- `docs/designs/issue-watcher.md` section 7.4 holds a T-16 row with the columns of the neighbouring rows, and the FU-11 row says "partly built by issue 821" and names what stays unbounded.
- `docs/designs/issue-watcher-setup.md` lists `store_size_limit` as a warning with exit code 0 and its two keys, next to `approvers_stale`.
- No other line of either document changes, except the count sentence at line 576 of the setup document (M-5).
- Line 576 of `docs/designs/issue-watcher-setup.md` says 80 names and lists 79 (M-5).
- `make lint` and `make test` pass, or each remaining failure is shown to fail identically on a clean copy of `origin/integration` (M-1).

## Task 8: Write the pull request body draft

Depends on: Task 6, Task 7

Covers: REQ-821002, REQ-821003

Write `./artifacts/pr-body.md`, the body the pull request will carry. It names the issue on exactly one line as `Refs IronbellyOrg/IronClaude#821`, and the file contains none of the words close, closes, closed, fix, fixes, fixed, resolve, resolves or resolved. It carries this sentence verbatim: "This change removes only launch-free `failed` entries that are past their backoff and absent from a complete discovery read. It does not bound a store made of `claimed`, `launched`, `unknown` or `abandoned` entries (the `attempts_exhausted` tombstone included), which keeps growing and is reported by the `store_size_limit` warning. The 1 MiB acceptance test passes on a synthetic mixed store, not on any real store." It states three owner-visible limits: removing a `failed` entry restarts its attempt count, which can postpone a later `attempts_exhausted` block; safety holds at the moment of removal and assumes the clock does not go backwards; the audit line carries only the count of removed entries, not their issue numbers. It says that the issue body also holds two sibling items that this change does not deliver: the check that refuses a state folder that is not on a local disk, and the owner runbook update after the live test. It names, without filing, the follow-up of a durable completion record written by the coordinator. It also names, without filing, per-issue audit lines if the owner wants them. See `./source.md` section 8.

Acceptance criteria:
- `./artifacts/pr-body.md` holds the `Refs` line, the verbatim sentence and the three limits.
- The file states that the check for a state folder that is not on a local disk and the owner runbook update after the live test are not delivered by this change and stay with their own work.
- The file states that both follow-ups, the durable completion record for bounding `claimed` entries and per-issue audit lines, are named and not filed (M-4).
- `./artifacts/pr-body.md` names issue 821 on exactly one line, the `Refs IronbellyOrg/IronClaude#821` line, so `grep -c 821 ./artifacts/pr-body.md` prints 1 (M-3).
- `./artifacts/pr-body.md` contains none of the nine words close, closes, closed, fix, fixes, fixed, resolve, resolves, resolved as whole words in any letter case, so `grep -ciw -e close -e closes -e closed -e fix -e fixes -e fixed -e resolve -e resolves -e resolved ./artifacts/pr-body.md` prints 0 (M-3).
