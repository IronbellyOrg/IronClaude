# Disposition of the Round 2.5 invariant probe (orchestrator, 2026-11-30)

Standard depth has no Round 3, so the orchestrator disposes each UNADDRESSED item, using evidence from this session where it exists. Each row is one of: RESOLVED (the merge adds a rule), EVIDENCE (a fact observed in a worker shell), GATED (enforce stays blocked until a named live check passes), ACCEPTED (a stated limit of the design that the owner can overrule).

## New evidence gathered after the probe (read-only Orca calls, run from this worker's shell, 2026-11-30)

- `orca orchestration dispatch-show --task <task_id> --from <own handle> --json` works from a worker: `status: "dispatched"`, `assignee_handle` = own handle, `consumer_generation: 1`, `completed_at: null`, `capability_revoked_at: null` while the worker was live and working. About 200 ms, 1.5 KB.
- `orca orchestration worker-list --limit N --json` (no `--run`, no `--from`) also works from a worker and returns one row per dispatch with `agentTerminalHandle`, `dispatchId`, `taskId`, `dispatchStatus`, `workerState`, `terminalState`. It IS a handle-to-dispatch lookup. Cost: about 230 ms and 55 KB at `--limit 20`, 276 KB at `--limit 100`, 762 rows in total, newest first. This worker's own row showed `terminalState: retained` (the person had typed into the terminal), so a `--terminal-state active` filter would have missed it.
- Not observed: any of these calls from inside a hook subprocess (PATH, environment, time budget).
- `~/.claude/WORKER-CONTRACT.md` does not contain the "re-engage with a fresh preamble" text; it is in the Orca dispatch preamble a worker receives.

## HIGH items

| ID | Disposition | Rule added to the merge |
|---|---|---|
| INV-006 | RESOLVED | `CLAUDE_CODE_SESSION_ID` equality is dropped as a gate; payload `session_id` is only a log field. Identity rests on handle plus the Orca row. The env value is logged as a diagnostic. |
| INV-007 | EVIDENCE + GATED | Live status is `dispatched` and generation is 1 (observed above). A handle-to-dispatch lookup exists (`worker-list`). The hook-shell call is not observed: enforce is gated on P2 logging `orca_exit=0` from the hook. |
| INV-012 | RESOLVED | Scan windows are split: the latest user-message preamble is searched in a 256 KiB tail window, then a 64 KiB head window; the delivery evidence uses the tail only. If no preamble is found, fall back to `worker-list` pages (at most 3, newest first) matched on handle. Stdout cap is raised to 256 KiB for `worker-list`, 64 KiB for `dispatch-show`. All failures allow. |
| INV-018 | ACCEPTED | A Stop hook cannot see turns that never reach Stop: crash, kill, Ctrl-C, API error (`StopFailure`), context exhaustion, `/exit`. Those stay with the coordinator sweep (S3, S6, S8, S9). The spec states this as a non-goal. Owner question: whether a companion `StopFailure` hook is wanted. |
| INV-019 | ACCEPTED | After the cap the hook stops and sends nothing. The reason text steers the worker to the two coordinator-visible actions (`worker_done`, `ask`). Cap-reached counts are logged for owner review. Owner question: whether a cap-reached signal to the coordinator is wanted (it needs a sender, which this design forbids). |
| INV-020 | GATED | `Enforce` is blocked until P2 shows, in the log, one positive control (a seeded dispatched worker that stops early is a would-block) and four negative controls (person session, coordinator session, settled worker, pending ask). The `agent_id` check is kept only as a defensive filter: Stop does not carry it. |

## MEDIUM items (all dispositions go into the merged spec)

| ID | Disposition | Rule |
|---|---|---|
| INV-001 | RESOLVED | Mode file `off` always wins over the env var; otherwise env, then file, then `log`; one account-wide file `~/.claude/state/worker-stop/mode`. |
| INV-002 | RESOLVED | Log mode never reserves a slot; one would-block row per event key; the promotion metric counts distinct event keys. |
| INV-003 | RESOLVED | State is keyed by dispatch ID (`state/worker-stop/dispatch/<dispatch_id>/`); session id is logged only; event key = hash of dispatch ID plus last transcript entry id or offset; directories older than 14 days are removed by the hook on each run (bounded to 20 removals). |
| INV-004 | RESOLVED | The lock records a timestamp; a lock older than 10 s (twice the 5 s hook budget) is removed once by atomic rename; any other contention allows. |
| INV-005 | RESOLVED | The first verified `consumer_generation` is stored; a different value later means re-claimed or fenced: allow and log. No external comparison is needed. |
| INV-009 | RESOLVED + GATED | The block reason says "if you already sent worker_done, reply with one line and stop; never send it twice". P2 captures Stop-time transcript completeness. |
| INV-010 | RESOLVED | Causes in one Stop event are combined into one reason and one block; the cap counts blocks, not causes. |
| INV-013 | GATED | The user-message filter uses entry type and role and excludes tool results and compaction summaries; field names are UNVERIFIED, so P1 captures fixtures first. |
| INV-015 | GATED | P2 matrix includes the user-level Orca Stop hook running in parallel and one coordinator idle sweep during a block. |
| INV-016 | ACCEPTED | The S6 interrupt is searched in the last 16 transcript entries; a miss costs one block, then `stop_hook_active` allows. |
| INV-017 | ACCEPTED | A coordinator-ordered stop that is not `consumer_fenced` has no machine-readable signal; the cap bounds the cost to 2 blocks. Owner question. |

## Net effect on convergence

Unresolved HIGH after disposition: none are open as an unknown. Three are ACCEPTED or GATED limits (INV-018, INV-019, INV-020), and INV-007 keeps a hook-shell gate. They are reported in `unaddressed_invariants` and the run is `partial`, not `success`.
