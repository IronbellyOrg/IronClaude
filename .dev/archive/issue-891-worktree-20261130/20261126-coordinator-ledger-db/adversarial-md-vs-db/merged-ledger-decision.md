---
title: "Coordinator ledger: files plus a JSONL ledger now, SQLite per repo behind four triggers"
status: partial
unaddressed_invariants: "INV-004 part c (no push to a Claude session; delivery is a poll at a wake) and INV-005 (first ledger covers only issues the watcher or coordinator touches), both accepted as stated limits"
convergence: "76.2% after Round 1, 95.2% after Round 2 (weakened by the invariant probe)"
base: "Variant 2 (sonnet:architect, SQLite ledger per repo state dir), selected by tiebreaker 0.893 vs 0.882"
sources:
  - adversarial/variant-2-original.md (base)
  - adversarial/variant-1-original.md (files, merged per plan)
  - adversarial/refactor-plan.md
  - adversarial/diff-analysis.md
  - adversarial/debate-transcript.md
  - adversarial/base-selection.md
  - adversarial/invariant-probe.md
---
<!-- Merge header: base = Variant 2 (SQLite ledger); incorporated = Variant 1 (files); date = 2026-11-26; plan = 12 changes, executed by merge-executor -->

# Coordinator ledger: files plus a JSONL ledger now, SQLite per repo behind four triggers

## Verdict

<!-- Source: Base (original, modified) - verdict section added; Variant 1 (A files), Sections 3 and 8 - merged per Change #1 -->

- Recommendation: build files plus an append-only JSONL ledger now (Phase 0); build SQLite, one file per repo state dir, only when one of four named triggers fires (Phase 1).
- Why: both advocates ended at that position after Round 2 (20 of 21 diff points, 95.2%). At about 6 launches a day a database buys queries, CHECK constraints, an ordered cursor and atomic multi-fact change, not throughput. Phase 0 needs no data migration and rolls back by reverting the release.
- The base is a database spec because it is the more complete specification, not because the debate chose a database now.
- Confidence is lower than 95.2% suggests: the fault-finder found neither advocate had tested the coordinator's real write path. Status is partial: INV-004 part c and INV-005 are accepted limits, not closed.
- What would change the verdict: issue 718 or a second coordinator needing a consistent read of several facts within a release; the crash-injection test showing `dispatch.json` and the ledger disagreeing beyond what the T-8 sweep repairs; lock contention stalling a coordinator verb; a person's Status move misread as the coordinator's, or a lost state dir seen in practice.
- Events that drive `/sc:implement`: three event classes only prompt an evaluation, and none authorizes by itself: a `status_observed` line (the coordinator's own live Project read at a wake), a plan stage report, and an approval record. The send happens only when the gate in section 5 passes.

## 1. Engine and placement

<!-- Source: Base (original, modified) - engine kept for Phase 1 only; Phase 0 placement added per Change #1 -->

- Phase 0 engine: plain files and one append-only `ledger.jsonl` in the state dir. No new engine and no new dependency; "zero new moving parts" is not claimed, because Phase 0 adds six file kinds (run sidecar, instruction files, intent files, `coordinator.lock` with epoch, consumed files, the ledger).
- Phase 1 engine (behind triggers): stdlib `sqlite3`, `journal_mode=WAL`, `synchronous=FULL`, `foreign_keys=ON`, `busy_timeout=5000`, every write in `BEGIN IMMEDIATE`, version in `PRAGMA user_version`.
- Placement: `<state_dir>/` beside `dispatch.json`, `lock` and `DISABLED` (default `~/.local/state/superclaude/issue-watch/<repo>/`); Phase 1 adds `ledger.db` there. 0700 directory, 0600 files, the existing refusal of network filesystems (`NETWORK_FS_TYPES`; WAL needs shared memory and POSIX locks).
- Why not a central SQLite per OS user: one bad migration or corrupt file stops every repo, and each project has one coordinator, so a `repo_id` column buys nothing. Why not Postgres: a daemon, credentials and backups in every Coder workspace; it must be readable when the coordinator is down; no database precedent in the watcher; tests must run with fake runners and no service. Why not one DB per workspace: a workspace has no stable path.
- Repo allow-list: the slug is checked against `IronbellyOrg/IronClaude` (from `origin`) before any ledger file is created; any other slug, the upstream included, is refused.

## 2. Schema

<!-- Source: Base (original, modified) - split into 2.1 and 2.2 per Changes #2, #4, #11 -->

### 2.1 Phase 0: the JSONL ledger line and the file layout

<!-- Source: Variant 1 (A files), Section 3 rules 1, 2, 6 - merged per Change #2 -->
<!-- Source: Variant 1 (A files), Section 3, with INV-003, INV-007, INV-008 - merged per Change #4 -->

One line per fact in `<state_dir>/ledger.jsonl`, shaped as a future `events` or `actions` row so the move to Phase 1 is a replay:

`{seq, ts, run_id, issue, kind, actor, key, payload}`

| Field | Meaning |
|---|---|
| `seq` | gapless integer, last plus 1 under the ledger's own flock; the change cursor |
| `run_id` | the run the fact belongs to (null on the seed line) |
| `kind` | for example `status_observed`, `action_reserved`, `action_sent`, `action_acked`, `intent`, `seed` |
| `actor` | `watcher`, `coordinator`, `agent`, `sweep`, `cli` |
| `key` | `(run_id, stage, kind, plan_hash, auth_rev)` joined, for resend uniqueness checked under the lock |

Append rules: `O_APPEND` plus fsync under the ledger's own flock; never `write_prepared_bytes` (it is a tmp file plus `os.replace`, which swaps the inode and breaks a flock; export files keep it). Tail repair: before appending, truncate a torn last line. Consumers read only fsynced lines, so a repair never drops a line already read. No rotation, so the cursor stays gapless; `AuditLog` is not reused because it rotates `.1` to `.4`. One seed snapshot line carries the existing `dispatch.json` entries at first start.

Phase 0 file layout, all in the state dir (never in a worktree, so `orca worktree rm` cannot delete it):

| Path | Role |
|---|---|
| `runs/<N>/run.json` | run id sidecar, random id minted by the watcher at `pending`, atomic write, 0600; not a `dispatch.json` field because `Entry` has an exact key set |
| `runs/<N>/instructions/<run_id>__<stage>__<kind>__<plan_hash>__<auth_rev>` | created with `O_CREAT\|O_EXCL`; the name is the unique key; states reserved, sent, acked, uncertain |
| `runs/<N>/intents/...` | intent file written before each GitHub write, marked confirmed after |
| `coordinator.lock` | lifetime flock plus an integer epoch checked by every coordinator verb |
| `.dev/issues/<N>/{result.md,stage.md,continue.md}` | closed files an agent leaves, first line `run: <id>`; a differing or missing id is stale and ignored (fail closed); written to a temp name then renamed |

Consume by rename: `result.md` to `result.consumed.<run>.md`, `stage.md` to `stage.consumed.<run>.md`, `continue.md` to `continue.done`. A new plan hash or a person's re-arm gives a new key.

### 2.2 Phase 1: the SQLite first slice

<!-- Source: Base (original, modified) - trimmed to the first slice per Change #11; Variant 1 (A files) rules 1 and 6 correspond to this slice -->

The first slice is `runs`, `actions` and a change cursor, with the Phase 0 ledger replayed as the import. Remaining tables follow only when a trigger needs them.

| Table | Key columns |
|---|---|
| `meta` | `key PK`, `value`: `ledger_instance_id`, `generation`, `schema_version`, `repo`, `epoch`, `cursor:coordinator` |
| `runs` | `run_id PK` (ULID), `issue`, `generation`, `approval_event_id`, `stage`, `level`, `state CHECK IN (armed,running,result_pending,completed,superseded,aborted,recovery_hold)`, `worktree_path`, `minted_at`, `closed_at`; partial `UNIQUE(issue) WHERE state IN ('armed','running','result_pending')` |
| `actions` | `action_seq INTEGER PK AUTOINCREMENT` (the cursor), `run_id`, `stage`, `kind`, `plan_hash`, `auth_rev`, `epoch`, `state CHECK IN (reserved,sent,acked,uncertain,confirmed)`, `payload_json`, `created_at`, `settled_at`; `UNIQUE(run_id,stage,kind,plan_hash,auth_rev)`; triggers abort DELETE and UPDATE of identity columns |
| `events` | `event_id INTEGER PK`, `ts`, `issue`, `run_id`, `actor CHECK IN (watcher,coordinator,agent,sweep,cli)`, `type`, `payload_json`, `dedup_key UNIQUE NULL`; append-only triggers |

Later, if triggers demand: `github_writes` (the Status the coordinator last wrote, recorded in the transaction that plans the write), `considered` and `consumed_log` (per-row undo, M-06), and the one-to-one `issues` image of `Entry` with CHECKs mirroring `validate()`. Indexes: `actions(run_id)`, `events(run_id,event_id)`, `runs(issue,state)`.

## 3. Writers and readers

<!-- Source: Base (original, modified) - one-writer-per-file rule inserted per Change #3 -->

<!-- Source: Variant 1 (A files), Section 3 - merged per Change #3 (INV-001) -->

Access goes through one module `issue_ledger/store.py` with a `Ledger` Protocol, a file-backed ledger, `SqliteLedger` (Phase 1) and an in-memory `FakeLedger`; the existing `Store` Protocol (`load`, `save`, `lock`, `disabled`) and the pure transitions T-1..T-13 are untouched.

One writer per file. This follows from INV-001: `FileStore.lock` is `LOCK_EX|LOCK_NB` and raises `LockHeld` at once (`record.py` 403-405), and the watcher holds it for the whole locked body, up to 240 s (`cycle.py` 725-727). A verb that wrote `dispatch.json` without the lock would lose its change, because the commit saves the whole loaded document.

- Watcher: the only writer of `dispatch.json`; mints `runs/<N>/run.json` at `pending`, committed before the launch; appends `ledger.jsonl` lines under the ledger flock. Reads GitHub only.
- Coordinator: writes only its own files (instruction and intent files, ledger lines, `coordinator.lock`) under its own lock; reads `dispatch.json` without a lock, as `status_report` does. It is the only GitHub writer and the only producer of `status_observed` lines. Every verb checks the epoch; a stale epoch returns `fenced`.
- Launched worktree agent: never opens the ledger; writes closed files only.
- Person-started session: observed by the sweep, never messaged, never a writer.
- Sweep and status CLI: read-only; Phase 1 uses a `mode=ro` connection.

Ledger files and logs: `audit.jsonl` stays the diagnostics log and is not the ledger (two append logs with different keys would diverge). `launch-prompts.json` moves into ledger lines. The day cap keeps one source, `dispatch.json`.

## 4. How status changes reach coordinators

<!-- Source: Base (original, modified) - "exactly-once effect" replaced per Change #8; "drive" defined per Change #5 -->

Polling by cursor; no triggers (a SQLite trigger cannot wake another process) and no daemon. On each wake the coordinator runs `issue-ledger next --after <seq>` and gets ledger lines above its cursor. The cursor moves only together with the coordinator's own action record, so a crash re-delivers the line and the unique key absorbs it. Guarantee: at-least-once delivery, at-most-once automatic send; an `uncertain` action is never resent.

What "drive" means (INV-004): the watcher skips claimed and pending entries with `already_dispatched` before any Project read (`cycle.py` 981-982) and stores no Status, so it cannot observe moves on owned issues. The coordinator therefore produces `status_observed` lines itself, from its own live Project read at each wake. A ledger line only prompts an evaluation and never authorizes (WORKER-CONTRACT: never act on a Status move alone). Accepted limit, INV-004 part c: nothing pushes to a Claude session, and the sweep is capped at once every 5 minutes (WC-16, a cap not a cadence), so latency is the wake interval plus the watcher cycle for GitHub changes. Optional `next --wait <s>` (Phase 1) polls `PRAGMA data_version` once a second, only while the coordinator is inside that call.

## 5. Events that drive /sc:implement

<!-- Source: Base (original, modified) - gate unchanged in substance; advance-marker handling per Change #7 -->
<!-- Source: Variant 1 (A files), Section 3 rule 7 - merged per Change #5 -->

Inputs that prompt an evaluation (none authorizes by itself): a `status_observed` line, a plan stage report, an approval record. The send happens only when all of these hold:

1. A live Project read made just before shows Status exactly `Implement`, recorded as a ledger observation. A remembered Status never counts.
2. The run is open; its `run_id` and `approval_event_id` match the grant row; the plan-hash approval is `acked` for the same plan hash (claim-time approval does not count).
3. Assignee and labels in the same read match the grant row.
4. The plan stage is closed, no result pending, and `continue.md` carries the current run id and is not yet consumed.
5. Reserve the instruction key (Phase 0: `O_EXCL` file; Phase 1: insert into `actions`); the unique key refuses a second one.

Then `reserved`, send, `sent`, the agent's ack, `acked`. A crash after `reserved` makes the action `uncertain`; it is listed at each wake and never auto-resent. A level worktree, full or full submit starts its own agent, so the coordinator starts no worker for those levels.

Telling a person's Status move from the coordinator's is an owner decision (see Open decisions). Default, fail closed: a Status that differs from the last recorded intent, with no matching intent, is treated as ambiguous and needs renewed authorization by chat or dashboard. The advance-marker comment is not the default: no advance marker exists today (the watcher reads only `CLAIM_MARKER` comments), and it would add a timeline entry per move that may notify subscribers (unverified) and a second non-atomic GitHub write.

## 6. Fit with the existing watcher and coordinator

<!-- Source: Base (original, modified) - launch-prompts and day-cap handling per Change #12 -->

Stays: the pure functions of `record.py`, the `Store` seam and `CrashingStore` (extended to a crashing ledger), the watcher flock, `DISABLED`, 0600 modes, `write_prepared_bytes` for exports and sidecars (not for the ledger), injected `Runner` and `Clock`, fake-runner tests, the single-GitHub-writer rule, `approval_record.py` as grant truth, `audit.jsonl` as diagnostics. Changes: `complete --run` takes the `run_id` as well as the approval event id; `WORKER-CONTRACT.md` "Issue pipeline duties" gets a paragraph on `ingest` and `next`; `launch-prompts.json` becomes ledger lines; `dry-run.json` moves in Phase 1. In Phase 1, `cycle.py` gets a `SqliteStore` through `Deps` and a contract test runs the whole transition suite against `FileStore` and `SqliteStore`.

## 7. Migration path

<!-- Source: Base (original, modified) - re-ordered; five-phase dual-write plan dropped from "build now" per Change #1 -->
<!-- Source: Variant 1 (A files), Section 8 - merged per Change #1 (no data migration, revert-the-release rollback) -->
<!-- Source: Variant 1 (A files) R2 and Variant 2 (B) R2 triggers - merged per Change #6 -->

### 7.1 Phase 0 (now)

1. Write the crash-injection test first: intent, send, settle, with a crash between each step.
2. Run id sidecar, `run:` line with fail-closed check, `O_EXCL` instruction files, intent files, `coordinator.lock` plus epoch, consume by rename.
3. `ledger.jsonl` with tail repair, a seed line, and the `status_observed` producer in the coordinator.

No data migration: `dispatch.json` stays at `SCHEMA_VERSION` 1. Rollback: revert the release; the run-id check fails closed.

### 7.2 Phase 1 (behind four triggers)

Build the SQLite first slice (2.2) when any one fires:

| Trigger | Condition |
|---|---|
| T1 | A crash-injection test or live run shows `dispatch.json` and the ledger disagreeing beyond what the T-8 sweep repairs |
| T2 | Issue 718 or a second coordinator needs a consistent multi-fact read |
| T3 | Lock contention stalls a coordinator verb |
| T4 | A person's move misread as the coordinator's, or a lost state dir seen in practice |

Steps: add the schema and `FakeLedger` with `issue-ledger init|status|export`; import by replaying `ledger.jsonl` in one transaction, refusing if `ledger.db` exists; run both stores under the contract suite; flip reads. Rollback: stop reading the database; the JSONL ledger remains the source until the database is trusted.

## 8. Failure modes and recovery

<!-- Source: Base (original, modified) - Phase 0 failures added; Phase 1 recovery kept -->

- Crash between the two files (INV-002): the ledger and `dispatch.json` cannot be atomic. The gap is built in and stated; it is trigger T1.
- Torn last ledger line: truncated to the last newline before the next append; consumers read only fsynced lines.
- Lost or corrupt state: Phase 0 rebuilds the last-Status record from the live Status and enters `recovery_hold`; a person's move made during the gap is missed once, so an ambiguous move needs renewed authorization. Phase 1 runs `PRAGMA quick_check` at each coordinator start, keeps the damaged file, restores the latest backup (`VACUUM INTO` before every migration and on a schedule), else replays the JSONL ledger or reconstructs from GitHub plus the last `dispatch.json` export under a new `generation`; every recovered active run enters `recovery_hold`; never infer "not sent" from a missing row.
- Crash between a GitHub write and its confirm: the intent stays; the next wake settles it by reading GitHub.
- Coordinator down: records accumulate, the cursor stays, nothing is sent; on restart it replays from the cursor.
- Two coordinators: lifetime flock plus epoch fencing; does not stop a split brain across machines.
- Clock skew: order by `seq` or `action_seq`; leases are the one skew-sensitive field.
- Stale agent files: rejected by `run_id` (and `generation` in Phase 1). The rename-versus-overwrite race (an agent rewriting `stage.md` between read and rename) is mitigated by the run line, not eliminated.
- Concurrency: the path comes from repo config, not the cwd; Phase 1 retries `SQLITE_BUSY` as whole transactions, exit 75 after three tries.
- Security: files are 0600, owner-only; same-user agents are trusted processes; an agent can forge `continue.md`, so the live gate in section 5 is the control; append-only triggers and the allow-list are guard rails.
- Testing: `FakeLedger` for units, temp-dir fixtures with fake runners for integration, a crash-injecting wrapper, one contract suite on both stores.

## 9. Costs and what this does not solve

<!-- Source: Base (original, modified) - precedent claim corrected per Change #9; scope limit added per Change #10 -->

Phase 0 costs: six file kinds each with a format and tests, a hand-built ledger with torn-line repair, and a visible gap between two files until the crash test passes. Phase 1 costs: a package of about six modules (~1200 lines), a migration framework, two stores kept identical, a backup and recovery tool, and a new failure class (a corrupt or locked database).

Precedent: `issue_watch` and `issue_pipeline` use no SQLite; `src/superclaude/cli/review/telemetry.py` imports `sqlite3` (lines 11 and 385). At 6 launches a day Phase 1 buys queries, CHECK constraints, an ordered cursor and atomic multi-fact change, not throughput.

Does not solve:

- The ledger covers issues the watcher or coordinator touches (trigger-labelled or claimed). The watcher discovers only trigger-labelled issues (`cycle.py` 826-830); "every tracked issue" needs a Project scan under the call budget (INV-005, accepted).
- No push to a Claude session (INV-004 part c, accepted).
- GitHub and the local record stay non-atomic.
- Cross-machine coordination.

## 10. Assumptions

<!-- Source: Base (original, modified) - assumptions extended per Change #10 -->

- One coordinator per repo per OS user; local filesystem with working `rename`, `O_EXCL`, flock and, for Phase 1, WAL shared memory and `VACUUM INTO` (SQLite 3.27+); Python 3.10+.
- Same OS user and same HOME for the watcher and the coordinator (INV-009; the state dir is 0700 and the lock is owned by the euid, so a second user gets `lock_invalid`); untraced.
- Scale stays at about 6 launches a day (A-001); the three plan-review defects are not the whole need (A-005 rejected: a dashboard feed and audit are in scope).
- Agents write closed files and never hold a database handle; no timeline actor for Status moves is assumed; tests use fake runners and `uv run pytest`.

## Open decisions for the owner

<!-- Source: Variant 1 (A files), Section 3 rule 4 and Variant 2 (B) Section 5 - merged per Changes #7 and #10 -->

| # | Decision | Options and cost | Default until decided |
|---|---|---|---|
| 1 | Advance-marker comment | Post one marker comment before each coordinator Status move: survives a lost state dir, reuses `marker_comments` patterns, but adds a timeline entry per move (may notify), a second non-atomic GitHub write, and a new predicate | No marker; ambiguous move fails closed and needs renewed authorization |
| 2 | Scope of "every tracked issue" | Keep issues the watcher or coordinator touches, or add a Project scan (call budget, new reads) | Touched issues only |
| 3 | Same OS user and HOME for watcher and coordinator | Confirm, or specify a shared state dir | Assumed same, untraced |
| 4 | Trigger review owner and date | Who reviews T1 to T4, and when | Owner: ________ Date: ________ (left blank for the owner) |
