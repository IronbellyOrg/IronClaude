# Round 3 — Variant 3 (haiku:backend)

Converge on the repairs below, not on a claim of zero idle coordinator cost. Owner decisions remain gates, not approvals inferred from this debate.

## Eight HIGH resolutions

**INV-001 — Amend A2.** Replace timestamp ordering with `binding_generation`: proposed `coord-watch set-run` atomically writes `{run, binding_generation}` under the state lock; state stores the same generation. A new generation triggers re-baselining, clears old decision keys, retires old pending delivery without retargeting, and wakes for every currently waiting decision. A Run mismatch without a new generation remains unhealthy. Test both decision-present and decision-absent switches. **Residual:** non-decision changes during the switch are absorbed; require a coordinator pass at bind. Older Runs are not covered.

**INV-008 — Agree A2.** Require the full wait type set and 300000 ms timeout from `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md:102`. The owner's recorded wait differs at `/home/coder/.claude/projects/-home-coder-workspaces-IronClaude/memory/coordinator-never-stop-polling.md:15`; its replacement needs chat approval. Test the actual deployed wait. **Residual:** delivery can remain delayed until that approval and deployment; convergence is conditional.

**INV-011 — Amend A2.** Healthy requires matching Run/generation, age ≤15 minutes, outcome in `{unchanged,woke,rebased}`, no pending event older than 300 seconds, and a successful usable collection. `send_failed`, `no_run`, `orca_down`, `reset`, and unknown outcomes fail health. Preserve baseline and decision keys on collection failure. Test fresh timestamps with repeated send failures. **Residual:** a stopped watcher is detected after 15–20 minutes under the five-minute wait, excluding coordinator downtime.

**INV-014 — Agree A2, clarify replay.** Write `deferred <event_id>` before batch acknowledgement; write `swept <event_id>` only after successful inspection. A duplicate deferred event is still owed work, not “already handled.” A timeout with unmatched deferrals is not empty. These rules respect notes-before-ack at `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md:104-105` and repair the cap at `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md:111`. **Residual:** up to five minutes of scheduling delay while the coordinator is available; busy turns add time.

**INV-027 — Agree A2.** Owner must retire or narrow the recurring prompt, preserving or explicitly relinquishing its peer/PR duties. A narrowed prompt still costs tokens. Do not claim strict unchanged-schedule silence until retirement, or explicitly approved narrower acceptance wording. **Residual:** either residual prompt cost or lost auxiliary coverage; neither is silently accepted.

**INV-028 — Agree A2.** State exactly: “Watcher ticks use no model; the retained coordinator timeout loop does.” Re-arming remains mandatory at `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md:290`; liveness reads remain at `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md:111`. **Residual:** roughly 12 timeout turns/hour when idle, with liveness and health reads, subject to owner acceptance.

**INV-029 — Agree A2.** Keep heartbeat handling and liveness supervision; do not mislabel silence as zero cost. Heartbeats wake the wait, and three empty waits trigger enumeration (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md:102-109`). **Residual:** silent heartbeat turns; moving supervision outside the session requires a separately approved change.

**INV-030 — Amend A2.** Require deterministic coordinator replay tests for rebind, unhealthy fallback, duplicate/deferred delivery, and restart before acknowledgement. Keep the live gate: inject within the cap, observe deferred then swept within 10 minutes. Assert the decision was inspected, not merely that a report exists. **Residual:** live model compliance remains sampled, not guaranteed; no gate has been run here.

## Backend additions

- Freeze pending payloads: never merge new facts under an already attempted event ID; queue the next difference separately. Test send-success/state-save crashes.
- Version migrations must preserve pending identities and deferrals; unsupported versions stay unhealthy, never silently reset as delivered.
- Runbook must cover upgrade, rollback, corrupted state, and rebind recovery without manual file editing; surface degraded delivery once, retain retries.

## Final resolution table

“Yes” means owner decision required, not granted.

| INV | Agreed resolution | Owner decision |
|---|---|---|
| INV-001 | Generation-based rebaseline; never retarget pending delivery | No |
| INV-008 | Full type set, five-minute deployed wait | Yes |
| INV-011 | Closed health predicate; preserve facts on failure | No |
| INV-014 | Durable deferred-to-swept obligation | No |
| INV-027 | Retire/narrow prompt; disclose coverage/cost tradeoff | Yes |
| INV-028 | Zero-token watcher only; accept timeout costs | Yes |
| INV-029 | Retain heartbeat supervision and disclose costs | Yes |
| INV-030 | Replay tests plus live decision-inspection gate | No |
