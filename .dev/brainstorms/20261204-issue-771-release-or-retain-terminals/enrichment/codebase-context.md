# Codebase context: terminal settlement after closeout (issue 771 remainder)

Quality tier: `primary` (Augment code search via `mcp__litellm__augment_code-augment_code_search`, branch `integration`, plus local Grep/Read to confirm). Checked 2026-12-04 in worktree `issue-771-2`.

## What already exists (confirmed by Read or grep in this worktree)

| Fact | Where |
|---|---|
| Post-merge finish duty: Saved number and notice, Merge check, Not-done result, Other closeout results, Cleanup. Ends at worktree cleanup; says nothing about terminals. | `src/superclaude/core/WORKER-CONTRACT.md` lines 446-451 |
| Duty intro: "never removes anything without the person's own yes in chat: every step below that writes to GitHub or removes something waits for that yes". | same file, line 446 |
| Closure clause: coordinator may close another session's terminal only with 4 conditions (handle recorded in handoff, not the coordinator's own, handoff `handed-off`, idle empty prompt on two reads 5 min apart), only via `orca terminal close --terminal <handle> --tab --json`. Written for the claim session. | line 439 |
| Run rule: one Run; other Runs read-only (`worker-list --run`, `task-list --run`); Run id always from Orca. | line 440 |
| Closeout identity: the Dispatch id in `handoff.execution` and the adoption row is what `/sc:closeout --dispatch` receives. | line 441 |
| Baseline sentence: "After `worker_done`, the coordinator opens the contract, then releases or reuses the worker." No procedure behind it. | line 116 |
| Standing orders O4 (small low-risk steps decided by coordinator; destructive/outward actions not ordered go to owner) and O5 (merge/closeout of owner's own PRs). Line 318: no order changes S14 (only the person's own answer settles a terminal ask). | lines 312-313, 318 |
| Closeout never releases, stops, abandons or messages a worker. | `src/superclaude/commands/closeout.md`; `docs/designs/sc-closeout.md` D15 |
| Coordinator-protocol closeout ref is scaffolding for a later wave of issue 716. | `src/superclaude/skills/sc-coordinator-protocol/refs/closeout.md` |

## Existing Orca terminal accounting vocabulary (reuse, do not invent)

The read-only `orca orchestration worker-list` rows already carry the data the duty needs:

- `terminalState`: `active`, `reclaimable`, `retained`, `released` (OBSERVED 2026-12-03 over 769 rows: completed/succeeded released 451, reclaimable 73, retained 131; failed/failed released 62, reclaimable 3, retained 18). Source: `tests/hooks/fixtures/worker_stop/README.md`.
- Top-level `counts`: `{active, reclaimable, retained, released}` (`src/superclaude/cli/observe/view.py:140`, `SOURCE_COUNT_KEYS`).
- Per row: `runId`, `dispatchId`, `taskId`, `agentTerminalHandle`, `workerState`, `dispatchStatus`, `projection.nextAction.kind`, and a `resource` object with `retainedReason`, `releaseState`, `releaseRequestedAt`, `releaseCompletedAt`, `releaseError`, `ownershipState`, `ownerDispatchId`, `worktreeId`.
- The sweep classifier already treats `terminal_state == "reclaimable"` with `next_action == "release"` as the releasable pair, and `retained` as "no" (`src/superclaude/cli/sweep/classify.py:572-588`, `safe_to_close`).

Consequence: "a finished worker still holding a reclaimable terminal" has an existing, Orca-side definition (`terminalState: reclaimable`, `nextAction: release`, scoped by `runId`). A `retainedReason` field already exists on Orca's side for retained rows. No new watcher or state machine is needed to identify rows.

## Not found / not verified

- No `worker-release` or `worker-retain` rule in the contract, coordinator protocol, or tests (the only `worker-release` text found is the removed `release.py` launch-guard release, a different thing: `src/superclaude/cli/issue_pipeline/release.py`, which creates a guard `.ok` file). Do not confuse the two.
- The installed Orca verbs and options for releasing or retaining a worker terminal: NOT VERIFIED. A read of `orca orchestration --help` was blocked by this session's launch-level guard (it blocks all `orca` commands), so no syntax is quoted here. The design must name the operation by role and leave exact options to a verified read at implementation time.
- Whether a retained terminal's reason is written by the coordinator into Orca or only into the run note: not known.
- Live behaviour of a release on a Dispatch whose Task is completed: not known.

## Test pattern to copy

`tests/skills/test_worker_contract.py` holds phrase-presence checks, section-bounded scans (for example `_check_wc9_lock_wording`, `_check_cap_sentence_in_wc16`) and negative-mutation tests that delete a sentence and expect the check to fail. New release/retain checks follow that pattern.
