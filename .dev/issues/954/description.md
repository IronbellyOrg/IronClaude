# Description given to /sc:issue --create

# Keep each worker's return contract before its worktree is removed

Draft for the coordinator to pass to `/sc:issue --create`. Nothing here has been filed.

## Problem

`superclaude sweep run` can only call a worker "finished" when it reads that worker's `return-contract.yaml`. The worker writes that file inside its own worktree, and the worktree is later removed. After removal the file is gone for good: it is in no git ref, and the Orca message that ends the worker does not carry its contents.

## Evidence

Measured on Orca Run `run_3c5063203944` (195 workers) with the sweep fixes from pull requests 937, 945 and 948 in place:

- 194 of 195 contracts were lost. They lived in worker worktrees that were removed later: Issuecleanup 166 workers, Realign 12, Analyze716 9, Analyze717 5, issue-597 2. Only the `Coordinator` checkout still existed (1 worker).
- The live sweep reads 344 rows: 1 finished, 343 could not determine. Before pull request 945 it read 0 finished.
- All 195 briefs name a candidate contract path (150 through `--report-dir` or `--output-dir`, 45 through a relative path), so the paths were known; the files were not there to read.
- Orca's outcome and the worker's own `worker_status` line are both the worker's own claim, so they are not independent proof. The sweep must keep refusing to finish a row from them alone.
- Measured by the coordinator on 2026-11-30 (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/766/run-id-research.md`): 759 worker rows across 66 Runs had 759 distinct dispatch ids. 12 of 162 worktrees held workers of more than one Run (one held 13 Runs). One Run's 195 workers sat in only 6 worktrees (Issuecleanup held 166).

## Recommended design

Source: `/home/coder/workspaces/worktrees/IronClaude/issue-766/.dev/brainstorms/20261130-contract-survives-worktree-removal/merged-requirements.md`.

1. **Key and folder.** The key is the dispatch id. Keep each contract at `.dev/run-contracts/<dispatch id>/` in the Coordinator checkout, with two files: `return-contract.yaml` (a byte copy) and `receipt.yaml` (`dispatch_id`, `run_id`, `task_id`, `source_path`, `sha256`, `source_mtime_ns`, `kept_at`, `admitted_status`). The Run id is grouping only and is taken from Orca, never from the contract file. Nothing goes under `.dev/issues/` or `.dev/tasks/` (`.dev/tasks/` is always staged). The folder is untracked and must never be staged; git does not ignore it today, so add an ignore rule.
2. **Writer.** A new command `superclaude contract keep --dispatch <id> --run <id> --from <absolute path>`, run by the coordinator at admit (when it opens the contract after `worker_done`). Only the coordinator writes the copy: workers may write only in their report folder, and the sweep is read-only.
3. **Gate before removal.** `superclaude contract keep --check` must pass before `orca worktree rm`. It exits non-zero when the copy is missing or the original changed after admit. The worker instructions say never to run `orca worktree rm` before `--check` passes. A command is used, not prose, because prose steps were not followed on the Run examined.
4. **Keep at admit only for the bound Run.** A coordinator is bound to one Run, and a `check` on another Run fails with `consumer_fenced`. For any other Run nothing is kept at admit. The sweep reads any Run through `worker-list --run` without binding; it uses the original if it still exists, and otherwise says "worktree removed: contract gone".
5. **Sweep fallback (read-only).** When the reason is "worktree removed: contract gone", the contract reader looks in the sweep root's `.dev/run-contracts/` by the row's dispatch id (id from Orca, never from the file). A live original always wins over a copy. A used copy is labelled as a kept copy in the row's source.

## Trust checks (a copy is accepted only when all hold)

- Its path is inside the sweep root, and it is a regular file, not a symlink.
- Its hash matches `receipt.yaml`.
- The receipt's `run_id` equals Orca's `run_id` for that dispatch, and the dispatch id matches.
- `source_path` is a path the worker's brief named.
- The copy parses and fits the brief; its `worker_status` equals `admitted_status` recorded at admit.
- Where Orca's `dispatch_ended` is present, the copy's `kept_at` falls in the dispatch window; when it is absent the rule is skipped and the source row says so.
- Orca `failed` with a `succeeded` copy is a conflict row, never finished.

Otherwise the sweep reports the specific failed check and leaves the row "could not determine". The class still comes from the contract's own `worker_status`; Orca's outcome alone is never proof.

## Acceptance criteria and tests

- A valid copy with the original gone gives "finished", labelled as a kept copy.
- Each of these is refused with its own reason: one changed byte, wrong dispatch id, wrong run id, a prior dispatch's copy, `source_path` not named in the brief, a symlinked copy, a folder outside the root.
- An original that still exists wins over a copy.
- A kept `failed` or `blocked` contract is never finished.
- Orca `failed` with a `succeeded` copy gives a conflict row.
- The sweep writes no file.
- `contract keep --check` exits non-zero on a missing copy and on a changed original.
- The worker instruction text says never to run `orca worktree rm` before `--check` passes.
- A live run on a new Run, started after the change, shows finished rows for workers whose worktrees were removed.

## Risks

- **Run binding.** Only the bound Run's `worker_done` reaches the coordinator through `check`. After a restart the coordinator must `run-use` the right Run first, or keep-at-admit never runs for it (issues 755 and 786).
- **Worktrees used by several Runs.** 12 of 162 worktrees held workers of more than one Run, so a lookup by worktree or by Run alone is not enough. Always look up by dispatch id.
- **`reportPath` is missing in 4 of 33 `worker_done` messages seen** (and is relative), so nothing may depend on it. The source path comes from the brief.
- **`dispatch_ended`.** Not measured whether Orca fills it for every settled worker, or the right time slack.
- **Sweep root.** The coordinator checkout is the sweep root only when the sweep runs from it; a sweep run elsewhere would not see the copies.
- **Unverified (coordinator's report):** whether `run-use` on a second Run releases the first at once; whether `inbox` pages beyond 100 rows; whether multi-Run worktrees were used by several Runs at the same time; whether a `worker_done` for an unbound Run is delivered anywhere but that Run's mailbox; which `worker-start` result field the Run ledger hook reads for the Run id (4 results had none on 2026-11-30). A live `worker_done` for the bound Run was not observed; the Run id evidence comes from 33 older `worker_done` rows.
- **Trust limit.** It cannot stop someone who can edit both the copy and its receipt. That is the same trust as a live contract today.
- **Where the command lives.** No `superclaude contract` command group exists yet; this is new code.

## What it does not recover

It helps only Runs from the day the coordinator starts keeping copies. The 194 contracts already lost on `run_3c5063203944` stay lost, and those rows stay "could not determine". Reading removed worktrees' transcripts as a second proof is a different option that needs a spec amendment and an owner decision; it is not part of this issue.

## Related issues (related, not duplicates; overlap check done by the coordinator on 2026-11-30: no open or closed issue covers keeping the return contract before worktree removal)

- 766: parent bug (the sweep reports Orca workers as "could not determine"). Stays open.
- 771: post-merge closeout and the `/sc:worktrees` cleanup route.
- 881: `/sc:worktrees` and finished worktrees.
- 800: coordinator C19, settle each worker at the end (release or retain its terminal).
- 755: Run rule (coordinator created several Runs).
- 786: coordinator C5, Orca Run lifecycle (create once, rebind after a restart).
- 716: coordinator umbrella.
