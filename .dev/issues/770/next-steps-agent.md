# Issue 770: next-step plan (agent), 2026-12-08

## What is still open (checked today, not copied from the closeout note)

- The code part is merged: `superclaude issue-pipeline pending-list` exists (`src/superclaude/cli/issue_pipeline/cli.py:1025`), and PR 1204 added the contract duties. Verified by running `--help` on this branch.
- The only open criterion is the recorded live run of the whole chain: cron tick, claim, listing, adoption, Run worker, result, `issue-pipeline complete`.
- `docs/designs/issue-watcher-live-test.md` section "Full-chain live test (issue 770)" (lines 138-163) is the ready-made record: seven rows, all `Not observed`. Filling it in is the deliverable.
- This is 3 tasks or fewer, so no /sc:workflow. No code change is expected; a code or contract fault found by the run becomes its own finding.

## Dependencies of the live run

| # | Needed | Status today | Who |
|---|---|---|---|
| D1 | Code of 770 on the host's `superclaude` (pending-list, contract wake step) | Merged (PR 1204); the host binary must be that version: I check `superclaude issue-pipeline pending-list --help` on the host | me |
| D2 | Watcher cron is running | Yes: `* * * * *` `superclaude issue-watch run-all` is in crontab; log tail shows healthy cycles | me (read-only) |
| D3 | A disposable test issue in IronbellyOrg/IronClaude with the watcher's trigger label and an approved assignee, created for this run only (like 1096 and 1098 in the earlier live test) | Not created | coordinator decides: I create it, or it names one |
| D4 | Pipeline level of the test issue is None (the case 770 covers); claim comment names the stage | Set when the issue is created | me |
| D5 | The coordinator session COORD-IronClaude is alive and runs the wake by hand (adopt-create, adopt-mark, worker-start) | Coordinator-only duty; a worker may not start workers | coordinator |
| D6 | The grant row for `issue-pipeline complete` on the test issue (outward write: result comment) | Not given | coordinator, from the owner |
| D7 | GitHub search lag: a new labelled issue showed up about 9 minutes late in the earlier test | Known | me (wait, record it) |
| D8 | Scheduled wake is issue 757 and is not built. The wake is started by hand, and the record says so. | Known | the "Cron tick" row then covers the watcher's cron only |

GitHub writes: only the test issue (create, then the claim's own comments and labels by the watcher, then the result comment by `complete`) and, afterwards, closing the test issue. Any other write: I ask the coordinator first.

## Steps and how each is shown

1. Preflight (read-only). Run `superclaude issue-watch check-config`, `superclaude issue-watch status --json`, `crontab -l`, `pending-list` with the real approvals and worktrees dirs. Show: the outputs saved in `.dev/issues/770/live-run-evidence.md`. Stop and tell the coordinator if any fails.
2. Create the test issue (D3, D4). Show: issue number and URL in the evidence file.
3. Cron tick and claim. Wait for the watcher's next cycle. Copy the exact `audit.jsonl` cycle and decision lines and the `dispatch.json` entry (state `claimed`, `approval_event_id`, `launch_prompt` word) with read times. Show: rows "Cron tick" and "Claim" of the table.
4. Listing. Run `pending-list` before and after the claim; copy the first output that has the row in `unadopted`. Show: row "Listing". I treat it as data only.
5. Adoption and Run worker. Send the coordinator the wake request with the issue number; the coordinator runs `claim-status`, `steps-check`, `adopt-create`, `adopt-mark` and `worker-start`. I copy their receipts. Show: rows "Adoption" and "Run worker" (Dispatch id and Run id read from Orca).
6. Result and complete. When the worker writes `result.md`, copy the `pending-list` `files` row, then the rename to `result.done`. On the grant row, the coordinator runs `issue-pipeline complete`. Copy the closed word and the result comment marker. Show: rows "Result" and "Complete".
7. Record. Fill the seven rows in `docs/designs/issue-watcher-live-test.md` with the copied lines and times; a row without evidence stays `Not observed`. Rewrite the section intro ("Not run") to match. Record the cost (expected zero, apart from the worker's own model run) and the cron note from D8.
8. Test: add or extend one check in `tests/` that the live-test record has no `Met` row without an evidence line (if the existing record tests do not already cover it). Run `uv run pytest tests/issue_pipeline tests/cli/test_issue_pipeline_registered.py tests/skills`, `make lint`, `make verify-sync`.
9. PR: `/sc:pr-submit --monitor 3` against IronbellyOrg/IronClaude, base integration; report the number to the coordinator. Do not merge or close.

## Risks

- The run depends on the coordinator doing steps 5 and 6 while it is busy: I send one clear request and wait.
- If the watcher does not claim a level-None issue (labels or approver), step 3 fails: I record `FAIL` with the log lines, not a guess.
- Closing the test issue afterwards needs the coordinator's okay.

## Update 2026-12-08 (after the coordinator's answers)

- Test issue created: https://github.com/IronbellyOrg/IronClaude/issues/1230 (label `issue-watch:trigger`, assignee ironbelly, title starts "[TEST for 770 live run, do not work]"). Approved is NOT set. Only the owner sets it.
- Preflight done (read-only, 2026-12-08 about 16:25 UTC): `check-config --config ~/.config/superclaude/issue-watch.d/IronClaude.json` valid; `status --json` healthy, last cycle 32 s old, 34 claimed, 1 unknown (issue 534); `pending-list` runs (counts: unadopted 5, report 7, governed 22, files 16). Details go in `.dev/issues/770/live-run-evidence.md`.
- Nothing below runs until the coordinator says the Approved and the grant row on issue 1230 exist.

### The wake commands for the coordinator (order of WORKER-CONTRACT.md lines 430-433 and 465; issue 1230 only)

APPROVALS=/home/coder/.local/state/superclaude/issue-pipeline/IronClaude-approvals

0. Read first, no write: `superclaude issue-pipeline pending-list --repo IronbellyOrg/IronClaude --approvals-dir $APPROVALS --worktrees-root /home/coder/workspaces/worktrees/IronClaude` (1230 must show in `unadopted` with `ready` true), then `superclaude issue-pipeline claim-status --repo IronbellyOrg/IronClaude 1230` (gives the live Status, so the stage), then `superclaude issue-pipeline steps-check --next-steps <checkout>/.dev/issues/1230/next-steps.md --stage <stage> --level none`.
1. `superclaude issue-pipeline adopt-create $APPROVALS --issue 1230 --stage <stage>` (only `created` may go on).
2. The worktree step of `sc-issue-protocol` (contract line 433), then `orca orchestration worker-start --worktree path:<path it printed> --agent claude --spec <brief built by superclaude.cli.issue_pipeline.brief for that stage>` (the brief is built by the coordinator from the Status table; I cannot give its exact bytes before the claim exists).
3. `superclaude issue-pipeline adopt-mark $APPROVALS --issue 1230 --stage <stage> --state started --dispatch-id <Dispatch id read from Orca>` (use `--state uncertain` if the start is not ready).

`<stage>` comes from the claim's own `launch_prompt` or the live Status; it is not known until the watcher has claimed 1230. After the worker writes `result.md`, the coordinator runs `superclaude issue-pipeline complete --repo IronbellyOrg/IronClaude --issue 1230 --project-id PVT_kwDODPJUp84Bo16j --run <approval event id from the dispatch.json entry> --outcome succeeded --stage <stage>` under the grant row.
