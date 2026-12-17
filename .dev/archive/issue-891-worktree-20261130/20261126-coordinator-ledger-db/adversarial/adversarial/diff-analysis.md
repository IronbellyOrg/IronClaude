# Diff Analysis: spec Comparison (coordinator ledger database)

## Metadata
- Generated: 2026-11-26T21:40:00Z
- Variants compared: 3 (V1 sonnet:architect, V2 haiku:analyzer, V3 sonnet:backend)
- Total differences found: 25
- Categories: structural (3), content (8), contradictions (4), unique (6), shared assumptions (4)
- Orchestrator: this pipeline run (no separate debate-orchestrator agent; steps 1, 3, 4 done inline, advocates and merge executor as sub-agents)

## Structural Differences

| # | Area | V1 | V2 | V3 | Severity |
|---|---|---|---|---|---|
| S-001 | Section order | Follows the required 10 headings | Same 10 headings plus an opening "identity before infrastructure" thesis paragraph | Same 10 headings | Low |
| S-002 | Schema presentation | Table list with CHECK constraints inline; names a file layout (`schema.sql`, `migrations.py`) | Prose-heavy table list, adds `dispatch(entry_json)` retaining the old entry as a JSON blob | Table list with triggers (append-only `RAISE(ABORT)`) and a `repos` allow-list | Medium |
| S-003 | Migration structure | 5 phases, each with a rollback flag; phase 1 = SqliteStore behind `Store` | 4 phases; phase 1 = identity only (no storage change) | 6 phases; phases 1-2 = module plus shadow write, nothing reads it | Medium |

## Content Differences

| # | Topic | V1 | V2 | V3 | Severity |
|---|---|---|---|---|---|
| C-001 | Placement | One `ledger.db` per repo state dir | One per repo state dir, owned by the coordinator's OS user, outside every checkout | ONE file per OS user per machine, `repo_id` on every table | High |
| C-002 | How an agent reports | Writes closed files only; an `issue-ledger ingest` verb reads them and accepts by `run_id` plus `ledger_instance_id` | Proposed narrow ledger-report operation appends reports; Markdown stays beside source with path and hash | `ledger report --run --token` verb may only INSERT events and stages for its own run; token hash stored; `.md` ingest kept as fallback | High |
| C-003 | Run identity | `runs.run_id` autoincrement plus approval_event_id, written to `.dev/issues/<N>/run.json`, plus `ledger_instance_id` | UUID `run_id`, `generation` column changes after reconstruction | `r_`+ULID plus a per-run token (sha256 stored) in the launch prompt | Medium |
| C-004 | Person vs coordinator Status move | `status_observations(source, actor_login)`; keeps the marker comment until proven; depends on the GitHub timeline actor | `last_status_write_action`, intended and confirmed value per action; ambiguous or away-and-back moves require renewed authorization | `github_writes` with intent row then `verified_at`; a differing live Status with no pending write is `observed_by='person'`; no marker comment | High |
| C-005 | Notification | Poll `issue-ledger next --after <cursor>` at each coordinator wake (5 min) | Coordinator polls pending actions every 5 s while active | `next --wait 30` re-checks `PRAGMA data_version` every 1 s; otherwise the cron wake interval | Medium |
| C-006 | Two-coordinator guard | `meta.coordinator_lease` with `BEGIN IMMEDIATE`; admits it is advisory beyond the DB | Non-blocking lifetime flock `coordinator.lock`; never steals by heartbeat | `coord_lease` with `epoch` fencing on every coordinator verb | Medium |
| C-007 | Fate of `dispatch.json` | Read-only export after each commit, retired after a release | `dispatch` table holds `entry_json`; JSON export for recovery only | Rows; rewritten from ledger for one release as downgrade path | Low |
| C-008 | Backup and recovery | Nightly `VACUUM INTO`; `rebuild` from last export plus GitHub; new `ledger_instance_id` | Online backup; without one, `recovery_hold` on every active run under a new generation | Hourly `VACUUM INTO` keep 24, plus before every migration; `quick_check` at coordinator start; rebuild marks live instructions `uncertain` | Medium |

## Contradictions

| # | Point of Conflict | V1 | V2 | V3 | Impact |
|---|---|---|---|---|---|
| X-001 | How often the coordinator can look at the ledger | "up to the wake interval (5 minutes worst case)" | "The coordinator's existing wake loop queries ... every five seconds while active" | "about 1 s while inside `next --wait`; otherwise the cron wake interval" | High. WORKER-CONTRACT WC-16 runs the sweep at most every 5 minutes on a wake; V2's 5 s loop has no basis in the repo and a Claude session cannot poll itself |
| X-002 | Does flock stay | Keeps `lock` flock for the watcher cycle | Keeps the watcher flock and adds a coordinator lifetime flock | "`FileStore.lock()` flock is replaced by SQLite write locks plus `coord_lease`" | Medium |
| X-003 | Is atomic write still needed | `write_prepared_bytes` kept for `run.json` and export | Kept for reports, export, backups | "No longer needed for state" | Low |
| X-004 | Who decides person-vs-coordinator | Assumes GitHub timeline gives the actor | States polling "cannot prove who made an identical-value change" | Treats any non-pending differing Status as a person's | High. If the timeline does not expose the actor V3 attributes a coordinator write that was never recorded as a person's and V1 loses its main saving |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | V1 | `SqliteStore` behind the existing `Store` Protocol with one contract test run against both `FileStore` and `SqliteStore` so they cannot drift | High |
| U-002 | V1 | `ledger_instance_id` in every worktree file, so files from a rebuilt database are rejected | Medium |
| U-003 | V2 | Phase 1 ships identity only (run id in launch context and reports) before any storage migration; "database supplies transactions, identifiers supply correctness" | High |
| U-004 | V2 | `recovery_hold` state and `generation`: never infer "not sent" from missing rows | High |
| U-005 | V3 | Per-run token (hash stored) so an agent can only insert events for its own run; `repos` slug allow-list so upstream cannot be registered; append-only triggers | Medium |
| U-006 | V3 | `github_writes` two-step intent then `verified_at`, and `coord_lease` epoch fencing; `instructions.idem_key = run:kind:plan_hash` | High |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Classification | Impact | Status |
|---|---|---|---|---|---|
| A-001 | SQLite (stdlib, WAL) is the right engine class and polling, not triggers, is the notification path | All three | STATED | Postgres and a daemon are rejected by all, the owner's third option is never costed | Not promoted |
| A-002 | The ledger is required for correctness; the stale-file and resend defects cannot be fixed with run ids in closed files plus rename | All three | UNSTATED | Variant A in this debate tests exactly this | Promoted |
| A-003 | All participants (watcher, coordinator, agents, sweep) share one OS user and one local filesystem | All three | STATED (V2, V3 explicit; V1 implicit) | Coder workspaces with several users or containers break it | Not promoted |
| A-004 | Worktree agents can run `superclaude` and reach the ledger path (or at least write a file) | V2, V3 explicit | UNSTATED for V1 | A sandbox hiding `~/.local/state` breaks reports | Promoted |
| A-005 | GitHub plus the old export is enough to rebuild a lost ledger safely | V1, V3 | CONTRADICTED by V2 (approvals and send receipts cannot be recreated) | Recovery cost and the `recovery_hold` design | Promoted |
| A-006 | A coordinator session can be woken or can run a poll loop at the stated latency | All three | CONTRADICTED by WC-16 (sweep at most every 5 minutes) for V2's 5 s loop | Latency claims | Promoted |

(A-002, A-004, A-005, A-006 are the four promoted L3-relevant points; A-001 and A-003 are documented only.)

## Summary
- Total structural differences: 3
- Total content differences: 8
- Total contradictions: 4
- Total unique contributions: 6
- Total shared assumptions surfaced: 6 (UNSTATED: 3, STATED: 2, CONTRADICTED: 2 [A-005 and A-006 are partly UNSTATED-then-CONTRADICTED]); promoted: 4 (renumbered below for the debate as A-002, A-004, A-005, A-006)
- Highest-severity items: C-001, C-002, C-004, X-001, X-004
- Total diff points for convergence: S 3 + C 8 + X 4 + A 4 = 19
