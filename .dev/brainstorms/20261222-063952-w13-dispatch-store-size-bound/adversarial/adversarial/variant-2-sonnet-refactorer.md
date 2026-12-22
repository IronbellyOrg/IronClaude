# Spec: W13 size bound for the dispatch store (issue 821), refactorer variant

Paths are relative to the worktree root. Every `file:line` was read in this worktree.

## 1. Decision summary

- Only entries that never launched anything may be dropped: state `failed` or `abandoned`, with `launches == 0`, `consumed_at`, `pending_at` and `operation_id` all null, and the issue absent from this cycle's complete discovery list.
- Every other entry stays, whatever its state or age. That includes every `claimed` entry. No rule here can prove a claimed entry is safe to forget (section 2).
- One pure function `record.trim_store(doc, discovered, limit)` runs in `_commit_store` after `prune_consumed_log`, only when the exact serialized bytes exceed 1,048,576.
- It drops all eligible entries or none. There is no byte-target arithmetic, no clock and no new GitHub read.
- No schema bump, no new entry field, no compact tombstone.
- If protected entries alone exceed the limit, nothing more is dropped. One audit warning, `store_size_limit`, reports it each committing cycle.
- A dry run never trims. A trim never touches `consumed_at`, `consumed_log`, `rearmed`, `seen_status` or `considered`.

## 2. Eligibility rule

The proof is the entry's own validated fields, not age and not a finished-looking state. Validation already forces `launches == 1` to carry `consumed_at` and `pending_at` (record.py:235-236) and `failed` to have `launches == 0` (record.py:237-238). `mark_pending` is the only writer of `consumed_at`, `pending_at` and `launches = 1` (record.py:660-669). Its write is saved before the spawn, so no session can exist for an entry that never reached it. The cycle even undoes an unsaved pending write on `budget_exhausted` (cycle.py:1975-1978).

An entry is eligible only when all five clauses hold:

1. `state in {"failed", "abandoned"}`.
2. `launches == 0`, `consumed_at is None`, `pending_at is None`.
3. `operation_id is None`. This clause is defence in depth; no transition breaks it for clause-2 entries.
4. `discovered is not None` and the issue number is not in it. The cycle sets `discovered` only after a complete read; a truncated read stops the cycle (github.py:1416-1417, cycle.py:1333).
5. The entry is not `claimed` (implied by clause 1, stated for the tests).

State by state:

| State | Rule | Why |
|---|---|---|
| `pending` | Keep | In flight; it is the at-most-once record and the launch gate skips it as `already_dispatched` (cycle.py:1613-1614). |
| `launched` | Keep | Lease and marker check decide T-10 (cycle.py:1631-1642). Its `consumed_at` feeds the day cap. |
| `unknown` | Keep | The replay pass reads it with no discovery filter (cycle.py:1997-2001). `reset` is the only exit besides the replay (record.py:546). |
| `failed` | Drop if clauses 1-4 hold | `launches == 0`, so nothing ever started. Loss: the attempt counter restarts at 0. |
| `abandoned`, `pending_at` set (`spawn_error`, `pending_orphan`, `claim_not_observed`) | Keep | A session may exist. The marker guard needs `pending_at` (cycle.py:1631-1634). |
| `abandoned`, no `pending_at` (the `attempts_exhausted` tombstone) | Drop if clauses 1-4 hold | Only `fail` writes it (record.py:616-624). Loss: the stop signal for a poison issue. |
| `claimed` | Keep, always | See below. |

**Why claimed is never dropped.** Four options were weighed.

- (a) "Issue closed plus coordinator finished" fails twice. The cycle never reads a closed issue (discovery is open-only, github.py:291-309), so a proof would need a new per-issue read (G7, github.py:513-523). And nothing on disk says the coordinator finished: the approvals directory never touches `dispatch.json` (approval_record.py:4), and the only `issue_pipeline` reader of the store is `discover.py:396`.
- (b) "Not discovered for N cycles" needs a counter, which is a new field and a schema bump. `considered` is pruned to discovered issues (record.py:1008-1010), so it holds no absence history.
- (c) A coordinator-written tombstone is a new field and a new writer. It is a follow-up that needs an owner decision.
- (d) Is the chosen rule.

Dropping a claimed entry also changes behaviour, not only storage. With the entry, a fresh label approval is skipped as `already_dispatched` and only an Implement move re-arms (cycle.py:1615-1628). Without it, a re-approval after a reopen leaves the old marker earlier than the new `approved_at` (predicates.py:607), so the issue launches a second time. Behaviour would then depend on file size. That is the exact failure the issue forbids.

**Reopen and re-approve for eligible entries.** No block is needed: they never launched, so a new launch is a first launch.

## 3. Trim mechanism

New in `src/superclaude/cli/issue_watch/record.py`:

```python
STORE_SIZE_LIMIT = 1_048_576

def serialize_store(doc: StoreDoc) -> bytes: ...
# json.dumps(_to_raw(doc), sort_keys=True, indent=2, ensure_ascii=True).encode() + b"\n"

@dataclass(frozen=True)
class TrimReport:
    size_before: int
    size_after: int
    dropped: tuple[int, ...]   # issue numbers, ascending
    over_limit: bool           # size_after > limit

def trim_store(doc: StoreDoc, discovered: Collection[int] | None,
               limit: int = STORE_SIZE_LIMIT) -> tuple[StoreDoc, TrimReport]: ...
```

- **One byte source.** `FileStore.save` (record.py:448-456) is changed to call `serialize_store`. The measure and the write are then the same bytes, and the 1 MiB test cannot drift from the file. The `Store` Protocol (record.py:396-409) is unchanged.
- **Trigger.** `size_before = len(serialize_store(doc))`. If `size_before <= limit`, return `(doc, report)` with `doc` the same object and `dropped == ()`. Exactly 1,048,576 bytes is untouched ("above 1 MiB", design FU-11, docs/designs/issue-watcher.md:905).
- **Action.** Above the limit and with `discovered is not None`: build `entries` without every eligible issue, `replace(doc, entries=...)`, measure again.
- **Pure and deterministic.** No clock, no I/O, no input mutation (a `doc -> doc` function, design 7.4, docs/designs/issue-watcher.md:510). Eligibility depends only on the entry and `discovered`. `limit` is the test seam, like `migrations` at record.py:418.
- **Ordering.** Not needed: the rule drops the whole eligible set, and `sort_keys=True` fixes the bytes.
- **Idempotent.** The second pass finds no eligible entry and returns an equal document.
- **Call site.** `cycle.py:_commit_store`, inside `if changed:` (cycle.py:2163-2166), directly after `prune_consumed_log`:

```python
doc = record.prune_consumed_log(doc, now)
keep = None if self.discovered is None else {i.number for i in self.discovered}
doc, report = record.trim_store(doc, keep)
self.doc = doc
self.deps.store.save(self.doc)
self.dirty = False
if report.size_before > record.STORE_SIZE_LIMIT:
    self._warn("store_size_limit", store_bytes=report.size_after,
               trimmed_entries=len(report.dropped))
```

  The warning is added after a successful `save`, so a failed write (caught as `state_dir_unwritable` at cycle.py:2147-2148) never reports a trim that did not happen. `_conclude` writes `self.lines` afterwards (cycle.py:2218-2225).
- **Not called elsewhere.** The mid-cycle `_save` (cycle.py:1045-1050) carries the pending write that must reach disk before a spawn. `reset` and `init-state` do not trim.
- **Dry run.** `_commit` sends a dry run to `_commit_shadow` (cycle.py:2143-2144), which never calls `trim_store` and writes only `dry-run.json`. The real store stays byte-identical.
- **Failed write.** `write_prepared_bytes` is atomic, so the prior file survives (record.py:452-454).

## 4. Outcome when protected entries alone exceed 1 MiB

- `trim_store` returns the document unchanged, with `dropped == ()` and `over_limit == True`. No protected entry is removed, and the watcher does not refuse to save or launch (refusing would halt the watcher over file size and break at-most-once bookkeeping).
- `_commit_store` appends warning `store_size_limit` with `store_bytes` above 1,048,576 and `trimmed_entries` 0, every committing cycle. This follows the per-cycle `discovery_count` warning (cycle.py:1335-1336). Exit code and `healthy` are unchanged.
- Audit surface (small): one `REASON_TABLE` row of kind `warning` (audit.py:121-126), two optional ints `store_bytes` and `trimmed_entries` in the warning key set (audit.py:395-408), `_TYPES` (audit.py:428-436), `_RULES` as `>= 0` (audit.py:510), and the `warning_line` signature (audit.py:641-675).
- A `status` field is not added. One channel is enough; the audit tail is already read by `status`.
- Honest consequence: a store that fills with `claimed` entries is not bounded by this slice. The seed brief's figure of about 619 bytes per entry puts 1 MiB near 1,700 entries. The follow-up needs an owner decision on a durable "complete" proof (option c).

## 5. Interactions

- **Day-cap count.** `day_cap_count` sums `consumed_at` of entries plus `consumed_log` inside `(now - 24 h, now]` (record.py:905-909). Eligible entries have `consumed_at is None`, and `trim_store` never writes `consumed_log`, so the count is equal by construction, including at the 24 h edge (`_in_window`, record.py:895-896). `prune_consumed_log` runs first (record.py:899-902).
- **Implement re-arm.** `rearm` (record.py:929-947) acts only on `claimed`, which is protected. `rearmed` is never touched. `_floor` (cycle.py:1487-1493) and `_undo_rearm` (cycle.py:1578-1603) finish before commit. A re-arm and a trim in the same commit are independent.
- **Unknown-launch replay.** `_recover_unknown` (cycle.py:1982-2001) and `retry_due` (record.py:732-762) need `unknown`, which is protected.
- **Coordinator discovery.** `discover.claims` lists only `claimed` entries (discover.py:216-219) and `build` counts them (discover.py:402). All are protected, so the listing is unchanged.
- **Marker window.** An eligible entry has no `pending_at`, so it already sits in the "no entry" branch, `when > approved_at` (predicates.py:606-607; cycle.py:1658, 1483). Dropping it keeps that branch. Entries with `pending_at` (the `>= pending_at - skew` branch) are all protected.
- **Store lock.** The commit runs inside `with deps.store.lock()` (cycle.py:1163-1165, 1177). `reset` writes under the same lock, so no write is lost.

## 6. Requirements

- **REQ-W13-001 (MUST)** `trim_store` drops only entries meeting all clauses of section 2 and keeps every other entry field-for-field.
- **REQ-W13-002 (MUST)** Size is `len(serialize_store(doc))`, and `FileStore.save` writes exactly those bytes.
- **REQ-W13-003 (MUST)** At or below the limit, `trim_store` returns the input document and an empty `dropped`.
- **REQ-W13-004 (MUST)** With `discovered is None`, nothing is dropped.
- **REQ-W13-005 (MUST)** `day_cap_count(doc, t)` is identical before and after a trim for every `t`.
- **REQ-W13-006 (MUST)** `consumed_log`, `rearmed`, `seen_status`, `considered` and every scalar are unchanged by a trim.
- **REQ-W13-007 (MUST)** `trim_store` is idempotent, never mutates its input and takes no clock.
- **REQ-W13-008 (MUST)** The result passes `validate(_to_raw(...))` and round-trips through `FileStore.load`.
- **REQ-W13-009 (MUST)** The trim runs only in `_commit_store`, after `prune_consumed_log` and before `save`, inside the lock. A dry run writes no real store.
- **REQ-W13-010 (MUST)** If the document is still above the limit after the trim, no other entry is dropped, and warning `store_size_limit` carries `store_bytes` and `trimmed_entries`.
- **REQ-W13-011 (MUST)** A trim never causes a launch that the untrimmed store would block for a previously launched issue. `pending`, `launched`, `unknown`, `claimed` and `abandoned` with `pending_at` always survive.
- **REQ-W13-012 (MUST)** The warning is added only after `save` returns. A failed save leaves the prior file intact.
- **REQ-W13-013 (MUST NOT)** No in-flight concurrency cap, no filesystem allow-list check and no runbook rewrite is added.
- **REQ-W13-014 (SHOULD)** FU-11 (docs/designs/issue-watcher.md:905) and the section 7.5 table are updated to say what is built and what is deferred.

## 7. Acceptance tests

All seed their own store in `tmp_path`; no live store is read.

| Test file | Function | Seeded store and assertion |
|---|---|---|
| `tests/issue_watch/test_record.py` | `test_trim_store_drops_only_proof_carrying_entries_above_one_mib` | About 1,800 entries (eligible `failed` and tombstones, plus one of every protected kind); precondition `len(serialize_store) > 1_048_576`; protected entries equal, eligible gone, size smaller. |
| `tests/issue_watch/test_record.py` | `test_trim_store_leaves_a_store_at_the_limit_untouched` | `limit == len(serialize_store(doc))` returns the same object; `limit - 1` trims. |
| `tests/issue_watch/test_record.py` | `test_trim_store_keeps_an_entry_that_fails_any_clause` | Parametrized: `launches 1`, `consumed_at`, `pending_at`, `operation_id` set; each of `pending`, `launched`, `unknown`, `claimed`, `abandoned` with `pending_at`; a discovered issue. All survive. |
| `tests/issue_watch/test_record.py` | `test_trim_store_with_no_discovery_drops_nothing` | `discovered=None`. |
| `tests/issue_watch/test_record.py` | `test_trim_store_is_idempotent_pure_and_valid` | Twice equals once; input unchanged; result loads. |
| `tests/issue_watch/test_record.py` | `test_trim_store_keeps_the_day_cap_count_at_the_24_hour_boundary` | Protected `consumed_at` at `now - 24 h` and `now - 24 h + 1 s`; count equal at `now` and `now + 1 s`. |
| `tests/issue_watch/test_record.py` | `test_a_protected_only_oversized_store_is_unchanged_and_reports_overflow` | `dropped == ()`, `over_limit`, entries equal. |
| `tests/issue_watch/test_record.py` | `test_save_writes_exactly_the_serialized_bytes` | `FileStore.save`, then file bytes equal `serialize_store`. |
| `tests/issue_watch/test_cycle.py` | `test_an_oversized_store_is_trimmed_at_commit_and_warns__w13` | Real cycle via `_run`; file shrinks; warning has sizes; kept entries intact. |
| `tests/issue_watch/test_cycle.py` | `test_a_dry_run_never_trims_the_real_store__w13` | Store bytes identical, as in the dry-run test at test_cycle.py:5045. |
| `tests/issue_watch/test_cycle.py` | `test_a_failed_save_after_a_trim_keeps_the_prior_file_and_adds_no_warning__w13` | `save` raises `OSError`; file bytes unchanged. |
| `tests/issue_watch/test_cycle.py` | `test_a_trim_never_permits_a_second_launch__w13` | Oversized store; discovered approved issues hold `launched`, `claimed` and `abandoned` entries; `deps.launcher.calls == []`. |
| `tests/issue_watch/test_cycle.py` | `test_the_rearm_still_works_when_the_same_commit_trims__w13` | Reuse `_claimed_run`; day-cap count and `rearmed[n]` as in test_cycle.py:6452-6463. |
| `tests/issue_watch/test_cycle.py` | `test_an_unknown_entry_survives_a_trim_and_is_still_replayed__w13` | Gate-open replay case, oversized store. |
| `tests/issue_watch/test_audit.py` | `test_the_store_size_limit_warning_line_is_valid__w13` | Reason and both keys validate. |
| `tests/issue_pipeline/test_discover.py` | `test_trimming_an_oversized_store_keeps_every_claim_row__w13` | `discover.claims` on the untrimmed and trimmed documents are equal. |

Run: `uv run pytest tests/issue_watch tests/issue_pipeline`, `make lint`, `make test`.

## 8. Risks

| Way the rule could be wrong | Duplicate launch | Hidden claimed work | Lower day cap |
|---|---|---|---|
| Tombstone dropped, issue reopened and re-approved after a person started a session by hand. The new approval is later than the old marker, so the watcher launches. | Possible but low. This equals the behaviour for an issue with no failure history. The tombstone is the one entry whose loss relaxes a launch block. | No | No |
| `failed` entry dropped; attempt counter restarts. | No (nothing ever launched) | No | No |
| Hand-edited store with `launches 0` but a real session. | Possible only by hand edit. Clauses 2 and 3 narrow it. | No | No |
| Discovery list lacks an issue because of a transient GitHub gap. | No; the attempt counter resets. | No | No |
| Clock error or boundary at 24 h. | No | No | No. The trim reads no clock and touches no `consumed_at`. |
| Someone later widens the rule to `claimed`. | Yes (re-approval relaunch, section 2). | Yes (`discover.claims`, discover.py:216-219). | Yes unless `consumed_at` moves to `consumed_log`. | 
| Store above limit with only claimed entries. | No | No | No. Cost is file growth only; the warning shows it. |

## 9. Out of scope

- A new in-flight concurrent-work cap, the sibling filesystem check (W14) and the runbook rewrite (W15).
- Any trim of `claimed` entries, a "complete" tombstone written by the coordinator, and any schema bump or compact entry shape.
- A `status` field, a new CLI verb and any trim of the live store.
- Rotating or capping `audit.jsonl`, which already rotates (audit.py:133).
- Dry-run reporting of a would-be trim.

## 10. Effort estimate

| Piece | Hours |
|---|---|
| `serialize_store`, `FileStore.save` refactor, `trim_store`, `TrimReport` | 2.0 |
| `_commit_store` wiring and warning | 1.0 |
| `audit.py` reason, keys, rules, `warning_line` | 1.5 |
| `test_record.py` tests (8) | 3.0 |
| `test_cycle.py` tests (6) | 3.5 |
| `test_audit.py` and `test_discover.py` tests | 1.5 |
| Design doc rows (FU-11, 7.5) | 0.5 |
| Lint and full test run, fixes | 1.0 |
| **Total** | **14.0** |

## Corrections to the seed brief

- "A closed issue's entry is never read until reopened" holds only for `_examine`. `unknown` entries are replayed with no discovery filter (cycle.py:1997-2001), and `discover.py` and `status` read entries of any issue.
- The claimed per-cycle GitHub read applies only to discovered candidates, and the candidate cap applies (predicates.py:610-616). Not every claimed entry is read every cycle.
- Open question 6 names `recorded`, `instructed`, `acked`, `revoked`. Those are plan-approval states. The adoption row that `discover.py` uses has states `reserved`, `started`, `uncertain` (approval_record.py:44-45). None means "finished", and neither lives in `dispatch.json`.
- The `attempts_exhausted` tombstone is a launch block, not only a record. With it, a re-approval is skipped as `already_dispatched` (cycle.py:1643-1644, 1473-1485). The seed brief's remark about `_reclaim` hides that dropping it relaxes the block.
- Line references checked and correct: record.py:448-456, 899-909, 929-947, 1004-1011; cycle.py:1605-1692, 2150-2166, 2168+; predicates.py:590-607; github.py:291-309.
