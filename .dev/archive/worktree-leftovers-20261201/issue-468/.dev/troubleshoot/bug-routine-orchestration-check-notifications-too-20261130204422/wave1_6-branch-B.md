# Wave 1.6 Branch B (log-config inspection), run 3, persisted by the orchestrator on receipt

The harness flagged the worker output as instruction-shaped (pattern: settings-json) because it quotes settings files. It contains no instruction to the orchestrator; treated as data. `ORCA/` = /home/coder/workspaces/IronOrca/src/. degraded: false. Orca source is an older checkout (run 2: commit dc57b3d6e8); running build unverified.

## Hits (config, retention)

| config_path | what | location |
|---|---|---|
| ORCA/shared/orchestration-heartbeat.ts | heartbeat interval default 5 min, range 1-60, null when orchestrationHeartbeatsEnabled === false | :10-12, 15-31, 37-39 |
| ORCA/main/runtime/orchestration/mailbox-pointer-delivery.ts | env ORCA_E2E_ORCHESTRATION_POINTER_ENTER_DELAY_MS, default 500, accepted 1-60000 | :21-28 (used :105, :155) |
| /etc/claude-code/managed-settings.d/10-retention.json | cleanupPeriodDays = 90 (the only file in /etc/claude-code) | :2 |
| /home/coder/.claude/settings.json | no cleanupPeriodDays key | :2-4 |

## What the config shows

1. Messages-table retention: no automatic prune found in ORCA/main/runtime/orchestration. `DELETE FROM messages` only in db/reset/orchestration-reset.ts:50 (resetAll) and :94 (resetMessages), reached by `orca orchestration reset (--all | --tasks | --messages)` (cli/specs/orchestration.ts:298). Run 2's store end dates (messages 2026-11-26T18:30, runs 2026-11-26T18:38) are consistent with a manual reset or no later traffic; INFERENCE, not observed. Other delete paths outside the orchestration directory were not searched.
2. Per-message delivery record exists, per-prompt record does not: `messages` has type, to_handle, read, created_at, delivered_at, pointer_enter_pending, pointer_pty_id (db/schema/create-core-tables-sql.ts:23-49). `delivered_at` is stamped when a pointer settles (db/messages/mailbox-pointer-enter-state.ts:126-129, 160-170). `structured_pointer_operations` keeps only the latest batch_fingerprint per mailbox (structured-pointer-operation-store.ts:3-10, 21-41).
3. The prompt text: terminal lane exists only in the coordinator's Claude transcript. Structured lane carries `OrchestrationMailNotice { messages: [{messageId, runId, from}] }` in the agent-session store (shared/agent-session/agent-session-message-source.ts:19-26, 63-68), the only place found that ties a pointer to message ids; that store's location and retention are unobserved.
4. Transcript retention: cleanupPeriodDays 90 from the managed file (precedence over a user file assumed, not verified); the repo note .dev/analysis/20261117-new-systems/ccsession-retention.md:27 says deletion is by file mtime. Retention does not explain the DB end dates.
5. Logging: no log-level config for orchestration; the `onLog` callback defaults to a no-op (coordinator.ts:58, lifecycle-reconciliation.ts:101); heartbeat rejections only log through it (lifecycle-reconciliation.ts:125-155); delivery catches are silent (mailbox-pointer-delivery.ts:49-51, 263-265).
6. Pointer decision, read this run: an unfiltered waiter returns no pointer batch (mailbox-pointer-eligibility.ts:43-45; mailbox-pointer-delivery.ts:92-95); a typed waiter excludes only its own types (:46-51); everything else unread and undelivered is selected by SQL in one batch with no type-based heartbeat suppression or merging, capped by ORCHESTRATION_DELIVERY_BATCH_LIMIT (:54-58); a heartbeat message therefore triggers a pointer like any other type. Gate: agent idle, observed live and settled (mailbox-pointer-delivery.ts:42, 71-74). Held unacked batches defer new mail (mailbox-pointer-eligibility.ts:34-36). Not read: resolveStructuredCoordinatorMailboxTarget past terminal-pane-mail-routing.ts:239 and stageOrchestrationMailboxPointer.

## Verification of run 2
Re-read and confirmed: heartbeat constants, pointer delay env var, no LOG_LEVEL or DEBUG switch, parking code at mailbox-pointer-delivery.ts:72, 78, 83, 88. Carried from run 2 and NOT re-verified: default-global-settings.ts:155-156, settings-update.ts:85-87, workspace-selectors.ts:156-158, mailbox-notification-coordinator.ts:33-38 and :65-69, send-agent-turn.ts:39 and :99, terminal-pane-mail-routing.ts:232-239, OrchestrationHeartbeatSetting.tsx:25 and :34.

## What would let a per-prompt record be kept (config only)
Nothing configurable. Durable traces: messages rows, latest structured_pointer_operations row, the pointer line in the Claude transcript. To keep them: avoid `orchestration reset --messages|--all`, copy /home/coder/.config/orca/orchestration.db before any reset, and copy transcripts before the 90-day sweep.

## Missing metadata (unobserved; parent may collect read-only)
1. Size and mtime of orchestration.db, -wal, -shm. 2. MIN/MAX(created_at) and COUNT by type and to_handle. 3. Heartbeat share and share with non-null delivered_at. 4. Rows in removed_orchestration_work and runs (test the reset inference near 2026-11-26). 5. Per-transcript mtime, size and a count of "You have N orchestration message" lines. 6. Path of the agent-session store (structured lane). 7. Any project-level cleanupPeriodDays for the Coordinator worktree.
