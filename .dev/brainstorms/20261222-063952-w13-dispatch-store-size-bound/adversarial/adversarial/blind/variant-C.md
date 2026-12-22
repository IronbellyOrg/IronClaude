# Dispatch store size bound specification

## 1. Decision summary
The dispatch store remembers which issues must not start again, not merely launch history.
Choose safety over a hard byte ceiling: retain every existing entry.
There is no verified durable completion proof that authorizes automatic deletion.
Use 1,048,576 bytes as an observable soft limit, never as permission to forget work.
Reject age, missing discovery, closed issues, and approval acknowledgments as deletion proof.
Keep the existing schema and explicit reset and Implement re-arm paths.
The requested mixed-store shrinking release is blocked, not silently replaced by a claim that monitoring completes it.

## 2. Eligibility rule
The automatic deletion set is empty. This is a concrete rejection of deletion under the stated constraints, not an unfinished choice. The following state-by-state rule protects both launch safety and existing retry behavior.

| Entry state | Decision and evidence |
|---|---|
| `pending`, a launch reserved before starting | Always keep. Its presence refuses another dispatch. |
| `launched`, a reported launch | Always keep, including after its lease expires. Its marker-check path still refuses another launch. |
| `unknown`, an uncertain launch outcome | Always keep, whether replay is available, spent, or too old. Uncertainty is not completion. |
| `failed`, a failure before launch reservation | Always keep. Even after backoff expires, its attempt count affects the eventual refusal. |
| `abandoned`, a refused or unconfirmed attempt | Always keep every reason. A reservation timestamp blocks dispatch; without that timestamp, the exhausted-attempt entry still blocks a fresh launch. |
| `claimed`, work claimed by a session | Always keep, including closed issues and apparently completed stages. Removal can bypass the special Implement authorization path. |

The launch branches supporting these decisions are in `/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py:1613-1659`. The failure transition increments attempts and eventually writes `attempts_exhausted`; elapsed backoff does not clear attempts (`/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/record.py:603-635`). Dropping an elapsed failure would reset that policy even though it could not duplicate a launch from that particular entry.

Only the existing explicit reset and checked Implement re-arm authorize deletion. Both preserve the launch-accounting timestamp; re-arm also records a marker floor (`/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/record.py:912-947`). Automatic trimming MUST NOT invoke either operation on the operator's behalf.

A closed issue plus coordinator completion is rejected: neither fact is a permanent launch blocker after removal. Absence for any number of discovery cycles is rejected because absence has several causes, not just completion. A new coordinator completion record and compact replacement entries are rejected within this change because they introduce a new persistent contract. No age cutoff is chosen.

### Corrections to the seed brief

The requirement that an oversized mixed store must shrink assumes an eligible class that the source does not supply. Failure and exhausted-attempt records are not disposable history. A real deletion implementation cannot honestly pass that acceptance criterion without changing the constraints. The coordinator's completion command takes an approval event number supplied by its caller, not an automatic store lookup (`/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_pipeline/cli.py:562-607`). This inspection does not establish how every caller obtains that number.

## 3. Trim mechanism
Introduce only `serialize_store(doc: StoreDoc) -> bytes` in the record module, shared by saving and size reporting. It MUST return the current sorted, two-space-indented, ASCII-escaped JSON representation plus its final newline. Measure `len(serialize_store(doc))`, not characters, entry counts, filesystem allocation, or an alternative compact encoding. The current writer defines those bytes (`/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/record.py:448-456`).

There is deliberately no automatic entry-deletion function. Retain `prune_consumed_log(doc: StoreDoc, now: datetime) -> StoreDoc` as the sole automatic trimming transition. The proposed implementation MUST NOT add an empty candidate helper that suggests safe deletion has been implemented. The existing final commit stamps cycle bookkeeping, prunes the accounting log, and saves only when changed; retain that ordering (`/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py:2150-2166`). The size observation describes the document after that housekeeping, not a stale file length.

Sorting belongs to serialization. No eviction order exists because no entry qualifies. Repeated housekeeping at the same supplied time produces equal documents and identical bytes; it MUST NOT change entry timestamps. Size observation is pure and deterministic. Existing saving remains atomic and uses the existing lock. Do not add a standalone maintenance verb or extra remote reads.

Dry-run MUST NOT serialize a hypothetical deletion into the real store, mark it dirty, or introduce a new write. Preserve existing shadow behavior, including the replay dry-run path that saves no shadow (`/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py:2138-2186`). The seed's phrase “writes nothing in dry-run” therefore means no real-store write attributable to trimming, not a prohibition on all existing shadow output.

Compacting an entry into fewer fields is not selected. The reader requires an exact entry key set (`/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/record.py:193-196`). Nulling fields while retaining keys also requires proving all readers can lose those values. This specification authorizes neither change.

## 4. Outcome when protected entries alone exceed 1 MiB
Keep the oversized document usable and retain normal launch gates. Do not fail a cycle, disable dispatch, reset entries, shorten retry history, or change the daily cap merely because the file is large.

For the observable overflow outcome, add one read-only status object named `store_size`, meaning serialized store size. It contains `serialized_bytes`, `limit_bytes: 1048576`, `over_limit`, and `entry_deletion: "blocked_no_durable_proof"` only when over limit (otherwise `"not_needed"`). Equality is not overflow. Do not add a stored field, audit reason, or new exit code. Status already returns accounting and health separately, so the size observation must not redefine health (`/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py:2599-2612`).

This is an explicit blocked-deletion outcome. It does not meet the requested shrink criterion and MUST NOT be presented as a completed automatic size-bound feature. No unreviewed completion-proof protocol is smuggled into this watcher-only change.

## 5. Interactions
**Coordinator discovery.** Preserve claimed entries byte-for-byte at the entry-value level. Discovery classifies every claimed entry, and its file scan is restricted to the set of claimed issue numbers. Removing even a malformed-looking claim can therefore hide a report or result file, not just an adopted worker (`/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_pipeline/discover.py:201-228,395-417`).

**Completion evidence.** Reject adoption and approval rows as retirement proof. Adoption has only reserved, started, and uncertain states; approval acknowledgment means an instruction was acknowledged, not that all work finished (`/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_pipeline/approval_record.py:3-18,43-46`). Completion posts a result marker and may move Project Status; that operation does not write a dispatch-store retirement receipt (`/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_pipeline/complete.py:425-469`). No coordinator store or completion command changes are selected.

**Daily count.** Keep every entry's launch-accounting time unchanged. Prune only log timestamps at or before exactly 24 hours ago; the counting window excludes that boundary and includes now. Preserve repeated identical log timestamps because they can represent separate launches (`/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/record.py:895-909`). No new timestamp transfer occurs because no entry is deleted.

**Implement and marker floors.** Preserve the authorized mover and newer-move checks (`/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py:1527-1576`). Keep the re-arm floor map unchanged by size handling; its existing discovered-set pruning is a separate operation (`/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/record.py:929-971`).

**Unknown replay.** Keep every saved replay field and its spent allowance. Recovery selects entries from local store state and matching working directory, not just discovered issues (`/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py:1982-2002`). Missing discovery therefore cannot certify even an unknown entry as inactive.

**Reopen and marker window.** A fresh approval alone does not authorize forgetting an existing claim. The marker rule without a reservation timestamp accepts only a marker strictly later than approval; with a timestamp it accepts the skew-adjusted reservation window (`/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/predicates.py:590-607`). Deletion would change which rule applies. Discovery covers only open, labeled, assigned issues, so missing discovery is not evidence of permanent retirement (`/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/github.py:291-309`).

**Store lock.** Size handling must stay within the existing locked final commit, never load a second snapshot and save it later. The cycle holds the store lock across its body and commit (`/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py:1162-1177`); status explicitly takes no lock and performs no write (`/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py:2515-2527`). Preserve both contracts. Housekeeping remains a pure document-to-document operation, matching the transition rule in `/home/coder/workspaces/worktrees/IronClaude/issue-821/docs/designs/issue-watcher.md:490-510`.

## 6. Requirements list
- REQ-W13-001: Size handling MUST retain all entries and all their field values.
- REQ-W13-002: Measurement MUST equal the exact save bytes, including escapes and newline.
- REQ-W13-003: Overflow MUST mean strictly greater than 1,048,576 bytes.
- REQ-W13-004: Overflow MUST be visible through the proposed status object without changing health or exit behavior.
- REQ-W13-005: Housekeeping MUST preserve daily counts at the same supplied time and preserve duplicate timestamps.
- REQ-W13-006: Size handling MUST preserve retry allowances, failure attempts, marker floors, and coordinator discovery.
- REQ-W13-007: Dry-run MUST cause no new real-store write; status MUST remain read-only.
- REQ-W13-008: Serialization extraction MUST preserve atomic saving, permissions, and locking behavior.
- REQ-W13-009: Repeated observations MUST be deterministic and leave input documents unchanged.
- REQ-W13-010: A release claiming automatic deletion MUST fail acceptance until a durable retirement protocol is separately authorized and specified. Passing observation tests alone MUST NOT close that gap.

## 7. Acceptance tests
These are proposed tests, not executed results. Use only temporary stores. Existing builders cover full reservation and failure entries (`/home/coder/workspaces/worktrees/IronClaude/issue-821/tests/issue_watch/test_record.py:88-145`); cycle tests already import fake runners, launchers, and crashing stores (`/home/coder/workspaces/worktrees/IronClaude/issue-821/tests/issue_watch/test_cycle.py:33-58`).

In `/home/coder/workspaces/worktrees/IronClaude/issue-821/tests/issue_watch/test_record.py`:

- `test_w13_serialized_bytes_match_saved_file`: seed escaped non-ASCII values, save, and compare bytes exactly, including the newline; load must recover the same document.
- `test_w13_threshold_is_strict`: construct valid serialized stores of 1,048,575, 1,048,576, and 1,048,577 bytes using controlled string padding; assert only the last exceeds the limit.
- `test_w13_all_states_are_protected`: seed more than 1 MiB containing every state, every abandoned reason, elapsed failures, and claims with zero launches; housekeeping preserves all entry values. Reverse insertion order and repeat to prove deterministic bytes and unchanged input.
- `test_w13_accounting_boundary_and_duplicates`: seed entry and log times at now, cutoff, cutoff plus one second, and in the future, including repeated timestamps. Housekeeping preserves the count and retains future log times.
- `test_w13_save_failure_preserves_previous_bytes`: inject failure before atomic replacement; the old file remains loadable with unchanged entries. Do not claim that failure after replacement restores the prior bytes.

In `/home/coder/workspaces/worktrees/IronClaude/issue-821/tests/issue_watch/test_cycle.py`:

- `test_w13_overflow_does_not_restart_claimed_work`: seed oversized claims, omit an issue from discovery, then rediscover it with a fresh approval. With no authorized Implement move, assert zero launcher calls.
- `test_w13_preserves_rearm_and_unknown_replay`: seed protected padding plus a claim and an unknown outcome. Parameterize authorized and unauthorized moves, retry gate settings, and spent allowance; compare launcher calls and saved accounting with the same small store.
- `test_w13_dry_run_and_status_do_not_write_store`: seed an oversized real file, record bytes and modification time, then run dry-run and status separately. Both preserve the real file; allow existing shadow writes.
- `test_w13_claim_discovery_survives_overflow`: call coordinator discovery against temporary approvals and worktree folders before and after housekeeping; all claim classifications and result-file rows match.
- `test_w13_lock_held_prevents_save`: hold the temporary store lock in a competing caller; assert refusal and no save.

The demanded mixed-store deletion-and-shrink test has no honest seed: no verified entry class qualifies. Treat that as a release blocker, not an expected-failure test that makes an incomplete feature look green.

## 8. Risks
| Wrong rule | Duplicate launch | Hidden claimed work | Lower daily count |
|---|---|---|---|
| Delete old, closed, or undiscovered claims | Yes | Yes | Yes, if counted timestamps disappear |
| Delete unknown or abandoned launch protection | Yes | Possible later claim/result becomes invisible | Yes |
| Delete elapsed failures or exhausted attempts | Bypasses retry refusal; can permit unintended work | No direct effect | No for genuine pre-launch failures |
| Use acknowledgment as completion proof | Yes | Yes | Yes |
| Drop duplicate accounting timestamps | No direct effect | No | Yes |
| Rewrite marker floors or replay allowance | Yes | Possible | Possible |
| Keep everything, the selected rule | No added risk | No added risk | No added risk |

The selected rule leaves storage growth unresolved. Reporting size requires serializing the full document and increases temporary memory use. These are accepted limits, not evidence that deletion became safe.

## 9. Out of scope
No concurrent-work cap, sibling filesystem check, runbook rewrite, schema migration, replacement store, completion-receipt protocol, coordinator mutation, or live-store cleanup. No claim of a hard ceiling. This specification was produced by static source inspection only; no network calls, tests, or live-store inspection were performed.

## 10. Effort estimate in hours per piece
| Piece | Hours |
|---|---:|
| Shared byte serializer and read-only size observation | 1.5 |
| Boundary, preservation, and failed-save tests | 2.5 |
| Cycle, discovery, replay, and lock regression tests | 3.5 |
| Review and focused verification of the observation change | 1.5 |
| Total for the bounded interim change | 9 |

Automatic deletion is not included in that total. It has no conforming implementation under this specification's retained constraints, rather than an unknown estimate for supposedly finished work.
