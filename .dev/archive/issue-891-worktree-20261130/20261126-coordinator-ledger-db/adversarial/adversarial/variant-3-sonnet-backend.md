# Variant 3 (BACKEND): one SQLite ledger per OS user per machine, verb-first API

## 1. Engine and placement

Engine: SQLite in WAL mode (stdlib `sqlite3`, `uv run`). Placement: ONE central file per OS user per machine, `~/.local/state/superclaude/ledger/ledger.db` (dir 0700, file 0600), holding every repo and every worktree, with a `repo_id` column on every table. Not per repo state dir.

- Against per-repo state dir: the failures in the reviews cross checkouts (M-01 continue.md read in another checkout, M-07 claim checkout vs worktree). Worktrees and the state dir are different directories, so a per-repo file gives no single owner either. One absolute, machine-wide path is reachable from every worktree and every Claude session of that OS user without path hunting.
- Against Postgres: needs a daemon, credentials and backups per Coder workspace; the repo has zero database precedent and tests must run with fake runners and no service. WAL SQLite gives atomic multi-row transactions, which is all we need at roughly 10 writes per minute.
- Against per-workspace: Coder workspaces are per-user; "workspace" has no stable path. Per OS user is the honest boundary. A second OS user gets its own ledger and its own coordinator (the "one coordinator per project" rule already implies one per user).
- Cost: blast radius is every repo of the user. Mitigated by backups (section 8). Network filesystems stay refused (reuse `NETWORK_FS_TYPES`), because WAL needs shared memory and POSIX locks.

## 2. Schema

All times UTC `YYYY-MM-DDTHH:MM:SSZ` text. `PRAGMA journal_mode=WAL; synchronous=FULL; foreign_keys=ON; busy_timeout=5000; user_version=<schema>`.

- `meta(key PK, value)`: `ledger_id` (uuid), `schema_version`, `created_at`.
- `repos(repo_id PK, slug UNIQUE, project_id, enabled)`: slug is `IronbellyOrg/IronClaude`; a CHECK refuses any slug not in an allow list stored in `meta` (upstream cannot be registered).
- `issues(repo_id, issue_no, PK(repo_id, issue_no), observed_status, observed_status_at, observed_by CHECK IN ('person','coordinator','unknown'), assignee_login, labels_json, approved_event_id, obs_rev INTEGER)`: the live GitHub picture as last read; `obs_rev` bumps on any change.
- `runs(run_id PK 'r_'+ULID, repo_id, issue_no, stage, level, state, approval_event_id, operation_id, worktree_path, token_hash, minted_at, lease_expires_at, closed_at, close_reason)`. `state CHECK IN ('minted','launching','launched','working','reported','completed','blocked','failed','abandoned','superseded')`. Partial unique index `one_live_run ON runs(repo_id, issue_no) WHERE closed_at IS NULL` gives exactly one open run per issue. Maps dispatch.json: pending=launching, claimed=a run minted by a person session (`origin='person'`, column `origin`).
- `stages(run_id, stage, PK(run_id, stage), state CHECK IN ('open','done','blocked','failed'), started_at, ended_at, outcome)`: replaces planned `stage.md`.
- `events(event_id INTEGER PK AUTOINCREMENT, ts, repo_id, issue_no, run_id NULL, actor CHECK IN ('watcher','coordinator','agent','person','sweep'), kind, payload_json, idem_key UNIQUE NULL)`. Append-only: `BEFORE UPDATE`/`BEFORE DELETE` triggers `RAISE(ABORT)`. Index `(repo_id, event_id)`, `(run_id, event_id)`.
- `instructions(instruction_id PK, run_id, kind CHECK IN ('plan','implement','continue'), idem_key UNIQUE = run_id||':'||kind||':'||plan_hash, state CHECK IN ('decided','sent','acked','uncertain','void'), gate_json, decided_at, sent_at, acked_at, dispatch_id)`. Records every instruction and fixes the resend loop (M-04).
- `github_writes(write_id PK, repo_id, issue_no, run_id, field, value, idem_key UNIQUE, written_at, verified_at)`: the Status the coordinator last wrote. A Status read that differs from the last row where `field='status'` and is not a pending write is a person's move (`observed_by='person'`), no marker comment needed.
- `watcher_meta(repo_id, key, value)` (`next_permitted_at`, `last_completed_cycle_at`), `considered(repo_id, issue_no, at)`, `consumed(repo_id, issue_no, consumed_at)`: the dispatch.json cooldown and day cap, as separate rows so a restore touches only a candidate's rows (M-06).
- `coord_lease(repo_id PK, holder, epoch INTEGER, expires_at)`, `coord_cursor(repo_id PK, epoch, last_event_id, heartbeat_at)`.

## 3. Writers and readers

All access goes through one module `superclaude/cli/ledger/` exposing a `Ledger` Protocol (like `Store`), with `SqliteLedger` and an in-memory `FakeLedger`. Every verb is one `BEGIN IMMEDIATE` transaction with an `idem_key`; a repeat returns the stored result, never a second row.

- Watcher: verbs `observe` (upserts `issues`, event `observed`), `run-mint` (creates the run in `launching`, inserts `consumed`, then COMMIT before launch, same durable-before-launch rule as FR-010), `run-launched`, `run-unknown`, `sweep`. Reads GitHub only. Replaces `FileStore` calls in `cycle.py`; pure `record.py` transitions stay and operate on rows loaded into the existing `StoreDoc`.
- Coordinator: sole GitHub writer. Verbs `next` (events after cursor), `gate` (section 5), `instruct-decide/sent/ack`, `status-intent` then `status-written` (two-step: intent row before the `gh` call, `verified_at` after), `complete`, `advance`, `run-close`. The existing `issue-pipeline complete/advance/claim-status` verbs keep their names and become thin callers.
- Launched worktree agent: verb `superclaude ledger report --run r_X --token T --kind stage_done|result|blocked --body-file f`. It may only INSERT into `events` (actor `agent`) and `stages` for its own run; it cannot change `runs.state` or `issues`. The token is minted at `run-mint`, only its sha256 is stored, and it travels in the launch prompt. A closed or superseded run rejects with `run_closed`. Decision on the open question: agents write a report, never state; the coordinator's `ingest` turns a report into a transition.
- Person-started session: `ledger claim --issue N` mints a run with `origin='person'` (T-11 equivalent). Same verb the watcher uses.
- Sweep: read-only connection (`mode=ro` URI), selects runs with `lease_expires_at < now` and cursors behind head; emits report only.
- Status CLI: read-only; replaces `status_report` reading dispatch.json without lock (WAL readers never block).

## 4. How status changes reach coordinators

Polling with a cursor, not triggers. SQLite triggers cannot wake another process, so none are used for notification. `coord_cursor.last_event_id` is the position; `superclaude ledger next --repo R --wait 30` does `SELECT ... WHERE event_id > cursor` and, while empty, re-checks `PRAGMA data_version` plus `SELECT max(event_id)` every 1 s up to the wait. Latency: at most about 1 s while a coordinator is inside `next --wait`; otherwise the existing coordinator wake interval (cron sweep) because a Claude session cannot be pushed to by the DB. The cursor advances only in the same transaction as the coordinator's action row (`instruct-decide`, `status-intent`), so a crash between read and act re-delivers the event and the idempotency key absorbs it. At-least-once delivery, exactly-once effect.

## 5. Events that drive /sc:implement

`gate --run r_X --kind implement` runs in one read transaction and returns `go` only if ALL hold; the snapshot is stored as `instructions.gate_json`:

1. `runs.closed_at IS NULL` and `runs.run_id` is the issue's single live run (stale-run rejection by id, fixing M-01 and M-02, not by mtime).
2. `issues.observed_status = 'Implement'` and `observed_status_at` within 120 s, else the coordinator re-reads GitHub itself and calls `observe` first (live Status, not a remembered one).
3. `runs.approval_event_id` equals `issues.approved_event_id` (approval still current) and a `plan_hash` from `stages` where `stage='plan'` is `done`.
4. Assignee equals the claiming login; required labels present in `labels_json`.
5. No `instructions` row exists with `idem_key = run||':implement:'||plan_hash` in state `sent`, `acked` or `uncertain`.

On `go` the coordinator does `instruct-decide` (INSERT, state `decided`), sends via Orca, then `instruct-sent` with `dispatch_id`. Send failure of unknown outcome becomes `uncertain`, never resent automatically (same rule as the adoption `uncertain` row). The agent's first `report --kind ack` moves it to `acked`. A blocked or failed stage writes `stages.state` and an event but sends nothing; only a new `plan_hash` or a person-driven new run changes the key (fixes M-04). `result.md` is accepted only as an event with the run's `run_id` and `stages` row `done`, so an old result cannot finish a re-armed run (M-02), and a worktree Plan run reports `plan_waiting` as a stage event, giving the coordinator evidence before it writes `result.md` (M-05).

## 6. Fit with the existing watcher and coordinator

Stays: pure transition functions and their tests, `Store`-style Protocol seam with `CrashingStore` wrapping (`CrashingLedger`), fake `Runner` for GitHub and Orca, the `DISABLED` kill file, 0600/0700, the 240 s cycle deadline, 6/day cap and cooldown semantics, the `issue-pipeline` verb names, `approval_record.py` states (`recorded/instructed/acked/revoked`) which map onto `instructions`. Changes: `FileStore.lock()` flock is replaced by SQLite write locks plus `coord_lease` for the coordinator role. The atomic-write helper is no longer needed for state, since a transaction is atomic and fsynced by WAL with `synchronous=FULL`; it stays for exported files. GitHub-write rule is enforced in code: only verbs in the `coordinator` group can insert `github_writes`, and agents' token cannot reach them. Launch prompts (`launch-prompts.json`) and `dry-run.json` become rows (`watcher_meta`, `considered` with `dry_run` flag).

## 7. Migration path

1. Ship the ledger module, schema, `Ledger` Protocol, `FakeLedger`, `ledger init|status|export` verbs. Nothing calls it. Rollback: delete the dir.
2. Shadow write: the watcher cycle mirrors each save of dispatch.json into `runs`/`consumed`/`events` after the file save succeeds; a nightly `ledger verify` diffs the two. dispatch.json stays the truth. Rollback: stop mirroring.
3. Flip the watcher to read and write the ledger; dispatch.json is rewritten from the ledger on each commit for one release (a downgrade path). Rollback: flag `ledger.primary=false` returns to the file, losing at most the last cycle.
4. Mint `run_id` and token at claim; `ledger report` replaces `result.md`; `.md` files still written and ingested as events with `run_id` read from front matter.
5. Gate and `instructions` table for `/sc:implement`; `github_writes` for Status; remove mtime comparisons.
6. Retire dispatch.json writing and the `.md` ingest after two clean releases.

Minimum viable step: phase 3 limited to `instructions` plus `github_writes` and `run_id`, since those remove M-01, M-02, M-04 without moving the watcher.

## 8. Failure modes and recovery

- Lost database: `ledger rebuild` reconstructs `issues` and `runs` from GitHub (Status, assignee, labels, approvals) and dispatch.json if present; `instructions` become `uncertain` for any live run, requiring `worker-list` reading before resend. Loses day-cap precision (rebuilt conservatively as full) and history.
- Corruption: `PRAGMA quick_check` at each coordinator start; on failure rename to `ledger.db.corrupt-<ts>`, restore latest backup, replay by rebuild. Backups: `VACUUM INTO` hourly into `backups/` keeping 24, plus before every migration.
- Crash mid-write: transactions roll back; WAL recovery on open. The `launching` row committed before the Orca call is the only half-done state, swept to `abandoned/pending_orphan` after the lease, as T-8.
- Coordinator down: events accumulate; cursor resumes. Nothing starts, as the contract says.
- Two coordinators: `coord_lease` with an `epoch`; every coordinator verb passes its epoch and a stale epoch returns `fenced`. Lease 90 s, renewed by `next`.
- Clock skew: ordering uses `event_id`, not time; times are only for leases, with the existing 60 s skew warning.
- Stale agent writes: rejected by run_id and token hash; `run_closed` logged as an event, never applied.
- Concurrent worktrees: WAL permits one writer at a time; `busy_timeout` 5 s, verbs retry three times then exit 75 `lock_held`, matching the current exit code.
- Migration: `user_version` checked on open; a newer version refuses to run (the `store_invalid` rule); older runs `migrate` in one transaction after a backup.

## 9. Risks and what this design does not solve

- A person can still edit the DB with `sqlite3`; 0600 stops other users, not the owner. Append-only triggers are guard rails, not security.
- Central file couples all repos: one bad migration stops every watcher. Needs the pre-migration backup to be tested.
- A Claude coordinator cannot be woken by the DB; latency is bounded by its own wake loop.
- Agents in a worktree need the `superclaude` CLI and the ledger path; a sandbox that hides `~/.local/state` breaks reports, so `.md` ingest stays as a fallback and costs two paths for a while.
- Does not decide who may approve; approvals stay in GitHub issue fields.
- Reviews' M-03, M-07, M-08, M-10 are plan-level questions the ledger supports but does not answer.

## 10. Assumptions

- Linux, local ext4/xfs home directory, Python 3.10+ stdlib `sqlite3` with WAL and `VACUUM INTO` (SQLite 3.27+).
- One OS user runs the watcher, coordinator and agents of a project; several users each get their own ledger.
- Write volume stays under about 100 transactions per minute.
- The origin remote is `IronbellyOrg/IronClaude`; the allow list in `meta` is set at `ledger init` from it.
- Tests use `FakeLedger` for unit tests and a temp-dir `SqliteLedger` with fake runners for integration; no service is required.
