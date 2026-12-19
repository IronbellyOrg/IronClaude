# Wave 1.6 branch A (log-call inspection), run 2, persisted by the parent from the returned data

degraded: false (Grep/Read; codegraph not used)

| file | line | call_type | snippet | richness |
|---|---|---|---|---|
| /home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-pointer-delivery.ts | 49 | swallowing_catch | `} catch { // Persisted mail remains available to explicit check or a later idle edge.` | none |
| same | 201 | swallowing_catch | `} catch { // Runtime teardown can close the DB ...` | none |
| same | 263 | swallowing_catch | `} catch { // Durable mail remains available ...` | none |
| .../orchestration/mailbox-notification-coordinator.ts | 122 | swallowing_catch | `} catch { return this.resolveDetachedMailbox(handle) }` | none |
| .../orchestration/lifecycle-reconciliation.ts | 72 | swallowing_catch | `} catch { onInvalidJson(); return {} }` (payload parse) | none |

No log, counter, metric, journal or telemetry call in any of the five orchestration files; formatter.ts and send-point-to-point.ts have none; lifecycle-reconciliation.ts:134 and :179 are comments saying the send path "has no logger" (the branch read only line 72 of that file).

## New this run: can the heartbeat share be counted afterwards? Yes, from the database.

- Database file: `orchestration.db` in Electron's `userData` directory (named at /home/coder/workspaces/IronOrca/src/main/runtime/workspaces/persisted-surfaces/automation-operations.ts:170; OS path not resolved by the branch).
- Table `messages` (/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/db/schema/create-core-tables-sql.ts:23-49): columns `id, run_id, delivery_contract, from_handle, to_handle, subject, body, type, priority, thread_id, payload, read, sequence, created_at, delivered_at, sender_pane_key, pointer_enter_pending, pointer_pty_id, pointer_process_incarnation`; `type` is checked against status, dispatch, worker_done, merge_ready, escalation, handoff, decision_gate, question, heartbeat (lines 32-36).
- Counting query: `SELECT run_id, type, COUNT(*) FROM messages GROUP BY run_id, type`.
- Read state: `getUndeliveredUnreadMessages` selects `read = 0 AND delivered_at IS NULL AND pointer_enter_pending = 0` (db/messages/message-inbox.ts:97-103); only an explicit check sets `read`.
- Table `deliveries` (create-core-tables-sql.ts:90-101): `id, run_id, mailbox_handle, consumer_generation, message_ids (JSON array), status (outstanding|acknowledged|fenced), created_at, acknowledged_at`.
- Caveat: `delivered_at` can be reset to NULL (helper-mailbox-hand-back.ts:46, legacy-coordinator-mail-takeover.ts:16, mailbox-pointer-enter-state.ts:148) and rows may be pruned (retention unchecked), so counts can undercount re-fires.

## Is the pointer injection itself recorded persistently? Only indirectly.

`settleMailboxPointerEnter` stamps `delivered_at` once per message (mailbox-pointer-enter-state.ts:126-129); `pointer_enter_pending` is transient. No per-pointer record ("pointer written at time T covering N messages"). `structured_pointer_operations` (create-core-tables-sql.ts:212) exists but was not read; whether the PTY pointer creates a `deliveries` row was not checked.
