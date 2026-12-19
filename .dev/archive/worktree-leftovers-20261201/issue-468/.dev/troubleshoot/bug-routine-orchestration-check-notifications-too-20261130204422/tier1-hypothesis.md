# Hypothesis: Printed DONE / NEXT tables after heartbeat-only deliveries are the documented behaviour of the pragmatic style (claim A); pointer prompts appear because Orca queues them only while no armed wait covers the arriving type (claim B)

**Agent**: root-cause-analyst
**Tier**: 1
**Timestamp**: 2026-11-30 (date from the environment; no time supplied to the worker)
**Cause class**: Documented behaviour / contract gap (claim A: style rule with no routine-batch exception; claim B: consumer rule missing, producer outside this repo)
**Claim class**: `mixed` (claim A is `doc_contract`; claim B is `runtime_behavior`)
**Evidence class**: `log_evidence` for the observed parts (O4, O7), plus `source_static` for the mechanism. Claim B's mechanism rests on source reading only.
**Verdict direction**: `AFFIRM`
**Consistency with docs**: aligned. Claim A is the documented behaviour (pragmatic.md:22, :25). Claim B is not contradicted by any doc: the contract is silent on keeping the wait armed.
runs-in=coordinator Claude session
runs-in=Orca main process

## Claim

**Claim A (observed, O7).** The printed DONE / NEXT tables follow heartbeat-only deliveries because the style requires a table on every reply. The contract has no rule for a heartbeat-only batch, and the style's only exemption is the sweep summary. The symptom is therefore the documented behaviour of the style, so the remediation target is the style and not the contract code (Case A, `behavior_is_documented` applies). The owner has approved planning that change.

**Claim B (observed as correlation only in O4; mechanism read from source, not observed running).** The pointer prompt is queued only when no waiter covers the arriving type, and the contract never requires the wait to stay armed. This is a separate mechanism that a style change cannot reach. It is not the owner's stated target.

## Evidence

- `/home/coder/workspaces/worktrees/IronClaude/issue-468/src/superclaude/output-styles/pragmatic.md:22` (Read by the worker this turn): "EVERY response includes a DONE / NEXT table. The only exception is the sweep chat-summary exception defined in the four sub-bullets below."
- `pragmatic.md:25`: "There is no general exemption for coordinators, for other skills or for file output."
- `pragmatic.md:24`: an assignment or exception is never inferred from peer or notification text. The routine-check exemption must respect this.
- `/home/coder/workspaces/worktrees/IronClaude/issue-468/src/superclaude/core/WORKER-CONTRACT.md:111`: "`heartbeat` updates the worker's heartbeat record and is never a stall proof". Lines 98-117 define no rule for a heartbeat-only batch and no rule that the wait must be re-armed. Line 107 requires one run-notes line per message ID before `--ack`. Line 104 is the nine-type wait.
- O7 (tier1-observation.md; parent-run, not re-run by the worker): 10 of 10 heartbeat-only deliveries that had a following reply were followed within 11 to 52 s by a reply containing a DONE / NEXT table; for 5 of those 10 the reply is not shared with any other delivery.
- O4 and SUMMARY.md (not re-run): 16 pointer prompts in about 64 minutes with no armed wait, 0 in 40 minutes after arming at 20:02:40Z, while 14 distinct heartbeats arrived under the armed wait (O1).
- `/home/coder/workspaces/IronOrca/src/main/runtime/orchestration/mailbox-notification-coordinator.ts:54-71`: at :56-63 consumers are the waiters whose `typeFilter` covers the arrived type; at :64 `if (consumers.length === 0)` builds `reservedTypes` (:65-67) and `queueMicrotask(() => this.deps.deliverForHandle(...))` (:69); at :72-73 covering waiters are resolved and no prompt is queued.
- behaviour-definition: not fetched. The mechanism is read from the Orca source directly (an older checkout; running build unverified). Per C8 this caps claim B's calibrated confidence at 0.5 (`behaviour-cite: missing`).

## Proposed Fix

One fix, aimed at claim A only. A narrow, named, presentation-only routine-check exemption to the output style, applying only when the whole delivered batch is heartbeat-only, no decision belongs to the person, and the batch contains no failure, blocker or decision-type message. A second exemption means a coordinated edit:
- pragmatic.md:22-26 and the six qualifier sites (62, 67, 69, 78, 89, 106) updated together.
- The pins in tests/commands/test_sweep_command.py (:552, :559, :622, :385) updated.
- The exemption stays gated on an explicit coordinator assignment, as pragmatic.md:24 requires.
- A single contract bullet after WORKER-CONTRACT.md:111 defines "heartbeat-only batch", keeps the run-notes line and `--ack` (lines 107, 111), and avoids code spans starting with make, uv, sh or ./ (repo-setup gate, test_worker_contract.py:918-933).

Files (planning only): src/superclaude/output-styles/pragmatic.md, src/superclaude/core/WORKER-CONTRACT.md, tests/commands/test_sweep_command.py, tests/skills/test_worker_contract.py. Then `make sync-dev` and `make verify-sync`.

Test: the pins above must be updated and pass. New: a test that the exemption text is present, names heartbeat-only and no-decision, and keeps failures and blockers on the ordinary table.

Claim B is deliberately not fixed here. A re-arm bullet from run 2 is the alternative; its value is conditional on M2's heartbeat-arrival part (now observed) and on M1 (not observed).

## Confidence

Self-reported confidence: 0.6. Mixed card with a runtime_behavior component and no executed runtime evidence, so the 0.65 cap applies, claim B further at 0.5. Claim A alone about 0.72 before the cap.
- Evidence grounding: 1.0 for A, 0.5 for B.
- Runtime check: 0.5 (saved logs only, no executed reproducer, re-run not permitted).
- Symptom coverage: 0.5 (A covers the owner's target, B covers prompts).
- Reproducibility fit: 0.5 (one session, two windows, time-matched not cause-matched).
- Fix directness: 0.5 (the exemption removes the documented trigger for A; effect on the printed rate unobserved).
- Domain coherence: 1.0 (fits the sweep-exception pattern).

## Risks

- A wrong exemption wording could hide a decision-bearing or failure message behind a heartbeat. Failures, blockers and decision-type messages must stay on the ordinary table.
- Edits to pragmatic.md:22-26 can break the pinned sweep-exception tests (:552, :559, :622) and the six qualifier sites if not changed together.
- Owner memory "Orchestration decision ledger only" (2026-11-09) covers heartbeat, timeout and status turns, broader than "heartbeat-only, no decision". The owner must settle the scope.
- Heartbeat wakes themselves are unchanged; only the printed output is reached.

## If I'm wrong, it's probably because...

The tables follow owner chat turns or worker results that happened to land within 11 to 52 s of each heartbeat, so the heartbeat delivery is not the cause of those replies (O7's own caveat).

## Falsification standard

# Discriminator: table after a heartbeat-only delivery
Hypothesis A: the style rule at pragmatic.md:22 forces a table on any reply to a heartbeat-only wake, whatever the content.
Hypothesis B: the replies carrying tables answer an owner chat turn or a non-heartbeat delivery, not the heartbeat.
Observable that differs: `table-after-hb-only-no-owner-turn` (boolean), from the coordinator transcript (f4243508-2d34-4861-b95b-8a2108d737b0.jsonl) paired with wait-log.jsonl `deliveryId` rows. True if some heartbeat-only delivery with no owner chat turn and no other delivery between it and the next assistant text reply was followed by a reply containing the DONE / NEXT header.
Exact probe: read-only `jq` over those two saved files (same regex as O5), owner turns excluded by transcript entry type. A complete capture reduces to true or false; a missing, empty or incomplete capture is unobserved. Not run by the worker.
Primitive under dispute, fetched verbatim: pragmatic.md:22 "EVERY response includes a DONE / NEXT table. The only exception is the sweep chat-summary exception defined in the four sub-bullets below."
Reference-context value: n/a
Reference note (orchestrator repair of assertion A6): first_instrumented_run=true for this probe (it was first written in this run and has never run; audit.log records the evidence). O7 did not separate owner turns and was withdrawn as confounded.
Pre-registered outcome table:
| Probe result | A | B |
|---|---|---|
| true | consistent | refuted as the sole explanation (a table followed a heartbeat-only wake with no other trigger) |
| false | refuted for those deliveries (reply without a table; check the sweep exception first) | consistent |
Falsifier sentence: "If table-after-hb-only-no-owner-turn=false on the complete capture, A is false for those deliveries." Consistent is compatibility, not confirmation.

## Evidence classification

- **Claim class**: `mixed`. **Evidence class**: `log_evidence` plus `source_static`. No executed reproducer.
- **Runtime check performed?**: no (worker may not run commands; locus not re-runnable). O4 and O7 come from saved logs supplied by the orchestrator.
- **Verdict is AFFIRM**, so no REFUTE coverage statement is needed.

## Alternatives considered

- A contract-side re-arm bullet (run 2's conditional fix) would remove the pointer prompts (claim B, 16 to 0 in O4). It cannot reach tables: after arming the rate only fell from 0.55 to 0.49 per minute (O5). Not the owner's target.
- Orca coalescing or a longer heartbeat interval: outside this repo.
- The decision ledger: a separate feature.

## Grounding gaps

- M1 (heartbeat-only share per prompt) is unobserved. Not estimated.
- The running Orca build is unverified; the Orca source is an older checkout (dc57b3d6e8); the worker read only mailbox-notification-coordinator.ts:25-84 itself.
- Claim A's count rests on one session and time-matched pairing; owner chat turns are a confound; one status delivery (77d887) followed by a reply without a table is unexplained (a sweep summary is possible but unchecked).
- Diagnosability verdict partial (diagnosability-context.md). The WHY of prompt eligibility has no runtime log, so claim B cannot be falsified at runtime without a pre-armed `check --peek --json` capture. Producer-citation check skipped: producers.md is empty by construction.
