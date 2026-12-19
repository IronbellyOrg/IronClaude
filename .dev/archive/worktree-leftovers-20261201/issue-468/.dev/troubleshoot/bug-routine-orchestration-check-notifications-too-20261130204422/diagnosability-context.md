# Diagnosability Context Card (run 3, issue 468)

**failing_component**: the decision "show a pointer prompt or wake the coordinator" in Orca (outside this repo) plus the coordinator-side handling of a delivered batch and the printed reply (WORKER-CONTRACT.md:102-117, pragmatic.md:22).
**Verdict**: partial
**Complexity classification**: trivial (soft-warn at most, no hard stop)
**Captured-bytes (failing run)**: n/a (audit-time only; the capture files peek-log.jsonl 17119 bytes and wait-log.jsonl 59530 bytes at read time are evidence, not log output of the failing component)

## 3-W's coverage

| Question | Answerable? | Basis |
|---|---|---|
| WHEN did a prompt, heartbeat wake or table occur | yes | coordinator transcript timestamps; wait-log.jsonl wait_returned; peek-log.jsonl sampled_at |
| WHERE (which mailbox, which type) | partial | wait-log and peek-log show types and ids per batch; Orca records no pointer injection, and 16 pre-armed prompts have no peek log beside them |
| WHY (which rule caused it) | partial | Orca source read (older checkout), no runtime log of the eligibility decision; about 14 silent catches and a no-op `onLog` (wave1_6-branch-A.md) |

## What changed since run 2

- M2 is now observed on a live capture: 16 prompts in about 64 minutes with no armed wait, 0 in the 40 minutes after arming; 14 distinct heartbeats returned by the armed wait (tier1-observation.md O1, O4).
- The printed-table rate was counted from the transcript (O5): 0.55 per minute unarmed, 0.49 armed.
- Still unobserved: M1 (heartbeat-only share per prompt), the share of tables printed after a heartbeat-only wake, the running Orca build.

## Consequence

Hypothesis work can proceed on correlation plus source reading, with the printed-table and prompt claims kept separate. Pending rows: see diagnosability-tasklist.md.
