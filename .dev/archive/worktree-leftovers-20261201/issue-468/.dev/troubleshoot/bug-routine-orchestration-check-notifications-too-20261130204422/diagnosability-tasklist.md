# Diagnosability tasklist (run 3, issue 468), informational

discriminator-required: no (producers.md has 0 surviving rows; the observation is a frequency, not an enum, and it is not absent from a captured output)
round counter: not incremented (counter increments only for discriminator-required: yes)
branch/venue identity: issue-468 / coordinator-session-capture
re-run permitted: no for this worker (it may not message or drive another session); the coordinator's own session may run the rows below.

## Emitter search

emitters-found: 0 for a per-prompt record in Orca (no logger, counter or per-pointer row; see wave1_6-branch-A.md and wave1_6-branch-B.md item 2). already-read-files: formatter.ts, send-point-to-point.ts, mailbox-pointer-delivery.ts, mailbox-pointer-eligibility.ts, mailbox-notification-coordinator.ts (partly).
candidate exclusions: Orca `onLog` (no-op default, not retained); `structured_pointer_operations` (latest row per mailbox only).
usable-capture-routes: 2. (1) the coordinator Claude transcript (the pointer line and the printed tables are in it); (2) a coordinator-side `check --peek --json` logger run BEFORE any wait is armed, plus a per-minute count of transcript prompts, so each prompt can be aligned with the batch it announced.

## Measurement rows

### M1 (core, pending): share of pointer prompts whose batch is heartbeat-only
- Command (proposal, to be run by the coordinator session; read-only): leave the all-nine wait UNARMED for a window of at least 60 minutes while logging `orca orchestration check --peek --json` every 60 seconds unfiltered and without acking; afterwards list each "You have N orchestration messages" line in the transcript with its time and compare with the peek sample nearest before it.
- value-if-claim-true (heartbeat-only batches are the majority of prompts): more than half of prompts align with a peek sample whose unread messages are all type heartbeat.
- value-if-claim-false: half or fewer.
- Outcomes: more than half heartbeat-only = consistent; half or fewer = refuted; prompts that cannot be aligned to a peek sample = inconclusive.
- Approximate observation (added after the unarmed-window transcript was re-read; tier1-observation.md O8): of the 10 readable prompts in the unarmed window, 0 were heartbeat-only (2 had heartbeats with a question or status, 8 had none); 6 of 16 prompts were unreadable. Outcome: refuted for pointer prompts in this window (approximate, one session, extraction by the orchestrator, not validated); the prospective capture proposed above would give a clean count.
- Remaining pending reason for a clean count: needs a coordinator session with the wait unarmed on purpose and `check --peek --json` logged unfiltered; this worker cannot run it.

### M2 (core, observed): prompts under an armed all-nine wait
- Observed in tier1-observation.md O4: 16 prompts unarmed (about 64 min), 0 armed (40 min); heartbeats arrived under the armed wait (O1: 14 distinct). Outcome: consistent (no prompt in the armed interval while heartbeats were present).
- Limits: one session, one window each, worker mix changed; prompt count is a transcript text match.

### M3 (core, observed): are printed DONE / NEXT tables printed after heartbeat-only deliveries?
- Run in this run from saved files (tier1-observation.md O7). Command: pair each distinct deliveryId in wait-log.jsonl with the next assistant text reply in the coordinator transcript and test it for the table header.
- value-if-claim-true (heartbeat-only deliveries are followed by a printed table): most heartbeat-only deliveries are followed by a reply with a table.
- value-if-claim-false: few or none.
- Outcomes: most followed = consistent; few or none = refuted; replies not tied to a delivery = inconclusive.
- Observed: 10 of 10 heartbeat-only deliveries that had a following reply were followed by a reply with a table within 11 to 52 s; 5 of the 10 replies are not shared with any other delivery. Re-check after the Tier 2 root-cause card: each of those 5 sits about 1 to 18 s from an owner chat turn (20:03:10, 20:04:07, 20:13:41, 20:42:47, 20:43:41), and the wait loop ran in the background, so heartbeat-only deliveries did not wake the model. Outcome: INCONCLUSIVE (confounded by owner turns); the earlier "consistent" reading is withdrawn.
- Open: to test whether a heartbeat-only wake of the model produces a table, use the real wake path (pointer prompt or a foreground wait), not this background-loop capture.

## Linked enabling task

### Task 1: record the baseline and window
- Record in the coordinator run notes: window 2026-11-30T18:57:30Z to 20:43:47Z; unarmed 16 prompts and 0.55 tables per minute; armed 0 prompts and 0.49 tables per minute; source SUMMARY.md and tier1-observation.md.
- Verification: the note names counts, window and source. Rollback: delete the note.
