# Wave 1.5 branch C (semantic restrictions), persisted by the parent from the returned data

| source_file:line | quoted_text | applies_to |
|---|---|---|
| src/superclaude/core/WORKER-CONTRACT.md:104 | `orca orchestration check --wait --types status,dispatch,worker_done,merge_ready,escalation,handoff,decision_gate,question,heartbeat --timeout-ms 300000` | Narrowing `--types`: the wait lists all nine types. Pinned verbatim by tests/skills/test_worker_contract.py:206. |
| WORKER-CONTRACT.md:106 | "`--types` only decides when a waiter wakes. A returned Delivery is the whole FIFO batch, replayed until `--ack`" | `--types` never filters a batch. Pinned at test:207. |
| WORKER-CONTRACT.md:107 | "The coordinator handles every message in the batch and writes one run-notes line per message ID before it sends `--ack`. If the notes write fails, the batch is not acked." | A silent ack is not allowed; each heartbeat still needs a run-notes line before `--ack`. Pinned at test:208. |
| WORKER-CONTRACT.md:108 | "An unknown type puts its sender in S11 and is shown to the person, never silently acked." | Any auto-ack must keep surfacing unknown types. |
| WORKER-CONTRACT.md:111 | "`heartbeat` updates the worker's heartbeat record and is never a stall proof" | Heartbeat still updates the record. |
| WORKER-CONTRACT.md:81, :161 | "Context exhaustion, heartbeats and the coordinator's own nudges are not stall proofs." | Pinned at test:198, :337. |
| WORKER-CONTRACT.md:214-215 | "UNVERIFIED: what `check --wait` wakes on when `--types` is not given. The coordinator always lists every type." and the narrow-`--types` miss of `reply` (stored as type `status`) | Dropping or narrowing `--types` is unsafe. Pinned at test:352-356. |
| WORKER-CONTRACT.md:115 | "Deadline W is `max(10 min, 2 x the observed median heartbeat interval)`" | The coordinator must keep seeing every heartbeat. |
| merged-output.md:328 (brainstorm, stale) | "If wakes become too frequent, the coordinator may batch-process heartbeats without a sweep, but it may not filter them out of the wake set." | The design's own allowance for coalescing; it forbids narrowing the wake set. |
| merged-output.md:324 | "records each message ID with its handling in the run notes, and only then runs `check --ack <deliveryId>`. **Persist before ack:**" | FR-012 restricts ack-without-output ideas. |

Other test pins a contract edit must keep or update (test_worker_contract.py): 176-181 heartbeat cadence authority; 428-432 progress token; 414-419 "never stops, retries or releases a worker because a heartbeat is late"; 443-447 one heartbeat when `ask` returns; 435-440 WC-12 ack wording. (Line numbers from the branch's Grep output; contract lines 104-111 re-read by the parent.)
