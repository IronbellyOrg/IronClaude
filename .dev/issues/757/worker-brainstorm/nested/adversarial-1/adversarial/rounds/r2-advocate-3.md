# Round 2 — Variant 3 (haiku:backend)

## 1. Replies

- **Best opposing case: reports preserve evidence but introduce retention and quota failures. Conceded.** Drop watcher publication; durable pending notifications do not require reports. Publication creates fresh immutable names, not a replaceable snapshot (/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/commands.py:182-208). Keep compact triggering facts in pending state instead.
- **Best opposing case: V3 leaves health detection, contract wording and tests insufficiently specified. Conceded.** Retain my R1 adoption of V2 health/Run checks and V1's concrete edits/tests. These must distinguish the retained liveness sweep from the added report-producing read, currently coupled by /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md:290.
- **Best opposing case: A1/A2 correctly say a successful send followed by a crash produces duplicates, not lost queued delivery. Conceded; the objection is narrower.** Mailbox replay until acknowledgement protects accepted delivery (/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md:104). It does not preserve an observed event when sending fails and the condition reverses before recollection. That is loss after observation, not sampling blindness. Persisting pending facts first protects that boundary. Pending-first starvation during transport outages remains an explicit limitation, surfaced through unhealthy ticks.
- **Best opposing case: A2's completed-pass guard avoids A1's started-pass crash hole without another store. Answered with a timing counterexample.** Collection can start before `observed_at` and finish afterward, missing the triggering change. A completion timestamp alone proves neither coverage nor event handling. Existing notes are per mailbox message ID, not cross-send event ID (/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md:105). Extend those same notes, not a second database.

## 2. Open items

**C-008:** retain V3 pending-before-send, stable event ID across retries, and advance-after-success. Record successful event handling in the existing run notes before mailbox acknowledgement; duplicates skip only after that record. No watcher report, report quota, report-file confirmation or timed resend after transport success. This is proposed machinery requiring crash tests, not an existing guarantee.

**Best opposing case: a fixed Run is simpler than another coordinator duty. Conceded on simplicity, rejected on lifecycle.** Adopt A1/A2: the coordinator atomically writes the Run file immediately after binding/rebinding, before waiting; watcher only reads it. Explicit Run configuration is necessary when binding lookup fails (/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/probes.py:397-407). Missing/invalid identity sends nothing; wrong-Run pending events are quarantined, never retargeted.

**Wakes:** agree with A1/A2: retain liveness supervision; `/sc:sweep` runs for unhandled watcher events, other non-heartbeat messages, and unhealthy-watcher timeouts. Healthy empty timeouts and heartbeat-only wakes produce no report. Preserve the liveness sweep's five-minute cap (/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md:111).

**Rule wording**, immediately before ordinary status handling at /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md:109:

> A `status` in the `[coord-watch]` namespace is handled before all other status rules: validate its version, source, current Run and event ID; invalid events are logged and shown to the person, never applied. Valid events enter WC-16 event handling. Neither case sets S9, acknowledges worker instructions, or proves worker state.

Also prohibit report paths/completion claims in watcher payloads; never acknowledge externally.

**Longer idle wait:** agree with A2's deferral. Keep 300000 ms; a follow-up needs an explicit failure-detection bound, not merely freshness at wait entry (/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md:98-102).

## 3. Changed winners only

- **X-003:** V3 → V1/V2, 95%: no watcher report; immutable publication adds unnecessary retention.
- **C-011:** V2 → V1 Run-file approach plus V2 mismatch detection, 92%: coordinator-owned refresh resolves writer ambiguity without automatic Run discovery.
