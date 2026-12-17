# M1 and M2 measurement addendum (issue 468)

Run after the person answered Yes to "run M1 and M2" (2026-11-30). Read-only `jq` counts over saved coordinator transcripts under `/home/coder/.claude/projects/*-Coordinator/`; no message content copied. NOT checked by the evidence validator; REPORT.md's validated Evidence list is unchanged and its status stays `partial`.

## M2: does a prompt appear while an all-nine-type wait is armed?

Result: **consistent** with the claim (no prompt under an armed wait), with limits below.

| Session | Window (UTC) | Armed all-nine waits | Pointer prompts |
|---|---|---|---|
| IronOrca coordinator c70ac6da-32a5-44c8-bf08-dba112641dcb | 2026-11-27T01:24Z to 22:40Z | 249 (`--types status,dispatch,worker_done,merge_ready,escalation,handoff,decision_gate,question,heartbeat --timeout-ms 300000`), all with `run_in_background` true | 0 |
| IronOrca coordinator 2ad1c684-a66f-4d04-976c-58b8bc122044 | 2026-11-26T16:06Z to 2026-11-27T01:21Z | 110, same shape | 0 |
| IronClaude coordinator 2ef80283-3250-4fd0-bfd4-c32d9d7c1193 | 2026-11-27 | 1, same shape | 0 |
| IronClaude coordinator 13857fc3-5361-469e-ac84-7b1752b69f87 (contrast) | 2026-11-23 to 2026-11-26 | 0 (polling with `--peek` and `--ack` only) | 139 (77 held form) |

360 armed all-nine waits across about 30 hours produced 0 prompts; one session with no armed wait produced 139. Because every wait ran in the background, the coordinator pane was idle while a wait was armed, so "the pane was busy" does not explain the 0.

Limits: (1) whether heartbeats actually arrived during those waits is not shown, since background-wait output is stored outside the transcript; (2) the two sessions differ in project (IronOrca vs IronClaude) and date, so worker count and heartbeat rate may differ; (3) the earlier sessions' coordinator may also have had no workers dispatched at times. A wake count per heartbeat (the all-nine wait returning once per message) is not measured here.

## M1: share of heartbeat-only batches behind each prompt

Result: **unobserved**. Pointer prompts do not carry message types, and the coordinator's own `--peek` commands filter heartbeat bodies out of what they print, so the transcripts cannot show the heartbeat share. Needs the Orca database or a captured `check --peek --json` output taken before filtering.

## Effect on the report

M2 moves the Tier 1 and root-cause mechanism (prompts appear when no waiter lists the type) from "unobserved" to "supported by log evidence, heartbeat arrival unconfirmed". It does not lift the report to `success`: runtime evidence is still log-only, M1 is open, and the calibrated cause confidence (0.30) predates this evidence. A fresh `/sc:troubleshoot ... --fix` run would recalibrate with these counts as captured observations.
