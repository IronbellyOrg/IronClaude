# Hypothesis: the printed DONE / NEXT tables in the capture window follow owner turns and non-heartbeat events, not heartbeat-only deliveries. Tier 1's claim A is not supported by O7, and its claim B is a necessary condition for a prompt but not a sufficient one.

**Agent**: root-cause-analyst (lens: independent root-cause test)
**Tier**: 2
**Timestamp**: 2026-11-30 (date from the environment; no clock time supplied)
**Cause class**: Mis-attributed correlation. The documented style rule is real, but the measurement that was meant to link it to heartbeats cannot do so.
**Claim class**: `mixed` (`doc_contract` for the style rule, `runtime_behavior` for the wake path)
**Evidence class**: `log_evidence` plus `source_static`. No executed reproducer.
**Verdict direction**: `REFUTE`. This refutes Tier 1's evidential mapping (O7, and B as a sufficient mechanism). It does not refute that the style rule applies to every reply the model prints.
**Consistency with docs**: aligned. pragmatic.md:22-25 documents the per-reply table. WORKER-CONTRACT.md:98-117 and :307 contain nothing that requires printed text for a heartbeat-only batch. No doc covers coalescing or a ledger (doc-context.md).
runs-in=coordinator Claude session
runs-in=Orca main process

## Claim

In the capture window the wait loop ran as a background Bash task (transcript lines 2758 and 2762, `run_in_background:true`) and acknowledged what it read. The coordinator's own Monitors are labelled "new non-heartbeat Orca messages" (line 2021) and "new worker questions, worker_done and escalations ... (my own sends excluded)" (line 2424). So no heartbeat-only delivery in the wait log woke the model. Every table in the window is covered by owner turns, Monitor events or agent notifications. O7's 5 "unshared" heartbeat-only replies each sit within -4 to +18 s of an owner turn. Whether heartbeat-only wakes cause tables on the real path (pointer prompt or foreground wait) is untested, and the data to test it is already in the transcript.

## Evidence

- E1 Heartbeats were consumed in the background. Transcript lines 2758 and 2762 are `run_in_background:true`. The Monitor summaries at lines 2021 and 2424 exclude heartbeats. No live feed of wait returns was found in the model's turns; the model reading the log file was not ruled out.
- E2 All 5 "unshared" heartbeat-only deliveries (table times from the worker's own reads; the owner-turn times were re-checked by the orchestrator with `jq`: 20:03:10.003, 20:04:07.707, 20:13:41.530, 20:42:47.469, 20:43:41.104):

| Heartbeat delivery | Owner turn (line) | Next table (line) |
|---|---|---|
| 20:03:13 | 20:03:10.0 (2797) | 20:03:24 (2813) |
| 20:03:49 | 20:04:07.7 (2818) | 20:04:29 (2844) |
| 20:13:45 | 20:13:41 (3226) | 20:13:59 (3230) |
| 20:42:46 | 20:42:47.5 (3542) | 20:43:24 (3578) |
| 20:43:36 | 20:43:41.1 (3588) | 20:44:13 (3615) |

- E3 The other 5 heartbeat-only deliveries: wait-log lines 21/22, 33/32, 65/67 and 75/76 pair each heartbeat with a question or status delivery within about 25 s. The 20:08:52 heartbeat (line 30) arrived mid-owner-request (turn at 20:08:25, line 2930). All 10 are confounded. The 11th, 20:44:31, has no reply.
- E4 Window 2 has about 26 non-heartbeat triggers: 15 owner turns (lines 2797 to 3588), 8 Monitor events and 3 agent notifications (the worker's counts). ORCHESTRATOR CORRECTION: a `jq` count of string-content user entries between 20:02:40 and 20:43:47 gives 17 owner or skill-invocation entries and 11 task notifications (Monitor events and agent notifications). The window has 20 tables (matches O5). The worker's claim "Tables are fully covered without heartbeats" is not established by either count; what is shown is the 5 unshared heartbeat-only deliveries each sitting about 1 to 18 s from an owner turn.
- E5 Not every reply gets a table (O5: 36 of 49 text replies in window 1, 20 of 24 in window 2). The style rule is not applied mechanically.
- E6 The 16 prompt lines matched to the next table by transcript line order: 12 of 16 were followed by a table before any other string-content user entry; the 4 that were not are lines 418, 1490, 2383 and 2698. Line-order only; the message types of those prompts were not extracted by the worker.
- E7 Claim B is necessary, not sufficient. IronOrca `mailbox-notification-coordinator.ts:64-69` calls `deliverForHandle` when no waiter covers the type; `mailbox-pointer-delivery.ts` then returns early at :42 (agent not idle), :71 (not settled), :82 (flight), :87 (active watermark) and :93 (unfiltered waiter). Wait-log line 1 shows heartbeats created 20:01:26, 20:01:48 and 20:02:33 with `delivered_at:null`; they arrived in the 74 s before the wait was armed at 20:02:40 and produced no prompt (the only prompts near that time are lines 2698 at 20:01:18 and 3711 at 20:56:39). Messages created 19:57:07 and 19:59:26 were delivered at 20:01:18; pointer prompts already batch. "0 prompts after arming" is also explained by the loop reading and acknowledging every message. The wait-log has 181 lines with the last return at 20:44:31, and a prompt appears at 20:56:39, which fits a stopped loop; the stop is unobserved.
- E8 Contract compatibility with silence (read by the worker): WORKER-CONTRACT.md:107 requires a run-notes line per message ID before `--ack` (a file write, not printed text); :111 says `heartbeat` updates the record and is never a stall proof, with no requirement to show it; :108 and :109 require showing only unknown types and mismatches; :113 and :307 require a sweep, a re-arm and a read, not text. A silent reply to a heartbeat-only batch breaks no contract rule if the run-notes line and `--ack` still happen. The style rule (pragmatic.md:22) is the only thing that forces text.
- E9 Producer-side volume: of the 9 heartbeats read in wait-log lines 1-60, 8 came from one worker (`term_8e60...`), with progress subjects ("alive cmd1 wave3 variants generating (3 agents) progress=3") at intervals of 22, 45, 40 and 36 s, then 3 to 4 minutes. WORKER-CONTRACT.md:7 and :66 leave the cadence to the Orca preamble; the IronOrca snapshot says every 5 minutes (older checkout). The sources of the other 5 heartbeats were not read.
- behaviour-definition: not fetched. B's mechanism is read from source only, which caps B at 0.5 (`behaviour-cite: missing`).

## Proposed Fix

Planning only; no edits. Same fix as Tier 1 with a gate in front of it.
1. Run the M1 probe below first. If no pointer prompt or foreground wake was heartbeat-only, the exemption is not justified by this data.
2. If heartbeat-only wakes exist, plan one narrow, named exemption: applies only when every message in the delivered batch is a heartbeat, no decision belongs to the person, and no failure or blocker is present; gated on an explicit coordinator assignment (pragmatic.md:24).
3. In WORKER-CONTRACT.md after :111, add one bullet defining a heartbeat-only batch as: update the record, write the run-notes line, `--ack`, and print nothing.

Files (planning only): pragmatic.md (:22-26 plus the six qualifier sites, with the test pins at test_sweep_command.py :552, :559, :622 and :385), WORKER-CONTRACT.md and test_worker_contract.py. Avoid the repo-setup-gate code spans (test_worker_contract.py:918-933).

## Confidence

Self-reported: 0.5 (B capped at 0.5, behaviour citation missing).
- Evidence grounding 1.0 (every citation read by the worker); Runtime check 0.5 (saved logs only); Symptom coverage 0.5 (explains the capture window, not the owner's live path); Reproducibility fit 0.5 (one session; capture design bypasses the real wake path); Fix directness 0.5 (unchanged from Tier 1 and still depends on M1); Domain coherence 1.0.

## Risks

- If heartbeat-only wakes are common in live use, this refutation of A understates the problem; the 12 of 16 prompt-to-table result is compatible with A.
- An over-wide exemption could hide a decision-bearing message. Keep failures, blockers and decision types on the ordinary table.
- The owner's 2026-11-09 memory covers heartbeat, timeout and status turns, broader than "heartbeat-only, no decision". The owner must settle the scope.

## If I'm wrong, it's probably because...

The coordinator did read the background wait log or a heartbeat-fed Monitor in a way the worker could not see in the grep. Heartbeat-only deliveries would then have reached the model, and the table after each would be real.

## Falsification standard

# Discriminator: table after a heartbeat-only wake of the model
Hypothesis A: the style rule at pragmatic.md:22 makes the model print a table after a wake that carries only heartbeats.
Hypothesis B: tables follow owner turns, Monitor events and non-heartbeat messages; a heartbeat-only wake yields no table, or no wake at all.
Observable that differs: `hb-only-wake-table` (boolean). True if at least one heartbeat-only model wake with no string-content user entry between it and the next assistant text reply has a reply containing `| Status | Result |`.
Exact probe: one read-only extraction over the saved coordinator transcript f4243508-2d34-4861-b95b-8a2108d737b0.jsonl.
1. For each of the 16 prompt lines (418, 843, 862, 876, 894, 927, 946, 1250, 1268, 1322, 1490, 1747, 2106, 2351, 2383, 2698), take the type list of the next `check` tool_result.
2. Keep the prompts where every type is `heartbeat`.
3. Test whether the next assistant text reply carries the table header, with no intervening string-content user entry.
Also report M1 as the count of heartbeat-only prompts out of 16. The worker's own extraction pattern matched only line 398 because of escaping; the extraction was not done by the worker and the probe was not executed by it (the orchestrator ran the type extraction afterwards, see tier1-observation.md O8).
A complete capture reduces to true or false. If zero heartbeat-only prompts exist, the result is unobserved, not false.
Primitive under dispute, fetched verbatim: pragmatic.md:22 "EVERY response includes a DONE / NEXT table. The only exception is the sweep chat-summary exception defined in the four sub-bullets below. In a wrap-up or a multi-point reply it leads the response; in any other response it closes the response." Also mailbox-pointer-delivery.ts:93-95 "if (hasUnfilteredOrchestrationWaiter(waiters)) { return }".
Reference-context value: false
Reference note (kept as one literal for assertion A6): the reference arm is window 2, where the worker observed that no heartbeat-only delivery reached the model cleanly (0 of 10 clean); that matches the literal expectation, so no self-consistency mismatch.
Pre-registered outcome table:

| Probe result | A | B |
|---|---|---|
| true | consistent. A clean heartbeat-only wake got a table. | refuted as the sole explanation |
| false (at least 1 qualifying wake, none with a table) | refuted for those wakes. The exemption is not needed for them. | consistent |
| unobserved (no qualifying wake, or incomplete capture) | skip the table | skip the table |

Falsifier sentence: "If hb-only-wake-table=false on a complete capture with at least one qualifying wake, A is false for those wakes." Consistent means compatible, not confirmed.

## Evidence classification

- **Claim class**: `mixed`. **Evidence class**: `log_evidence` plus `source_static`. **Runtime check performed?**: no. **REFUTE coverage**: the worker read wait-log lines 1-60 plus all delivery rows, all 42 peek-log lines, transcript user entries (string content) from line 2791 onward, the table and prompt line numbers, the Orca source at coordinator :25-130 and pointer-delivery :25-155 and :215-273, and the contract lines named above. Not inspected: wait-log lines 61-181 in full; the message types of the 16 pre-arming prompts; how the wait-loop output was read by the model; the other 5 heartbeat sources; the running Orca build.

## Alternatives considered

- Heartbeats from one over-sending worker (E9) are a producer-side cause of volume. A contract floor on worker cadence is a different fix and not the owner's target.
- A coordinator that runs both a Monitor and a wait feed doubles wakes for the same message. A design cause outside this file.
- Claim A as stated by Tier 1 is unsupported, not refuted. Its path is untested.

## Grounding gaps

- M1 was unobserved when the worker finished; the orchestrator's extraction is O8 in tier1-observation.md.
- The running Orca build is unverified; the Orca source is an older checkout.
- Whether the capture loop was stopped before 20:56:39 is unobserved.
- Diagnosability verdict partial (diagnosability-context.md). No runtime log of why a prompt was or was not eligible. Producer-citation check skipped (producers.md is empty).
