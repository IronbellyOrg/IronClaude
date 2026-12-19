# Issue 766: Run id research (read-only, 2026-11-30)

Scope: three open facts from `/home/coder/workspaces/worktrees/IronClaude/issue-766/.dev/brainstorms/20261130-contract-survives-worktree-removal/merged-requirements.md` (its "Open points" list the first one; Q2 and Q3 come from the owner). Everything below was read with read-only commands from the Coordinator worktree. Bound Run at the time: `run_194a4f5c4a71`. Raw data was in `/tmp/rr/` (temporary).

## Q1 Run id at admit

Answer: YES. Every message the coordinator receives, including `worker_done`, carries the Run id, and so does every `worker-list` row and `worker-show` result. The Run id is known at the moment of admit without extra calls.

Evidence:
- `orca orchestration check --peek --json` (bound Run) returns `result.runId = "run_194a4f5c4a71"` for the batch, and each message row has `run_id`, `to_handle` (`run:<run_id>`), `from_handle`, `type`, `payload` (a JSON string), `sequence`.
- Real settled `worker_done` rows, taken from `orca orchestration inbox --limit 100 --json` (33 `worker_done` rows in the last 100 messages): top-level `run_id` is set on every one (4 Runs seen: run_3c5063203944 x27, run_915328e33d9a x4, run_20a750dbf442 x1, run_34f08f297142 x1). Example row: `run_id: run_34f08f297142`, `type: worker_done`, `payload: {"taskId":"task_e4785384311c","dispatchId":"ctx_78d06120c924","outcome":"succeeded","reportPath":".dev/issues/545/worker-plan/return-contract.yaml"}`. Payload key sets seen: `dispatchId,filesModified,outcome,reportPath,taskId` (24), `dispatchId,outcome,reportPath,taskId` (5), `dispatchId,outcome,taskId` (2), `dispatchId,filesModified,outcome,taskId` (2). So `reportPath` is optional (29 of 33) and relative; `dispatchId`, `taskId`, `outcome` are always there.
- `check --peek` on the bound Run held only heartbeat, question and status rows (no `worker_done` pending), with the same shape (`run_id` + payload `taskId`/`dispatchId`). A live bound-Run `worker_done` was therefore not seen; the 33 rows above are from other, older Runs.
- `orca orchestration worker-list --json` rows: `runId`, `taskId`, `dispatchId`, `resource.worktreeId`, `projection.runId`. `worker-show --dispatch ctx_83c11d25d335 --json` also holds `runId` (in `dispatch` and `projection`).
- Orca skill ref `messaging-and-gates.md`: a check "returns the bound Run's oldest FIFO Delivery"; the Run is the mailbox (`run:<id>`).

Caveat: the Run id on the message is Orca's. A Run id inside a contract file must not be trusted (the plan already says "ids from Orca, never from the file").

## Q2 One worktree across Runs

Answer: YES, it happens now. 12 real worktrees had workers of more than one Run, one of them 13 Runs.

Method: `orca orchestration run-list --json --limit 100` (66 Runs; `--limit` above 100 is rejected with "Too big: expected number to be <=100"; `nextCursor` was null, so that is all). Then `worker-list --run <id> --json --limit 100` for each of the 66 Runs, following `page.nextCursor` while `page.hasMore`. Unscoped `worker-list` from a bound terminal returns only the bound Run (`scope.source = "bound"`, 6 rows), so the per-Run loop was needed. Result: 759 rows, 759 distinct dispatch ids, 55 Runs with at least one worker, 162 distinct `resource.worktreeId` values plus 10 rows with none.

Distinct Runs per worktree: 149 worktrees with 1 Run, 9 with 2, 2 with 3, 1 with 4 (the no-worktree-id group), 1 with 13.

Worktrees spanning more than one Run (path, Runs, dispatches):
- `/home/coder/workspaces/worktrees/Coder/IB-CPlus-01`: 13 Runs, 38 dispatches
- `/home/coder/workspaces/worktrees/Coder/auggie-mcp-regNotConnected`: 3 Runs, 8
- `/home/coder/workspaces/worktrees/IronClaude/OrcaCLICommandRefactor-Specs`: 3 Runs, 18
- `/home/coder/workspaces/worktrees/IronClaude/issue-409-mvp`: 2 Runs, 9
- `/home/coder/workspaces/worktrees/IronClaude/issue-504`: 2 Runs, 6
- `/home/coder/workspaces/worktrees/IronClaude/issue-463`: 2 Runs, 53
- `/home/coder/workspaces/worktrees/IronClaude/codegraph-release-monitor`: 2 Runs, 4
- `/home/coder/workspaces/worktrees/IronClaude/issue-597`: 2 Runs, 3
- `/home/coder/workspaces/worktrees/IronClaude/issue-330-ponytail-plugin`: 2 Runs, 3
- `/home/coder/workspaces/worktrees/IronClaude/mcp-audit`: 2 Runs, 2
- `/home/coder/workspaces/worktrees/IronClaude/exp346-v-stoprule`: 2 Runs, 2
- `/home/coder/workspaces/worktrees/IronClaude/feat-codememory-codegraph-init`: 2 Runs, 18
- rows with no `resource.worktreeId` (folder or unsupervised): 4 Runs, 10 dispatches

The three worktrees the Coordinator took over today (issue-468, issue-766, issue-891) each show 1 dispatch in 1 Run (`run_194a4f5c4a71`); earlier Runs' workers for issue 766 do not show in worker-list.

Reading: IB-CPlus-01 (Coder repo) looks like a reused long-lived worktree. A per-Run folder keyed on the Run that dispatched the worker stays correct per dispatch, but a lookup by worktree would find contracts under several Runs. Not measured: whether those Runs overlapped in time.

## Q3 One coordinator across Runs

Answer: A coordinator terminal is bound to ONE Run at a time. It can rebind with `run-use --id <run_id>` (or `run-create`), but the consuming `check` is fenced to the bound Run. Read-only views of other Runs are `inbox`, `worker-list --run`, `task-list --run`, `run-list`, `run-show`.

Evidence:
- `orca orchestration check --run run_6b8dde609470 --all --json` from the bound terminal fails: `error.code = "consumer_fenced"`, "This caller is bound to Run run_194a4f5c4a71, not Run run_6b8dde609470. Nothing changed." So `--run` on `check` is not an all-Runs reader.
- `check` help: default "return the bound Run's oldest unacknowledged FIFO batch"; `--peek` and `--all` are read-only; `--all` and a Run `--peek` show at most 100 rows.
- `orca orchestration inbox --limit 100 --json` returns messages across recipients and Runs (rows carry `run_id`); it ran without a fence and is read-only. Whether it pages beyond 100 rows: UNVERIFIED (only `--limit`).
- `worker-list` help: without `--run` it is "scoped to the Run bound to the calling terminal, and to every Run when there is no binding"; with `--run <id>` it worked for all 66 Runs (no fence).
- `run-list` lists all Runs with `coordinator_handle` and `consumer_generation`. Replaced coordinators show generation 2 to 5 and sometimes `coordinator_handle: null` (run_71871571be85: generation 5, handle null).
- `run-use --help`: "Resume coordinating a Run"; a worker cannot bind its own or an ancestor Run. Orca skill: "After a restart, resume your own Run with `run-use --id <run_id>`."
- Issue 755 (open) documents the same loss: after `run-create` the coordinator could no longer read the earlier Run's inbox and fell back to reading `return-contract.yaml` from disk.
- Repo: `/home/coder/.claude/WORKER-CONTRACT.md` has no match for `run-use`, `run-list`, "Run id" or "bound Run"; it says "one wait per Run inbox" (line ~207 also says UNVERIFIED whether two consumers on one mailbox both get a batch). It gives no rule on how many Runs a coordinator holds or how it learns the Run id.
- Sweep: `src/superclaude/cli/sweep/commands.py:224-290` takes `--run` (repeatable), else `probes.bind_run` (`run-current`, `probes.py` around line 397), else the Run ids from the Run ledger. It reads each Run with `worker-list --run`, `task-list --run` and `worker-show` (`probes.py` 1120-1230). So the sweep already spans several Runs without binding; only the consuming `check` is single-Run.
- Run ledger `~/.local/state/superclaude/run-ledger.json` (keys `counts, generated_at, orca, runs, version`): 12 Run entries (id, created_at, objective, reasons, `live_worktree_ids`, `unfinished_task_count`). The hook `src/superclaude/hooks/scripts/run-ledger-record.sh:66` writes "worker-start: no Run id found in the result; the next ledger rebuild will pick the Run up"; `~/.local/state/superclaude/run-ledger-hook.log` shows this 4 times today (18:54, 18:56, 19:05, 19:14). So a `worker-start` result sometimes carries no Run id where the hook looks.

## Planning risks

1. Single binding. Only the bound Run's `worker_done` reaches the coordinator through `check`. After a restart the coordinator must `run-use` the right Run first; if it binds another, the first Run's `worker_done` is invisible (`consumer_fenced`) and a keep-at-admit step never runs for it.
2. Other Runs' workers finishing while the coordinator is bound elsewhere: the contract is not kept at admit. A fallback is needed (keep at sweep time from `worker-list --run` rows, or read `inbox`), or the plan says "keep only for the bound Run".
3. A worktree reused across Runs (12 found, one with 13 Runs): lookup by worktree or by Run alone is not enough. Lookups must use the dispatch id from Orca.
4. Dispatch ids are unique across all data seen (759 rows, 759 ids), so dispatch id alone names one attempt; the Run id adds grouping, not uniqueness.
5. `reportPath` is in only 29 of 33 `worker_done` rows and is relative to the worker's worktree; do not depend on it, take the source path from the brief.
6. Replaced coordinators leave Runs nobody is bound to (`coordinator_handle: null`), so cleanup by Run folder is hard to decide.
7. `inbox` is capped at 100 rows and is not a Run-scoped consumer; it cannot ack and must not be a delivery mechanism.

## Related open issues

(from `gh issue list --repo IronbellyOrg/IronClaude --state open --search ...`; bodies read for 755, 786, 757, 770, 788)
- 755 "Coordinator created multiple Orca Runs by default; find why, set a Run rule, compare one Run per project vs many": direct. Records the `consumer_fenced` loss of an earlier Run's inbox after `run-create`; asks for a Run rule.
- 786 "Coordinator C5: Orca Run lifecycle: create once, rebind after a restart": direct. Create-once and `run-use` after a restart; the restart risk lives here.
- 757 "Run the coordinator sweep outside the session and wake it only on change": related. The sweep would run outside the session with no binding and read Runs by id.
- 770 "The watcher hands each claim to the coordinator, and results come back to it": related. Results must reach the coordinator across Runs the watcher creates.
- 788 "Coordinator C7: Worker start: Task, worker-start, issue link, Dispatch id, worktree check, unknown-outcome handling": related. Where the Run id and Dispatch id are first recorded.
- 800 "Coordinator C19: Settle each worker at the end: release or retain its terminal": related. Same admit moment where a copy would be kept.
- 784 "Coordinator C3: Return contract printed last": related to the contract copy.
- 716 (umbrella of 786, 788, 800, 784), 531 "Shadow Run Module", 339 "Orchestrator - To Run and manage ALL sessions within a worktree": weak links (titles only; 339 is about many sessions in one worktree).
- 918 (watcher claim contract source, seen on issue 534): same family, different question (title only).

## Recommendation

Key the kept copy by dispatch id and store the Run id in the receipt.
- Layout: `.dev/run-contracts/<dispatch id>/` with `return-contract.yaml` and `receipt.yaml` (`run_id` from Orca's message or `worker-list` row, `task_id`, `source_path`, `sha256`). Dispatch ids are unique across all 66 Runs seen, the `worker_done` payload carries `dispatchId`, a reused worktree (12 cases) cannot make two attempts collide, and a coordinator bound to a different Run later still finds the copy by the id the sweep row already has.
- If the owner wants Run grouping, keep `<run id>/<dispatch id>/` but have the reader find by dispatch id and accept a copy only when the receipt's `run_id` equals Orca's row for that dispatch. The plan's "wrong run id" refusal still holds.
- Keep at admit only for the bound Run; for other Runs the sweep keeps the copy only if the original is still present when it reads the settled row, otherwise it says "worktree removed: contract gone" (as the current plan does).

What to measure if still unknown:
1. Capture one real `worker_done` for the bound Run at admit (`check --json`, not `--peek`): `run_id`, payload keys, and `dispatch_ended` from `worker-show` (the requirements' open point 2).
2. For the 12 multi-Run worktrees, compare `run-list` `created_at` windows to see whether the Runs overlapped.
3. In a throwaway terminal, `run-use --id <other Run>` (an Orca write; needs owner go) and confirm the first Run is fenced and `consumer_generation` rises.
4. Find which field `run-ledger-record.sh` reads in a `worker-start` result and why 4 results had no Run id today.

## Unverified

- Whether `run-use` on a second Run releases the first at once (issue 755 and the `consumer_fenced` result suggest so; not run, it is an Orca write).
- Whether `inbox` pages beyond 100 rows, and whether its `read` flag is per Run.
- Whether the multi-Run worktrees were used by several Runs at the same time.
- Whether a `worker_done` for a Run the coordinator is not bound to is delivered anywhere other than that Run's `run:<id>` mailbox (observed: stored there; `check` cannot read it unless bound).
- The exact `worker-start` result field the ledger hook reads for the Run id.
- A live `worker_done` for the bound Run was not observed; Q1's `worker_done` evidence comes from other Runs' older messages.
