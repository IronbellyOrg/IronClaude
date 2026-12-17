# Variant 1 (ARCHITECT): SQLite ledger behind the existing Store seam, one database per repo state dir

## 1. Engine and placement

Engine: SQLite (stdlib `sqlite3`, WAL journal, `synchronous=FULL`, `BEGIN IMMEDIATE` for every write). Placement: one `ledger.db` per repo state dir, next to `dispatch.json` and `lock` (default `~/.local/state/superclaude/issue-watch/<repo>/`). The path keeps the existing `NETWORK_FS_TYPES` refusal and 0600/0700 modes.

Why not the alternatives:
- Postgres is a service to install, secure and keep up in every Coder workspace; the ledger must survive when the coordinator is down and be rebuildable, so a second thing that can be down is the wrong trade. Nothing here needs more than a few writers on one machine.
- One database per workspace or central mixes repos, so one corrupt file or one schema migration blocks every repo, and several OS users cannot share a WAL file safely. The coordinator already owns exactly one project (WORKER-CONTRACT, "each project has one coordinator"), so per-repo matches ownership.
- Plain JSON files keep the pain points: no transaction across "entry + run + event", no unique constraint to stop a resend, no query for "latest event per run".

The architectural point: the ledger sits behind the existing `Store` Protocol in `record.py`. A new `SqliteStore` implements `load() -> StoreDoc`, `save(doc)`, `lock()`, `disabled()`. The pure transition functions T-1..T-13 stay untouched; only persistence changes.

## 2. Schema

File: `src/superclaude/cli/issue_ledger/schema.sql` plus `migrations.py` (ordered `MIGRATIONS: dict[int, Callable[[Connection], None]]`, same idea as the existing empty `MIGRATIONS`). Version in `PRAGMA user_version`. Tables:

- `meta(key PK, value)`: `created_at`, `next_permitted_at`, `last_completed_cycle_at`, `schema_version`, `repo`, `project_id`. This keeps the rate-limit cooldown separate from entries (fixes M-06: undo is per-row, not whole-document).
- `issues(issue INTEGER PK, state CHECK IN (pending,launched,unknown,failed,abandoned,claimed), attempts, launches CHECK IN (0,1), operation_id, approver_id, approval_event_id, approved_at, launch_cwd, launch_login, launch_account_id, consumed_at, pending_at, created_at, updated_at, lease_expires_at, last_reason)`: a one-to-one mapping of `Entry`, so the 17 fields stay and `validate()` invariants become CHECK constraints.
- `considered(issue PK, examined_at)` and `consumed_log(consumed_at)`: day cap (6 per 24 h).
- `runs(run_id INTEGER PK AUTOINCREMENT, issue, repo, kind CHECK IN (watcher_launch,coordinator_worker,person_session), stage, level, approval_event_id, operation_id, worktree_path, state CHECK IN (armed,running,result_pending,completed,superseded,aborted), result_outcome, result_comment_marker, created_at, closed_at, UNIQUE(issue) WHERE state IN ('armed','running','result_pending'))`. The partial unique index allows exactly one open run per issue.
- `status_observations(obs_id PK, issue, project_status, observed_at, source CHECK IN (coordinator_write,coordinator_read,watcher_read), actor_login, run_id NULL)`: the answer to "did a person or the coordinator move this Status": the coordinator inserts a `coordinator_write` row in the same transaction as its GitHub write is intended, then confirms it.
- `events(event_id INTEGER PK, run_id, issue, ts, actor CHECK IN (watcher,coordinator,agent,person,sweep,cli), type, payload_json, dedup_key UNIQUE NULL)`: append-only; no UPDATE or DELETE granted by the store API.
- `instructions(instr_id PK, run_id, issue, command, status_at_send, approval_event_id, sent_at NULL, acked_at NULL, state CHECK IN (planned,sent,acked,failed), UNIQUE(run_id, command))`: records that an instruction exists and was sent (section 5).
- `grants(issue PK, ...)`: not duplicated; the existing approval/adoption rows in `approval_record.py` stay the grant truth. The ledger stores `approval_event_id` references only.

Indexes: `events(run_id, event_id)`, `events(type, event_id)` (for the notification cursor), `runs(issue, state)`, `status_observations(issue, obs_id DESC)`.

run_id: minted by the writer that arms the run (watcher at T-4 `pending`, or `/sc:issue --claim` via the `issue-ledger` CLI), as the `runs.run_id` autoincrement plus the existing `approval_event_id`. It is written into the worktree file `.dev/issues/<N>/run.json` (`{run_id, ledger_instance_id, issue}`) at launch. `ledger_instance_id` is a random UUID in `meta`, so a file from a rebuilt database is rejected too.

## 3. Writers and readers

All writes go through one module `issue_ledger/store.py` (`LedgerPort` Protocol: `arm_run`, `record_event`, `plan_instruction`, `mark_sent`, `close_run`, `observe_status`). No other code opens the database.

- Watcher (`cycle.py`): reads GitHub, writes `issues`, `considered`, `meta`, `runs` (arm) and `events` (`launch_pending`, `launched`, `unknown`). It holds `lock()` for the cycle as today; the pre-launch durable `pending` becomes one committed transaction. It never writes GitHub.
- Coordinator: the only writer of `status_observations.coordinator_write`, `instructions`, `runs.state` transitions to `completed`/`superseded`, and of GitHub. Calls `superclaude issue-pipeline complete --run <run_id>`, which now also closes the run row and the result marker in one transaction.
- Launched worktree agent: does not open the database. It writes closed files only: `.dev/issues/<N>/result.md` carrying `run_id` and `ledger_instance_id` in front matter. This answers the open question conservatively: the agent's checkout is not trusted with a shared DB handle (concurrent worktrees, stale agents), and an ingestor keeps one schema owner.
- Ingestor: `superclaude issue-ledger ingest` (called by the sweep and by the coordinator wake) reads result/stage/continue files, accepts a file only if its `run_id` equals an open run's id and instance id matches, then inserts an `events` row (`result_file_seen`, `dedup_key = run_id:sha256(file)`) and moves the run to `result_pending`. A stale file (old `run_id`) inserts a `stale_file_rejected` event and changes nothing (M-01, M-02).
- Person-started session: not a writer. The sweep observes it and inserts a `runs(kind=person_session)` row and event for visibility; never messaged (WC-16).
- Sweep (`/sc:sweep`): read-only on the ledger except through `ingest` (which is a separate verb). The report adds a section from `runs`/`instructions`.
- Status CLI: `superclaude issue-ledger status [--issue N] [--json]` opens the DB read-only (`mode=ro` URI) without the lock; WAL lets it read during a cycle.

## 4. How status changes reach coordinators

Polling of the ledger, no triggers. The coordinator already wakes and runs the sweep at most every 5 minutes (WC-16). On each wake it runs `issue-ledger next --after <cursor>`, which returns `events` rows with `event_id > cursor` of types it handles (`status_changed`, `result_file_seen`, `launch_unknown`, `stale_file_rejected`, `run_armed`), and stores its cursor in `meta(key='cursor:coordinator')` only after it has acted. Latency: up to the wake interval (5 minutes worst case), plus the watcher cycle period for GitHub changes. SQLite triggers cannot reach another process, so a trigger would only write more rows; a notification would need a daemon that the "coordinator may be down" constraint forbids. Optional later scaffolding (not built): `issue-ledger next --wait <s>` using a 1 s poll on `PRAGMA data_version` for a faster in-session wake.

## 5. Events that drive /sc:implement

The coordinator sends (or, at level `worktree`/`full`, the launched agent is told to continue) the implement instruction only when one transaction in `issue-ledger gate --issue N --command implement` passes all checks, then inserts the `instructions` row:

1. A live Project read, done by the coordinator immediately before, inserted as `status_observations(source=coordinator_read)`, shows Status == Implement. A remembered Status never counts.
2. A `runs` row exists in `armed|running` with a matching `run_id` and `approval_event_id`; approval is the plan-hash approval row (`record-mark` = `acked`) tied to the same plan hash, not the claim-time approval.
3. Assignee and required labels from the same live read match the grant row.
4. `result_pending`/`completed` is absent for this run (the plan stage for this run is closed).
5. No `instructions` row exists with `(run_id, command='implement')` in `planned|sent|acked`.

Resend prevention: `instructions UNIQUE(run_id, command)`. The coordinator inserts `planned`, performs `reply`/`worker-send`, then marks `sent` with `sent_at`; a crash between leaves `planned`, which the next wake settles by asking the worker (`worker-list`) rather than resending (same pattern as the `uncertain` adoption row). A blocked or failed stage never re-fires because the run keeps its `sent` row (M-04). A person re-arming Implement creates a new `run_id` (the watcher sees a new Status observation by a non-coordinator actor with no matching `coordinator_write`), so a new instruction is legitimate. This replaces file-time comparisons with id equality.

## 6. Fit with the existing watcher and coordinator

Stays: `record.py` pure functions and state names; the `Store` Protocol and `CrashingStore` wrapper; `lock` file with flock and inode re-check (it still serializes the watcher cycle; SQLite's own lock guards single transactions); `DISABLED` kill file; 0600 modes; atomic-write helper `write_prepared_bytes` (used for `run.json` and the JSON export); injected `Runner` and `Clock`; fake-runner tests; the single-GitHub-writer rule.

Changes: `cycle.py` receives a `SqliteStore` through `Deps` (tests keep using an in-memory `FakeStore`, and a new contract test runs the same transition suite against `FileStore` and `SqliteStore`, so the two cannot drift). `complete.py` gains `--run <run_id>` accepted alongside the current approval event id. `WORKER-CONTRACT.md` "Issue pipeline duties" gets a paragraph on `issue-ledger next/gate/ingest`. Tests use `sqlite3.connect(":memory:")` or `tmp_path`, never a real state dir. `dispatch.json` becomes a read-only export written after each commit (phase 1 to 3) so existing readers and the `status_report` keep working.

## 7. Migration path

1. Phase 1 (minimum viable step): add `issue_ledger` package, `SqliteStore` behind `Store`, dual-write: SQLite is truth for `issues`/`meta`; `dispatch.json` regenerated after each commit. Contract tests on both stores. Rollback: set `store_backend: file` in config; `dispatch.json` is current, so nothing is lost.
2. Phase 2: `runs` table plus `run.json` in the worktree; `complete --run`; ingestor rejects stale files by id. Rollback: ignore the `run.json` check (flag `ledger_run_checks: off`); old mtime rule is still present in code for one release.
3. Phase 3: `events`, `instructions`, `gate`, and the coordinator's `next` cursor. Rollback: stop calling `gate`; the coordinator falls back to the current `stage-status` path.
4. Phase 4: `status_observations` and person-vs-coordinator Status attribution, removing the marker comment. Rollback: marker comment path stays behind a flag until observed in production.
5. Phase 5: retire `dispatch.json` as a source of truth (keep export for one release), then drop file-time comparisons.

Import at phase 1: `issue-ledger init --from dispatch.json` reads the validated document once, in one transaction; refuses if `ledger.db` exists.

## 8. Failure modes and recovery

- Lost or corrupt database: `PRAGMA integrity_check` at open; on failure the store raises `store_invalid` (the existing closed reason), the watcher stops, and `issue-ledger rebuild` recreates it from the last `dispatch.json` export plus a GitHub read, writes a new `ledger_instance_id` (old worktree files then fail the id check and are rewritten by a re-arm), and marks open runs `aborted` with an event. Run history and `instructions` are lost beyond the last backup; a nightly `VACUUM INTO ledger.db.bak` bounds this to a day.
- Crash mid-write: SQLite transactions are atomic; the pre-launch `pending` commit survives, T-8 sweeps orphans as today.
- Coordinator down: events accumulate; the cursor stays; nothing is sent; on restart it replays from its cursor. Duplicate handling is by `dedup_key` and `UNIQUE(run_id, command)`.
- Two coordinators: the `meta` row `coordinator_lease(owner, expires_at)` taken with `BEGIN IMMEDIATE`; the second sees a live lease and exits. A lease is advisory beyond the DB, so GitHub writes still rely on the `grants` row rule; this does not fully prevent a split brain across machines.
- Clock skew: all instants come from the writer's `Clock`; ordering uses `event_id`, not time. Leases (60 min) still use wall time and are the one skew-sensitive field.
- Stale agent writes: an agent only writes files; the ingestor rejects mismatched `run_id`. An agent from an old run that keeps running can still waste work, but cannot move state.
- Concurrent worktrees: they share nothing in the database; the ledger path is derived from the repo config, not from the cwd. `SQLITE_BUSY` is handled by `busy_timeout=5000` and a retry of whole transactions.

## 9. Risks and what this design does not solve

- Costs: a new package (~6 modules, ~1200 lines), a migration framework to maintain, and two stores to keep identical during phases 1-4.
- WAL needs `-wal`/`-shm` files in a local, same-user directory; several OS users in one Coder workspace each get their own ledger, so two coordinators under different users never see each other.
- Cross-machine coordination is out of scope (a laptop and a Coder workspace have separate ledgers).
- 5-minute notification latency stays.
- It does not make GitHub and ledger atomic: after a GitHub write succeeds and before the ledger confirm, a crash leaves `planned`; the design only makes this visible and idempotent.
- The agent-must-not-write rule means the result is only seen at the next wake plus ingest.
- Complexity may exceed what a 6-per-day issue flow needs; phase 1 alone fixes M-06 only, and M-01/M-02/M-04 arrive in phases 2-3.

## 10. Assumptions

- One coordinator per repo per OS user; the state dir is on a local filesystem.
- Python 3.10+ stdlib `sqlite3` is built with WAL support (true on Linux builds used by uv).
- The 5-minute wake cadence is acceptable latency for pipeline instructions.
- The watcher can obtain the actor of a Project Status change from GitHub (issue timeline) to attribute person moves; if not, the marker comment stays.
- Existing approval/adoption rows in `approval_record.py` remain the grant truth and are not moved into the ledger.
- Tests will keep fake runners and a fake clock; no test touches a real state dir.
