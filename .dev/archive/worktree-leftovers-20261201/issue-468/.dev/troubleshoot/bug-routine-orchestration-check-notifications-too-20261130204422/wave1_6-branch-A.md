# Wave 1.6 Branch A (log-call inspection), run 3, persisted by the orchestrator on receipt

Source: Grep and Read by the worker; codegraph not used (it does not index IronOrca). degraded: false. captured_bytes: null on every hit (none supplied). `ORCA/` = /home/coder/workspaces/IronOrca/src/main/runtime/. Orca source is an older checkout (commit dc57b3d6e8 per run 2); the running build is unverified.

Worker's correction of run 2: "five swallowing catches" undercounts (about 14 swallowing sites in the pointer path); "no log in the pointer path" is false (two console.warn calls); "no counter" is correct for the files searched (only a comment at mailbox-consumer.ts:31 matched "counter").

| file | line | call_type | level | what | richness |
|---|---|---|---|---|---|
| ORCA/orchestration/mailbox-delivery-target.ts | 47 | console.warn | warn | owner resolved to an unknown terminal | rich, rare |
| ORCA/orchestration/mailbox-delivery-target.ts | 83 | catch | n/a | `.catch(() => this.probeDeferredPtyIds.delete(ptyId))` | silent |
| ORCA/orchestration/structured-mailbox-pointer-host.ts | 64-70 | catch + console.warn | warn | structured journal unreadable | rich except not-attached (silent null) |
| ORCA/orchestration/structured-mailbox-pointer-host.ts | 129-132 | catch | n/a | StructuredMailHeldError becomes `{ kind: 'held' }`, never counted | minimal |
| ORCA/orchestration/mailbox-pointer-delivery.ts | 49, 201, 263 | catch | n/a | "Persisted mail remains available to explicit check or a later idle edge" | silent |
| ORCA/orchestration/mailbox-notification-coordinator.ts | 122 | catch | n/a | falls back to resolveDetachedMailbox | silent |
| ORCA/orchestration/mailbox-pointer-stage.ts | 73, 109, 110 | catch | n/a | settle or preserveAmbiguousWrite | silent |
| ORCA/orchestration/mailbox-pointer-pty-write.ts | 25 | catch | n/a | returns reason code, no log | minimal |
| ORCA/orchestration/mailbox-pointer-submit.ts | 137, 153, 160 | catch | n/a | redrive and DB-teardown catches | silent |
| ORCA/orchestration/structured-mailbox-pointer-delivery.ts | 101, 119, 231 | catch | n/a | `void this.deliver(...).catch(() => undefined)` | silent |
| ORCA/orchestration/lifecycle-reconciliation.ts | 72 | catch | n/a | `onInvalidJson()` callback, no log (seen in grep, not Read) | minimal |
| ORCA/orchestration/lifecycle-reconciliation.ts | 134, 179 | comment | n/a | "Send-path reconciliation has no logger" | n/a |
| ORCA/orchestration/db/messages/mailbox-pointer-enter-state.ts | 199 | catch | n/a | rolls back and rethrows | error propagates |
| ORCA/orchestration/formatter.ts; ORCA/rpc/methods/orchestration/messaging/send-point-to-point.ts | none | none | n/a | no logger, catch, counter or telemetry | n/a |

Repo-side:
- /home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/codegraph-migration/orchestration/wait-actionable.sh: line 8 waits on worker_done, escalation, question only (not heartbeat); line 14 logs non-heartbeat messages only; lines 17-18 ack a batch with no actionable message, output to /dev/null, nothing counts heartbeat-only batches. A heartbeat can still appear inside a delivered batch (pointer eligibility excludes only types a waiter holds, mailbox-pointer-eligibility.ts:47-51).
- /home/coder/workspaces/worktrees/IronClaude/issue-468/src/superclaude/core/WORKER-CONTRACT.md:102-117 is prose only; the run-notes line (:107) is the only coordinator-side per-message record and depends on the agent writing it.

What can be counted: heartbeat arrivals (messages table, afterwards; schema not re-verified here); pointer injections only indirectly (no log or per-pointer row found); heartbeat-only deliveries not from Orca; pointer failures, held pointers and redrives no; printed DONE / NEXT tables only from transcripts (agent output, not produced by this path).

Pending or unobserved: orchestration.db location and row counts (no Bash for the worker); whether the PTY path writes a `deliveries` row or what `structured_pointer_operations` records; whether console.warn output reaches a file or sink (Branch B scope); mailbox-pointer-delivery.ts not read in full.
