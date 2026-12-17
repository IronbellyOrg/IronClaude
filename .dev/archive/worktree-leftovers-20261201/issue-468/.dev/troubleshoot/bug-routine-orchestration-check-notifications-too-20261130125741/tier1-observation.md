# Tier 1 observation (issue 468, run 2)

No live repro available: run-site unobservable (artifact-file access only). Captured evidence below is read-only `jq` counts over saved coordinator transcripts (parent-collected, from the caller context file `.dev/troubleshoot/bug-routine-orchestration-check-notifications-too-20261130030625/m1-m2-addendum.md` and the run-1 observation file); no message content was copied. Pointer = a user turn whose text starts "You have N (new) orchestration message(s)". Armed wait = a Bash tool call whose command contains `orchestration check` and `--wait`.

## Captured observations (run/arm/command provenance)

| Run (session) | Window (UTC) | Arm | Armed all-nine waits | Pointer prompts | Source |
|---|---|---|---|---|---|
| IronClaude coordinator 13857fc3-5361-469e-ac84-7b1752b69f87 | 2026-11-23T21:40Z to 2026-11-26T15:52Z | no armed wait (polling with `--peek` and `--ack` only) | 0 | 139 (77 are the "new ... after delivery <id>, which you have not acknowledged" form); busiest hours: 2026-11-23T23 = 44, 2026-11-24T21 = 30, 2026-11-24T22 = 29, 2026-11-24T20 = 22 | jq count, /home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/ |
| IronOrca coordinator c70ac6da-32a5-44c8-bf08-dba112641dcb | 2026-11-27T01:24Z to 22:40Z | armed all-nine wait `--types status,dispatch,worker_done,merge_ready,escalation,handoff,decision_gate,question,heartbeat --timeout-ms 300000`, all with `run_in_background` true | 249 | 0 | jq count, /home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronOrca-Coordinator/ |
| IronOrca coordinator 2ad1c684-a66f-4d04-976c-58b8bc122044 | 2026-11-26T16:06Z to 2026-11-27T01:21Z | same wait shape | 110 | 0 | same |
| IronClaude coordinator 2ef80283-3250-4fd0-bfd4-c32d9d7c1193 | 2026-11-27 | same wait shape | 1 | 0 | same |

Not captured: whether heartbeats arrived during those waits (background-wait output is stored outside the transcript); the heartbeat-only share of the batches behind each prompt (prompts carry no types and the coordinator's `--peek` commands filter heartbeat bodies); worker counts per session. An earlier nested-loop scan printed an identical 55 for every file and was discarded; the numbers above come from a single `jq` call and per-file checks.

## Captured observation: message types in Orca's own store (added at Wave 1.6 of run 2, parent-collected, artifact-file)

Source: a private scratch COPY of `/home/coder/.config/orca/orchestration.db` (plus its `-wal` and `-shm`), copied 2026-11-30T13:00Z; the original was only read. Query tool: `uv run python -I` with `sqlite3` opened `mode=ro` on the copy; the script and the copy were kept in separate folders under a private `/tmp` folder (removed after use). Counts only; no `body`, `subject` or `payload` was read or recorded. Table `messages` (columns include `type`, `run_id`, `to_handle`, `created_at`); date range 2026-10-29T15:55:59 to 2026-11-26T18:30:35 (older or later rows may be pruned: retention unchecked); 7,498 rows.

| Slice | heartbeat | question | worker_done | status | escalation | decision_gate | total | heartbeat share |
|---|---|---|---|---|---|---|---|---|
| all rows | 4664 | 1397 | 698 | 691 | 47 | 1 | 7498 | 62% |
| rows with `to_handle LIKE 'run:%'` (coordinator run mailboxes) | 3348 | 1395 | 671 | 288 | 45 | 1 | 5748 | 58% |
| by day 2026-11-23 | 39 | | | | | | 70 | 56% |
| by day 2026-11-24 | 254 | | | | | | 437 | 58% |
| by day 2026-11-25 | 4 | | | | | | 8 | 50% |

Per run (top by size): run_93bfa00cae heartbeat 2458 of 3075 (80%); run_58af03dbfa 580 of 781 (74%); run_3c50632039 290 of 485 (60%); run_f0e2c5772f 284 of 440 (65%); run_0410650d5b 179 of 228 (79%); run_26ae542643 183 of 225 (81%); run_05d7fa3f59 0 of 1094 (0%, 1,094 non-heartbeat rows concentrated on 2026-11-17, likely a test or burst run); run_6b8dde6094 59 of 176 (34%). `deliveries` table: acknowledged 3057, outstanding 32, fenced 2.

What this does and does not show: heartbeats are the single largest message type by a wide margin, so a rule that keeps heartbeat out of the printed prompt and the DONE / NEXT output affects the majority of messages. It does NOT give the heartbeat-only share of *prompts* or *batches* (a prompt covers every unread message at that moment, and `delivered_at` can be reset, so batch composition is not reconstructible from this table). Orca's tables do not record the pointer injections themselves (branch A), so the 139 prompts in the transcript session cannot be matched to rows exactly. For the days of that coordinator session (2026-11-23 to 2026-11-25) the database holds 297 heartbeat and 218 other messages (58% heartbeat).

## Captured observation: delivery-lane facts of the runs (added at Wave 3 of run 2, parent-collected, artifact-file)

Source and method as in the section above (a fresh private COPY of `/home/coder/.config/orca/orchestration.db` made 2026-11-30T13:07Z, `uv run python -I`, `sqlite3` opened `mode=ro`, counts and ids only, copy removed afterwards). Table `runs` (65 rows; created 2026-10-24T14:55:52 to 2026-11-26T18:38:33). Lane rule read from source: a run's mail goes to the structured-session lane only when `coordinator_handle` is null AND `coordinator_orca_session_id` is present (structured-session-mail-target.ts:24-37, terminal-pane-mail-routing.ts:232-234,258-265); otherwise the terminal-pointer lane.

| Group | runs | created range |
|---|---|---|
| `coordinator_handle` null, session id absent (terminal lane by the rule) | 30 | 2026-10-24 to 2026-11-23T22:20 |
| `coordinator_handle` present, session id absent (terminal lane) | 35 | 2026-10-29 to 2026-11-26T18:38 |
| `coordinator_handle` null AND session id present (structured lane) | 0 | none |

Reference run `run_c6c0e8864967` (the run of the 139-prompt session 13857fc3): `coordinator_handle` present, session id absent, created 2026-11-23T22:31:35, 2 heartbeat and 1 worker_done messages stored. This is the "reads false" reference value the root-cause card pre-registered.

What this shows: no run in the store has the structured-lane facts, so the structured-lane confound cannot explain a difference between sessions for any run recorded up to 2026-11-26T18:38. What it does not show: which run belongs to which IronOrca session (no session-to-run mapping in the transcripts or the store was found), and anything after 2026-11-26T18:38, which covers most of the c70ac6da window (2026-11-27). The store holds only 2 heartbeats for the reference run although the session saw 139 prompts, so per-run message counts in the store do not reproduce the transcript's prompt count. The reason is not established: the session may have addressed several runs (the pointer text names a `--run` id), or one unread message may have been pointed at repeatedly while an unacked batch replayed (77 of the 139 prompts are the held "not acknowledged" form); neither was checked.

## Behaviour definitions

Rows 1-6 are in `behaviour-definitions.md` (same Orca commit dc57b3d6e8; the checkout was unchanged at the start of this run, `git log -1` = dc57b3d6e8 2026-10-27 and `git status --short` empty). Verbatim lines (read in run 1 and re-confirmed as unchanged by the commit id):

- `orchestration/mailbox-notification-coordinator.ts:56-70` (row 3): `const consumers = waiters ? [...waiters].filter((waiter) => !arrivedTypes || !waiter.typeFilter || arrivedTypes.some((type) => waiter.typeFilter?.includes(type))) : []` then `if (consumers.length === 0) { const reservedTypes = new Set(waiters ? [...waiters].flatMap((waiter) => waiter.typeFilter ?? []) : []); queueMicrotask(() => this.deps.deliverForHandle(mailboxHandle, reservedTypes)); return }`; lines 72-74 resolve the covering waiters instead.
- `orchestration/mailbox-pointer-eligibility.ts:46-51` (row 1): `const excludedTypes = new Set(input.reservedTypes); for (const waiter of input.waiters ?? []) { for (const type of waiter.typeFilter ?? []) { excludedTypes.add(type) } }`.
- `orchestration/formatter.ts:121-124` (row 4): held form "You have ${count} new orchestration ${noun} after delivery ${heldDeliveryId}, which you have not acknowledged." and plain form "You have ${count} orchestration ${noun}. Run `${cliCommand} orchestration check${runFlag}`.".
- `orchestration/lifecycle-reconciliation.ts:144-149,161` (row 5): inactive dispatch => `db.markAsReadAndDelivered([msg.id])`, `suppressed`; live heartbeat => `db.recordHeartbeat(dispatchId, msg.created_at)`.
