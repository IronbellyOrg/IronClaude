# Issue 770 full-chain live run: evidence (raw lines, with the time each was read)

Test issue: IronbellyOrg/IronClaude#1230 (disposable). Project item PVTI_lADODPJUp84Bo16jzhPkciU on Project 2 (PVT_kwDODPJUp84Bo16j). Pipeline unset. Written by me on the coordinator's go: issue create (16:25Z), Project add and Status Research (16:44:13Z). Approved set by the owner (event 1796748106, 2026-12-08T16:41:46Z).

## Preflight (read 2026-12-08 about 16:25Z)
- `superclaude issue-watch check-config --config ~/.config/superclaude/issue-watch.d/IronClaude.json`: `configuration is valid`
- `superclaude issue-watch status --json --config ...`: `healthy: true`, `last_completed_cycle_age_seconds: 32`, counts claimed 34, unknown 1 (issue 534).
- Cron (`crontab -l`): `* * * * * ... superclaude issue-watch run-all ...` (the log shows a cycle about every 2 minutes).

## Row: Cron tick / Claim (read 16:45Z)
Before the Project fix, cycle at 16:43:08Z: `{"issue": 1230, "reason": "project_mismatch", "approval_event_id": 1796748106, ...}` (audit.jsonl line 14995). Cause: 1230 was on no Project (`predicates.py:447` `project_check`). Earlier cycles 16:25:08Z to 16:41:09Z: `not_approved`.

After the Project add, cycle f988c43459fe4e3282943dbb37463ee6, 2026-12-08T16:45:09Z:
`{"issue": 1230, "kind": "decision", "reason": "launch_unknown", "state": "unknown", "approval_event_id": 1796748106, ...}` and
`{"kind": "cycle", "reason": "launch_unknown", "exit": 7, "discovery_count": 12, "gh_calls": 11, ...}`.

`dispatch.json` entry for 1230 (read 16:45Z): `state: unknown`, `last_reason: launch_unknown`, `launches: 1`, `operation_id: null`, `launch_cwd: .../IronClaude/Coordinator`. It carries no `launch_prompt`.

Orca terminal list (read 16:45Z): terminal `term_5ba0de22-82e6-4be6-a477-89b03110cc34`, title `Coordinator-sc-issue-claim-1230-1208-164510-236b`. Screen read 16:45:59Z: the claim session is running ("Drizzling... 23s"). So a claim session DID start, but the watcher recorded the launch as unknown (no operation id read). Same shape as issue 534 (2026-11-27).

Verdict: Cron tick = observed (audit cycle lines). Claim = NOT met as `claimed`: the entry is `unknown`; the contract (WORKER-CONTRACT.md line 430) says an `unknown` entry is reported to the owner and never adopted by the coordinator.

## Rows not yet observed
Listing, Adoption, Run worker, Result, Complete: Not observed.

## Note: what the watcher saw versus what Orca shows (added 2026-12-08 16:47Z, on the coordinator's request)
- The watcher saw: a launch outcome of kind `unknown` with no operation id (`dispatch.json` 1230: `state: unknown`, `operation_id: null`, `launches: 1`). In `launch.py` that outcome comes from `_unknown`, which keeps an id only when it can read a valid one from the reply; the audit line does not store which of the details (`non_json`, `no_operation_id`, `operation_id_invalid`, `op_unknown`) applied.
- Orca shows: a claim terminal exists and works (`term_5ba0de22-82e6-4be6-a477-89b03110cc34`, title `Coordinator-sc-issue-claim-1230-1208-164510-236b`, started 16:45:10Z, working at 16:45:59Z). So the launch was real. The launch reply is what lacked a readable operation id; its raw text was not kept, so the reason is UNVERIFIED.
- Earlier example: issue 534, `dispatch.json` entry `state: unknown`, `last_reason: launch_unknown`, `operation_id: null`, `launches: 1`, `updated_at: 2026-11-27T03:26:15Z`, same launch directory (the Coordinator worktree). Its audit lines have rotated out of `audit.jsonl*`, and its terminal is gone, so only the `dispatch.json` entry is left as evidence. It is the same shape, not proof of the same cause.
- Contrast: on 2026-12-02 (Part B record, U2 PASS) a normal launch of disposable issue 1098 stored an id read at `result.operationId`. So the failure is not "this launch path never reads an id".
- Held on the coordinator's order: no change to `dispatch.json`, no reset, no relaunch, no adoption. The claim session on 1230 is left to finish.

## Finding: the unknown entry healed itself (added 2026-12-08 16:58Z, on the coordinator's request)
Sequence in the watcher audit (`audit.jsonl`) and `dispatch.json` for 1230, read 16:55Z:
- 16:45:09Z `launch_unknown`, state `unknown`, operation_id null (cycle f988c434...).
- 16:47:08Z `already_dispatched` (coordinator's read; the entry was still `unknown`).
- 16:49:08Z `{"reason":"claimed","state":"claimed"}` (cycle 15208612b8dd4ea38e95a18615bc76cc); `dispatch.json`: `state: claimed`, `last_reason: claimed`, `launches: 1`, `consumed_at 16:45:09Z`, `updated_at 16:49:08Z`, `launch_cwd` the Coordinator worktree, `operation_id` still null.
- 16:51:04Z, 16:53:08Z, 16:55:08Z `already_dispatched`.
So the watcher resolved unknown to claimed within 4 minutes (3m59s) with no human action and no second launch. Cause of the first `unknown` and what resolved it: UNVERIFIED (not traced in code yet). The claim session produced `issue-summary.md` and `next-steps.md` under `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/1230/` at 16:48Z; not edited. Claim row: met, with this finding. The coordinator did not run the reset.

## Row: Claim (met, 16:55Z)
`dispatch.json` 1230: `state: claimed`, `approval_event_id 1796748106`, `launches 1`. `launch_prompt` is not in the entry; the kept line in `launch-prompts.json` is `"/sc:issue --claim 1230 --pipeline none --stage research"`. (The table row asks for a `launch_prompt` word in the entry: it is in launch-prompts.json for this attempt, not in the entry.)

## Row: Listing (met, 16:57Z)
`pending-list --repo IronbellyOrg/IronClaude --approvals-dir /home/coder/.local/state/superclaude/issue-pipeline/IronClaude-approvals --worktrees-root /home/coder/workspaces/worktrees/IronClaude`, row in `unadopted`: `{"approval_event_id":1796748106,"claimed_at":"2026-12-08T16:49:08Z","issue":1230,"level_source":"kept-line","ready":true,"stage":"research"}`; counts then: unadopted 2, adopted 4, claimed 35, files 17 (none for 1230 yet). Earlier preflight (16:25Z) used the Coder approvals folder by mistake; this read uses the right one.

## Finding: steps-check refuses the claim's own next-steps.md
`superclaude issue-pipeline steps-check --next-steps <Coordinator>/.dev/issues/1230/next-steps.md --stage research --level none` printed `refused:next-steps-chain-mismatch` (16:57Z). Contract line 430 says report it and go on. Cause UNVERIFIED.

## Rows still Not observed
Adoption, Run worker, Result, Complete. The wake commands are in `.dev/issues/770/live-run/wake-commands-1230.md`.

## Row: Adoption (met, read 2026-12-08 16:58Z; run by the coordinator)
Coordinator's report: `adopt-create` 16:56:36Z result `created`; `adopt-mark` 16:58:08Z result `marked`, state `started`. The adoption row file `/home/coder/.local/state/superclaude/issue-pipeline/IronClaude-approvals/adoption-1230-research.json` is copied below (read by me, read-only). The `steps-check` refusal `next-steps-chain-mismatch` was noted and did not stop the start (contract line 430).

## Row: Run worker (met, read 2026-12-08 16:58:25Z)
Worktree script printed `created /home/coder/workspaces/worktrees/IronClaude/issue-1230` (branch ironbelly/issue-1230). `orca orchestration worker-list --json`, filtered to the Dispatch (my own read-only call): `dispatchId ctx_4270b0399aa6`, `taskId task_19e40ea0a3b0`, `runId run_194a4f5c4a71`, `workerState ready`, `dispatchStatus dispatched`, `stage.activity working`, `liveness live`, terminal `term_f59ca466-0ce6-4d85-b6e3-4753569a8f30` (active), workspace `.../IronClaude/issue-1230`, provider claude. The coordinator used the Run its own session is bound to (run_194a4f5c4a71); my shell has none.

Adoption row as read (16:58Z): `{"created_at":"2026-12-08T16:56:36Z","dispatch_id":"ctx_4270b0399aa6","issue":1230,"kind":"adoption","stage":"research","state":"started","updated_at":"2026-12-08T16:58:08Z"}`

## Rows still Not observed
Result, Complete (waiting for the worker's `result.md` and the coordinator's `complete`).

## Rows Result and Complete (read 2026-12-08 17:01Z, after the coordinator's report)
- Worker report: `worker_done` "research done: issue 1230 needs no work", `worker_status succeeded` (coordinator's report). Its files, copied by me at 17:01Z before the worktree is archived, are in `/home/coder/workspaces/worktrees/IronClaude/issue-770/.dev/issues/770/live-run/worker-worktree-1230/`: `worker-research/return-contract.yaml`, `worker-research/handoff/1-sc-research.md`, `research_issue-1230-disposable-watcher-live-run_20261208-165900.md`. Worker worktree `.dev/issues/1230/` held no `result.md` (listing: accuracy-check.md, claim-comment.md, clickup.json, issue-summary.md, next-steps.md, recommend.md, scout.md, worker-research/).
- `pending-list` (17:01Z): counts adopted 5, unadopted 1, files 19; no `files` row and no `unadopted` row for 1230.
- `complete`: result comment on 1230 at 2026-12-08T17:00:58Z, https://github.com/IronbellyOrg/IronClaude/issues/1230#issuecomment-7524417358, body `<!-- sc:issue:result issue=1230 run=1796748106 stage=research -->` / `Result of the run: succeeded` / `Artifacts: none` / `Pull request: none`. Project Status of the item: `In review`. dispatch.json entry unchanged: `state claimed`, `launch_prompt null`.

## Findings (all unverified as to cause)
1. `launch_unknown` then self-healed to `claimed` in 3m59s (see above).
2. `project_mismatch`: an approved issue on no Project is skipped every cycle.
3. `pending-list` printed `refused:store_missing` when the coordinator gave a missing approvals folder.
4. `steps-check` refused the claim's own next-steps.md (`next-steps-chain-mismatch`).
5. A level-none worker writes no `result.md`; the `files` rows of `pending-list` never show it.
6. The claim session's next-steps.md puts `/sc:research ... --depth quick`; the brief's Command row has `--unattended --report-dir`: the two chains differ (likely cause of 4).

## Cost
No model cost I can measure from here: the claim session and the research worker are model runs inside the owner's approval; the disposable issue asked for a quick note. Not read from a ledger.
