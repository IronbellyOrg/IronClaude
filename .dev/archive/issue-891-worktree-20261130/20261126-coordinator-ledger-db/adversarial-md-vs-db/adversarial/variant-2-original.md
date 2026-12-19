# Variant B: a SQLite ledger per repo state dir, built now

Source: the best database design of the brainstorm (merged-requirements.md at /home/coder/workspaces/worktrees/IronClaude/issue-891/.dev/brainstorms/20261126-coordinator-ledger-db/merged-requirements.md, Phase 2 and its inputs V1 and V3). This variant argues the database as the first release, not the second: it is the design the brainstorm recommends if the owner accepts the cost today.

## 1. Engine and placement (chosen: SQLite, WAL, one file per repo state dir)

- Engine: stdlib `sqlite3` (no new dependency), `journal_mode=WAL`, `synchronous=FULL`, `foreign_keys=ON`, `busy_timeout=5000`, every write in `BEGIN IMMEDIATE`, version in `PRAGMA user_version`.
- Placement: `<state_dir>/ledger.db` beside `dispatch.json`, `lock` and `DISABLED` (default `~/.local/state/superclaude/issue-watch/<repo>/`). 0700 directory, 0600 file, the existing refusal of network filesystems (`NETWORK_FS_TYPES`: WAL needs shared memory and POSIX locks).
- Why not a central SQLite per OS user: one bad migration or corrupt file stops every repo, and the contract gives each project one coordinator, so a `repo_id` column buys nothing. Why not Postgres: a daemon, credentials and backups in every Coder workspace; it must be readable when the coordinator is down; the repo has no database precedent and tests must run with fake runners and no service; write volume is a few transactions a minute at a 6-per-day launch cap. Why not one DB per workspace: a workspace has no stable path; the repo state dir already is the per-owner boundary.
- Repo allow-list: the slug is checked against `IronbellyOrg/IronClaude` (from `origin`) before the file is created; any other slug, the upstream included, is refused.

## 2. Schema

| Table | Key columns |
|---|---|
| `meta` | `key PK`, `value`: `ledger_instance_id`, `generation`, `schema_version`, `repo`, `project_id`, `epoch`, `next_permitted_at`, `last_completed_cycle_at`, `cursor:coordinator` |
| `issues` | `issue PK`, `state CHECK IN (pending,launched,unknown,failed,abandoned,claimed)`, `attempts`, `launches CHECK IN (0,1)`, `operation_id`, `approver_id`, `approval_event_id`, `approved_at`, `launch_cwd`, `launch_login`, `launch_account_id`, `consumed_at`, `pending_at`, `created_at`, `updated_at`, `lease_expires_at`, `last_reason`: a one-to-one image of `Entry`; the invariants of `validate()` become CHECKs |
| `considered`, `consumed_log` | per-row rows for the day cap and the examined stamp, so an undo touches one candidate (M-06) |
| `runs` | `run_id PK` (ULID), `issue`, `generation`, `approval_event_id`, `stage`, `level`, `state CHECK IN (armed,running,result_pending,completed,superseded,aborted,recovery_hold)`, `worktree_path`, `minted_at`, `closed_at`; partial `UNIQUE(issue) WHERE state IN ('armed','running','result_pending')` |
| `actions` | `action_seq INTEGER PK AUTOINCREMENT` (the change cursor), `run_id`, `stage`, `kind`, `plan_hash`, `auth_rev`, `epoch`, `state CHECK IN (reserved,sent,acked,uncertain,confirmed)`, `payload_json`, `created_at`, `settled_at`; `UNIQUE(run_id,stage,kind,plan_hash,auth_rev)`; triggers abort DELETE and UPDATE of identity columns |
| `github_writes` | `write_id PK`, `issue`, `run_id`, `field`, `intended_value`, `state CHECK IN (intent,confirmed)`, `written_at`, `verified_at`: the Status the coordinator last wrote, recorded in the same transaction that plans the write |
| `events` | `event_id INTEGER PK`, `ts`, `issue`, `run_id`, `actor CHECK IN (watcher,coordinator,agent,sweep,cli)`, `type`, `payload_json`, `dedup_key UNIQUE NULL`; append-only triggers |

Indexes: `actions(run_id)`, `events(run_id,event_id)`, `runs(issue,state)`.

## 3. Writers and readers

All access through one module `issue_ledger/store.py` with a `Ledger` Protocol, `SqliteLedger` and an in-memory `FakeLedger`; a `SqliteStore` implements the existing `Store` Protocol (`load`, `save`, `lock`, `disabled`), so the pure transitions T-1..T-13 are untouched.

- Watcher: writes `issues`, `considered`, `consumed_log`, `meta`, `runs` (mints the run at `pending`, committed before the launch, the FR-010 rule), `events`. Reads GitHub only. Keeps the flock `lock` for the whole cycle (up to 240 s of network calls).
- Coordinator: the only writer of `actions`, `github_writes`, run state transitions to `completed` or `superseded`, and of GitHub. Holds `coordinator.lock` (lifetime flock) and a `meta.epoch` checked on every verb; a stale epoch returns `fenced`.
- Launched worktree agent: never opens the database. It writes a closed file (`result.md`, `stage.md`, `continue.md`) with `run_id` and `generation` in front matter, to a temp name then renamed. An ingestor verb (`issue-ledger ingest`, called by the sweep and by the coordinator at each wake) accepts a file only when the ids match an open run, inserts an `events` row, and renames the file to a consumed name.
- Person-started session: observed by the sweep, never messaged, never a writer.
- Sweep and status CLI: read-only connection (`mode=ro`), no lock; WAL readers never block the writer.

## 4. How status changes reach coordinators

Polling by cursor; no triggers (a SQLite trigger cannot wake another process) and no daemon. On each wake the coordinator runs `issue-ledger next --after <cursor>`: it returns `actions` and `events` rows above the cursor, and the cursor moves only in the same transaction as the coordinator's own action row, so a crash re-delivers the event and the unique key absorbs it (at-least-once delivery, exactly-once effect). Latency is no faster than a wake (WC-16 caps the sweep at once every 5 minutes; that is a cap, not a cadence) plus the watcher cycle for GitHub changes. An optional `next --wait <s>` polls `PRAGMA data_version` every second but only while the coordinator is inside that call.

## 5. Events that drive /sc:implement

Inputs that prompt an evaluation (none authorizes by itself): a `status_observed` event, a plan stage report, an approval record. The send happens only when one transaction passes all of:
1. A live Project read made just before shows Status exactly `Implement`; inserted as an observation. A remembered Status never counts.
2. The `runs` row is open and its `run_id` and `approval_event_id` match the grant row; the plan-hash approval row is `acked` for the same plan hash (claim-time approval does not count).
3. Assignee and labels in the same read match the grant row.
4. The plan stage is closed, no result pending.
5. Insert `actions(run_id, stage, kind='implement', plan_hash, auth_rev)`; the UNIQUE key refuses a second one.
Then `reserved`, send, `sent`, the agent's ack, `acked`. A crash after `reserved` makes the action `uncertain`; it is never auto-resent and is listed for the coordinator at each wake. A new plan hash or a person's re-arm gives a new key. A person's Status move is recognised only by the absence of a pending `github_writes` intent matching the value; an ambiguous move requires renewed authorization by chat or dashboard.

## 6. Fit with the existing watcher and coordinator

Stays: the pure functions of `record.py`, the `Store` seam and `CrashingStore` (as `CrashingLedger`), the watcher flock, `DISABLED`, 0600 modes, `write_prepared_bytes` for exports and sidecars, injected `Runner` and `Clock`, fake-runner tests, the single-GitHub-writer rule, `approval_record.py` as grant truth. Changes: `cycle.py` gets a `SqliteStore` through `Deps`; a contract test runs the whole transition suite against `FileStore` and `SqliteStore`; `complete --run` takes the `run_id` as well as the approval event id; `WORKER-CONTRACT.md` "Issue pipeline duties" gets a paragraph on `ingest` and `next`; `launch-prompts.json` and `dry-run.json` become rows.

## 7. Migration path

1. Add the module, schema, `FakeLedger`, `issue-ledger init|status|export`; nothing calls it. Rollback: delete the file.
2. Shadow write: after each `dispatch.json` save the watcher mirrors it into `issues`, `runs`, `events`; a nightly `verify` diffs them; the JSON file stays the truth.
3. Flip the watcher to the database; `dispatch.json` is rewritten from the ledger after each commit for one release as the downgrade path. Rollback: `store_backend: file`, losing at most the last cycle.
4. Mint `run_id` at claim, ingest closed files by id, `actions` and the `implement` gate, `github_writes`; delete mtime comparisons.
5. Retire the `dispatch.json` writing and the file ingest after two clean releases.
Import: `issue-ledger init --from dispatch.json`, one transaction, refuses if `ledger.db` exists. Smallest first slice that removes the review defects: `runs` plus `actions` plus the run-id check on files (phase 4's core), without moving the watcher.

## 8. Failure modes and recovery

- Lost or corrupt database: `PRAGMA quick_check` at each coordinator start; on failure keep the damaged file, restore the latest backup (`VACUUM INTO` before every migration and on a schedule), else reconstruct from GitHub plus the last `dispatch.json` export under a new `generation`; every recovered active run enters `recovery_hold`; never infer "not sent" from a missing row. Run history and `actions` beyond the last backup are lost.
- Crash mid-write: SQLite transactions are atomic; the `pending` commit before launch survives; T-8 sweeps orphans. A crash between a GitHub write and its confirm leaves a `github_writes` intent, settled at the next wake by reading GitHub.
- Coordinator down: rows accumulate, the cursor stays, nothing is sent; on restart it replays from the cursor.
- Two coordinators: lifetime flock plus epoch fencing; does not stop a split brain across machines.
- Clock skew: order by `action_seq`, not time; leases are the one skew-sensitive field.
- Stale agent files: rejected by `run_id` and `generation`.
- Concurrent worktrees: the path comes from repo config, not the cwd; one writer at a time; `SQLITE_BUSY` retried as whole transactions, exit 75 after three tries.
- Security: the file is 0600 and owner-only; same-user agents are trusted processes; append-only triggers and the allow-list are guard rails, not access control.
- Testing: `FakeLedger` for units, a temp-dir `SqliteLedger` with fake runners for integration, a crash-injecting wrapper, one contract suite on both stores.

## 9. Costs and what this variant does not solve

A new package (about six modules, ~1200 lines), a migration framework, two stores kept identical during phases 1-4, a backup and recovery tool, and a new failure class (a corrupt or locked database) that files do not have. No SQLite precedent exists in `issue_watch` or `issue_pipeline`. The database cannot push to a Claude session; latency is bounded by the wake. GitHub and the ledger stay non-atomic. Cross-machine coordination is out of scope. At the present 6-launches-per-day volume the database buys queries, CHECK constraints and an ordered cursor, not throughput.

## 10. Assumptions

One coordinator per repo per OS user; local filesystem; Python 3.10+ `sqlite3` with WAL and `VACUUM INTO` (SQLite 3.27+); agents write closed files and never hold a database handle; no timeline actor for Status moves is assumed; tests use fake runners and `uv run pytest`.
