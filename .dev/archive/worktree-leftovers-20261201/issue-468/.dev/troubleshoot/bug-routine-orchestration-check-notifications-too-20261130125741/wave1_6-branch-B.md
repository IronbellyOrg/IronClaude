# Wave 1.6 branch B (log-config inspection), run 2, persisted by the parent from the returned data

degraded: false (reachability_verdicts empty: no logger hit to rate)

| config | type | effective value | location |
|---|---|---|---|
| ORCA_E2E_ORCHESTRATION_POINTER_ENTER_DELAY_MS | env var | default 500 ms; accepts 1-60000, else 500 | /home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-pointer-delivery.ts:21-28 (used at :105) |
| orchestrationHeartbeatsEnabled | global setting | default true; only an explicit false turns heartbeats off | IronOrca/src/shared/orchestration-heartbeat.ts:37; default-global-settings.ts:155; UI OrchestrationHeartbeatSetting.tsx:25,34 |
| orchestrationHeartbeatIntervalMinutes | global setting | default 5; range 1-60; invalid becomes 5 | orchestration-heartbeat.ts:10-12,15-31; default-global-settings.ts:156; settings-update.ts:85-87 |
| getOrchestrationHeartbeatMinutes() | consumer | null when heartbeats are off; the value goes into the worker dispatch brief | IronOrca/src/main/runtime/workspaces/workspace-selectors.ts:156-158 |

New this run:
- Opt-out of the terminal pointer: none by setting. A separate structured-session lane exists: `deliverForHandle` (mailbox-notification-coordinator.ts:33-38) tries `structuredPointerDelivery` first and returns early when it handled the handle; the lane applies when `resolveStructuredMailboxTarget` (terminal-pane-mail-routing.ts:232-239) returns a target for a run handle, which depends on the session type, not on a setting. That lane has no PTY (mailbox-notification-coordinator.ts:16) and delivers through send-agent-turn.ts:39,99 (kind `structured-session`).
- No per-type suppression flag and no hold/park setting; parking is code only (mailbox-pointer-delivery.ts:72,78,83,88); a waiter with a type filter reserves those types (mailbox-notification-coordinator.ts:65-69).
- No LOG_LEVEL, DEBUG or trace env var in the orchestration directory; the only `process.env` reads there are the pointer delay and ORCA_USER_DATA_PATH (coordinator-task-dispatch.ts:128, a dev-mode flag); logging is `console.warn` and `onLog` with no config (lifecycle-reconciliation.ts:148).
- The heartbeat settings change only what workers are told to send (orchestration-heartbeat.ts:1: omitted from the settings-update RPC so workers cannot change it). No code path was found that makes the coordinator ignore heartbeat pointers.
Not checked by the branch: `selectOrchestrationPointerBatch` for heartbeat merging, and `resolveStructuredCoordinatorMailboxTarget` past terminal-pane-mail-routing.ts:239.
