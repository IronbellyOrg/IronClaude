# Wave 1.6 branch A (log-call inspection), persisted by the parent from the returned data

degraded: true (Grep/Read only; no semantic search in the brief)

| file | line | call_type | snippet | richness |
|---|---|---|---|---|
| /home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-pointer-delivery.ts | 49 | exception_handler | `} catch { // Persisted mail remains available to explicit check or a later idle edge. }` | silent |
| same | 201 | exception_handler | `} catch { // Runtime teardown can close the DB before the final PTY frame is drained. }` | silent |
| same | 263 | exception_handler | `} catch { // Durable mail remains available to explicit check or a later idle edge. }` | silent |

Does anything in the three producer files record how many pointers were injected? No (delivery file read in full, 273 lines; eligibility file 84 lines, pure selection; send-point-to-point.ts heartbeat path lines 107-135 ends in `runtime.notifyMessageArrived(...)` at :133 with no log call).
Caveat from the branch: the pointer text is built downstream in `mailbox-pointer-stage` / `mailbox-pointer-resume`, which it did not inspect. The only persisted state is per-message pointer-enter phases (`MAILBOX_POINTER_RESERVED`, `MAILBOX_POINTER_WRITE_ATTEMPTED`, delivery file lines 13-14, 176-179), released or cleared after use, not a running count.
Consumer file WORKER-CONTRACT.md: prose only; line 165 says the coordinator's own nudge receipt is logged.
