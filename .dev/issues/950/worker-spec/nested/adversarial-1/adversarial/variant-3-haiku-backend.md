# Worker Stop guard: backend variant

## Decision summary

Ship a conservative advisory guard, defaulting to log-only. Enforcement requires positive worker identity, a fresh active dispatch, and complete delivery evidence. Uncertainty always allows stopping. Keep the contract unchanged initially; do not introduce worker-written identity or delivery markers. These would add an unreliable second writer rather than prove delivery. The requested boundary is the top-level dispatched worker, not every Orca terminal [B][C].

All mechanisms below are proposals, not existing implementation. **UNVERIFIED:** transcript event schemas, completion receipts and Orca terminal-state semantics still need fixture capture before enforcement.

## Worker identity (which source, how combined, what happens when a source is missing)

Require all three sources:

1. Valid Stop payload `session_id` and readable `transcript_path`, without `agent_id`.
2. One structurally recognized dispatch preamble in an actual user-message event, carrying Task ID and Dispatch ID. Ignore quoted examples, assistant text and tool output. Multiple candidate dispatches mean unknown identity.
3. `ORCA_TERMINAL_HANDLE` plus the existing `orca orchestration dispatch-show --task <task_id> --from <handle> --json`: `assignee_handle` must equal that handle, with the same dispatch and an active consumer generation [E].

The exact returned dispatch-ID property is **UNVERIFIED**; capture it before implementing the comparison. Never infer identity from a successful CLI exit alone. Orca environment variables also occur in person-started sessions [E]. Missing sources, mismatches, compacted-away preambles or unsupported transcript versions allow stopping.

Never use or modify the launch-level binding store. It represents restrictions, does not cover all workers, and the proposed nonce flow does not solve level-none identity [B]. Coordinators and person sessions without a matching dispatch preamble are no-ops.

## Delivery state (how worker_done sent / pending ask / timed-out ask are known)

Derive state from structured tool invocations and their matching results for this session and dispatch, not command substrings. A `worker_done` invocation alone proves an attempt, not acceptance. A correlated successful receipt permits stopping; failed or ambiguous sends become unknown and allow stopping. Report files do not prove delivery: the contract separately requires a top-level `worker_done` [C].

Read dispatch fields `status`, `completed_at`, `consumer_generation`, `capability_revoked_at`, and `assignee_handle` [E]. Only the observed active value `dispatched`, null completion/revocation, and a consistent generation can support blocking. Any terminal-looking, unfamiliar or conflicting state allows. **UNVERIFIED:** `completed_at` specifically means accepted completion; do not assert that until a live send/read comparison confirms it.

An unresolved correlated `ask` invocation allows stopping. A timeout result with message ID remains `ask_resume_pending` until a correlated successful resume/result and application acknowledge it. Unknown message ID also allows, with an uncertainty log. Never infer that a timeout cancelled the question. The contract requires resuming the same message ID, and the brief reports a real stranded timeout [C][B].

No `check` or `task-list` calls: the former consumes mail and the latter was refused for a worker [B][E]. One dispatch lookup maximum, with a one-second wall timeout, process-group termination and no retry; missing binary, nonzero exit, malformed/oversized JSON or timeout allows. Cap stdout at 64 KiB, transcript scanning at 4 MiB, and total processing at two seconds. Incomplete scans allow. These limits are proposed budgets, not measured performance.

## Exceptions and allow-list (S6 handoff, consumer_fenced, settled, pending ask, ask-timeout resume, stop_hook_active, subagent stop, coordinator and person sessions)

Evaluate these before considering a block:

- `stop_hook_active=true`: unconditional allow; missing/non-boolean value is uncertainty, also allow.
- `agent_id` present or `hook_event_name` other than `Stop`: allow; register no new SubagentStop handler. Subagent lifecycle messages belong to the top-level worker [C].
- Accepted completion, settled state, consumer revocation or correlated `consumer_fenced`: allow. Workers must stop without completion when fenced [C].
- Pending ask or timeout awaiting resume: allow silently, with no heartbeat, duplicate question or automatic resume.
- S6: recognize the contract's coordinator instruction “write your handoff file now, then end your turn” in a subsequent inbound user event. Require a subsequent readable handoff naming the same Task and Dispatch IDs for a confirmed exception [C]. A file alone is insufficient: ordinary chain steps also produce handoffs [C]. Ambiguous handoff intent or missing file remains unknown and allows, not a block.
- Coordinator/person identity, or any unresolved identity: allow.

A timeout exception must not disappear silently operationally: record its message ID once for coordinator inspection. Existing coordinator answer/ack supervision supplies escalation [C]; this hook cannot guarantee recovery without that supervision. It never reads screen text, which the brief identifies as ambiguous [B].

## Block message and loop/spam control

Input is one JSON object on stdin. Read exactly `session_id`, `transcript_path`, `stop_hook_active`, optional `agent_id`, and `hook_event_name`; ignore `last_assistant_message` and unknown fields. Malformed input allows. Output is empty stdout and exit 0 for allow/log-only/error. A block emits only `{"decision":"block","reason":"Active worker: continue your brief, or report through your coordinator using the dispatch preamble. Do not duplicate an existing ask or completion."}` and exits 0. Never mix this with exit 2 or emit `additionalContext`. JSON blocking and the continuation flag are evidenced in [A]; live behavior remains untested there.

**NEW state layout:** `$HOME/.claude/state/worker-stop/sessions/<sha256(session_id)>/state.json`, sibling `events.jsonl` and `lock/`. Directory/file permissions are 0700/0600; reject symlinks and wrong ownership. State fields are `version`, `session_id`, `task_id`, `dispatch_id`, `consumer_generation`, `blocks`, `last_event_key`. The event key hashes session, dispatch, generation and transcript end offset.

Acquire `lock/` by atomic directory creation; contention or stale lock allows, never steals. Under lock, validate state, reserve `blocks=1`, and atomically replace a same-directory temporary file after flush/fsync. Never reset the counter automatically: **one lifetime block per session**, even across dispatch changes. Missing state starts at zero; corruption allows. Persist and log before emitting a block. A crash after reservation may lose the reminder, but cannot duplicate it. Remove the lock on ordinary exit; crash leftovers fail open. Log-only never spends the block allowance. Repeat event keys produce neither another block nor another log entry.

## Log-only rollout and kill switch

**NEW control file:** `$HOME/.claude/state/worker-stop/mode`, accepting only `off`, `log-only`, `enforce`. Absent means log-only; malformed/unreadable means off. Only the account owner or authorized maintainer flips it; the hook never does. Atomic replacement is recommended. Read it before Orca access; off performs no lookup. No new environment variable is needed.

Append bounded JSONL records under the lock: `version`, `timestamp`, `session_id`, `task_id`, `dispatch_id`, `event_key`, `mode`, `decision`, `reason_code`, `blocks`, `elapsed_ms`, `orca_exit`, `ask_message_id`. Unknown values are null. Exclude transcript text, tokens and report contents. One record per event key; readers ignore an incomplete final line. Logging/state failure permits stopping. Rotate locally at 1 MiB, retaining one prior file.

Promotion requires owner approval after live normal completion, omitted completion, ask timeout/resume, S6, coordinator and person-session tests, including coexistence with the existing user Orca Stop hook described in [A]. Preserve that hook unchanged.

## Installer, hooks.json and tests changes (file by file)

- **NEW** `/home/coder/workspaces/worktrees/IronClaude/issue-950/src/superclaude/hooks/scripts/worker-stop-guard.sh`: implement the bounded evaluator; unavailable JSON/locking/time-budget dependencies fail open.
- `/home/coder/workspaces/worktrees/IronClaude/issue-950/src/superclaude/hooks/hooks.json`: add a Stop command `~/.claude/hooks/worker-stop-guard.sh`, timeout 3. Existing SubagentStop remains unchanged [H].
- `/home/coder/workspaces/worktrees/IronClaude/issue-950/src/superclaude/cli/install_hooks.py`: add the script to the actual `_FRESHNESS_SCRIPTS` list; preserve additive, exact-command-identity merging and atomic settings replacement [I].
- `/home/coder/workspaces/worktrees/IronClaude/issue-950/tests/cli/test_install_hooks.py`: extend coexistence, duplicate-install and malformed-settings coverage [E].
- `/home/coder/workspaces/worktrees/IronClaude/issue-950/tests/cli/test_verify_sync_hooks.py`: cover script registration [E].
- **NEW** `/home/coder/workspaces/worktrees/IronClaude/issue-950/tests/hooks/test_worker_stop_guard.py`: payload, receipt, exception, timeout, concurrency, crash-reservation, corruption, log-only and kill-switch fixtures. No contract edit initially.

## Risks and what could break existing agent flows

Transcript formats and preamble spoofing threaten identity; CLI completion lag threatens duplicate reporting. Conservative unknown-state handling intentionally sacrifices coverage. Large/compacted transcripts bypass enforcement. Lifetime caps miss later omissions but prevent reminder storms. Filesystem failure also bypasses enforcement. Parallel Stop hooks cannot rely on execution order [B]; this guard neither waits for nor replaces Orca's hook.

## Acceptance-criteria mapping

1. Positive active worker, complete negative delivery evidence: one concise block.
2. All named ordinary/exception states: explicit allow fixtures.
3. Continuation flag, atomic reservation and lifetime cap: no repeat loop.
4. Additive installation twice beside Orca: coexistence assertions.
5. Default log-only, owner-controlled switch, documented live promotion gate.

These map the five success criteria in [B]; enforcement remains gated on resolving the marked evidence gaps.

## Open questions for the owner

Approve unchanged-contract, incomplete-coverage rollout, or require a separately designed **NEW WC-18** marker protocol? Approve the one-block lifetime cap and owner-only enforce switch? Who owns reviewing timeout-resume logs and demonstrating coordinator recovery? Until answered, remain log-only; no speculative marker or new Orca verb is required.

[B]: /home/coder/workspaces/worktrees/IronClaude/issue-950/.dev/issues/950/worker-spec/seed-brief.md
[E]: /home/coder/workspaces/worktrees/IronClaude/issue-950/.dev/issues/950/worker-spec/enrichment/codebase-context.md
[A]: /home/coder/workspaces/worktrees/IronClaude/issue-950/.dev/issues/950/accuracy-check.md
[C]: /home/coder/.claude/WORKER-CONTRACT.md
[I]: /home/coder/workspaces/worktrees/IronClaude/issue-950/src/superclaude/cli/install_hooks.py
[H]: /home/coder/workspaces/worktrees/IronClaude/issue-950/src/superclaude/hooks/hooks.json
