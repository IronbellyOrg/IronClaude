# Reviewer brief 1 (persona: analyzer)

## T1 card excerpt

Tier 1 card of the plan against its spec, the part for the analyzer lens (summary, the code-form and consistency findings, the risk list). Verbatim from `.dev/reflect/pre-designSpec-20261222074216/t1-card.md`.

**Summary**

Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md` (8 tasks) against `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md`. Tier 1, advisory, read-only.
The plan is faithful to the spec and its source citations are accurate: I read every `record.py`, `cycle.py`, `audit.py`, `cli.py`, test-helper and design-document line the plan names and all of them say what the plan claims. The 12 + 12 + 2 tests of the spec map one to one onto Tasks 1, 2, 5, 6, 3 and 6.
No High finding. Four Medium: Task 4's literal code drops the `prune_consumed_log` result; Task 5's failed-save check cannot see the line it guards; no task runs lint, the full suites or even the new tests of Tasks 2, 5 and 6; Task 8 tags two out-of-scope requirements as "Covers".
Five Low findings (shared test helper in the wrong file, FU-11 wording drift, stale state diagram, warning visible only in `audit.jsonl`, unanswered in-flight-cap watch-out).
Numbers: 9 findings (0 High, 4 Medium, 5 Low). Coverage matrix: `.dev/reflect/pre-designSpec-20261222074216/artifacts/coverage-matrix.md`.

| ID | Severity | What is wrong or missing | Consequence if left as is | Citations (plan line; spec or source line it conflicts with) |
|---|---|---|---|---|
| F-01 | Medium | Task 4 tells the implementer to call `doc, removed, size = record.trim_store(doc, keep, now)` and then `self.doc = doc`. In the current `_commit_store` the local `doc` is the value from before the prune: the prune result is assigned straight to `self.doc` (`self.doc = record.prune_consumed_log(doc, now)`), never back to `doc`. Following the text literally trims the un-pruned document and overwrites the pruned `self.doc` with it. When nothing is removed, `trim_store` returns the same un-pruned object, so on every saving cycle the 24-hour prune is silently lost. The spec has the same words, so the plan copies the defect. | The existing test `test_a_saving_cycle_prunes_the_consumed_log__design_7_5` fails (Task 4's own check "existing cycle tests still pass" catches it), costing a fix loop. If that test were skipped, `consumed_log` would stop being pruned at commit, against REQ-W13-009 ("after `prune_consumed_log`"). | Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md:73`. Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:70` and `:73`. Source: `src/superclaude/cli/issue_watch/cycle.py:2163-2166` (`self.doc = record.prune_consumed_log(doc, now)`), test `tests/issue_watch/test_cycle.py:4989-5001`. |
| F-02 | Medium | Task 5's last criterion says a write that fails before the atomic replace "ends with `state_dir_unwritable` and logs no warning". In that path `_conclude` writes nothing to `audit.jsonl` at all (it raises `OSError` and falls back to stderr), and the existing test of this path asserts `_audit_lines(tmp_state) == []`. A check on `audit.jsonl` for "no `store_size_limit` line" therefore passes with or without the warning code. The other half, "keeps the old bytes", is also a tautology when the patched `write_prepared_bytes` raises before any write. The only check that can fail is on `res.lines`, which the criterion does not name. The repo already has a `FailingStore(tmp_state, fail_saves=(1,))` for this case. | The test can pass while the warning is wrongly appended before `save` (the exact fault REQ-W13-016 and spec section 3.3 step 3 guard against). The guard is shown as present but cannot see what it guards. | Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md:95`. Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:189` and `:153`. Source: `src/superclaude/cli/issue_watch/cycle.py:2220-2221` (`if self.stop_reason == "state_dir_unwritable": raise OSError(...)  # stderr only`), `tests/issue_watch/test_cycle.py:5916` and `:5923`. |
| F-05 | Low | Task 2 puts the byte-exact store builder in `tests/issue_watch/test_record.py`, and Task 5 says to use "the byte-exact store builder of Task 2" in `tests/issue_watch/test_cycle.py`. Test modules of this package share helpers only through `.conftest`; `test_cycle.py` imports nothing from `test_record.py` (no use of `entry_raw`, `store_raw` or `failed_entry_raw`), and neither task says to put the helper in `conftest.py`. Task 5's tests need only "above the limit", not exact bytes. | The implementer must choose between a cross-test-module import (the one precedent is `test_security_invariants.py:1200`), a duplicate, or a new `conftest.py` edit the Constraint's scope line does not clearly allow. | Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md:43` and `:88`. Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:168`. Source: `tests/issue_watch/test_cycle.py:33`, `tests/issue_watch/test_record.py:39`. |
| F-06 | Low | Task 7's FU-11 text differs from the requirement's exact text and does not say which cell to replace. The spec and REQ-W13-020 read "partly built by issue 821: launch-free `failed` entries trimmed above 1 MiB; every other state unbounded pending ...". Task 7 uses commas for the colon and the semicolon. The FU-11 row has three cells (id, item, trigger); "replace the row text" does not say whether the trigger cell "store above 1 MiB" stays (the FU-8 row shows the pattern: status in the item cell, gate in the last cell). Criterion 1 checks only the phrase "partly built by issue 821". | A reviewer comparing the document with REQ-W13-020 finds different punctuation, or the trigger cell is lost. | Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md:118` and `:121`. Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:97`; requirement text `.dev/brainstorms/20261222-063952-w13-dispatch-store-size-bound/merged-requirements.md:177`; target `docs/designs/issue-watcher.md:902` and `:905`. |
| F-07 | Low | The design record keeps a state diagram that shows every way an entry leaves the store (only `reset`; "claimed: terminal"). Task 7 adds row T-16 to the table but leaves the diagram alone, and its last criterion forbids any other changed line. After the change the diagram no longer shows that a `failed` entry can be removed. | The design document disagrees with itself: section 7.3 shows no removal of `failed`, section 7.4 has T-16. Low, because the diagram is a summary and T-16 is stated. | Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md:123`. Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:96`. Source: `docs/designs/issue-watcher.md:469-487`. |
| F-08 | Low | The new warning is written to `audit.jsonl` and nowhere else a person looks. `status` surfaces only the `approver_roles_unreadable` warning and the discovery count; nothing reads `store_size_limit`. The PR sentence says an unbounded store "is reported by the `store_size_limit` warning". A `status` key is forbidden by REQ-W13-021, so this is a known trade-off, but Task 7's setup-document row ("a description of the line and its two keys") does not say where the line can be seen. | The owner is told a store is "reported" but has no named place to look; the warning also repeats once per saving cycle (about every minute) while over the limit. | Plan: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md:118` and `:131`. Spec: `.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/source.md:160`. Source: `src/superclaude/cli/issue_watch/cycle.py:2374-2386`. |
| F-01 | In Task 4 (`.dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md:73`) and `source.md:73`, say that `trim_store` takes the pruned document: assign `doc = record.prune_consumed_log(doc, now)` first (or pass `self.doc` after the prune) and keep `self.doc = doc` after the trim. | `uv run pytest tests/issue_watch/test_cycle.py -q -k prunes_the_consumed_log` passes; add one assertion to a Task 5 test that a `consumed_log` time at or older than 24 hours is gone from the saved file of a trimming cycle. |
| F-02 | In Task 5 (`...md:95`), require the failed-save test to assert on `res.lines` (no `store_size_limit` line) and on `FailingStore(tmp_state, fail_saves=(1,))` as in `tests/issue_watch/test_cycle.py:5910-5925`, and say the `audit.jsonl` check alone is not enough because that file is empty on this path. | Mutation check: move the `_warn` call before `save` in a scratch copy; the test must fail. |
| F-05 | In Tasks 2 and 5, say where the builder lives: put it in `tests/issue_watch/conftest.py` (add that file to the Constraint's scope line) or build the over-limit store inline in `test_cycle.py`. | `uv run pytest tests/issue_watch/test_record.py tests/issue_watch/test_cycle.py -q` collects both modules and each uses the helper without importing the other. |
| F-06 | In Task 7 (`...md:118`) copy the FU-11 text from `source.md:97` verbatim and say which cell it replaces (the item cell; the trigger cell stays). | `grep -n "partly built by issue 821:" docs/designs/issue-watcher.md` returns the FU-11 row at line 905. |
| F-07 | Either add a `failed --trim--> (removed)` line to the diagram at `docs/designs/issue-watcher.md:486` in Task 7 and relax its "no other line changes" criterion, or state in the T-16 row that the diagram is not updated. | The diagram and the 7.4 table both show the removal, by reading section 7.3 and 7.4. |
| F-08 | In Task 7's setup-document row (`...md:118`) add the sentence that the line is visible in `audit.jsonl` only and is not shown by `status`. | The new row in `docs/designs/issue-watcher-setup.md` near line 622 says where the line appears. |

**Risks**

Regression candidates and blast radius, from the code read above:

- `FileStore.save` refactor (Task 1). `record.py` is imported by 21 files (spec count; the coordinator readers `discover.py` and `dispatch.py` among them) but only the body of `save` moves; its signature, write order (`write_prepared_bytes`, `chmod`, `_fsync_dir`) and the `Store` Protocol stay. Low risk; the on-disk bytes test in Task 1 pins it.
- `_commit_store` (Task 4) runs on every saving cycle, about once a minute under the documented schedule, so a mistake there hits every cycle. The F-01 slip is the realistic one; the existing prune test catches it. The extra serialization is one more `json.dumps` of a store that is about 33 KB today.
- Audit registry (Task 3). A key or rule missing from any of the five places makes `audit.line` raise `ValueError` after the save; `_commit` catches only `OSError`, so the cycle ends with every audit line lost. Task 5's full-cycle test is the only guard, which is why F-02 matters: the one warning-path test that cannot fail is the failed-save one, not the happy path.
- Attempt-count restart is a real behaviour change, not only a documentation point: a trimmed `failed` entry starts again at attempts 0. The plan states it (Tasks 6 and 8). Blast radius is limited to launch-free `failed` entries of issues that are no longer discovered and only when the file is above 1 MiB.
- Clock rollback after a trim can let a returning issue start inside what would have been its backoff. Documented and pinned by a test (Task 6); it is not a duplicate launch.
- Audit volume: while a store stays above the limit with nothing eligible (the claimed-heavy case the plan itself describes), one warning line per saving cycle joins the cycle line, roughly doubling lines per minute and shrinking the 256 KiB window `status` reads (F-08). No throttle by design.
- Test-file churn: `test_audit.py` pins move 79 to 80 at five places; a miss fails `test_audit.py`, which Task 3 runs.
- Design documents: `docs/designs/issue-watcher.md` already says "77 names" for `REASON_TABLE` at line 727 while the code has 79; the plan does not touch it (drift exists before this change).


## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-22T07:37:24Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-821 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-821

### .dev/tasks/to-do/TASK-WF-designSpec-20261222-073653/TASK-WF-designSpec-20261222-073653.md:1-136

`````markdown
---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261222-073653
version: "1"
priority: Medium
created_date: "2026-12-22"
---

# Implementation workflow: size bound for the issue watcher's dispatch store (issue 821, W13)

Source: ./source.md
Goal: When the saved `dispatch.json` is above 1,048,576 bytes, the watcher's final commit removes only launch-free `failed` entries that are past their backoff and absent from a complete discovery read, keeps every other entry, and writes one `store_size_limit` audit warning whenever it removed something or the file is still above the limit; the design record and a pull request body draft state plainly that launched and claimed entries stay unbounded.

## Constraints

- Scope is the watcher only: `src/superclaude/cli/issue_watch/record.py`, `cycle.py`, `audit.py`, their tests, `tests/issue_pipeline/test_discover.py` and two design documents. No schema change, no new entry field, no compaction, no `status` key, no stored throttle, no per-issue audit line, no in-flight cap, no state-folder filesystem check and no runbook rewrite.
- The removable class is exactly: state `failed`, `launches` 0, `consumed_at`, `pending_at` and `operation_id` null, `record.backoff_elapsed` true, a complete discovery read, and the issue absent from it. The `attempts_exhausted` tombstone and every other `abandoned` entry, and every `pending`, `launched`, `unknown` and `claimed` entry, stay. The state is checked before `backoff_elapsed`, which raises for any other state.
- Tests seed their own stores in temporary folders. Nothing reads, trims or writes the live store under `~/.local/state/superclaude/issue-watch`.
- Python runs through `uv run`. Nothing under `.claude/` is edited.
- Requirement numbers 001 to 021 in the tables of `./source.md` are the merged requirements of the brainstorm; test names carry the suffix `__w13`.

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

In `src/superclaude/cli/issue_watch/cycle.py` change `_commit_store` (`cycle.py:2150-2166`), inside `if changed:` and directly after `record.prune_consumed_log`, as `./source.md` section 3.3 specifies. Build `keep` as `None` when `self.discovered is None`, else `frozenset(i.number for i in self.discovered)` (`self.discovered` is a tuple of `DiscoveredIssue` objects, `cycle.py:1002`, set at `cycle.py:1333`; the file already converts it this way at `cycle.py:2157` and `2178`). Call `doc, removed, size = record.trim_store(doc, keep, now)`, assign `self.doc = doc`, call `self.deps.store.save(self.doc)`, set `self.dirty = False`, and only after `save` returns call `self._warn("store_size_limit", store_bytes=size, trimmed_entries=len(removed))` when `removed` is non-empty or `size > record.STORE_SIZE_LIMIT`. Leave `_commit_shadow` (`cycle.py:2168`), `_examine` (`cycle.py:1605-1692`), `_rearm` (`cycle.py:1527`), the replay pass and every other save untouched.

Acceptance criteria:
- The argument to `trim_store` is numbers or `None`, never `DiscoveredIssue` objects, so a discovered issue that was not examined this cycle (one past `MAX_CANDIDATES`, `cycle.py:34`) keeps its entry.
- The trim runs only in `_commit_store`, under the existing store lock, after `prune_consumed_log` and before `save`; a dry run goes to `_commit_shadow` and the real `dispatch.json` stays byte-identical.
- The warning is appended after `save` returns, so a save that fails before the file replace logs no warning; the line precedes the cycle line in `audit.jsonl`, and the exit code is unchanged.
- `_commit_store` has one caller, `_commit` (`cycle.py:2138`), and the existing cycle tests still pass: `uv run pytest tests/issue_watch/test_cycle.py -q`.
- Start state: none, launch path unchanged: src/superclaude/cli/issue_watch/cycle.py:1605-1692

## Task 5: Add the commit-point tests for the trim and the warning

Depends on: Task 4

Covers: REQ-821001

In `tests/issue_watch/test_cycle.py` add, with the helpers `_run` (line 1882), `_seed_doc` (line 3108), `_warnings_of` (line 9585) and the byte-exact store builder of Task 2: `test_a_cycle_over_the_limit_trims_and_warns_once__w13`, `test_a_discovered_past_backoff_failed_entry_survives_a_trim__w13`, `test_an_empty_discovery_read_trims_eligible_entries__w13`, `test_a_protected_only_store_over_the_limit_warns_and_exits_as_before__w13`, `test_a_dry_run_over_the_limit_writes_no_store__w13` and `test_a_failed_save_before_the_replace_keeps_the_old_file_and_logs_no_warning__w13`; and add `exit_for("store_size_limit") == 0` to the exit-code checks beside line 1219. The existing lock test `test_lock_held_is_exit_75_with_zero_calls_and_one_line__fr017_fr020` (line 2170) already covers the lock; add no new lock test.

Acceptance criteria:
- A cycle over the limit saves a smaller store and `audit.jsonl` holds exactly one valid `store_size_limit` line with `store_bytes` and `trimmed_entries`, followed by the cycle line.
- A discovered, past-backoff `failed` entry that was not examined survives the trim; a successful read with zero results trims eligible entries and keeps every protected entry.
- A store above the limit with nothing eligible is saved intact, writes one line with `trimmed_entries` 0 and returns the same exit code as the untrimmed store.
- A dry run over the limit leaves the real `dispatch.json` byte-identical and writes no `store_size_limit` line.
- A write that fails before the atomic replace (patch `write_prepared_bytes` to raise) keeps the old bytes, ends with `state_dir_unwritable` and logs no warning; the test does not claim rollback for a later `chmod` or directory-sync failure.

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

## Phase 4: Design record and delivery text

## Task 7: Update the design documents

Depends on: Task 2, Task 3

In `docs/designs/issue-watcher.md` add row T-16 to the transitions table of section 7.4 (the table ends with T-15 at line 508): from a `failed` entry with `launches` 0 and the null launch fields; trigger: the cycle's final commit with the saved size above 1,048,576 bytes, backoff elapsed and a complete discovery read lacking the issue; to: no entry; effects: only `entries` changes, `consumed_log` is untouched, the attempt count is lost; function `record.trim_store(doc, discovered, now, limit)`. Replace the FU-11 row text at line 905 with: partly built by issue 821, launch-free `failed` entries trimmed above 1 MiB, every other state unbounded pending a durable completion record, which needs an owner decision. In `docs/designs/issue-watcher-setup.md` add a row for `store_size_limit` to the reason table beside `approvers_stale` (line 622), with exit code 0, kind warning, and a description of the line and its two keys `store_bytes` and `trimmed_entries`. See `./source.md` section 3.5.

Acceptance criteria:
- `docs/designs/issue-watcher.md` section 7.4 holds a T-16 row with the columns of the neighbouring rows, and the FU-11 row says "partly built by issue 821" and names what stays unbounded.
- `docs/designs/issue-watcher-setup.md` lists `store_size_limit` as a warning with exit code 0 and its two keys, next to `approvers_stale`.
- No other line of either document changes.

## Task 8: Write the pull request body draft

Depends on: Task 6, Task 7

Covers: REQ-821002, REQ-821003

Write `./artifacts/pr-body.md`, the body the pull request will carry. It names the issue on exactly one line as `Refs IronbellyOrg/IronClaude#821`, and the file contains none of the words close, closes, closed, fix, fixes, fixed, resolve, resolves or resolved. It carries this sentence verbatim: "This change removes only launch-free `failed` entries that are past their backoff and absent from a complete discovery read. It does not bound a store made of `claimed`, `launched`, `unknown` or `abandoned` entries (the `attempts_exhausted` tombstone included), which keeps growing and is reported by the `store_size_limit` warning. The 1 MiB acceptance test passes on a synthetic mixed store, not on any real store." It states three owner-visible limits: removing a `failed` entry restarts its attempt count, which can postpone a later `attempts_exhausted` block; safety holds at the moment of removal and assumes the clock does not go backwards; the audit line carries only the count of removed entries, not their issue numbers. It says that the issue body also holds two sibling items that this change does not deliver: the check that refuses a state folder that is not on a local disk, and the owner runbook update after the live test. It names, without filing, the follow-up of a durable completion record written by the coordinator. See `./source.md` section 8.

Acceptance criteria:
- `./artifacts/pr-body.md` holds the `Refs` line, the verbatim sentence and the three limits.
- The file states that the check for a state folder that is not on a local disk and the owner runbook update after the live test are not delivered by this change and stay with their own work.
- The file states that the follow-up record for bounding `claimed` entries is named and not filed.
`````

### src/superclaude/cli/issue_watch/cycle.py:2150-2166

`````python
    def _commit_store(self) -> None:
        doc = self.doc
        if doc is None:
            return
        now = self.now()
        changed = self.dirty
        if self.examined and self.discovered is not None:
            numbers = [i.number for i in self.discovered]
            doc = record.set_considered(doc, self.examined, numbers, now)
            changed = True
        if self.stop_reason is None and self._exit() == 0:
            doc = record.set_last_completed(doc, now)  # step 14
            changed = True
        if changed:
            self.doc = record.prune_consumed_log(doc, now)
            self.deps.store.save(self.doc)
            self.dirty = False
`````

### src/superclaude/cli/issue_watch/cycle.py:1605-1692

`````python
    def _examine(self, c: _Cand) -> tuple[str, str | None]:
        """Steps 10 and 11 for one candidate: ``(reason, entry state or None)``."""
        d, cfg = self.deps, self.deps.config
        assert self.doc is not None
        e = c.entry
        state = e.state if e is not None else None
        c.seen_prior = self.doc.seen_status.get(c.n)
        items: object = None
        if state == "pending":
            raise _Skip("already_dispatched")
        if e is not None and state == "claimed":
            # Issue 891: a claimed issue is read once per cycle. Only a person's
            # move to Implement re-arms it; every other Status stays dispatched.
            items = self._val(
                github.project_items(
                    d.runner, self.budget, c.n, self._tf, repo=cfg.repo
                ),
                "already_dispatched",
            )
            live = self._observe(c, items)
            if live is None or live.status_name != "Implement":
                raise _Skip("already_dispatched")
            self._status_gate(c, live)
            self._rearm(c, e)
            e = None
            state = None
        if e is not None and (
            state in ("launched", "unknown")
            or (state == "abandoned" and e.pending_at is not None)
        ):
            markers = self._val(
                github.marker_comments(
                    d.runner, self.budget, c.n, self._tf, repo=cfg.repo
                )
            )
            if self._hit(markers, e.pending_at, None, self.doc.rearmed.get(c.n)):
                return self._claim(c, None)  # T-10
            raise _Skip("already_dispatched")
        if state == "abandoned":  # an attempts_exhausted tombstone
            return self._reclaim(c, "already_dispatched")
        if e is not None and not record.backoff_elapsed(e, self.now()):
            return self._reclaim(c, "in_backoff")  # OQ-36
        if self._day_cap_reached():
            raise _Skip("day_cap")
        assert c.issue is not None
        owned, why = predicates.is_intended_owner(c.issue.assignees, self.login or "")
        if not owned:
            raise _Skip(why or "assigned_other")
        markers = self._val(
            github.marker_comments(d.runner, self.budget, c.n, self._tf, repo=cfg.repo)
        )
        events = self._events(c.n)
        approval = self._approve(c, events)
        if self._hit(markers, None, self._floor(c.n, approval.approved_at)):
            return self._claim(c, approval)  # T-11, T-12
        edits = self._val(
            github.edits(d.runner, self.budget, c.n, self._tf, repo=cfg.repo)
        )
        why = predicates.unchanged_since(
            approval.approved_at,  # type: ignore[arg-type]
            edits,  # type: ignore[arg-type]
            events,  # type: ignore[arg-type]
            own_login=self.login or "",
        )
        if why is not None:
            raise _Skip(why)
        if items is None:  # a re-armed claim already read it this cycle
            items = self._val(
                github.project_items(
                    d.runner, self.budget, c.n, self._tf, repo=cfg.repo
                )
            )
        live = self._observe(c, items)
        why = predicates.project_check(items, cfg.project_id)  # type: ignore[arg-type]
        if why is not None:
            raise _Skip(why)
        c.item = live
        assert live is not None  # project_check passed, so exactly one live item
        self._status_gate(c, live)
        # The ship gate (R33) sits before _launch, so a dry run's would_launch is
        # honest and a gated level touches no store and no probe.
        if (
            not launch.GOVERNED_LEVELS_ALLOWED
            and c.item is not None
            and c.item.pipeline_name not in (None, "None")
        ):
            raise _Skip("level_gated")
        return self._launch(c, approval)
`````

### src/superclaude/cli/issue_watch/record.py:448-456

`````python
    def save(self, doc: StoreDoc) -> None:
        """Write ``doc`` atomically, force mode 0600, then fsync ``state_dir``."""
        from superclaude.cli.swarm.atomic import write_prepared_bytes  # C18

        text = json.dumps(_to_raw(doc), sort_keys=True, indent=2, ensure_ascii=True)
        path = self.state_dir / STORE_FILE
        write_prepared_bytes(path, text.encode() + b"\n")
        os.chmod(path, 0o600)
        _fsync_dir(self.state_dir)
`````

### src/superclaude/cli/issue_watch/record.py:603-635

`````python
def fail(doc: StoreDoc, n: int, reason: str, now: datetime) -> StoreDoc:
    """T-1 and T-3 (plus DF-43): record a pre-pending failure of issue ``n``.

    Allowed from no entry and from ``failed``; ``attempts`` grows by one and at
    ``MAX_ATTEMPTS`` the entry becomes ``abandoned`` ``attempts_exhausted``.
    ``reason`` must be ``prompt_invalid`` or ``revalidation_transient``.
    """
    state = _state_of(doc, n)
    if reason not in _FAIL_REASONS or state not in (None, "failed"):
        raise _refuse(n, state, reason)
    entry = doc.entries.get(n) or _new_entry(n, "failed", now)
    attempts = entry.attempts + 1
    exhausted = attempts >= MAX_ATTEMPTS
    return _with_entry(
        doc,
        replace(
            entry,
            state="abandoned" if exhausted else "failed",
            attempts=attempts,
            updated_at=now,
            last_reason="attempts_exhausted" if exhausted else reason,
        ),
    )


def backoff_elapsed(entry: Entry, now: datetime) -> bool:
    """T-2: True when a ``failed`` entry may be examined again.

    Elapsed iff ``now >= updated_at + BACKOFF`` and ``attempts < MAX_ATTEMPTS``.
    """
    if entry.state != "failed":
        raise _refuse(entry.issue, entry.state, "backoff_elapsed")
    return entry.attempts < MAX_ATTEMPTS and now >= entry.updated_at + BACKOFF
`````

### src/superclaude/cli/issue_watch/audit.py:641-675

`````python
def warning_line(
    *,
    ts: str,
    host: str,
    login: str | None,
    cycle_id: str,
    dry_run: bool,
    reason: str,
    issue: int | None = None,
    discovery_count: int | None = None,
    clock_skew_s: int | None = None,
    role_read_kind: str | None = None,
    wait_s: int | None = None,
    approvers_commit: str | None = None,
    approvers_age_s: int | None = None,
) -> dict:
    """Build a ``warning`` line."""
    return line(
        "warning",
        ts=ts,
        host=host,
        login=login,
        cycle_id=cycle_id,
        dry_run=dry_run,
        reason=reason,
        **_optional(
            issue=issue,
            discovery_count=discovery_count,
            clock_skew_s=clock_skew_s,
            role_read_kind=role_read_kind,
            wait_s=wait_s,
            approvers_commit=approvers_commit,
            approvers_age_s=approvers_age_s,
        ),
    )
`````

### tests/issue_watch/test_cycle.py:5905-5930

`````python
@pytest.mark.parametrize(
    "build",
    [lambda w: None, lambda w: w.issue(9, assignees=["other-user"])],
    ids=["idle", "one_skipped_issue"],
)
def test_a_failed_final_save_is_exit_6_with_no_cycle_line_and_no_health_stamp__fr023_c7(
    tmp_path, tmp_state, gh_world, capsys, build
):
    world = gh_world()
    build(world)
    before = _snapshot(tmp_state)
    store = FailingStore(tmp_state, fail_saves=(1,))  # no launch: save 1 is the last
    deps = replace(world.deps(tmp_path, tmp_state), store=store)
    res = cycle.run_cycle(deps, False)
    assert (res.exit_code, res.reason) == (6, "state_dir_unwritable")
    assert store.saves == 1
    assert _snapshot(tmp_state) == before
    assert tmp_state.load().last_completed_cycle_at is None  # no health stamp
    assert _audit_lines(tmp_state) == []  # stderr only (FR-020)
    assert _stderr_fallback(capsys)["reason"] == "state_dir_unwritable"
    assert res.lines[-1]["exit"] == 6


# -- C-8: the audit log cannot be written --------------------------------------


`````

### tests/issue_watch/test_cycle.py:4985-5001

`````python
    assert stored.last_completed_cycle_at == CYCLE_NOW  # the cycle did save
    assert dict(stored.considered) == {5: _T1, 6: _T_OLD}


def test_a_saving_cycle_prunes_the_consumed_log__design_7_5(
    tmp_path, tmp_state, gh_world
):
    """Design 7.5: `consumed_log` is pruned in every saving cycle (t <= now - 24 h)."""
    edge = CYCLE_NOW - timedelta(hours=24)
    kept = edge + timedelta(seconds=1)
    _seed_doc(tmp_state, consumed_log=(edge, kept))
    assert tuple(tmp_state.load().consumed_log) == (edge, kept)  # the seed holds both
    res, _ = _run(tmp_path, tmp_state, gh_world())
    assert res.exit_code == 0
    stored = tmp_state.load()
    assert stored.last_completed_cycle_at == CYCLE_NOW  # the cycle did save
    assert tuple(stored.consumed_log) == (kept,)
`````


## Coverage slice

**3.1 Parsed rows (exact ID token, `\bID\b`, against the whole tasklist)**

| requirement_id | source | match_method | tasklist lines | matched tasks | manual disposition |
|---|---|---|---|---|---|
| T-13 | parsed (design-row reference, not a requirement) | none | - | - | Not covered, and none needed: it points at an existing design row (`docs/designs/issue-watcher.md:506`), which no task edits. The tasklist has no `T-13` token. This is the one deterministic unmapped parsed row. |
| T-16 | parsed (design-row reference (the new row Task 7 adds)) | exact | 118, 121 | Task 7 | Matched by token in Task 7, which really adds row T-16 to `docs/designs/issue-watcher.md`. A true coverage, but the token is a design-row name, not a requirement id. |
| REQ-821001 | parsed (real requirement) | exact | 41, 71, 86, 101 | Task 2, Task 4, Task 5, Task 6 | Matched through "Covers: REQ-821001" in Tasks 2, 4, 5 and 6. Real coverage of the trim; but the spec delivers REQ-821001 only on a synthetic store (spec line 201), which the PR text says. |
| REQ-821002 | parsed (real requirement; spec says out of scope) | exact | 129 | Task 8 | Token matched in Task 8 ("Covers: REQ-821002, REQ-821003"), but Task 8 only writes a PR-body sentence saying the item is NOT delivered; the spec (line 15) and Constraint line 19 put it out of scope. Matched by token, not implemented, by design. See card finding F-04. |
| REQ-821003 | parsed (real requirement; spec says out of scope) | exact | 129 | Task 8 | Same as REQ-821002 (W15 runbook rewrite is out of scope). |

**3.2 Inferred rows (containment rule)**

| ID | method | matched task | best ratio | manual disposition (added by reviewer; does not change the deterministic result) |
|---|---|---|---|---|
| INF-001 | none | - | 0.308 (best Task 2) | Not covered, and none needed: framing sentence (the spec designs, `/sc:implement` builds). The tasklist is that build plan. |
| INF-002 | none | - | 0.250 (best Task 2) | Covered by Constraint line 23 ("Requirement numbers 001 to 021 in the tables of `./source.md` are the merged requirements of the brainstorm"). |
| INF-003 | containment | Task 7 | 0.750 | - |
| INF-004 | none | - | 0.391 (best Task 2) | Covered by the Goal line (line 15 of the tasklist), which restates the size check, the one removable class and the warning. |
| INF-005 | containment | Task 8 | 1.000 | - |
| INF-006 | none | - | 0.462 (best Task 5) | Covered by Constraint line 19 (scope: `record.py`, `cycle.py`, `audit.py`, their tests, `test_discover.py`, two design documents). |
| INF-007 | none | - | 0.250 (best Task 3) | Covered by Constraint line 19 (no schema change, no new entry field, no compaction, no `status` key, no stored throttle, no per-issue audit line, no in-flight cap, no filesystem check, no runbook rewrite). |
| INF-008 | none | - | 0.533 (best Task 6) | Covered by Constraint line 20 (exact removable class) plus Task 2 criterion on `day_cap_count` and Task 6 criterion on coordinator discovery. |
| INF-009 | none | - | 0.500 (best Task 7) | Covered by Constraint line 20 ("The removable class is exactly: ..."). |
| INF-010 | containment | Task 2 | 0.818 | - |
| INF-011 | none | - | 0.375 (best Task 2) | Covered by Task 2 (`trim_eligible` step 3, `backoff_elapsed`) and Constraint line 20. |
| INF-012 | none | - | 0.250 (best Task 2) | Covered by Task 2 (step 4, `discovered is not None` and issue not in it) and Task 4 (complete read). |
| INF-013 | none | - | 0.333 (best Task 8) | Covered only by implication: Constraint line 20 says the class is "exactly" five clauses, none of which is entry age. No line states "no age test". Low risk. |
| INF-014 | none | - | 0.318 (best Task 2) | Covered only by implication (Constraint line 20 "exactly"); no task states "no new per-issue GitHub read". Low risk. |
| INF-015 | none | - | 0.438 (best Task 2) | Covered by Constraint line 19 ("No schema change, no new entry field"). |
| INF-016 | none | - | 0.400 (best Task 2) | Covered by Task 7 (FU-11 text "needs an owner decision") and Task 8 (follow-up named, not filed). |
| INF-017 | containment | Task 8 | 0.722 | - |
| INF-018 | containment | Task 2 | 0.900 | - |
| INF-019 | containment | Task 8 | 1.000 | - |
| INF-020 | containment | Task 2 | 0.750 | - |
| INF-021 | containment | Task 4 | 0.750 | - |
| INF-022 | containment | Task 1 | 1.000 | - |
| INF-023 | containment | Task 1 | 0.692 | - |
| INF-024 | none | - | 0.500 (best Task 1) | Covered by Task 1 criterion 1 (the bytes of `dispatch.json` equal `serialize_store(doc)`). |
| INF-025 | containment | Task 1 | 0.909 | - |
| INF-026 | containment | Task 2 | 0.833 | - |
| INF-027 | containment | Task 2 | 0.727 | - |
| INF-028 | containment | Task 2 | 0.667 | - |
| INF-029 | containment | Task 2 | 0.667 | - |
| INF-030 | containment | Task 2 | 0.846 | - |
| INF-031 | containment | Task 2 | 0.688 | - |
| INF-032 | containment | Task 2 | 0.800 | - |
| INF-033 | containment | Task 4 | 0.900 | - |
| INF-034 | none | - | 0.429 (best Task 6) | Covered by Task 4 text and its first criterion (numbers or `None`, never `DiscoveredIssue` objects). |
| INF-035 | containment | Task 4 | 1.000 | - |
| INF-036 | containment | Task 4 | 1.000 | - |
| INF-037 | containment | Task 4 | 0.727 | - |
| INF-038 | none | - | 0.385 (best Task 4) | Covered by Task 4 text ("every other save untouched"); no test asserts it, as the spec lists none either. |
| INF-039 | none | - | 0.545 (best Task 4) | Covered by Task 4 criterion 3 (the line precedes the cycle line in `audit.jsonl`) and Task 5 criterion 1. |
| INF-040 | containment | Task 3 | 1.000 | - |
| INF-041 | containment | Task 3 | 0.833 | - |
| INF-042 | containment | Task 5 | 0.667 | - |
| INF-043 | none | - | 0.429 (best Task 1) | Covered by Task 5 (`test_a_cycle_over_the_limit_trims_and_warns_once__w13` and its criterion 1: one valid line, then the cycle line). |
| INF-044 | containment | Task 7 | 1.000 | - |
| INF-045 | containment | Task 7 | 0.917 | - |
| INF-046 | none | - | 0.500 (best Task 1) | Covered by Task 2 criterion 1 (`pending` survives) and Task 6 criterion 1 (`pending_orphan`). |
| INF-047 | none | - | 0.286 (best Task 6) | Covered by Task 2 criterion 1 (`launched` survives) and Task 6 criterion 1. |
| INF-048 | none | - | 0.385 (best Task 2) | Covered by Task 2 criterion 1 and Task 6 criterion 5 ("the `unknown` entry is still replayed"). |
| INF-049 | containment | Task 6 | 0.750 | - |
| INF-050 | none | - | 0.462 (best Task 8) | Covered by Constraint line 20, Task 2 criterion 1 ("the tombstone included") and Task 6 criterion 1. |
| INF-051 | none | - | 0.462 (best Task 2) | Covered by Task 2 criterion 3 ("a `failed` entry with 3 attempts"). |
| INF-052 | none | - | 0.556 (best Task 6) | Covered by Constraint line 20 and Task 2 criterion 1. |
| INF-053 | containment | Task 2 | 0.800 | - |
| INF-054 | containment | Task 2 | 1.000 | - |
| INF-055 | containment | Task 2 | 0.889 | - |
| INF-056 | containment | Task 2 | 0.778 | - |
| INF-057 | containment | Task 2 | 1.000 | - |
| INF-058 | containment | Task 4 | 0.900 | - |
| INF-059 | none | - | 0.556 (best Task 2) | Covered by Task 3 criteria 1 and 2 plus Task 5 criterion 1 (exactly one valid line). |
| INF-060 | containment | Task 2 | 1.000 | - |
| INF-061 | none | - | 0.571 (best Task 4) | Covered by Constraint line 19. |
| INF-062 | containment | Task 5 | 0.900 | - |
| INF-063 | containment | Task 2 | 0.667 | - |
| INF-064 | containment | Task 2 | 0.667 | - |
| INF-065 | containment | Task 5 | 0.636 | - |
| INF-066 | none | - | 0.429 (best Task 4) | Covered by Task 5 criterion 5 (the test does not claim rollback for a later `chmod` or directory-sync failure). |
| INF-067 | none | - | 0.462 (best Task 4) | Covered by Task 3 (full registry, the `TypeError` note) and Task 5 (full-cycle test). See card finding F-02 on the one Task 5 check (the failed-save case) that cannot see the line it guards. |
| INF-068 | containment | Task 6 | 0.750 | - |
| INF-069 | containment | Task 4 | 0.750 | - |
| INF-070 | none | - | 0.429 (best Task 2) | Covered by Constraint line 19 ("no stored throttle"). |
| INF-071 | containment | Task 2 | 0.692 | - |
| INF-072 | containment | Task 2 | 0.684 | - |
| INF-073 | none | - | 0.000 (best Task 1) | Covered by Task 1 (both test names, suffix `__w13`); the deterministic miss is only the `__w13` suffix making the token differ. |
| INF-074 | containment | Task 2 | 0.833 | - |
| INF-075 | containment | Task 2 | 0.882 | - |
| INF-076 | containment | Task 2 | 0.750 | - |
| INF-077 | containment | Task 2 | 0.833 | - |
| INF-078 | containment | Task 2 | 0.900 | - |
| INF-079 | none | - | 0.000 (best Task 1) | Covered by Task 2 (the four names are listed with suffix `__w13`); suffix artifact. |
| INF-080 | containment | Task 2 | 0.667 | - |
| INF-081 | containment | Task 5 | 0.857 | - |
| INF-082 | containment | Task 4 | 0.600 | - |
| INF-083 | none | - | 0.333 (best Task 2) | Covered by Task 6 (both names listed with suffix `__w13`) and Task 6 criteria 1 and 2. |
| INF-084 | none | - | 0.556 (best Task 6) | Covered by Task 6 criterion 3. |
| INF-085 | containment | Task 6 | 0.800 | - |
| INF-086 | none | - | 0.000 (best Task 1) | Covered by Task 5 (`test_a_dry_run_over_the_limit_writes_no_store__w13`) and Task 6 (`rearm`, `replay`); suffix artifact. |
| INF-087 | none | - | 0.000 (best Task 1) | Covered by Task 5 (name with `__w13`) and criterion 3. |
| INF-088 | containment | Task 5 | 0.750 | - |
| INF-089 | none | - | 0.000 (best Task 1) | Covered by Task 6 (`test_claims_are_identical_before_and_after_a_trim__w13`) and criterion 5. |
| INF-090 | none | - | 0.000 (best Task 1) | Covered by Task 3 (test and pin updates). |
| INF-091 | containment | Task 3 | 0.778 | - |
| INF-092 | containment | Task 5 | 0.800 | - |
| INF-093 | containment | Task 5 | 0.800 | - |
| INF-094 | containment | Task 1 | 0.700 | - |
| INF-095 | none | - | 0.200 (best Task 5) | NOT COVERED. No task runs `make lint`, `make test`, the combined `uv run pytest tests/issue_watch tests/issue_pipeline -v`, or the "fail identically on a clean copy of `origin/integration`" check. Grep of the tasklist for lint, make test, ruff and identically found nothing. See card finding F-03. |
| INF-096 | containment | Task 8 | 0.929 | - |
| INF-097 | containment | Task 8 | 0.692 | - |
| INF-098 | containment | Task 8 | 0.714 | - |
| INF-099 | none | - | 0.250 (best Task 4) | Covered by Constraint line 22 ("Nothing under `.claude/` is edited"): no `make sync-dev` is implied. |
| INF-100 | none | - | 0.500 (best Task 7) | Not covered, and none needed: statement that no owner question is open; the tasklist adds none. |

**4. Summary**

```yaml
parsed_total: 5
parsed_matched: 4
inferred_count: 100
inferred_matched: 60
union_total: 105
coverage_pct: 0.8000
coverage_pct_union: 0.6095
unmapped_requirements: [T-13]
unmapped_requirements_union: 41 rows (T-13, plus 40 INF rows listed in 3.2)
S_scope: 8   # tasks (Task 1 to Task 8)
S_domains: 3   # code, tests, docs
S_dev_density: 0.3905   # 41 unmapped union rows / 105 union rows; missing_implementations_count not computed in this Tier 1 evidence pass (counted 0)
inferred_gt_parsed: true   # 100 > 5, so the Step 1B.2b parse-density guard fires (coverage_degraded: parsed-sparse)
```

S_domains basis, from the file paths the tasklist names: code = `src/superclaude/cli/issue_watch/record.py`, `cycle.py`, `audit.py`, `cli.py` (Tasks 1, 2, 3, 4); tests = `tests/issue_watch/*`, `tests/issue_pipeline/test_discover.py` (Tasks 1, 2, 3, 5, 6); docs = `docs/designs/issue-watcher.md`, `docs/designs/issue-watcher-setup.md`, `./artifacts/pr-body.md` (Tasks 7, 8). No infra path (no CI, Docker or deploy file) and no config path (`pyproject.toml`, YAML settings) is named.

Reading of the numbers. The deterministic density (0.3905) is above the 0.20 escalation line. Of its 41 unmapped rows, 37 are covered on manual reading (test-name rows lost to the `__w13` suffix, or restatements covered by a Constraint line or an acceptance criterion; see the dispositions in 3.2) and 4 are not: T-13 (design-row pointer); INF-001 (framing); INF-095 (final lint/test gate); INF-100 (no open question). On that reading the density is 0.0381. The deterministic figure is left as computed. The parse-density guard (inferred 100 vs parsed 5) fires for a structural reason: the real requirement ids of this spec are `REQ-W13-nnn`, which the regex does not match, and the REQ-82100x block holds the issue criteria, two of which the spec puts out of scope.

**4. Summary**

```yaml
parsed_total: 5
parsed_matched: 4
inferred_count: 100
inferred_matched: 60
union_total: 105
coverage_pct: 0.8000
coverage_pct_union: 0.6095
unmapped_requirements: [T-13]
unmapped_requirements_union: 41 rows (T-13, plus 40 INF rows listed in 3.2)
S_scope: 8   # tasks (Task 1 to Task 8)
S_domains: 3   # code, tests, docs
S_dev_density: 0.3905   # 41 unmapped union rows / 105 union rows; missing_implementations_count not computed in this Tier 1 evidence pass (counted 0)
inferred_gt_parsed: true   # 100 > 5, so the Step 1B.2b parse-density guard fires (coverage_degraded: parsed-sparse)
```

S_domains basis, from the file paths the tasklist names: code = `src/superclaude/cli/issue_watch/record.py`, `cycle.py`, `audit.py`, `cli.py` (Tasks 1, 2, 3, 4); tests = `tests/issue_watch/*`, `tests/issue_pipeline/test_discover.py` (Tasks 1, 2, 3, 5, 6); docs = `docs/designs/issue-watcher.md`, `docs/designs/issue-watcher-setup.md`, `./artifacts/pr-body.md` (Tasks 7, 8). No infra path (no CI, Docker or deploy file) and no config path (`pyproject.toml`, YAML settings) is named.

Reading of the numbers. The deterministic density (0.3905) is above the 0.20 escalation line. Of its 41 unmapped rows, 37 are covered on manual reading (test-name rows lost to the `__w13` suffix, or restatements covered by a Constraint line or an acceptance criterion; see the dispositions in 3.2) and 4 are not: T-13 (design-row pointer); INF-001 (framing); INF-095 (final lint/test gate); INF-100 (no open question). On that reading the density is 0.0381. The deterministic figure is left as computed. The parse-density guard (inferred 100 vs parsed 5) fires for a structural reason: the real requirement ids of this spec are `REQ-W13-nnn`, which the regex does not match, and the REQ-82100x block holds the issue criteria, two of which the spec puts out of scope.
