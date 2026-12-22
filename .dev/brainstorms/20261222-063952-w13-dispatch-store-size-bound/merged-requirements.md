---
topic: "Issue watcher W13: size bound for the dispatch store (issue 821)"
issue: 821
domain: code
strategy: systematic
depth: standard
adversarial_status: pass
convergence_score: 1.0
seed_brief: seed-brief.md
adversarial_artifacts: adversarial/adversarial/
created: 2026-12-22
---

<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant A (persona architect) -->
<!-- Merge date: 2026-12-22 -->

# Spec: W13 size bound for the issue watcher's dispatch store (issue 821)

<!-- Source: Base (original, modified) — helper and line citations corrected per Change #10 -->
Checked against the code at d865ad2fc in `/home/coder/workspaces/worktrees/IronClaude/issue-821`; every `file:line` refers to that tree. "Design" is `docs/designs/issue-watcher.md`. No live store was read.

## 1. Decision summary

<!-- Source: Base (original, modified) — per Changes #1, #2 and #7 -->
1. Only a launch-free **`failed`** entry may be removed: `launches == 0`; `consumed_at`, `pending_at` and `operation_id` null; `record.backoff_elapsed` true (state checked first); and a complete discovery read (`discovered is not None`; an empty read counts) that lacks the issue.
2. Everything else stays: `pending`, `launched`, `unknown`, `claimed`, every `abandoned` entry (the `attempts_exhausted` tombstone included) and any `failed` entry still in backoff. The tombstone is a launch block (`cycle.py:1643-1644`). No on-disk proof of completion exists, so `claimed` stays (section 2.1).
3. One pure function, `record.trim_store`, runs only in `_commit_store` (inside the lock, never in a dry run), measured on the exact bytes `FileStore.save` writes.
4. Strictly above 1,048,576 bytes it removes every eligible entry at once: deterministic and idempotent.
5. If the store is still above the limit the cycle carries on. Exactly one warning reason, `store_size_limit`, with integer keys `store_bytes` and `trimmed_entries`, is appended after `save` returns when the size before the trim was above the limit.
6. No compaction, schema bump, stored field, `status` key, stored throttle, GitHub read or in-flight counter.
7. Delivery is partial and the pull request says so: real stores are mostly `claimed`, so the trim often frees little, and the 1 MiB acceptance test passes on a synthetic mixed store only. The pull request uses `Refs`, not `Fixes` (REQ-W13-018), and names three owner-visible limits (REQ-W13-019).

## 2. Eligibility rule

<!-- Source: Base (original, modified) — per Change #1 (tombstone protected) and Change #2 (Round 2 consensus: backoff predicate) -->
An entry is eligible only when all of these hold (`record.trim_eligible`, evaluated in this order):

| Clause | Durable proof it rests on |
|---|---|
| 1. `state == "failed"` | It never launched: `fail` runs only from no entry or `failed` (`record.py:610-613`), and validation forbids `launches` 1 on `failed` (`record.py:237-238`). |
| 2. `launches == 0`; `consumed_at`, `pending_at`, `operation_id` null | `mark_pending` alone writes them (`record.py:662-675`), saved before any spawn (design:541-551): no session exists and the day-cap count cannot drop. Defence in depth beside clause 1. |
| 3. `record.backoff_elapsed(entry, now)` is true | An in-backoff entry is a launch refusal now (`in_backoff`, `cycle.py:1645-1646`). The predicate (`record.py:628-635`) needs `attempts < 3` and `now >= updated_at + 10 minutes`; no new constant. It raises `TransitionError` for any state but `failed` (`record.py:633-634`) and `_commit` does not catch that, so clause 1 MUST come first. |
| 4. `discovered is not None` and the issue is absent | `self.discovered` is set only after a successful read (`cycle.py:1333`); a truncated read stops the cycle (`cycle.py:1331`) and discovery fails closed at 100 results (`github.py:747-748`, `1416-1417`). An empty read sets `()` (`cycle.py:1332-1333`) and counts as complete. |

Absence shows only that `_examine` will not read the entry this cycle (closed, unlabelled or unassigned, `github.py:291-309`; or an empty read after a renamed label or changed login). It is a selection guard; the entry's fields are the safety proof.

State by state:

- **pending, launched**: kept. Write-ahead record, lease and marker window (`cycle.py:1613-1614`, `1631-1642`); `consumed_at` feeds the day cap.
- **unknown**: kept. Replayed with no discovery filter (`cycle.py:1997-2001`); only `reset N` removes it (`record.py:546`, `912-926`).
- **failed**: eligible only under all four clauses. In backoff, or with 3 or more attempts (hand-edited; `record.py:201-202`, `635`), it stays. The loss is the attempt count (section 5).
- **abandoned**: all stay. `spawn_error`, `pending_orphan` and `claim_not_observed` carry `pending_at` and `launches` 1 (`record.py:817-857`), a person's `reset N --forfeit-guarantee` decision (design:486, 506). The `attempts_exhausted` tombstone is launch-free but is a launch block: `cycle.py:1643-1644` sends it to `_reclaim`, which claims or skips and never launches (`cycle.py:1473-1485`); only a person's `reset` removes it (T-13, design:506).
- **claimed**: kept (section 2.1).

### 2.1 Why claimed entries are never trimmed

<!-- Source: Variant B (persona refactorer), Section 2 ("Why claimed is never dropped") and Variant C, Section 5 (completion evidence) — merged per Change #8 -->
Four ways to retire a `claimed` entry were weighed.

- **(a) Issue closed plus coordinator finished.** The cycle never reads a closed issue (discovery is open-only, `github.py:291-309`), so a proof needs a new per-issue read (G7, `github.py:513-523`). Nothing on disk says the coordinator finished: approvals never touch `dispatch.json` (`approval_record.py:4`) and hold only approval and adoption states (`approval_record.py:44-45`); `complete.py` never opens the store and writes no retirement receipt (`complete.py:425-469`); the only `issue_pipeline` reader is `discover.py:396`.
- **(b) Not discovered for N cycles.** Needs a counter: a new field and a schema bump. `considered` is pruned to discovered issues (`record.py:1008-1010`), so it holds no absence history.
- **(c) A coordinator-written tombstone.** A new field and writer: a follow-up that needs an owner decision.
- **(d) Never trim `claimed`.** The chosen rule.

Dropping one would also change behaviour. With the entry, a fresh label approval is skipped as `already_dispatched` and only an Implement move re-arms (`cycle.py:1615-1628`). Without it, re-approval after a reopen leaves the old marker earlier than the new `approved_at` (`predicates.py:605-607`) and the issue launches a second time. The coordinator also lists `claimed` entries (`discover.py:216-219`, `402`). Behaviour would then depend on file size.

### 2.2 Reopen and re-approve

<!-- Source: Base (original, modified) — per Changes #1 and #10 (INV-025) -->
An eligible `failed` entry never launched, so a later launch is a first launch. A past-backoff `failed` entry falls through to the launch checks exactly as no entry does (`cycle.py:1645` to `1692`). That is read from the code, not from design:545 (a crash-point table row), and holds only at the moment of the decision with a clock that does not go backwards. It is not true of the tombstone, which is why the tombstone is protected.

## 3. Trim mechanism

<!-- Source: Base (original, modified) — per Change #4 (`serialize_store` from Variant B; INV-007, INV-008) -->
### 3.1 Functions

New in `record.py` (standard library only; times are `now` parameters, `record.py:3-7`):

```python
STORE_SIZE_LIMIT = 1_048_576

def serialize_store(doc: StoreDoc) -> bytes: ...
def trim_eligible(entry: Entry, discovered: frozenset[int] | None, now: datetime) -> bool: ...
def trim_store(
    doc: StoreDoc,
    discovered: frozenset[int] | None,
    now: datetime,
    limit: int = STORE_SIZE_LIMIT,
) -> tuple[StoreDoc, tuple[int, ...], int]: ...
```

- **`serialize_store`** is the body of `FileStore.save` (`record.py:452-454`), moved out; `save` calls it, so the measured and written bytes have one source. The `Store` Protocol (`record.py:396-409`) is unchanged.
- **`trim_store`**: `size = len(serialize_store(doc))`. If `size <= limit` (exactly 1 MiB is untouched; design:905) or `discovered is None`, return `(doc, (), size)` with the same object. Otherwise remove every `trim_eligible` entry and return the new document (via `replace`, design:510), the removed numbers ascending, and the re-measured size. No other field changes; no I/O, no input mutation, no ordering policy; a second call removes nothing. It is recorded as row T-16 in design section 7.4.
- **`trim_eligible`** is an internal predicate for the parametrized test, not an extension seam.

### 3.2 Call site

<!-- Source: Variant B (persona refactorer), Sections 3 and 4 — merged per Changes #3 and #4 (INV-008, INV-013) -->
`_commit_store` (`cycle.py:2150-2166`), inside `if changed:`, after `prune_consumed_log`:

```python
doc = record.prune_consumed_log(doc, now)
numbers = None if self.discovered is None else frozenset(i.number for i in self.discovered)
doc, removed, size = record.trim_store(doc, numbers, now)
self.doc = doc
self.deps.store.save(self.doc)
self.dirty = False
if removed or size > record.STORE_SIZE_LIMIT:
    self._warn("store_size_limit", store_bytes=size, trimmed_entries=len(removed))
```

- **The argument is numbers.** `self.discovered` is a tuple of `DiscoveredIssue` objects (`cycle.py:1002`). Unconverted, every issue counts as absent, including issues discovered this cycle (for example past `MAX_CANDIDATES = 10`, `cycle.py:34`, `1260`).
- **Warning rule.** Removal happens only above the limit, so "`removed` is non-empty or the size after the trim is above the limit" equals "size before the trim above the limit". `store_bytes` is the size after the trim.
- **After the save.** A failed save (`state_dir_unwritable`, `cycle.py:2147-2148`) never logs a trim that did not land; `_conclude` appends the lines (`cycle.py:2200-2225`).
- **The clock.** `now` is the commit-time read (`cycle.py:2154`); boundary tests control it.

### 3.3 Dry run, failed writes and other saves

<!-- Source: Base (original, modified) — per Change #6 (Variant C, Section 7) -->
- **Dry run.** `_commit` sends it to `_commit_shadow`, never to `_commit_store` (`cycle.py:2143-2146`): no trim, no warning, no "would trim" report.
- **Failed write.** `FileStore.save` writes a temporary file, syncs it, replaces the target atomically, and only then runs `os.chmod` and the directory sync (`record.py:454-456`; `swarm/atomic.py:22-38`). A failure before the replace keeps the old bytes and logs no warning. A later `chmod` or directory-sync failure can leave the trimmed file with no warning line. No whole-save rollback is promised.
- **Other saves** do not trim: the write-ahead `pending` save (`cycle.py:1970`), the budget undo save (`cycle.py:1977`), the migration save (`cycle.py:1272`) and `reset`. A crash after the `pending` save leaves an over-limit file until the next saving cycle.

## 4. Outcome when protected entries alone exceed 1 MiB

<!-- Source: Variant B (persona refactorer), Section 4 — merged per Change #3 (INV-018) -->
The store is saved above the limit; the exit code and `healthy` do not change. Every saving cycle whose size before the trim was above 1,048,576 bytes writes one `store_size_limit` warning, like the per-cycle `discovery_count` warning (`cycle.py:1335-1336`; `audit.py:121`). Stopping would make nothing safer; a few MiB costs only I/O (`record.py:434`, `452-456`).

**No throttle.** Writing once a day needs the last size or time stored (a schema change) or an audit read inside the cycle; both are rejected. The log rotates at 5 MiB with 4 old files (`audit.py:133-134`); `status` reads a 256 KiB tail (`audit.py:143`, `276-287`), so each line shortens that window and a cut window shows as `limited` (`cycle.py:2406-2409`). No `status --json` key is added: it would widen the design 10.2 contract and cost a full serialization per read-only poll.

**Audit surface.** The audit module is a closed table, so the reason needs all of:

- one `REASON_TABLE` row of kind `warning` (`audit.py:121-126`);
- integer keys `store_bytes` and `trimmed_entries` in the warning key set (`audit.py:395-408`), `_TYPES` (`412-437`) and `_RULES` as `>= 0` (beside `510`);
- the `warning_line` signature (`audit.py:641-656`), which has fixed keyword parameters and gains `store_bytes: int | None` and `trimmed_entries: int | None`; omitting them raises `TypeError` through `cycle.py:1052-1062`;
- the pin tests in `tests/issue_watch/test_audit.py` (`len(REASON_TABLE)` and the exact table, lines 263-298).

**Why a malformed line matters.** `audit.line` raises `ValueError` for a key outside the warning key set (`audit.py:395-408`, `544-546`) or a type or rule failure (`519-531`). `_commit` catches only `OSError` (`cycle.py:2147`), so the error escapes, the CLI exits `cycle_crashed` with code 1 (`cli.py:138-144`), `_conclude` never runs, and every decision line, the cycle line and the `launched: N` line (`cli.py:147-149`) are lost, although the store is already saved. A full-cycle test asserts a valid `store_size_limit` line followed by the cycle line.

## 5. Interactions

<!-- Source: Base (original, modified) — per Changes #7 and #10 (INV-001, INV-002, INV-022) -->
- **Day-cap count** (`record.py:905-909`): only entries with `consumed_at is None` go and `consumed_log` is untouched, so `day_cap_count` is identical before and after for every `now`, including exactly 24 h and one second before (`record.py:895-896`), and duplicate `consumed_log` timestamps stay. `prune_consumed_log` runs first (`record.py:899-902`).
- **Re-arm and `rearmed` floors** (`cycle.py:1527-1576`, `record.py:929-947`): re-arm acts only on `claimed`. The trim never edits `rearmed` (`record.py:966-970`); a surviving floor still raises the marker floor (`cycle.py:1487-1493`). `_undo_rearm` and `set_considered` finish before the trim (`cycle.py:1578-1603`, `2156-2158`).
- **Unknown replay**: reads `unknown` entries only (`cycle.py:1997-2001`), never eligible.
- **Coordinator discovery** (`discover.py:201-228`, `396-403`): reads only `claimed` entries, so its lists and counts are unchanged. It loads without the lock; the atomic replace shows it the old or the new file (`record.py:454`).
- **Marker window** (`predicates.py:590-607`): an eligible entry has no `pending_at`, so it is already in the "no entry" branch (`cycle.py:1658`, `1483`).
- **Retry policy (owner-visible).** Removing a `failed` entry restarts its attempt count. Untrimmed, attempts 2 plus one more pre-launch failure (`cycle.py:1878`, `1886`) becomes the tombstone (`record.py:614-623`) and never launches; trimmed, the same failure gives attempts 1 and the issue reaches the launch path after 10 minutes. No block that exists at deletion is removed, but a future one can be postponed.
- **Clock (owner-visible).** Backoff is recomputed from the wall clock (`record.py:635`; `cycle.py:1014-1015`) and skew is only warned about (`cycle.py:1295-1300`). Safety holds at the moment of deletion and assumes the clock does not go backwards; if it does, a returning issue can make a first launch inside its backoff, not a duplicate launch.
- **Audit log (owner-visible).** The warning carries a count, not issue numbers (INV-022).
- **Store lock** (`record.py:458-497`): `_commit` runs inside `deps.store.lock()` (`cycle.py:1163-1177`), as does `reset` (`cli.py:503-504`); trim and save are one locked read-modify-write, covered by the existing `test_lock_held_is_exit_75_with_zero_calls_and_one_line__fr017_fr020`.
- **Status and sweep loop**: only the `status` count of `failed` can drop (`cycle.py:2534-2536`); the dispatcher reads `pending`, `launched`, `unknown` (`dispatch.py:101`, `235-236`).

## 6. Requirements

<!-- Source: Base (original, modified) — per Changes #1 to #7 (Variant C, Section 6; Round 2 consensus) -->
- **REQ-W13-001 (MUST)**: `record.serialize_store(doc)` returns exactly the bytes `FileStore.save` writes, and `save` uses it.
- **REQ-W13-002 (MUST)**: `STORE_SIZE_LIMIT == 1_048_576`; `trim_store` removes an entry only when `len(serialize_store(doc)) > limit`. A store of exactly 1,048,576 bytes is untouched.
- **REQ-W13-003 (MUST)**: `trim_eligible` is true only when every clause of section 2 holds, with the state checked before `backoff_elapsed`, so no state raises `TransitionError`.
- **REQ-W13-004 (MUST NOT)**: `trim_store` removes a `pending`, `launched`, `unknown` or `claimed` entry; any `abandoned` entry (the `attempts_exhausted` tombstone included); a `failed` entry whose `backoff_elapsed` is false; any entry with `launches == 1` or a non-null `consumed_at`, `pending_at` or `operation_id`; or any issue in the discovered set.
- **REQ-W13-005 (MUST)**: with `discovered is None`, nothing is removed; an empty frozenset counts as complete. The call site passes `frozenset(i.number for i in self.discovered)`, not the `DiscoveredIssue` objects.
- **REQ-W13-006 (MUST)**: `trim_store` is pure, does not mutate its input, reads no clock (it takes `now`), and returns the same object when nothing is removed.
- **REQ-W13-007 (MUST)**: `trim_store` is idempotent and deterministic; `removed` is ascending.
- **REQ-W13-008 (MUST)**: `day_cap_count(doc, now)` is equal before and after a trim, at `now` exactly 24 h after a `consumed_at`, one second before, and with duplicate `consumed_log` timestamps.
- **REQ-W13-009 (MUST)**: the trim runs only in `_commit_store`, inside the store lock, after `prune_consumed_log`, and never in a dry run or another save.
- **REQ-W13-010 (MUST)**: only `entries` changes; `considered`, `consumed_log`, `seen_status`, `rearmed` and the scalar fields are untouched.
- **REQ-W13-011 (MUST)**: exactly one warning reason, `store_size_limit`, with integer keys `store_bytes` (size after the trim) and `trimmed_entries`, is appended after `save` returns whenever the size before the trim was above 1,048,576 bytes, with no stored field, `status` key or throttle and no change to the exit code.
- **REQ-W13-012 (MUST)**: the audit surface of section 4 is complete (`REASON_TABLE` row, key set, `_TYPES`, `_RULES`, `warning_line` signature, pin tests), so a malformed `store_size_limit` line cannot occur.
- **REQ-W13-013 (MUST)**: a store above the limit with no eligible entry is saved intact, one `store_size_limit` line with `trimmed_entries` 0 is written, and the exit code is unchanged.
- **REQ-W13-014 (MUST)**: no trim causes a launch that the untrimmed store refuses at the moment of deletion. With a fixed clock, the first cycle in which a removed issue returns makes the same launcher calls as the untrimmed store, and every protected entry still blocks its launch.
- **REQ-W13-015 (MUST)**: coordinator discovery lists the same `claimed` entries before and after a trim.
- **REQ-W13-016 (MUST)**: a write that fails before the atomic replace leaves the old bytes and logs no warning; no whole-save rollback is promised for a later `chmod` or directory-sync failure.
- **REQ-W13-017 (MUST)**: the trimmed store passes `validate(_to_raw(...))` and round-trips through `FileStore.load`.
- **REQ-W13-018 (MUST)**: the pull request body names issue 821 with `Refs`, never `Fixes`, and carries this sentence: "This change removes only launch-free `failed` entries that are past their backoff and absent from a complete discovery read. It does not bound a store made of `claimed`, `launched`, `unknown` or `abandoned` entries (the `attempts_exhausted` tombstone included), which keeps growing and is reported by the `store_size_limit` warning. The 1 MiB acceptance test passes on a synthetic mixed store, not on any real store." The change MUST NOT be described as bounding a `claimed`-heavy store.
- **REQ-W13-019 (MUST)**: the pull request body names three owner-visible limits: removing a `failed` entry restarts its attempt count, which can postpone a later `attempts_exhausted` block; safety holds at the moment of deletion and assumes the clock does not go backwards; the audit log carries only the count of removed entries, not their issue numbers.
- **REQ-W13-020 (SHOULD)**: design section 7.4 (the transitions table, not 7.5) gains row T-16, and FU-11 (`docs/designs/issue-watcher.md:905`) reads "partly built by issue 821: launch-free `failed` entries trimmed above 1 MiB; every other state unbounded pending a durable completion record, which needs an owner decision". The follow-up issue is named in the text, not filed.
- **REQ-W13-021 (MUST NOT)**: the change adds a stored field, schema bump, compaction, `status` key, stored throttle, per-issue audit line, in-flight cap, sibling filesystem check (W14) or runbook rewrite (W15).

## 7. Acceptance tests

<!-- Source: Base (original, modified) — per Change #5 (Variant C, Section 7; Variant B, Section 7; INV-001, 002, 007, 008, 010, 011, 018, 023) -->
Helpers: `entry_raw` (`tests/issue_watch/test_record.py:88`), `doc_of` (`:1017`), `doc_in` (`:1030`), `tmp_state` (`tests/issue_watch/conftest.py:250`), `_run` and `_seed_doc` (`tests/issue_watch/test_cycle.py:1882`, `3108`). Each test asserts its own size precondition. Padding goes through a valid field (the absolute `launch_cwd` of a protected entry, `record.py:209`) and every store loads through `FileStore.load` first. The tests are proposed, not executed.

### 7.1 `tests/issue_watch/test_record.py`

| Test | Seeds and asserts |
|---|---|
| `test_serialize_store_is_the_exact_saved_bytes__w13` | saved file equals `serialize_store(doc)` (REQ-001) |
| `test_store_size_limit_is_one_mib__w13` | constant pin (REQ-002) |
| `test_trim_threshold_is_strict_at_byte_exact_stores__w13` | stores of 1,048,575, 1,048,576 and 1,048,577 bytes, each with an otherwise-eligible entry; only the last is trimmed (REQ-002, 006) |
| `test_trim_eligible_by_state_and_fields__w13` | parametrized: all states, every `abandoned` reason, the tombstone, an in-backoff `failed`, attempts 3, each protecting field; true only for the eligible entry, no state raises (REQ-003, 004) |
| `test_trim_backoff_boundary__w13` | `updated_at + 10 minutes` minus one second kept, exactly at it eligible (REQ-003, 004) |
| `test_trim_discovery_guard__w13` | `None` removes nothing; an empty `frozenset` removes every eligible entry only; a discovered issue survives (REQ-004, 005) |
| `test_trim_over_a_mixed_store_keeps_every_protected_entry__w13` | synthetic store above the limit (about 1,200 `claimed`, 50 of each other protected kind, 600 eligible); protected keys survive, result under the limit (REQ-004, 007) |
| `test_trim_is_pure_idempotent_and_deterministic__w13` | `deepcopy`, reversed insertion order, second call removes nothing (REQ-006, 007) |
| `test_trim_keeps_the_day_cap_count_at_the_24_h_boundary__w13` | times at `now - 24 h` and `+ 1 s`, repeated timestamps (REQ-008) |
| `test_trim_changes_only_entries__w13` | other fields equal (REQ-010) |
| `test_trim_over_a_store_with_nothing_eligible_returns_it_whole__w13` | same object, `removed == ()` (REQ-013) |
| `test_a_trimmed_store_validates_and_loads__w13` | `validate` and `FileStore.load` round trip (REQ-017) |

### 7.2 `tests/issue_watch/test_cycle.py`

| Test | Asserts |
|---|---|
| `test_a_cycle_over_the_limit_trims_and_warns_once__w13` | saved keys; `audit.jsonl` holds one valid `store_size_limit` line, then the cycle line (REQ-009, 011, 012) |
| `test_a_discovered_past_backoff_failed_entry_survives_a_trim__w13` | a discovered, past-backoff `failed` entry not examined (past `MAX_CANDIDATES`) survives (REQ-005) |
| `test_an_empty_discovery_read_trims_eligible_entries__w13` | `discovered == ()`: eligible go, protected stay (REQ-005) |
| `test_a_trim_launches_nothing_for_protected_entries__w13` | discovered `claimed`, `launched`, `unknown`, tombstone and `pending_orphan` entries plus bulk eligible ones; no launcher call (REQ-004, 014) |
| `test_the_first_returning_cycle_makes_the_same_launcher_calls__w13` | paired trimmed and untrimmed stores, fixed clock (REQ-014) |
| `test_the_attempt_count_restart_is_the_documented_difference__w13` | attempts 2, trim, return, one more pre-launch failure: attempts 1, not the tombstone (REQ-019) |
| `test_a_clock_rollback_after_a_trim_pins_the_documented_behaviour__w13` | removal at 10:10, rediscovery at 10:09; asserts the documented first launch, not equality (REQ-019) |
| `test_a_dry_run_over_the_limit_writes_no_store__w13` | `dispatch.json` byte-identical, no warning (REQ-009) |
| `test_the_rearm_still_works_after_a_trim__w13` | Implement move re-arms and launches once; day cap unchanged (REQ-014) |
| `test_the_unknown_replay_still_runs_after_a_trim__w13` | `gate_open` fixture; the `unknown` entry is replayed (REQ-004) |
| `test_a_protected_only_store_over_the_limit_warns_and_exits_as_before__w13` | one line with `trimmed_entries` 0, same exit code (REQ-011, 013) |
| `test_a_failed_save_before_the_replace_keeps_the_old_file_and_logs_no_warning__w13` | patched `write_prepared_bytes` raises; old bytes, `state_dir_unwritable`, no warning (REQ-016) |

The existing lock test (`test_cycle.py:2170`) covers the lock (REQ-009); no new lock test is added.

### 7.3 Other test files

| Test | Asserts |
|---|---|
| `tests/issue_pipeline/test_discover.py`: `test_claims_are_identical_before_and_after_a_trim__w13` | the pending list is equal before and after (REQ-015) |
| `tests/issue_watch/test_audit.py`: `test_store_trim_warnings_are_closed_reasons_with_int_fields__w13` | reason and both keys validate; the table pins include the new row (REQ-011, 012) |

## 8. Risks

<!-- Source: Base (original, modified) — per Change #9 (Variant C, Section 8; INV-001, 002, 008, 018, 022) -->
| Risk | Probability | Impact | Guard and test |
|---|---|---|---|
| A `launches == 0` entry whose spawn had started | Low: `pending` is saved before any spawn (design:541-551) | Duplicate launch | Clause 2; eligibility test |
| A protected entry (tombstone, `claimed`, `abandoned` with `pending_at`) is let through | Low: state clause first, table pinned; a leftover tombstone mention in the text is Medium | Duplicate launch after reopen (`predicates.py:605-607`), hidden claimed work, lowered day cap | REQ-004; eligibility test |
| A `failed` entry removed inside its backoff, or `backoff_elapsed` called before the state check | Low: one predicate, but wrong order crashes every over-limit cycle | Launch inside a backoff, or `TransitionError` crash | State-first order; boundary test |
| The attempt count restarts (INV-001) | High: it happens on every removal | A later `attempts_exhausted` block is postponed | Pull request names it (REQ-019); multi-cycle test |
| The clock moves backwards (INV-002) | Low: only skew warnings exist, no rollback case is known | First launch inside a backoff, not a duplicate | Documented limit; rollback test |
| `discovered` passed as `DiscoveredIssue` objects (INV-008) | Medium: the type error is silent | Entries of issues discovered this cycle removed | `frozenset` of numbers; survival test |
| Malformed or unregistered warning (INV-018) | Medium: closed table, fixed `warning_line` parameters, pins | Crash after the save; all audit lines and `launched: N` lost | REQ-012; full-cycle warning test |
| Audit volume, one line per saving cycle | High: every healthy cycle saves (`cycle.py:2160-2162`) | Shorter `status` window, more `limited`; no safety effect | Same rate as `discovery_count`; rotation |
| Empty or failed discovery read | Low for failure (`None` removes nothing); Medium for an empty read after a renamed label | Attempt counts restart; no blocking entry lost | REQ-005; empty-read test |
| Trim outside the lock or in a dry run | Low: called only in `_commit_store` | Lost concurrent entry, or a real store written in a dry run | REQ-009; dry-run test |
| Reader takes the change as bounding a `claimed`-heavy store | Medium: real stores are mostly `claimed` | A false completion claim | REQ-018; `Refs`; FU-11 text |
| Stored field, `status` key or throttle creeps in | Low: each needs a schema bump or owner decision | Schema change | REQ-021 |

## 9. Out of scope

<!-- Source: Base (original, modified) — per Changes #1 to #4 -->
- Any trim of `claimed`, `launched`, `unknown` or `abandoned` entries (the tombstone included), and any completion record or tombstone file that would allow one: a follow-up needing a schema or file decision, named and not filed.
- Compaction into a smaller entry shape (`_ENTRY_KEYS`, `record.py:147`; needs schema 4).
- An in-flight cap, the sibling filesystem check (W14), the runbook rewrite (W15).
- A `status --json` field, a dry-run "would trim" report, per-issue audit lines, a stored throttle.
- Trimming in `reset`, migration or write-ahead saves; reading or changing any live store.
- Rejected designs: an entry-age clause (a 24-hour minimum age with a `TRIM_MIN_AGE` constant), replaced by `backoff_elapsed`; a `TrimReport` type, replaced by a tuple; two warnings (`store_trimmed`, `store_over_bound`), replaced by one `store_size_limit`.

## 10. Effort estimate

<!-- Source: Base (original, modified) — re-estimated per Change #11 -->
| Piece | Hours |
|---|---|
| `record.py`: `serialize_store`, `trim_eligible`, `trim_store`, `save` refactor | 1.5 |
| `cycle.py`: `_commit_store` hook and warning | 0.5 |
| `audit.py`: reason, keys, types, rules, `warning_line` | 1.0 |
| `test_record.py` (12 tests) | 3.0 |
| `test_cycle.py` (12 tests) | 3.5 |
| `test_audit.py` and `test_discover.py` (2 tests, pin updates) | 0.75 |
| Design rows: T-16 and FU-11 | 0.5 |
| `uv run pytest tests/issue_watch tests/issue_pipeline`, `make lint`, `make test`, fixes | 1.0 |
| **Total** | **11.75** |

The claim summary's 5-hour estimate covered the unsplit trim. The work stays inside the watcher, with no schema migration, so the claim rubric's complex classification does not apply.

## Corrections to the seed brief

<!-- Source: Base (original, modified) — merged with Variant B, Corrections, per Changes #8 and #10 -->
- "Watcher-only change: `record.py`, the commit point in `cycle.py`, and tests" is too narrow: the audit reason also needs `audit.py` (`121-126`, `395-408`, `412-437`, `641-656`) and the pins in `tests/issue_watch/test_audit.py`.
- Candidate (a) "the coordinator has finished it" has no on-disk source. Approval rows hold `recorded`, `instructed`, `acked`, `revoked`, and the adoption row `reserved`, `started`, `uncertain` (`approval_record.py:44-45`); none means "finished" and none lives in `dispatch.json`. The `--run` link is an instruction to the agent (`WORKER-CONTRACT.md:478`).
- The discovery filter is incomplete as stated: it also fails closed at 100 results (`github.py:747-748`, `1416-1417`), `self.discovered` stays `None` on any failure (`cycle.py:1331-1333`), and a successful empty read sets `()`.
- "A closed issue's entry is never read until reopened" holds only for `_examine`: `unknown` entries are replayed with no discovery filter (`cycle.py:1997-2001`), and `discover.py` and `status` read entries of any issue. Not every `claimed` entry is read each cycle either: the candidate cap applies (`predicates.py:610-616`).
- The `attempts_exhausted` tombstone is a launch block, not only a record (`cycle.py:1643-1644`, `1473-1485`); the seed's `_reclaim` remark hides that removing it relaxes the block.
- "A past-backoff `failed` entry is treated like no entry" rests on `cycle.py:1645`, not on design:545 (a crash-point row), and only at the moment of the decision.