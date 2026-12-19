# Issue 949: Coordinator-Owned Handoff Contract

## Scope and Grounding

For watcher claims at `worktree` and `full` without submit, retain a short-lived initial agent, but transfer execution exclusively to the project's primary coordinator. Preserve `none` and `full --submit`. This is a proposed contract, not a description of implemented behavior.

The watcher currently starts the claim session in its configured worktree, rather than notifying the coordinator: `/home/coder/workspaces/worktrees/IronClaude/issue-949/src/superclaude/cli/issue_watch/launch.py:145-166`. Current launch deduplication checks a launch entry before starting, but writes that entry afterward; timeout removes the pending record despite possible startup: `/home/coder/workspaces/worktrees/IronClaude/issue-949/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1748-1769,1829-1869`.

The existing reservation contract is conservative: only a newly created adoption row permits startup; reserved or uncertain rows require reconciliation. Preserve that rule: `/home/coder/workspaces/worktrees/IronClaude/issue-949/src/superclaude/cli/issue_pipeline/approval_record.py:235-298`.

## Functional Requirements

### FR-1. Roles and Authority

The claim agent performs existing claim checks and worktree preparation. The initial agent may inspect copied inputs, perform setup and enforcement preflight, publish its handoff, and exit. It must not execute stages, create subordinate agents, commit, push, or write issue/Project state. Only the primary coordinator creates the execution worker, in the exact prepared worktree. Before either new agent starts, verify the primary coordinator is available; absence or uncertainty queues the request without startup. No substitute coordinator is elected.

### FR-2. Handoff Record

The initial agent writes `handoff.json` inside the issue worktree's issue directory, whose absolute directory is recorded in the notification. Required fields are `schema_version: 1`, `handoff_id`, `repo`, positive integer `issue`, `approval_event_id`, `stage`, `level`, `submit: false`, `worktree_path`, `worktree_id`, `branch`, `claim_session_id`, `initial_session_id`, `initial_terminal`, `created_at`, `inputs`, `preflight`, and `outcome` (`ready|blocked|failed`).

`inputs` maps each required claim artifact to its absolute path and SHA-256. `preflight` records each named check, result, and fixed reason code. The coordinator validates the record; its worker reads it before any stage. The record contains facts and references, never executable issue text or approval. Successful publication makes it immutable; a conflicting retry is refused, not overwritten.

### FR-3. Durable Notification

Use `coordinator-handoff.json` in the claim checkout's issue directory as the notification and progress record. Its absolute location is discoverable from the watcher claim context. Fields are `schema_version`, `handoff_id`, `repo`, `issue`, `approval_event_id`, `coordinator_id`, `stage`, `level`, `worktree_path`, `worktree_id`, `handoff_path`, `handoff_sha256`, `state`, `revision`, `claim`, `initial`, `execution`, `cleanup`, `updated_at`, and nullable `error_code`. Unknown identities remain null and block identity-dependent actions.

The claim script creates it before initial startup. A validated helper performs subsequent role-authorized updates; the coordinator reads it every wake. Session objects contain session, terminal, operation, and dispatch identifiers where applicable. Notification delivery is file discovery; optional messages only accelerate discovery. A missing message cannot lose work. Watcher dispatch data remains read-only.

### FR-4. Atomicity and Validation

Derive `handoff_id` deterministically from repository, issue, approval event, stage, and worktree identity. Serialize updates under an issue lock shared across claim checkouts. Require expected `revision`; stale writers receive `conflict` without mutation. Validate closed enums, identity matches, canonical worktree membership, and symlink-free artifact parents.

Write JSON through an exclusive same-directory temporary file, flush and fsync, atomically replace, then fsync the directory. Notifications containing session identifiers use mode 0600. Reject malformed records rather than treating them as absent. Return one JSON result with `status` (`advanced|already|blocked|conflict|failed`), `state`, `revision`, and fixed `reason`. Multiple files are not one transaction: recovery reconciles durable identities before advancing.

### FR-5. State Transitions and Retries

- **claimed:** bind the watcher claim and approval event. Repeating the same identity returns `already`; changed inputs require review.
- **worktree-ready:** reuse the existing worktree lookup, finish copying inputs, and persist canonical identity. Retry never creates another matching worktree. Persist initial-start intent before launch; ambiguous startup blocks another attempt.
- **handed-off:** validate a ready handoff and its digest. The claim's notification already identifies the request; the coordinator can discover publication after either agent dies. Before execution startup, prove the initial and claim sessions stopped and close their recorded terminals. A ready file alone is insufficient.
- **coordinator-agent-started:** require a reserved adoption, current claim eligibility, fresh enforcement checks, and confirmed coordinator-owned Dispatch. Replay repairs records; it never launches again.
- **cleaned-up:** verify removal of temporary terminals and dead-session bindings. Retain the handoff, notification tombstone, adoption, and execution launch identity. Replay verifies absence and succeeds without deleting additional resources.

Errors retain the last committed state plus a reason; they never reset it to `claimed`.

### FR-6. Adoption and Launch Binding

Reserve through `adopt-create` before the execution start; only `created` authorizes the call. The adoption remains keyed by issue/stage in its existing store; the notification links its approval event and worktree. Existing rows must reconcile, not be deleted to permit a new claim. `adopt-mark started` records the confirmed Dispatch; ambiguous responses become `uncertain`. Repeated marks first read the row and accept an identical settled value without issuing an invalid transition.

The setup launch must not occupy the execution `launch` entry. Keep its identity separately. Extend the execution entry and worktree mirror with handoff, Dispatch, terminal, nonce, and start-intent identity while retaining level/submit/time. Existing legacy entries block automatic conversion and require reconciliation.

Publish a separate nonce for each governed session. Persist the execution nonce before startup and include its marker in the coordinator brief. Current `pending` publishes afresh on every call, so it is not itself idempotent; retries must use the saved intent rather than call it again. Preserve IR-4 checks, L2 installation/checking and advisory policy, and session binding. Never remove pending state merely because a response timed out.

### FR-7. Execution Semantics

Extend the brief builder with validated level-aware stage rows and a handoff reference; preserve its closed-input and nonce validation. `worktree` retains its implementation approval boundary; `full` retains its authorized chain. Ownership transfer grants no additional approval. Workers invoke stages through their skills and report to the coordinator; they do not launch workers or perform coordinator completion writes. Existing progress and continuation rules remain enforced.

### FR-8. Failure Recovery and Cleanup

Claim death after worktree creation leaves discoverable intent. Initial death before handoff blocks execution; after durable handoff, the coordinator can finish adoption. Coordinator downtime leaves records queued. A lost worker-start reply requires worker-list reconciliation: one matching Dispatch repairs state; zero or multiple matches require a person, never an automatic second start. Missing heartbeats are not proof of death.

Cleanup targets only recorded, freshly verified temporary identities. Close terminals and confirm session termination before removing their pending/session/approval bindings. Never remove the execution worker's binding or blanket-delete a store. Current release instructions require a person; implementing dead-session cleanup needs a narrowly authorized host-side path, not weakening live-session protection. If unavailable, record `cleanup-blocked`, retain evidence, and escalate. Preserve transcripts and ownership tombstones.

## Acceptance Criteria and Tests

1. Each affected level produces one ready handoff and exactly one coordinator-owned execution worker; temporary sessions are stopped before execution begins.
2. Concurrent claims, duplicate wakes, stale revisions, and replay after every transition yield at most one start per role.
3. Inject crashes before/after nonce publication, startup, adoption marking, mirror writes, and cleanup. Ambiguous outcomes never trigger blind retries.
4. Reject wrong repository/worktree, changed input hashes, malformed JSON, symlinks, stale approval, and reused session identity.
5. Verify stage boundaries, nonce binding, enforcement refusal, unchanged `none`/submit behavior, and repeated cleanup preserving unrelated sessions.

Extend `/home/coder/workspaces/worktrees/IronClaude/issue-949/tests/skills/test_issue_orca_worktree.py`, `/home/coder/workspaces/worktrees/IronClaude/issue-949/tests/issue_watch/test_launch.py`, `/home/coder/workspaces/worktrees/IronClaude/issue-949/tests/issue_watch/test_cycle.py`, and `/home/coder/workspaces/worktrees/IronClaude/issue-949/tests/issue_pipeline/test_brief.py`; add crash/concurrency cases beside existing adoption tests. Require affected tests, full tests, lint, synchronization checks, and observed governed-worker binding before rollout.

## Files to Change

- `/home/coder/workspaces/worktrees/IronClaude/issue-949/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`: record lifecycle and recovery.
- `/home/coder/workspaces/worktrees/IronClaude/issue-949/src/superclaude/skills/sc-issue-protocol/refs/claim.md`: scoped setup and notification.
- `/home/coder/workspaces/worktrees/IronClaude/issue-949/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`: separate setup from execution.
- `/home/coder/workspaces/worktrees/IronClaude/issue-949/src/superclaude/cli/issue_pipeline/brief.py` and `/home/coder/workspaces/worktrees/IronClaude/issue-949/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`: governed briefs.
- `/home/coder/workspaces/worktrees/IronClaude/issue-949/src/superclaude/core/WORKER-CONTRACT.md`: coordinator adoption and cleanup duties.

Retain watcher prompt validation. Installed instructions must reference installed/project primitive locations, not source-checkout paths; synchronize development copies without staging them.
