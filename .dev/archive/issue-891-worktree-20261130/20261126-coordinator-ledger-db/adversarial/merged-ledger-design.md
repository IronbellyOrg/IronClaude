---
title: "Coordinator ledger: run identity on files first, per-repo SQLite behind the Store Protocol later"
status: partial  # INV-004 (SQLite timing) is an accepted, dated risk, not a closed one
convergence: "0.95 (Round 1, 18 of 19 points), 1.0 (Round 2, 19 of 19 points)"
base_variant: "Variant 1 (sonnet:architect)"
sources:
  - "variant-1-sonnet-architect.md (base)"
  - "variant-2-haiku-analyzer.md"
  - "variant-3-sonnet-backend.md"
  - "refactor-plan.md (12 planned changes)"
  - "base-selection.md, invariant-probe.md, debate-transcript.md (evidence)"
  - "src/superclaude/cli/issue_watch/record.py, src/superclaude/core/WORKER-CONTRACT.md (cited facts only)"
---
<!--
Merge header
Base: Variant 1 (sonnet:architect), score 0.917
Incorporated: Variant 2 (haiku:analyzer), Variant 3 (sonnet:backend)
Merge date: 2026-11-26
Executed by: merge-executor, plan = refactor-plan.md (12 changes)
Provenance tags per section: Base (original) | Base (original, modified) | Variant N, Section ref, per Change #N
-->

# Coordinator ledger design (merged)

Fixed by this design: stale files accepted across runs (M-01, M-02), the idle resend loop (M-04), file-time comparisons, the cross-checkout confusion, and whole-document undo of the cooldown (M-06). Phase 1 uses files and run identity. Phase 2 (SQLite) is built only after the decision gate in section 7.3.

## 1. Engine and placement
<!-- Source: Base (original, modified) - Phase 1 is files, SQLite moved to Phase 2 per Change #1; per-repo SQLite and kept seams per Change #11; fork allow-list per Change #12 -->

- **Phase 1 (no SQLite):** plain files in the per-repo state dir next to `dispatch.json`, `lock` and `DISABLED` (default `~/.local/state/superclaude/issue-watch/<repo>/`). The existing `NETWORK_FS_TYPES` refusal and the 0700/0600 modes apply. Everything the design needs to be correct (run identity, a unique send marker, intent records, an epoch) is a file here, because the debate agreed all three variants' defects are fixable without a store.
- **Phase 2 (only after the gate in 7.3):** SQLite (stdlib `sqlite3`, WAL, `synchronous=FULL`, `BEGIN IMMEDIATE` for every write), one `ledger.db` per repo state dir, one writer module, behind the existing `Store` Protocol (`record.py` line 318). The pure transition functions T-1..T-13 are untouched.
- **Dropped:** one central file per OS user (blast radius across repos; the contract gives each project one coordinator) and Postgres (a service that can be down when the ledger must be readable). Separate OS users each get their own state dir; they are not a shared deployment.
- **Kept in both phases:** the watcher `lock` (flock, non-blocking per cycle, 240 s cycle) and the atomic-write helper (still needed for `run.json`, exports and backups).
- **Allow-list:** the repo slug is checked against `IronbellyOrg/IronClaude` (taken from `origin`) before any ledger path is created; any other slug, including the upstream, is refused.

## 2. Schema
<!-- Source: Base (original, modified) - tables become Phase 2 first slice; Phase 1 file layout added per Changes #2, #3, #5, #6, #11 -->
<!-- Source: Variant 2 (haiku:analyzer), Section 7 phase 1 and Section 2 - sidecar run identity merged per Change #2 -->
<!-- Source: Variant 3 (sonnet:backend), Section 2 `instructions`, `github_writes`, `coord_lease` - idempotency key, intent record, epoch merged per Changes #3, #5, #6 -->

`Entry` and `dispatch.json` do not change: `_entry` and the store validator reject any key set other than `_ENTRY_KEYS` (`record.py` lines 170 and 225), and `MIGRATIONS` is empty (line 247). Run identity is therefore a sidecar, not a new `Entry` field. `dispatch.json` stays at schema 1.

### 2.1 Phase 1: files in the state dir

| Path | Content | Written by | Rule |
|---|---|---|---|
| `runs/<N>/run.json` | `run_id`, `generation`, `issue`, `approval_event_id`, `minted_at` | watcher, at T-4 `pending`, before launch, under the watcher lock | `run_id` is a new random id (ULID); never the approval event id, because `mark_claimed` (line 654) overwrites that field and `reset_entry` (line 706) deletes the entry so ids could repeat. Atomic write. |
| `runs/<N>/instructions/<run_id>__<stage>__<kind>__<plan_hash>__<auth_rev>` | one line: state `reserved`, `sent`, `acked` or `uncertain`, with timestamps | coordinator | Created with `os.open(O_CREAT\|O_EXCL)`: the file name is the unique key. State changes use the atomic-write helper. |
| `runs/<N>/intents/<write_id>.json` | `field`, `intended_value`, `run_id`, `state` (`intent` then `confirmed`) | coordinator | Written before any GitHub write, updated after it. |
| `runs/<N>/log.jsonl` | append-only lines: `stale_file_rejected`, `recovery_hold`, `fenced`, `uncertain` | any ledger verb | History only; never read as authority. |
| `coordinator.lock` | lifetime flock plus an integer `epoch` | coordinator | Separate from the watcher `lock`. |

Agent-side files carry `run_id` and `generation` in front matter. The worktree copy `.dev/issues/<N>/run.json` is a convenience for the agent; the state-dir copy is the authority, so a claim folder copied into a later worktree (WORKER-CONTRACT, Issue pipeline duties) is rejected by id.

### 2.2 Phase 2: first slice (see 7.4)

| Table | Columns |
|---|---|
| `meta` | `key PK`, `value`: `ledger_instance_id`, `generation`, `schema_version`, `repo`, `project_id`, `repo_allow_list`, `cursor:coordinator`, `epoch` |
| `runs` | `run_id TEXT PK`, `issue`, `generation`, `approval_event_id`, `state CHECK IN (armed,running,result_pending,completed,superseded,aborted,recovery_hold)`, `worktree_path`, `minted_at`, `closed_at`; partial `UNIQUE(issue) WHERE state IN ('armed','running','result_pending')` |
| `actions` | `action_seq INTEGER PK AUTOINCREMENT` (the change cursor), `run_id`, `stage`, `kind`, `plan_hash`, `auth_rev`, `epoch`, `state CHECK IN (reserved,sent,acked,uncertain,confirmed)`, `payload_json`, `created_at`, `settled_at`; `UNIQUE(run_id,stage,kind,plan_hash,auth_rev)`; triggers abort DELETE and any UPDATE of identity columns |

Later slices (only if the contract test passes on both stores): `issues`, cooldown and `considered`/`consumed_log` as separate rows so an undo touches one candidate (M-06), with CHECK constraints mirroring `validate()`.

## 3. Writers and readers
<!-- Source: Base (original, modified) - agent reporting by closed file and ingest rules per Change #7; intent records per Change #5 -->
<!-- Source: Variant 3 (sonnet:backend), Section 3 - report verb and token noted per Change #7 -->

All writes go through one module `issue_ledger/store.py` (Phase 1: file-backed; Phase 2: `SqliteStore` behind `Store`). Nothing else opens a ledger file.

| Actor | Writes | Does not |
|---|---|---|
| Watcher (`cycle.py`) | `run.json` at `pending`, `dispatch.json`, cooldown and day cap | write GitHub, create instructions |
| Coordinator | instruction markers, intents, run state, `complete --run`, every GitHub write | share its lock with the watcher |
| Launched worktree agent | a closed file (`result.md`, `stage.md`, `continue.md`) carrying `run_id` and `generation`, written to a temp name then renamed into place so a reader never sees a half file | open a ledger file or change run state |
| Ingestor (`issue-ledger ingest`, from sweep or coordinator wake) | accepts a file only if its `run_id` and `generation` match the open run, then consumes it by rename; a mismatch logs `stale_file_rejected` and changes nothing | scan by modification time |
| Person-started session | nothing; observed by the sweep, never messaged (WC-16) | register itself into an active run |
| Sweep, status CLI | read-only (Phase 2: `mode=ro`, no lock) | write |

An optional `report` verb (the agent appends a report, never a state change) may come later with a per-run token, a convenience against accidents and not a security boundary. The closed-file path stays as the fallback.

## 4. How status changes reach coordinators
<!-- Source: Base (original, modified) - latency wording corrected per Change #9; ambiguity rule per Change #5 -->
<!-- Source: Variant 2 (haiku:analyzer), Section 4 - no actor assumption, renewed authorization per Change #5 -->

Polling, no triggers or notifications. On each wake the coordinator runs its sweep (WC-16 caps this at once every 5 minutes; that is a cap, not a cadence). Phase 1: scan `runs/*/` for new files and open markers. Phase 2: `issue-ledger next --after <cursor>` returns `actions` rows above the cursor, and the cursor is stored only after the coordinator acted.

Latency is therefore no faster than a wake, plus the watcher cycle period for GitHub changes; there is no promise of 5 minutes, and a down coordinator makes it unbounded. SQLite triggers cannot reach another process.

Who moved a Project Status: the coordinator writes an intent record first, performs the write, then marks it `confirmed`. A matching read after a confirmed intent is not a new request. A differing read with no pending intent is treated as ambiguous: it needs renewed authorization from the owner (chat or dashboard), never an assumed actor. Reason: a crash between the GitHub write and the confirm would otherwise look like a person's move. The marker comment stays until a timeline actor is shown to be readable.

## 5. Events that drive /sc:implement
<!-- Source: Base (original, modified) - instruction identity replaces run-id-only key per Change #3; uncertain handling -->
<!-- Source: Variant 2 (haiku:analyzer), Sections 5 and 8 - reserved/sent/acked/uncertain, never auto-resend per Change #3 -->

The coordinator sends the implement instruction only when all hold, checked in this order and finishing with the marker:

1. A live Project read, made immediately before, shows Status exactly `Implement`. A remembered Status never counts.
2. `runs/<N>/run.json` names an open run whose `run_id` and `approval_event_id` match the grant row.
3. The plan-hash approval row is `acked` for the same plan hash. Claim-time approval does not count (WORKER-CONTRACT binds approval to the plan hash).
4. Assignee and required labels in the same live read match the grant row.
5. The plan stage for this run is closed and no result is pending.
6. Create the marker `(run_id, stage, kind, plan_hash, auth_rev)` with `O_EXCL`. If it exists in any state, stop.

Then: marker `reserved`, send via `worker-send` or `reply`, marker `sent`, agent ack, marker `acked`. A crash after `reserved` leaves an attempt that may not have been sent: it becomes `uncertain`, is never resent automatically, and goes onto the coordinator's escalation list with the coordinator as named owner, reported at each wake. The coordinator settles it by reading the worker (`worker-list`) or asking the person.

A corrected plan has a new `plan_hash`, so a new key, so a legitimate new instruction. A blocked or failed stage keeps its marker and never refires. A person re-arming Implement mints a new run. File-time comparisons are deleted: completion must carry the active `run_id`.

## 6. Fit with the existing watcher and coordinator
<!-- Source: Base (original, modified) - atomic-write and watcher flock kept, coordinator lock added per Changes #6, #11 -->

Stays: `record.py` pure functions and state names, the `Store` Protocol and `CrashingStore`, the watcher `lock`, `DISABLED`, the 0600 modes, `write_prepared_bytes`, injected `Runner` and `Clock`, fake-runner tests, the single-GitHub-writer rule, and `approval_record.py` as grant truth.

Changes: `complete --run` keeps the approval event id and adds the `run_id` check. The coordinator gets `coordinator.lock` (section 8). `WORKER-CONTRACT.md` "Issue pipeline duties" gets a paragraph on `issue-ledger ingest` and the marker rule. In Phase 2 a contract test runs the same transition suite on `FileStore` and `SqliteStore`, and `dispatch.json` becomes an export.

## 7. Migration path
<!-- Source: Base (original, modified) - restructured into phases per Change #1; fail-closed rollback per Change #8 -->
<!-- Source: Variant 3 (sonnet:backend), Round 2 flip conditions - decision gate merged per Change #10 -->
<!-- Source: Variant 3 (sonnet:backend), Round 2 "if built" - Phase 2 first slice merged per Change #11 -->

### 7.1 Phase 1: run identity on files (no SQLite)

One release containing, in this order of build: (a) `runs/<N>/run.json` minted by the watcher at `pending`; (b) the ingestor: id match, consume by rename, `stale_file_rejected`; (c) O_EXCL instruction markers keyed `(run_id, stage, kind, plan_hash, auth_rev)`; (d) intent records around GitHub writes; (e) `coordinator.lock` with `epoch`; (f) `recovery_hold` and `generation`; (g) mtime comparisons deleted; (h) agent temp-name-then-rename writes. No `Entry` field, no `dispatch.json` change.

### 7.2 Rollback

The id check is fail-closed: a file without a matching id is rejected, with no flag that re-enables modification times. The mtime code is deleted in the same release. Rollback is to revert the release; the sidecar files are additive and `dispatch.json` is unchanged, so the older release reads it as before.

### 7.3 Decision gate for Phase 2

Phase 2 starts only when the owner decides, at a dated review or on the first trigger below, that one is met. Flip conditions (V3, Round 2):

| Trigger | Evidence needed |
|---|---|
| Dashboard (issue 718) needs a cursor or push feed | its design asks for ordered change reads |
| First torn or mixed-moment read | seen despite flock and write order |
| Second concurrent coordinator, or 3 or more concurrent reader/writer processes | counted, not assumed |
| Cross-run audit queries needed routinely, or events above a few hundred a day | measured |
| Person-started sessions need a shared registry | agreed requirement |

### 7.4 Phase 2: per-repo SQLite behind `Store`

If built: WAL, one `ledger.db` per repo, one writer module, behind `Store`. The exact first slice:

1. Tables `runs` and append-only `actions` as in 2.2, with `UNIQUE(run_id,stage,kind,plan_hash,auth_rev)`.
2. An `epoch` column on `actions`, checked on every write.
3. Action states `reserved`, `uncertain`, `confirmed` (plus `sent`, `acked` for instructions).
4. A change cursor: `actions.action_seq`, with `meta(cursor:coordinator)`.

Kept: atomic-write for exports and sidecars, and the watcher flock (the cycle spans network calls up to 240 s, so SQLite locks cannot replace it). Import: `issue-ledger init --from runs/` reads the Phase 1 files in one transaction and refuses if `ledger.db` exists. `dispatch.json` stays as an export for one release.

## 8. Failure modes and recovery
<!-- Source: Base (original, modified) - recovery_hold and generation per Change #4; coordinator lock and epoch per Change #6; integrity and backups per Change #12 -->
<!-- Source: Variant 2 (haiku:analyzer), Section 8 - recovery_hold per Change #4 -->
<!-- Source: Variant 3 (sonnet:backend), Sections 2 and 8 - epoch, quick_check, VACUUM INTO, allow-list per Changes #6, #12 -->

- **Lost or corrupt ledger:** fail closed (`store_invalid`). Reconstruct a conservative inventory from GitHub and the last `dispatch.json` under a new `generation`; every recovered active run enters `recovery_hold`. Never infer "not sent" from a missing marker or row: approvals and send receipts cannot be rebuilt from GitHub and an export. Old files then fail the generation check.
- **Phase 2 integrity:** `PRAGMA quick_check` at each coordinator start; `VACUUM INTO` a backup before every migration and on a schedule (cadence is an implementation choice); on failure keep the damaged file, restore the latest backup, then rebuild.
- **Crash mid-write:** Phase 1: write order is `run.json` first, then the `dispatch.json` entry; T-8 sweeps an orphan. Phase 2: transactions are atomic. A crash between GitHub write and confirm leaves an `intent` record, which the next wake settles by reading GitHub, or holds as `uncertain`.
- **Coordinator down:** files or events accumulate; nothing is sent; on restart it rescans all open runs.
- **Two coordinators:** `coordinator.lock` is a non-blocking lifetime flock; the second exits. The file holds `epoch`, incremented on acquire; every coordinator verb passes its epoch and a stale one returns `fenced`. The watcher `lock` is untouched. This does not stop a split brain across machines.
- **Clock skew:** order uses file sequence or `action_seq`, never time; leases (60 min) are the one skew-sensitive field.
- **Stale agent writes:** rejected by `run_id` and `generation`, logged, never applied. A stale agent can waste work but cannot move state.
- **Markers and worktree removal:** markers live in the state dir, so `orca worktree rm` does not delete them.
- **Concurrent worktrees:** the path comes from the repo config, not the cwd. Phase 2: `busy_timeout=5000`, retry whole transactions.

## 9. Risks and what this design does not solve
<!-- Source: Base (original, modified) - INV-004 accepted risk and invariant-probe findings added per Change #10 -->

- **INV-004 (HIGH, accepted):** the claim that the SQLite flip conditions are not met was not measured; the watcher, coordinator and `/sc:sweep` exist and the dashboard will read the same state. Accepted as a timing risk behind the gate in 7.3, with the `Store` seam kept so SQLite can follow.
- **INV-012:** the three advocates' agreement is weaker evidence than it looks (the diff analysis pre-labelled A-002; V3 conceded with the person-vs-coordinator point still open). Confidence is lowered; the files-versus-database question gets a fresh debate with a different pairing.
- Phase 1 has no atomic entry+run+event write and no consistent multi-fact snapshot; write order and `recovery_hold` cover the known crash windows only.
- GitHub and the ledger are never atomic: a crash after a GitHub write leaves an intent, visible and idempotent, not impossible.
- Same-user agents are trusted processes; markers and tokens are application rules, not access control.
- Cross-machine coordination is out of scope. Phase 2 costs a new package, a migration framework and two stores kept identical until the export is retired.

## 10. Assumptions
<!-- Source: Base (original, modified) - assumptions narrowed for file-first Phase 1 per Change #1 -->

- One coordinator per repo per OS user; the state dir is on a local filesystem.
- Phase 2 only: Python 3.10+ `sqlite3` with WAL and `VACUUM INTO` (SQLite 3.27+, from V3).
- Wake cadence is whatever the coordinator loop gives; no latency target is promised.
- A GitHub timeline actor for Status moves is not assumed; if it later proves readable, the marker comment can go.
- `approval_record.py` rows remain the grant truth.
- Owner approvals arrive through chat or a supported dashboard, never by asking the owner to edit a file (V2, Section 10).
- Tests keep fake runners and a fake clock and run with `uv run pytest`.

## 11. Open decisions for the owner
<!-- Source: Variant 3 (sonnet:backend), Round 2 flip conditions, and invariant-probe.md INV-004 and INV-012 - merged per Change #10 -->

| # | Decision | Recommendation |
|---|---|---|
| 1 | **INV-004 accepted risk:** proceed with files first although SQLite flip conditions were not counted. | Accept. Run Phase 1, count the processes that touch the state, and review at the gate. |
| 2 | Set the review date and the person who checks 7.3. | Pick a date after Phase 1 ships; the gate also fires early on any trigger in 7.3. |
| 3 | Approve the ambiguity rule: an unexplained Status move needs renewed authorization by chat or dashboard. | Approve; it avoids guessing who moved it. |
| 4 | Whether to run the fresh files-versus-SQLite debate (INV-012) before or after Phase 1. | Before Phase 2, with a different advocate pairing. |
