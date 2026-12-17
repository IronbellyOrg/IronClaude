# Analyze: WORKER-CONTRACT.md and the orchestration notification path (issue 468)

Depth: deep (limited). Method: Grep and Read only. Codegraph and the full `/sc:analyze` command file were not run; this is a lean pass by issue-worker-t1.

## Scope

- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md` (coordinator wait, sweep, liveness)
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude` (search for the notification text, a decision ledger, a question store)

## Findings

1. The text "You have N orchestration message" does not exist anywhere under `src/`. The producer is outside this repo (Orca). The issue's investigate-first note still holds. Severity: blocks choosing a code target.
2. The only cadence control in the repo is the coordinator rule at `WORKER-CONTRACT.md:106-111`: `orca orchestration check --wait --types <all types incl. heartbeat> --timeout-ms 300000`, then ack after one run-notes line per message ID. Heartbeat is in the wake list, so every worker heartbeat wakes the coordinator. A repo-level lever exists: drop `heartbeat` from the wake `--types` and rely on the 5-minute sweep (`:117`). Risk: `:203-204` records UNVERIFIED wake behaviour when `--types` is narrow, and that a `reply` stored as type `status` can be missed by a narrow list. So this lever needs a live check first.
3. Delivery is the whole FIFO batch shared by every wait on one Run inbox (`:110`), so the contract cannot filter heartbeats out of a delivery; it can only coalesce handling (one run-notes line per message, one ack per batch).
4. The decision ledger and "no DONE/NEXT noise" parts: no repo implementation. The only relevant rule is a user-side memory entry. The 2026-11-24 comment cites a dashboard question store and retention tests; no symbol with "question store" was found under `src/superclaude` (Not known yet where it lives).
5. No tests cover the wait, batching or ack replay (no test file was searched in depth; Not known yet). The done-when requires regression coverage.

## Subsystems touched

Worker contract (docs and coordinator behaviour), Orca CLI (external, producer), dashboard question store (unlocated), user-side chat output rules. More than one subsystem, hence complex.

## Gaps

- Baseline notification frequency and measurement window: not recorded anywhere.
- Orca source is not available in this checkout.
