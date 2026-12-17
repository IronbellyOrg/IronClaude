# Tier 1 observation (issue 468)

No repro available: run-site unobservable (artifact-file access only; no live Orca Run is driven by this worker).

## Captured evidence (verbatim, with source)

- Issue 468 body (fetched with `gh issue view 468`): "routine worker heartbeats repeatedly surfaced prompts saying \"You have 1 orchestration message. Run `orca orchestration check ...`\". ... Separate bounded background waits were already armed for actionable messages".
- `.dev/experiments/346-validation/phase1/scratch/i339_txt.tsv:944`: "You have 1 new orchestration message after delivery delivery_35b38c0b039f, which you have not acknowledged. ... run `orca orchestration check --ack delivery_35b38c0b039f`."
- Repo wait rule `src/superclaude/core/WORKER-CONTRACT.md:104`: the coordinator waits with all nine types, `--timeout-ms 300000`.
- Existing local workaround `.dev/codegraph-migration/orchestration/wait-actionable.sh:8`: wait with the narrow list `worker_done,escalation,question`, and ack heartbeat-only deliveries in a loop.

## Captured coordinator-session counts (added at Wave 5 by the parent; artifact-file access, counts only)

Source: the person's own saved coordinator transcripts under `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/*.jsonl` (22 files), read with `jq` and counted; no message content was copied. Pointer = a user turn whose text starts "You have N (new) orchestration message(s)". Wait/poll shapes = Bash tool commands naming `orchestration check`.

- Session 13857fc3-5361-469e-ac84-7b1752b69f87 (first entry 2026-11-23T21:40:32Z, last 2026-11-26T15:52:09Z; first pointer 2026-11-23T22:45:57Z, last 2026-11-25T01:01:37Z): 139 pointer prompts, of which 77 are the "new ... after delivery <id>, which you have not acknowledged" form. Busiest hours (UTC): 2026-11-23T23 = 44, 2026-11-24T21 = 30, 2026-11-24T22 = 29, 2026-11-24T20 = 22, 2026-11-23T22 = 10. 372 commands named an orchestration verb; the `orchestration check` shapes were `--ack` (75), `--peek` (37 + 7 + 4), a plain `check --run` (4) and unrelated ones that only mention the words; there was no command with `--wait` and none with `--types`. Of the 340 Bash commands naming `orchestration check`, none ran in the background (`run_in_background` null).
- Session 1c895379-7a14-475b-a056-eb6fcccbd13f (2026-11-24T19:07Z to 2026-11-26T15:55Z): 10 pointer prompts, 0 held-form, no `--wait`.
- Session b8e6e966-fad7-4cd6-b4de-bd71546ce339 (2026-11-23T22:13Z to 22:28Z): 2 pointers. Session 3d2bc2ae-a35e-443b-b41d-b9c2aa68587d: 1 pointer.
- Session 2ef80283-3250-4fd0-bfd4-c32d9d7c1193 (2026-11-27T01:22Z to 20:11Z): the only transcript with an armed wait, one command `check --wait --types status,dispatch,worker_done,merge_ready,escalation,handoff,decision_gate,question,heartbeat --timeout-ms 300000` (the contract's nine-type form); 0 pointer prompts, but it ran only 1 orchestration command, so this is a weak sample.
- Not counted: the share of heartbeats among the messages behind each pointer (the coordinator's own commands filter heartbeat bodies out of what they print, `select(.type!="heartbeat")`, which is circumstantial only).

## Behaviour definitions

Rows 1-6 are in `behaviour-definitions.md`. Verbatim lines (IronOrca checkout, commit dc57b3d6e8, 2026-10-27):

- `orchestration/mailbox-notification-coordinator.ts:56-70` (row 3): `const consumers = waiters ? [...waiters].filter((waiter) => !arrivedTypes || !waiter.typeFilter || arrivedTypes.some((type) => waiter.typeFilter?.includes(type))) : []` then `if (consumers.length === 0) { const reservedTypes = new Set(waiters ? [...waiters].flatMap((waiter) => waiter.typeFilter ?? []) : []); queueMicrotask(() => this.deps.deliverForHandle(mailboxHandle, reservedTypes)); return }`; lines 72-74 resolve the covering waiters instead.
- `orchestration/mailbox-pointer-eligibility.ts:46-51` (row 1): `const excludedTypes = new Set(input.reservedTypes); for (const waiter of input.waiters ?? []) { for (const type of waiter.typeFilter ?? []) { excludedTypes.add(type) } }`.
- `orchestration/formatter.ts:121-124` (row 4): held form "You have ${count} new orchestration ${noun} after delivery ${heldDeliveryId}, which you have not acknowledged." and plain form "You have ${count} orchestration ${noun}. Run `${cliCommand} orchestration check${runFlag}`.".
- `orchestration/lifecycle-reconciliation.ts:144-149,161` (row 5): inactive dispatch => `db.markAsReadAndDelivered([msg.id])`, `suppressed`; live heartbeat => `db.recordHeartbeat(dispatchId, msg.created_at)`.
