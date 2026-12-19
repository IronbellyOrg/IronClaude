# Diagnosability Context Card (run 2)

**Issue**: Routine orchestration check notifications are too frequent and noisy: heartbeat-only deliveries are not coalesced and no outstanding-decision ledger exists
**failing_component**: src/superclaude/core/WORKER-CONTRACT.md (coordinator wait rule, lines 102-117); producer in the Orca checkout /home/coder/workspaces/IronOrca/src/main/runtime/orchestration/ (outside this repo)
**Verdict**: insufficient (S10 for the producer's own logging; see the note on captured evidence below)
**Complexity**: trivial (score 0: type bug, scope one file, no stack trace, no intermittent or performance keyword, no listed cause class)
**Hard-stop fired**: false (insufficient + trivial = soft-warn)
**Round**: 0 of 3 (discriminator-required: no, so the shared counter is not incremented)
**Captured bytes (failing run)**: n/a (audit-time only)

## 3-W's coverage

| W | Answerable | Evidence |
|---|------------|----------|
| When  | partial | The producer logs nothing (branch A: five swallowing catches, no logger call), but Orca's own `messages` table keeps `created_at` per message and type, and saved coordinator transcripts keep each prompt with a timestamp. Prompt times are therefore recoverable from transcripts, message arrival times from the database. |
| Where | partial | The send path is traceable by reading (send-point-to-point.ts:107-139, mailbox-notification-coordinator.ts:48-75, mailbox-pointer-delivery.ts:62-118); the text builder `mailbox-pointer-stage` was not read. |
| Why   | partial | No state capture records which waiter types were active when a prompt was written; the transcripts show which waits were armed (tool-call commands), so the waiter state is recoverable per session. |

## Branch A, Log-call inventory

Total 5 hits, all swallowing catches (richness none); no logger_call, print or error_reporter_init. `degraded`: false.

## Branch B, Log-config reachability

No log-level config for the path. Operator settings: heartbeat interval (default 5 min, range 1-60) and heartbeat on/off in Orca's settings; pointer enter delay env var (default 500 ms). No per-type pointer suppression and no coordinator opt-out by setting; a structured-session lane exists but is selected by session type. `degraded`: false.

## Sufficiency rubric application

Row fired: S10 (no logger calls, no print, no error reporter near the symptom site). S14 not applicable. Captured evidence that softens the consequence: Orca's `messages` table (7,498 rows) and 360 armed waits across saved transcripts were readable read-only, so the frequency question is partly answerable from existing artifacts without new instrumentation.

## Implication for diagnosis confidence

The producer cannot report its own pointer rate, so the pointer count per hour comes only from transcripts. Heartbeats are 58-62% of stored messages (tier1-observation.md), and 360 armed all-types waits show 0 prompts against 139 in a session with no armed wait; both are log or store evidence, not a controlled run. The heartbeat-only share of prompts and heartbeat arrival during the armed waits remain unobserved. Next step: tasklist rows M1 and M2 (partly observed).

## Tasklist reference

/home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130125741/diagnosability-tasklist.md
