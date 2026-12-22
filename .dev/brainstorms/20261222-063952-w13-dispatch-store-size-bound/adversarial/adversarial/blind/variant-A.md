# Spec: W13 size bound for the issue watcher's dispatch store (issue 821)

Persona: architect. Source: `seed-brief.md`, checked against the code at d865ad2fc in `/home/coder/workspaces/worktrees/IronClaude/issue-821`, which every `file:line` refers to. No live store was read.

## 1. Decision summary

1. Only **launch-free** entries may go: state `failed` or `abandoned` with `launches == 0` and null `consumed_at`, `pending_at` and `operation_id`; issue absent from this cycle's complete discovery; `updated_at` at least 24 hours old.
2. `pending`, `launched`, `unknown`, `claimed`, and `abandoned` with a `pending_at` are never trimmed. No on-disk proof of coordinator completion exists, so `claimed` stays protected.
3. One pure function, `record.trim_entries`, called only in `_commit_store` (inside the lock, never in a dry run), measured on the exact bytes `FileStore.save` writes.
4. Strictly above 1,048,576 bytes it drops every eligible entry at once: deterministic, idempotent, no partial-ordering policy.
5. Still over the bound: the cycle carries on and writes a `store_over_bound` warning line with the byte count. The watcher never stops for size.
6. No compaction, no schema bump, no GitHub read, no in-flight counter.
7. Expectation: real stores are mostly `claimed`, so the trim often frees little; the warning is the honest outcome until a durable completion proof exists. `trim_eligible` is the single seam where that proof would later be added.

## 2. Eligibility rule

An entry is eligible only when **all** of these hold (`record.trim_eligible`):

| Clause | Durable proof it rests on |
|---|---|
| `state in {"failed", "abandoned"}` | `claimed` is terminal and read by the coordinator (`issue-watcher.md:487`, `discover.py:216-219`); the other states guard a launch that may be in flight. |
| `launches == 0`, `consumed_at is None`, `pending_at is None` | The write order saves `pending` (setting `launches` 1, `consumed_at`, `pending_at`) before any spawn (`record.py:662-675`, `issue-watcher.md:541-551`). All three null means no spawn ever started for this entry, so no launch can be duplicated and the day-cap count cannot drop. |
| `operation_id is None` | No Orca operation id was ever recorded, so nothing can be replayed or reported as a retry. |
| issue not in this cycle's discovered set, and that set is not None | `self.discovered` is set only after a successful discovery (`cycle.py:1328-1333`), and discovery fails closed at 100 or more results (`github.py:747-748`, `1416-1417`). Absent means closed, unlabelled or unassigned (`github.py:291-309`), so `_examine` will not read the entry until a person brings the issue back. |
| `now - updated_at >= 24 h` | A discovery that flaps (an issue briefly missing from the list) can reset an attempt count at most once a day. |

State by state:

- **pending**: kept. Write-ahead record of a launch in progress; the sweep turns it into `pending_orphan` (`record.py:844-845`); `_examine` skips it (`cycle.py:1613-1614`).
- **launched**: kept. Carries the lease and the `pending_at` marker window (`cycle.py:1631-1642`).
- **unknown**: kept. Read by the replay pass (`cycle.py:1997-2001`); only `reset N` removes it (`record.py:546`, `912-926`).
- **failed**: eligible. It never launched: `fail` runs only from no entry or `failed` (`record.py:610-613`) and validation forbids `launches` 1 (`record.py:237-238`). Dropping it loses only the attempt count and backoff.
- **abandoned**: eligible only as `attempts_exhausted` (no `pending_at`, `launches` 0). `spawn_error`, `pending_orphan` and `claim_not_observed` carry `pending_at` and `launches` 1 (`record.py:817-857`); removing those is the person's `reset N --forfeit-guarantee` decision (`issue-watcher.md:486`, `506`).
- **claimed**: kept. The coordinator lists it (`discover.py:201-228`, `402`) and `complete --run` is copied from it (`WORKER-CONTRACT.md:478`). No durable "done" proof exists: approval rows have only approval and adoption states (`approval_record.py:44-45`), and `complete.py` never touches the store.

Open question 2 (reopen and re-approve): a trimmed entry never launched, so a launch after the issue returns is its first. The real hazard, an old marker earlier than a fresh approval (`predicates.py:605-607`), applies only to `claimed`, which is never trimmed.

## 3. Trim mechanism

New in `record.py` (standard library only, no clock read, matching the module rule at `record.py:3-7`):

```python
MAX_STORE_BYTES = 1_048_576
TRIM_MIN_AGE = DAY_CAP_WINDOW  # 24 h, reused rather than a new constant value

def serialize(doc: StoreDoc) -> bytes: ...
def trim_eligible(entry: Entry, discovered: frozenset[int], now: datetime) -> bool: ...
def trim_entries(
    doc: StoreDoc,
    discovered: Iterable[int] | None,
    now: datetime,
    *,
    limit: int = MAX_STORE_BYTES,
) -> tuple[StoreDoc, tuple[int, ...], int]: ...
```

- **`serialize`** is the body of `FileStore.save` today (`record.py:452-454`) moved out; `save` calls it, so measured and written bytes come from one place.
- **`trim_entries`**: `size = len(serialize(doc))`. If `size <= limit` (exactly 1 MiB is untouched) or `discovered is None`, return `(doc, (), size)` with the same object. Else remove every `trim_eligible` entry and return the new doc, the removed numbers ascending, and the re-measured size. No other field changes.
- **Ordering and determinism**: all eligible entries go in one step, so no "which first" policy. The result depends only on the arguments; `sort_keys=True` makes the bytes stable (`issue-watcher.md:527`).
- **Idempotence**: afterwards nothing is eligible, so a second call returns its input and `()`.
- **Purity**: a new `StoreDoc` via `replace`, like every transition (`issue-watcher.md:510`); recorded as row T-16 in design section 7.4.
- **Call site**: `_commit_store` (`cycle.py:2150-2166`), inside `if changed:`, after `prune_consumed_log`:

```python
doc = record.prune_consumed_log(doc, now)
numbers = None if self.discovered is None else [i.number for i in self.discovered]
doc, removed, size = record.trim_entries(doc, numbers, now)
self.doc = doc
self.deps.store.save(self.doc)
self.dirty = False
if removed:
    self._warn("store_trimmed", trimmed=len(removed), store_bytes=size)
if size > record.MAX_STORE_BYTES:
    self._warn("store_over_bound", store_bytes=size)
```

The warnings are appended after the save, so a failed save (`OSError`, turned into `state_dir_unwritable` at `cycle.py:2147-2148`) never logs a trim that did not land. `_conclude` appends the lines after `_commit` (`cycle.py:1163-1177`, `2200-2225`).
- **Dry run**: `_commit` sends a dry run to `_commit_shadow` and never to `_commit_store` (`cycle.py:2143-2146`), so a dry run neither trims nor warns. No "would trim" report is added.
- **Other saves are not trimmed**: the write-ahead `pending` save (`cycle.py:1970`) adds at most one entry before the final commit; the migration save and `reset` never add one.

## 4. Outcome when protected entries alone exceed 1 MiB

The store is saved above the bound; exit code and cycle reason do not change. Every saving cycle while over the bound writes one `store_over_bound` warning with `store_bytes`, the same pattern as the repeated exit-0 `discovery_count` warning (`audit.py:121`). Reason: every protected entry serves at-most-once, the day cap or coordinator discovery, so stopping would end launches without making anything safer; a few MiB only costs load and save I/O (`record.py:434`, `452-456`).

`audit.py`: add `"store_trimmed": ("warning", 0)` and `"store_over_bound": ("warning", 0)` beside `audit.py:121-126`; add `trimmed` and `store_bytes` to the warning keys (`audit.py:395-408`), `_TYPES` as `(int, False)` (`412-437`) and the checks as `v >= 0` (beside `510`). No `status --json` key: it would widen the design 10.2 contract for a fact the audit log already carries.

## 5. Interactions

- **Day-cap count** (`record.py:905-909`): only entries with `consumed_at is None` are removed, and `consumed_log` is not touched, so `day_cap_count` is identical before and after a trim for every `now`. No move to `consumed_log` is needed (contrast `reset_entry`, `record.py:922-926`, and `rearm`, `record.py:940-947`).
- **Implement re-arm and rearmed floors** (`cycle.py:1527-1576`, `record.py:929-947`): re-arm acts only on `claimed`, never trimmed. The trim never edits `rearmed` (pruned only by `set_seen_status`, `record.py:966-970`); a surviving floor still raises the marker floor if the issue returns (`cycle.py:1487-1493`), the safe direction. `_undo_rearm` (`cycle.py:1578-1603`) runs before the commit.
- **Unknown-launch replay**: the replay list holds `unknown` entries only (`cycle.py:1997-2001`), and `unknown` is never eligible.
- **Coordinator discovery** (`discover.py:201-228`, `396-403`): reads only `claimed` entries, so every list and `counts.claimed` are unchanged. It loads without the lock (`discover.py:396`); the atomic replace (`record.py:454`) shows it the old or the new file, never a partial one.
- **Marker window** (`predicates.py:590-607`): a returning trimmed issue takes the no-entry path with floor `max(approved_at, rearmed)` (`cycle.py:1658`, `1487-1493`), the same floor its old entry used through `_reclaim` (`cycle.py:1483`, `issue-watcher.md:510`). Claim detection is unchanged.
- **Store lock** (`record.py:458-497`): `_commit` runs inside `with deps.store.lock()` (`cycle.py:1163-1165`, `1177`); trim and save are one locked read-modify-write.
- **Status and sweep loop**: `status` state counts (`cycle.py:2535-2536`) for `failed` and `abandoned` can drop, as expected. Stale rows (`cycle.py:2277-2285`) and the sweep loop's open states (`dispatch.py:101`, `235-236`) cover protected entries only.

## 6. Requirements

- **REQ-W13-001 (MUST)**: `record.serialize(doc)` returns exactly the bytes `FileStore.save` writes, and `save` uses it.
- **REQ-W13-002 (MUST)**: `record.MAX_STORE_BYTES == 1_048_576`; the trim acts only when `len(serialize(doc)) > limit`.
- **REQ-W13-003 (MUST)**: `trim_eligible` is true only when every clause of section 2 holds.
- **REQ-W13-004 (MUST)**: `pending`, `launched`, `unknown` and `claimed` entries, and any entry with `launches == 1`, a non-null `consumed_at`, `pending_at` or `operation_id`, are never removed.
- **REQ-W13-005 (MUST)**: with `discovered is None`, nothing is removed.
- **REQ-W13-006 (MUST)**: `trim_entries` is pure, does not mutate its input, and returns the same object when nothing is removed.
- **REQ-W13-007 (MUST)**: `trim_entries` is idempotent and deterministic; `removed` is sorted ascending.
- **REQ-W13-008 (MUST)**: `day_cap_count(doc, now)` is equal before and after a trim, including at `now` exactly 24 hours after a `consumed_at` and one second before.
- **REQ-W13-009 (MUST)**: the trim runs only in `_commit_store`, inside the store lock, and never in a dry run.
- **REQ-W13-010 (MUST)**: only `entries` changes; `considered`, `consumed_log`, `seen_status`, `rearmed` and the scalar fields are untouched by the trim itself.
- **REQ-W13-011 (MUST)**: a protected-only store above the bound is saved intact, and one `store_over_bound` warning with `store_bytes` is written; the exit code is unchanged.
- **REQ-W13-012 (MUST)**: a trim that removes entries writes one `store_trimmed` warning with `trimmed` and `store_bytes`, after a successful save only.
- **REQ-W13-013 (MUST)**: after a trim, no cycle launches an issue whose launch-blocking entry existed before the trim.
- **REQ-W13-014 (MUST)**: coordinator discovery lists the same claimed entries before and after a trim.
- **REQ-W13-015 (SHOULD)**: design section 7.4 gains row T-16, and FU-11 (`issue-watcher.md:905`) is marked as done by issue 821.

## 7. Acceptance tests

Existing helpers: `entry_raw`, `doc_of`, `doc_in`, `tmp_state` (`test_record.py:2651-2663`), `_run` and `_seed_doc` (`test_cycle.py:1882`, `3108`). Large stores repeat `entry_raw` under distinct numbers, and each test asserts its own size precondition.

`tests/issue_watch/test_record.py`:

| Test | Seeds and asserts |
|---|---|
| `test_serialize_is_the_exact_saved_bytes__w13` | save a doc; `read_bytes() == serialize(doc)` (REQ-001). |
| `test_max_store_bytes_is_one_mib__w13` | constant pin (REQ-002). |
| `test_trim_leaves_a_store_at_or_below_the_bound_untouched__w13` | `limit = len(serialize(d))` returns the same object; `limit - 1` trims (REQ-002, 006). |
| `test_trim_eligible_by_state_and_fields__w13` | parametrized over all six states and each protecting field set non-null; true only for launch-free `failed` and `attempts_exhausted` (REQ-003, 004). |
| `test_trim_keeps_discovered_and_recent_entries__w13` | eligible-looking entries in `discovered` or `updated_at` 24 h minus 1 s ago survive; exactly 24 h is eligible (REQ-003). |
| `test_trim_without_a_discovery_removes_nothing__w13` | `discovered=None` above the bound (REQ-005). |
| `test_trim_over_a_real_one_mib_store_keeps_every_protected_entry__w13` | above 1,048,576 bytes: about 1,200 `claimed`, 50 of each other protected kind, 600 eligible; every protected key survives, result under the bound, `removed` equals the eligible set (REQ-004, 007). |
| `test_trim_is_idempotent_and_does_not_mutate_its_input__w13` | `deepcopy` comparison; a second call returns `removed == ()` (REQ-006, 007). |
| `test_trim_keeps_the_day_cap_count_at_the_24h_boundary__w13` | `consumed_at` and `consumed_log` times at `now - 24h` and `now - 24h + 1s`; counts equal (REQ-008). |
| `test_trim_changes_only_entries__w13` | other fields equal (REQ-010). |
| `test_trim_over_a_protected_only_store_returns_it_whole__w13` | size reported above the limit, `removed == ()` (REQ-011). |

`tests/issue_watch/test_cycle.py`:

| Test | Asserts |
|---|---|
| `test_a_cycle_over_the_bound_trims_only_undiscovered_launch_free_entries__w13` | saved file keys and `store_trimmed` line (REQ-009, 012). |
| `test_a_trimmed_store_never_permits_a_second_launch__w13` | discovered issues with `claimed`, `launched`, `unknown`, `abandoned` `pending_orphan` entries plus bulk eligible; launcher never called, every reason `already_dispatched` (REQ-013). |
| `test_a_dry_run_over_the_bound_writes_no_store__w13` | `dispatch.json` byte-identical, no warning (REQ-009). |
| `test_the_rearm_still_works_after_a_trim__w13` | trim cycle, then an Implement move re-arms and launches once; day cap unchanged (REQ-013). |
| `test_the_unknown_replay_still_runs_after_a_trim__w13` | `gate_open` fixture; replay of the seeded `unknown` entry happens after a trim cycle. |
| `test_a_protected_only_store_over_the_bound_warns_and_exits_as_before__w13` | `store_over_bound` line, exit code as without the bound (REQ-011). |
| `test_a_failed_save_after_a_trim_keeps_the_old_file_and_logs_no_trim__w13` | patched `write_prepared_bytes` raises; old bytes kept, `state_dir_unwritable`, no `store_trimmed` (REQ-012). |

`tests/issue_pipeline/test_discover.py`: `test_claims_are_identical_before_and_after_a_trim__w13` builds the pending list on a seeded store, trims, builds again, and compares (REQ-014).

`tests/issue_watch/test_audit.py`: `test_store_trim_warnings_are_closed_reasons_with_int_fields__w13` (REQ-011, 012).

## 8. Risks

| Way the rule could be wrong | Duplicate launch | Hidden claimed work | Lowered day cap | Guard |
|---|---|---|---|---|
| A `launches == 0` entry whose spawn had started | yes | no | no | Impossible under the write order (`issue-watcher.md:541-551`); three fields are checked, not one. |
| A bug lets a `claimed` entry through | yes, after reopen and fresh approval (`predicates.py:605-607`) | yes | yes, if `consumed_at` is under 24 h old | State clause; parametrized state test. |
| `abandoned` with `pending_at` trimmed | yes | no | yes | `pending_at is None` clause. |
| Entry with non-null `consumed_at` trimmed | no | no | yes | `consumed_at is None` clause; boundary test. |
| Discovery list incomplete | no (entries are launch-free) | no | no | Fails closed at 100 (`github.py:1416-1417`); the worst case is a reset attempt count. |
| `attempts_exhausted` dropped, then the issue returns | no (no first launch), but it may launch once on its standing approval instead of waiting for `reset` | no | no | Needs a person to reopen, relabel or reassign, plus every launch check. **Owner-visible change; flag it in the PR.** |
| Trim saved outside the lock (a concurrent new entry overwritten) | yes | yes | yes | Called only in `_commit_store`, under the lock. |
| Trim in a dry run | no | no | no (but the real store is written) | `_commit_shadow` never reaches it. |
| Warning logged for a failed save | no | no | no | Warnings follow the save. |

## 9. Out of scope

- Any trim of `claimed` entries, and any new completion record or tombstone file that would allow one. That is a follow-up issue needing a schema or file decision.
- Compaction of entries into a smaller shape (it changes `_ENTRY_KEYS`, `record.py:147`, and needs schema 4).
- A new concurrent-work (in-flight) cap, the sibling filesystem check (W14) and the runbook rewrite (W15).
- A `status --json` field, a dry-run "would trim" report, per-issue audit lines for removed entries.
- Trimming in `reset`, migration saves or the write-ahead save.
- Reading or changing any live store.

## 10. Effort estimate

| Piece | Hours |
|---|---|
| `record.py`: `serialize`, `trim_eligible`, `trim_entries`, `save` refactor | 1.5 |
| `cycle.py`: `_commit_store` hook and two warnings | 0.5 |
| `audit.py`: two reasons, two keys, types and checks | 0.5 |
| `test_record.py` (11 tests) | 2.5 |
| `test_cycle.py` (7 tests) | 3.0 |
| `test_discover.py` and `test_audit.py` (2 tests) | 0.75 |
| Design doc T-16 row and FU-11 note | 0.5 |
| `uv run pytest tests/issue_watch tests/issue_pipeline`, `make lint`, `make test`, fixes | 1.0 |
| **Total** | **10.25** |

## Corrections to the seed brief

- The constraint "watcher-only change: `record.py`, the commit point in `cycle.py`, and tests" is too narrow. A closed audit reason for the overflow outcome also requires `audit.py` (reason table `audit.py:121-126`, warning keys `395-408`, types `412-437`).
- Candidate (a) "the coordinator has finished it" has no on-disk source. Approval rows hold only `recorded`, `instructed`, `acked`, `revoked` and adoption states `reserved`, `started`, `uncertain` (`approval_record.py:44-45`). `complete.py` never opens `dispatch.json`. The `--run` link is an instruction to the agent (`WORKER-CONTRACT.md:478`), not code.
- The discovery filter is incomplete as stated: besides open, labelled and assigned (`github.py:291-309`), discovery fails closed at 100 or more results (`github.py:747-748`, `1416-1417`), and `self.discovered` stays None on any discovery failure (`cycle.py:1328-1333`). The trim relies on both facts.
- An `abandoned` entry is a launch-free tombstone only in its `attempts_exhausted` form. Its other three forms carry `pending_at` and `launches` 1 (`record.py:817-857`), so "abandoned" alone is not a proof.
