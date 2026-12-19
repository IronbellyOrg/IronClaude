# Wave 1.5 branch C (semantic restrictions), run 2, persisted by the parent from the returned data

| source_file:line | quoted_text | applies_to |
|---|---|---|
| src/superclaude/core/WORKER-CONTRACT.md:104 | `orca orchestration check --wait --types status,dispatch,worker_done,merge_ready,escalation,handoff,decision_gate,question,heartbeat --timeout-ms 300000` | All nine types incl. heartbeat stay in the wake set; pinned verbatim by tests/skills/test_worker_contract.py:206 |
| WORKER-CONTRACT.md:106 | "`--types` only decides when a waiter wakes. A returned Delivery is the whole FIFO batch, replayed until `--ack`, and shared by every wait on one Run inbox." | narrowing `--types` cannot suppress batches; an unacked batch replays (a repeat-prompt source) |
| WORKER-CONTRACT.md:107 | "The coordinator handles every message in the batch and writes one run-notes line per message ID before it sends `--ack`. If the notes write fails, the batch is not acked." | heartbeat-only coalescing cannot skip the run-notes line or the ack |
| WORKER-CONTRACT.md:108 | "An unknown type puts its sender in S11 and is shown to the person, never silently acked." | coalescing or a ledger cannot swallow unknown types |
| WORKER-CONTRACT.md:111 | "`heartbeat` updates the worker's heartbeat record and is never a stall proof; ..." | heartbeat handling is a record update only |
| WORKER-CONTRACT.md:81, :161 | "Context exhaustion, heartbeats and the coordinator's own nudges are not stall proofs." / "Nudges, asks, heartbeats, repeated identical reads and context exhaustion are never stall proofs." | pinned at test:198, :337 |
| WORKER-CONTRACT.md:214, :215, :218 | UNVERIFIED notes: wake behaviour without `--types`; `reply` stored as type `status` ("Re: Question") so a narrow `--types` list may miss it; whether two consumers on one mailbox both get a batch (one wait per Run inbox) | cannot drop or narrow `--types`; pinned at test:352-356 |
| WORKER-CONTRACT.md:115 | "Deadline W is `max(10 min, 2 x the observed median heartbeat interval)`" | the coordinator must keep seeing every heartbeat; the 15 minute L5 mark is at :117 |
| src/superclaude/output-styles/pragmatic.md:22, :23 | "EVERY response includes a DONE / NEXT table. The only exception is the sweep chat-summary exception defined in the four sub-bullets below." | single exemption: a successful `/sc:sweep` final reply under five conditions |
| pragmatic.md:25 | "There is no general exemption for coordinators, for other skills or for file output." | blocks a coordinator exemption for check or wait replies unless the person changes the style |
| merged-output.md:328 (brainstorm, stale) | "the coordinator may batch-process heartbeats without a sweep, but it may not filter them out of the wake set." | the design's own allowance for coalescing; forbids narrowing the wake set |
| merged-output.md:323, :324, :325, :334 | FR-011 (list every type), FR-012 (persist before ack), FR-013 (unknown type "never acknowledged silently"), heartbeat row "Update the record ... Never a stall proof" | same as the contract rows above |

Test pins to keep (tests/skills/test_worker_contract.py, `liveness-wait` entry, lines 202-211): :205 `### Liveness supervision`; :206 the full nine-type command; :207 the FIFO sentence; :208 the run-notes sentence; :209 the three-empty-waits sentence. Related pins: :198, :218, :337, :352-356, :418.
Not read by the branch: pragmatic.md rows at lines 67, 89, 106 and other omitted long lines. (A stray quote in the branch's JSON for the pragmatic.md line-62 row is a typo for 62; that row restates the single exception.)
