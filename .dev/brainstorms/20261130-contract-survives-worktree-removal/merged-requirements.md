---
topic: contract survives worktree removal (issue 766, option b)
status: partial-pipeline
note: quick depth. Two variants were generated in parallel (Fable architect, Sonnet analyzer). No advocate debate, scoring agents or merge agent ran; the diff, decision and merge below are one pass by the orchestrating session. Opus was not used (owner rule).
variants: adversarial/adversarial/variant-1-fable-architect.md, adversarial/adversarial/variant-2-sonnet-analyzer.md
---

# Keeping a worker's return contract after its worktree is removed

## What both variants agree on (checked against the files they cite)

- The coordinator writes the copy, never the worker (workers may write only in their report folder, WC-9) and never the sweep (read-only).
- The copy is made when the coordinator opens the contract after `worker_done`, and removal of the worktree is blocked until the copy exists.
- The sweep reads the copy only when the original's worktree is gone, prefers a live original, and prints the source as a kept copy.
- The class still comes from the contract's own `worker_status`; Orca's outcome alone is never proof.
- It cannot stop someone with write access to both the copy and its record from forging them. That is the same trust as a live contract today.

## Where they differ, and which side wins

| Point | Variant 1 (feature worktree, tracked) | Variant 2 (Coordinator checkout, untracked) | Decision |
|---|---|---|---|
| Location | `.dev/tasks/kept-contracts/...` in the coordinator's feature worktree | `.dev/issues/766/contract-archive/...` in the Coordinator checkout | Neither as written. A feature worktree is itself removed after merge, and `.dev/tasks` is always staged, so 195 contracts would be committed into a feature branch. A path under one issue number is wrong because one Run spans many issues. Use a folder keyed by dispatch id in the Coordinator checkout, outside `.dev/tasks`: `.dev/run-contracts/<dispatch id>/`. The Run is grouping only (see "Key" below). |
| Mechanism | A new command `superclaude contract keep` plus `--check` before removal | Prose in section 4 only | Variant 1. The Run examined shows prose steps were not followed (only 8 of 165 succeeded rows named a commit), so the removal gate should be a command that fails when the copy is missing. Variant 1's claim "157 of 165 rows failed on instruction-only steps" is not supported: the 8 of 165 figure is about worker commits. |
| Trust check | Three checks (dispatch, source path, hash) | Seven checks plus a ledger file | Variant 2's checks, minus the ledger. Add: run id equals Orca's, copy parses and fits the brief, `worker_status` equals the status recorded at admit, an Orca `failed` with a `succeeded` copy is a conflict row. Drop `ledger.jsonl`: it adds no protection against a writer who can edit the receipt. |
| Time window | Uses `kept_at` | Window between dispatch start and end plus 10 minutes | Keep the window only when `dispatch_ended` is present; when absent, skip the rule and say so in the source row. Whether `dispatch_ended` is filled for every settled worker is not measured. |

## Recommended design

0. **Key.** The key is the dispatch id; the Run is grouping only. Measured by the coordinator (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/766/run-id-research.md`, 2026-11-30): 759 worker rows across 66 Runs had 759 distinct dispatch ids, and 12 of 162 worktrees held workers of more than one Run (one held 13 Runs). So a Run or worktree folder can collide or split; the dispatch id cannot. Orca supplies the Run id: every `worker_done` message, `worker-list` row and `worker-show` result carries `run_id`, and the `worker_done` payload always has `dispatchId`, `taskId` and `outcome`. `reportPath` is in only 29 of 33 seen payloads and is relative, so nothing depends on it; the source path comes from the brief.
1. **Folder.** `.dev/run-contracts/<dispatch id>/` in the Coordinator checkout: `return-contract.yaml` (byte copy) and `receipt.yaml` (`dispatch_id`, `run_id` taken from Orca, never from the contract file, `task_id`, `source_path`, `sha256`, `source_mtime_ns`, `kept_at`, `admitted_status`). Nothing under `.dev/issues/` or `.dev/tasks/`. The folder is untracked and must never be staged (it is not ignored by git today, so add an ignore rule).
2. **Writer.** The coordinator, at admit, with `superclaude contract keep --dispatch <id> --run <id> --from <absolute path>` (`--run` is written to the receipt as grouping). A coordinator is bound to one Run, and a `check` on another Run fails with `consumer_fenced`, so the copy is kept at admit only for the bound Run. Before `orca worktree rm` the same command with `--check` fails if the copy is missing or the original changed after admit.
3. **Sweep.** Read-only fallback in the contract reader: when the candidate's reason is "worktree removed: contract gone", look in the sweep root's run-contracts folder by the row's dispatch id (id from Orca, never from the file). Accept the copy only when its path is inside the root, a regular non-symlink file, the hash matches, the receipt's `run_id` equals Orca's `run_id` for that dispatch, `source_path` is a path the brief named, and the status checks hold. Otherwise report the specific failed check and leave the row "could not determine".
4. **Other Runs.** For a Run the coordinator is not bound to, nothing is kept at admit. The sweep (which reads any Run through `worker-list --run` without binding) keeps the copy only if the original is still present when it reads the settled row; if the original is gone it says "worktree removed: contract gone".
5. **Scope limit.** This helps Runs from the day the coordinator starts keeping copies. It does not recover the 194 contracts already lost on run_3c5063203944.

## Acceptance tests

Valid copy with the original gone gives finished, labelled kept copy. Each of these is refused with its own reason: one changed byte, wrong dispatch id, wrong run id, a prior dispatch's copy, `source_path` not in the brief, symlinked copy, folder outside the root. An original still present wins over a copy. A kept `failed` or `blocked` contract is never finished. Orca `failed` with a `succeeded` copy is a conflict row. The sweep writes no file. `contract keep --check` exits non-zero on a missing copy and on a changed original. The section 4 text says never run `orca worktree rm` before `--check` passes.

## Open points (not verified)

- RESOLVED 2026-11-30: the Run id is available at admit (every Orca message and row carries `run_id`). Caveat: a live `worker_done` for the bound Run was not observed; the evidence is 33 `worker_done` rows of older Runs.
- Unverified (from the coordinator's report): whether `run-use` on a second Run releases the first at once; whether `inbox` pages beyond 100 rows; whether the multi-Run worktrees were used by several Runs at the same time; whether a `worker_done` for an unbound Run is delivered anywhere but that Run's mailbox (observed: stored there, unreadable by `check` unless bound); which `worker-start` result field the Run ledger hook reads for the Run id (4 results had none today).
- Planning risk: after a restart the coordinator must `run-use` the right Run first, or the bound Run's `worker_done` never reaches the keep-at-admit step (issues 755 and 786).
- Whether `dispatch_ended` is populated for every settled worker, and the right slack.
- Where `superclaude contract keep` should live (a new CLI group does not exist yet). This is code and needs its own issue.
- The coordinator checkout path is the sweep root only when the sweep is run from it; a sweep run elsewhere would not see the copies.
