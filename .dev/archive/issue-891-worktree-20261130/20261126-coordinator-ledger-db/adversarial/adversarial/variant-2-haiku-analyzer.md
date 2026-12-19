# Variant 2: identity before infrastructure

The root causes are missing run identity, multiple competing workflow records, and file modification times used as evidence. Replace those three things, not the orchestration system. A database supplies transactions; explicit ownership and identifiers supply correctness. This proposal does not claim that putting existing JSON inside SQL fixes the protocol.

## 1. Engine and placement

Choose **SQLite in one per-repository state directory**, outside every checkout, owned by the designated coordinator's OS user.
The proposed location is `$XDG_STATE_HOME/superclaude/issue-watch/repos/IronbellyOrg-IronClaude/ledger.sqlite3`, with the existing home-state fallback when XDG_STATE_HOME is absent.
Per-workspace placement would split one issue's identity across workspaces; a central Postgres service adds credentials, deployment and availability work without a present multi-machine requirement.
All participating workspaces must resolve the same local directory; separate OS users are not silently treated as a shared SQLite deployment.

## 2. Schema

Use foreign keys, WAL journaling, full synchronous commits, a five-second busy timeout, directory mode 0700 and database/side-file mode 0600. Schema migrations use `PRAGMA user_version`. Timestamps explain history; integer sequences order it.

Tables and constraints:

- `repository(repo_id TEXT PRIMARY KEY, project_id TEXT NOT NULL, generation TEXT NOT NULL)`. This deployment accepts only `IronbellyOrg/IronClaude`; `generation` changes after reconstruction.
- `issues(issue INTEGER PRIMARY KEY, active_run_id TEXT, observed_status TEXT, observation_seq INTEGER, last_status_write_action TEXT, revision INTEGER NOT NULL)`. The Project item identity also lives here as `project_item_id TEXT UNIQUE`.
- `runs(run_id TEXT PRIMARY KEY, issue INTEGER REFERENCES issues, generation TEXT, approval_event_id INTEGER, approver_id INTEGER, approved_at TEXT, pipeline_level TEXT, state TEXT, worktree_path TEXT, session_id TEXT, operation_id TEXT, revision INTEGER)`. `run_id` is a new UUID, not an approval-event ID. States are `reserved`, `active`, `blocked`, `succeeded`, `failed`, `superseded`, `recovery_hold`. A partial unique index permits one nonterminal run per issue.
- `stages(run_id TEXT REFERENCES runs, stage_no INTEGER, name TEXT, state TEXT, plan_path TEXT, plan_sha256 TEXT, approval_source TEXT, approval_ref TEXT, approval_plan_sha256 TEXT, package_path TEXT, package_sha256 TEXT, PRIMARY KEY(run_id,stage_no))`. Names are `Research`, `Spec`, `Plan`, `Debug`, `Implement`; states are `ready`, `running`, `waiting_approval`, `blocked`, `succeeded`, `failed`, `cancelled`. Approval references identify actual chat/dashboard/GitHub evidence, never an approval invented from a file.
- `events(seq INTEGER PRIMARY KEY AUTOINCREMENT, event_id TEXT UNIQUE, run_id TEXT, stage_no INTEGER, kind TEXT, producer TEXT, payload_json TEXT, recorded_at TEXT)`. Foreign keys bind stage events. Kinds include `status_observed`, `approval_recorded`, `stage_reported`, `instruction_acked`, `run_superseded`, `github_write_confirmed`, `recovery_hold`.
- `actions(action_id TEXT PRIMARY KEY, run_id TEXT, stage_no INTEGER, kind TEXT, state TEXT, payload_json TEXT, gate_event_seq INTEGER, transport_ref TEXT, remote_ref TEXT, UNIQUE(run_id,stage_no,kind))`. Kinds include `start_stage`, `implement`, `result_comment`, `status_in_review`; states are `prepared`, `sending`, `sent`, `acked`, `uncertain`, `cancelled`.
- `dispatch(issue INTEGER PRIMARY KEY, run_id TEXT UNIQUE, entry_json TEXT NOT NULL)` retains every validated existing Entry field and its six dispatch states. `watcher_meta(id INTEGER PRIMARY KEY CHECK(id=1), created_at TEXT, next_permitted_at TEXT, last_completed_cycle_at TEXT)` owns global watcher control values.
- `considered(issue INTEGER PRIMARY KEY, considered_at TEXT)` and `consumption(id INTEGER PRIMARY KEY, consumed_at TEXT)` preserve scheduling and reset accounting. Count active dispatch consumption plus historical consumption, never both copies of one launch.

Indexes cover `events(run_id,seq)`, `actions(state,action_id)`, `runs(issue)`, and `consumption(consumed_at)`. `issues.active_run_id` references `runs`; transactions maintain the circular relationship. Persist each event and its authoritative projection together. Raw agent reports remain events until the coordinator validates them.

## 3. Writers and readers

**Watcher:** owns only dispatch, scheduling, and read-only GitHub observations. At reservation it inserts the run, dispatch entry and reservation event atomically. Retries reuse that run; a genuinely new approved attempt creates a new run. It cannot approve stages or create coordinator actions.

**Coordinator:** owns stage transitions, action rows, acceptance of agent reports and every GitHub mutation. It holds `coordinator.lock` for its process lifetime; per-issue grants remain mandatory. The database is the sole owner of accepted local workflow state; GitHub remains the authority for live Project Status and permissions.

**Launched worktree agent:** receives database location, generation, run ID, stage number and registered session identity in its launch context. Through a proposed narrow ledger-report operation it appends reports and acknowledgements, not authoritative stage updates. Validation rejects another session, stage or generation. Report Markdown stays beside its source; rows include absolute path and content hash.

**Person-started session:** registers an explicit claim, with approval evidence, before reporting into a run. It cannot infer identity from issue number or join an active run automatically. A conflicting claim stops for coordinator reconciliation.

**Sweep:** reads stages, action receipts and current run reports; Orca still supplies session/worktree liveness. It no longer discovers control instructions by scanning files.

**Status CLI:** opens SQLite read-only and displays run, stage, observed-status age, unsent/uncertain actions and recovery holds. These are proposed interfaces, not claims about existing commands.

## 4. How status changes reach coordinators

Use polling, not triggers or notifications. The coordinator's existing wake loop queries pending actions and validated-event candidates every five seconds while active; on restart it scans all nonterminal runs. An in-memory event cursor is only an optimization, never the sole pending-work record.

The watcher continues its configured GitHub polling schedule and appends observations. Therefore external-change latency is watcher interval plus up to five seconds and API duration; local agent-report latency is normally five seconds. Coordinator downtime makes latency unbounded. SQL triggers never invoke GitHub or send terminal input.

Record each coordinator Status write's intended value, confirmed value and action ID. Matching observations do not constitute new owner requests. Polling cannot prove who made an identical-value change or detect an unseen away-and-back move: ambiguous observations require explicit renewed authorization rather than guessing.

## 5. Events that drive /sc:implement

`status_observed`, `approval_recorded` and a successful Plan report prompt evaluation; none independently authorizes execution. Before preparing `implement`, the coordinator reads GitHub again through the injected runner and requires all of:

1. Open issue, exactly the configured Project item, live Status exactly `Implement`, intended assignee, trigger label and accepted current approval field/label evidence.
2. Valid approver identity and nonrevoked claim approval; applicable plan approval references the current plan hash. Status movement alone is insufficient.
3. Matching generation, active run, stage number, registered live session and per-issue grant; package path exists in the target worktree and matches the recorded hash.
4. No existing `implement` action for that run/stage and no unresolved earlier send.

Commit the gate evidence and `prepared` action together. Immediately before transport, repeat live gates; commit `sending` before calling transport. Successful transport records `sent` and its receipt; the agent validates the ticket/current run and records `instruction_acked` before invoking the actual command Skill. Its entry guard rechecks live eligibility, narrowing, not eliminating, the remote race.

A crash after `sending` becomes `uncertain`, never an automatic resend. Reconcile transport/session evidence or ask the person; only demonstrably unsubmitted `prepared` actions may be retried after fresh checks. This is at-most-one automatic send attempt, not fictional exactly-once delivery.

This removes F-02's split continuation location and missing acknowledgement, M-04's idle resend loop, and M-01's missing live Implement gate. F-05/M-02 disappear because completion must reference the active run and stage, never compare file times. Failed or blocked stages stay blocked until explicit new authorization creates a new stage/run, even if Status is unchanged.

## 6. Fit with the existing watcher and coordinator

Grounding was read directly in `/home/coder/workspaces/worktrees/IronClaude/issue-891/src/superclaude/cli/issue_watch/record.py`, `/home/coder/workspaces/worktrees/IronClaude/issue-891/src/superclaude/cli/issue_watch/cycle.py`, and `/home/coder/workspaces/worktrees/IronClaude/issue-891/src/superclaude/core/WORKER-CONTRACT.md`, including its Issue pipeline duties.

Retain the Store seam, pure dispatch transitions, watcher cycle flock, durable pending-before-launch save, deadlines, launch cap, day accounting, DISABLED file and fake Runner/Clock/Launcher tests. Add a SQLite Store adapter whose save updates only watcher-owned tables: it must never replace concurrent events or stage rows. Keep database transactions short; do not hold them across network calls or the full watcher cycle.

Retain atomic-write, permission and directory-fsync handling for human reports, exported `dispatch.json`, and backups. SQL commit replaces JSON replacement as the authoritative transaction. Exports are projections, never a second writable truth.

A re-arm request remains unconsumed until durable reservation. Candidate failure rolls back only candidate changes; global cooldown persists separately. This addresses F-04 and M-03/M-06 without whole-document restoration. Plan agents report completion before waiting for approval, addressing M-05; SQLite alone would not fix that ordering.

The coordinator still adopts level-none work and uses worker ask/reply rather than answering person prompts. Existing approval/adoption records migrate into stage approvals/actions, not parallel active ledgers. Only the coordinator calls Project-writing or result-comment verbs. Fork validation remains explicit; upstream SuperClaude-Org is never contacted. F-06 still needs guard coverage tests; database ownership is not a credential sandbox.

## 7. Migration path

1. **Identity first:** ship UUID-bearing launch context and reports; reject unidentified completion evidence. No automatic continuation yet. Rollback disables automated completion and preserves existing watcher operation.
2. **Shadow adapter:** under the watcher lock import dispatch state, scheduling and consumption; compare SQL projections against FileStore using fake-runner fixtures. JSON remains authoritative and shadow rows cannot dispatch. Rollback removes shadow enablement.
3. **Dispatch cutover:** stop scheduling, snapshot, import once and select SQLite as sole backend. Export JSON after commits for recovery only. Rollback stops automation, reconciles the latest export, and restores FileStore; never run both writers.
4. **Workflow cutover:** enable stage reports, approval references and durable actions for newly registered runs. Put legacy active runs in recovery hold until individually rebound. Retire `continue.md`/`stage.md` as control inputs. Rollback cancels unsent actions and pauses affected runs; it cannot erase uncertain sends or replay old files.

Each phase ships separately. The smallest useful release is phase 1: identity removes stale-file acceptance before introducing storage migration.

## 8. Failure modes and recovery

**Lost/corrupt database:** fail closed, preserve damaged files and restore a verified SQLite online backup. Without backup, reconstruct a conservative inventory from GitHub, exported dispatch and Orca sessions under a new generation. Historical approvals and send receipts cannot be recreated reliably; every recovered active run enters `recovery_hold`. Never infer “not sent” from missing rows.

**Crash mid-write:** SQLite commits event/projection together or neither. Durable pending survives launch ambiguity. External sends and GitHub writes use action states; reconcile uncertain result comments through stored remote identity or a run marker before retrying.

**Coordinator down:** reports accumulate; no continuation or GitHub write occurs. Watcher launch eligibility must retain the contract's coordinator-available gate; unavailable coordinator means no new launch. Restart scans pending work and live gates.

**Two coordinators:** the second fails the nonblocking lifetime flock. Helpers require the owner's live session identity; never steal ownership based on a heartbeat timestamp. Separate misconfigured directories remain a deployment error.

**Clock skew:** run membership and event order never use wall time. Existing injected-clock backoff, cooldown and daily-cap rules remain; detected clock discontinuity pauses launch accounting for reconciliation rather than granting extra launches.

**Stale writes/concurrent worktrees:** validate generation/run/stage/session, use revision-checked updates and unique constraints, and reject superseded reports. SQLite serializes short writes; busy timeout returns retryable failure, not success. A registered report with a missing or changed artifact blocks completion.

## 9. Risks and what this design does not solve

Costs include schema migration, backup/recovery tooling, CLI validation and changes to launch context, report producers, coordinator, sweep and status tests. No runtime behavior was tested for this proposal. Required fake-runner cases include every M-01–M-06 scenario, ambiguous transport, stale generations, coordinator restart and cooldown preservation.

No server, cross-machine replication, cross-user credential sharing, generic event bus or dashboard is added. Same-user agents are trusted processes: application writer rules are not SQL access controls. Live GitHub checks cannot atomically cover a later terminal send. Missed Project transitions and unavailable packages remain explicit holds, not invented progress.

## 10. Assumptions

One designated OS user can expose the same local state directory to participating workspaces. If containers cannot share that directory safely, this placement is unsuitable; do not copy independent databases. Multiple users require a later service/authentication decision.

The coordinator remains the only GitHub writer and holds issue grants. Owner approval comes through chat or a supported dashboard, never by asking someone to edit a file. Implementation and tests use `uv run`; external actions remain injected fake runners in tests. This is an offline, code-grounded design, not an operational validation or authorization to change production state.
