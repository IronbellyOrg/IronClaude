# Diagnosability Context Card

**Issue**: Routine orchestration check notifications are too frequent and noisy: heartbeat-only deliveries are not coalesced and no outstanding-decision ledger exists
**failing_component**: src/superclaude/core/WORKER-CONTRACT.md (coordinator wait rule, lines 104-117); producer in the Orca checkout /home/coder/workspaces/IronOrca/src/main/runtime/orchestration/ (outside this repo)
**Verdict**: insufficient
**Complexity**: trivial (score 0: type bug, scope one file, no stack trace, no intermittent/performance keyword, no listed cause class; the issue summary's own label "complex" uses a different rubric)
**Hard-stop fired**: false (insufficient + trivial = soft-warn, tasklist informational)
**Round**: 0 of 3 (discriminator-required: no, so the shared counter is not incremented)
**Captured bytes (failing run)**: n/a (audit-time only)

## 3-W's coverage

| W | Answerable | Evidence |
|---|------------|----------|
| When  | no | Producer has no log, counter or timestamped record of pointer delivery (branch A: three silent catch blocks, no logger call). |
| Where | partial | The send path is traceable by reading: send-point-to-point.ts:107-139 calls `notifyMessageArrived`; pointer writing is gated in mailbox-pointer-delivery.ts:62-118. The text builder (`mailbox-pointer-stage`) was not read. |
| Why   | no | No state capture around the pointer decision (which types were excluded by a waiter at that moment). |

## Branch A, Log-call inventory

Total 3 hits: exception_handler 3 (silent 3). No logger_call, print or error_reporter_init. `degraded`: true.

## Branch B, Log-config reachability

No log-level config for the path. Operator settings found: heartbeat interval (default 5 min, 1-60) and heartbeat on/off in the Orca settings UI; pointer enter delay env var (default 500 ms). Reachability: no Branch A logger hit to rate. `degraded`: false.

## Sufficiency rubric application

Row fired: S10 (no logger calls, no print, no error reporter near the symptom site). S14 not applicable.

## Implication for diagnosis confidence

The producer records nothing about how many pointers it injects, so the 50 percent reduction target has no measurable baseline today. The mechanism can still be established by reading the source (done), but a frequency claim cannot be verified from existing output. Any hypothesis about cause rests on source reading of an older Orca snapshot, not on a captured run. Next step: take a baseline from a coordinator transcript before changing the contract (tasklist, row M1).

## Tasklist reference

/home/coder/workspaces/worktrees/IronClaude/issue-468/.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130030625/diagnosability-tasklist.md
