<!-- /sc:issue feature template (simple). Copy to <D>/issue-body.md and fill every placeholder in place. Keep every heading. Write "Not known yet" under a heading when the description and the codebase pass give nothing; never invent a fact. The exception is ## Priority, ## Fix approach and ## Test plan: fill them at every depth from the codebase pass, never write "Not known yet" there, and state any assumption in the section (rules in refs/create.md). -->

## Feature Summary

Keep each worker's return contract in the Coordinator checkout when the coordinator admits its result, before its worktree is removed. Add `superclaude contract keep`, a check before removal, and a read-only sweep fallback keyed by dispatch id, without treating Orca's outcome alone as proof.

## Problem Statement

`superclaude sweep run` can only call a worker "finished" when it reads that worker's `return-contract.yaml`. The worker writes that file inside its own worktree, and the worktree is later removed. After removal the file is gone for good: it is in no git ref, and the Orca message that ends the worker does not carry its contents.

### Evidence

Measured on Orca Run `run_3c5063203944` (195 workers) with the sweep fixes from pull requests #937, #945 and #948 in place:

- 194 of 195 contracts were lost. They lived in worker worktrees that were removed later: Issuecleanup 166 workers, Realign 12, Analyze716 9, Analyze717 5, issue-597 2. Only the `Coordinator` checkout still existed (1 worker).
- The live sweep reads 344 rows: 1 finished, 343 could not determine. Before pull request #945 it read 0 finished.
- All 195 briefs name a candidate contract path (150 through `--report-dir` or `--output-dir`, 45 through a relative path), so the paths were known; the files were not there to read.
- Orca's outcome and the worker's own `worker_status` line are both the worker's own claim, so they are not independent proof. The sweep must keep refusing to finish a row from them alone.
- Measured by the coordinator on 2026-11-30 (`/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/766/run-id-research.md`): 759 worker rows across 66 Runs had 759 distinct dispatch ids. 12 of 162 worktrees held workers of more than one Run (one held 13 Runs). One Run's 195 workers sat in only 6 worktrees (Issuecleanup held 166).

These are the supplied draft's measurements, not a new live run by this drafting pass.

## User Story

As a coordinator, I want to keep the return contract when I admit a worker's result, so that the sweep can still check that result after the worker's worktree is removed.

## Proposed Solution

Source: `.dev/brainstorms/20261130-contract-survives-worktree-removal/merged-requirements.md` (a local, untracked file in the Coordinator checkout, `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261130-contract-survives-worktree-removal/merged-requirements.md`).

1. **Key and folder.** The key is the dispatch id. Keep each contract at `.dev/run-contracts/<dispatch id>/` in the Coordinator checkout, with two files: `return-contract.yaml` (a byte copy) and `receipt.yaml` (`dispatch_id`, `run_id`, `task_id`, `source_path`, `sha256`, `source_mtime_ns`, `kept_at`, `admitted_status`). The Run id is grouping only and is taken from Orca, never from the contract file. Nothing goes under `.dev/issues/` or `.dev/tasks/` (`.dev/tasks/` is always staged). The folder is untracked and must never be staged; git does not ignore it today, so add an ignore rule.
2. **Writer.** A new command `superclaude contract keep --dispatch <id> --run <id> --from <absolute path>`, run by the coordinator at admit (when it opens the contract after `worker_done`). Only the coordinator writes the copy: workers may write only in their report folder, and the sweep is read-only.
3. **Gate before removal.** `superclaude contract keep --check` must pass before `orca worktree rm`. It exits non-zero when the copy is missing or the original changed after admit. The worker instructions say never to run `orca worktree rm` before `--check` passes. A command is used, not prose, because prose steps were not followed on the Run examined.
4. **Keep at admit only for the bound Run.** A coordinator is bound to one Run, and a `check` on another Run fails with `consumer_fenced`. For any other Run nothing is kept at admit. The sweep reads any Run through `worker-list --run` without binding; it uses the original if it still exists, and otherwise says "worktree removed: contract gone".
5. **Sweep fallback (read-only).** When the reason is "worktree removed: contract gone", the contract reader looks in the sweep root's `.dev/run-contracts/` by the row's dispatch id (id from Orca, never from the file). A live original always wins over a copy. A used copy is labelled as a kept copy in the row's source.

### Trust checks

A copy is accepted only when all hold:

- Its path is inside the sweep root, and it is a regular file, not a symlink.
- Its hash matches `receipt.yaml`.
- The receipt's `run_id` equals Orca's `run_id` for that dispatch, and the dispatch id matches.
- `source_path` is a path the worker's brief named.
- The copy parses and fits the brief; its `worker_status` equals `admitted_status` recorded at admit.
- Where Orca's `dispatch_ended` is present, the copy's `kept_at` falls in the dispatch window; when it is absent the rule is skipped and the source row says so.
- Orca `failed` with a `succeeded` copy is a conflict row, never finished.

Otherwise the sweep reports the specific failed check and leaves the row "could not determine". The class still comes from the contract's own `worker_status`; Orca's outcome alone is never proof.

### Risks

- **Run binding.** Only the bound Run's `worker_done` reaches the coordinator through `check`. After a restart the coordinator must `run-use` the right Run first, or keep-at-admit never runs for it (issues #755 and #786).
- **Worktrees used by several Runs.** 12 of 162 worktrees held workers of more than one Run, so a lookup by worktree or by Run alone is not enough. Always look up by dispatch id.
- **`reportPath` is missing in 4 of 33 `worker_done` messages seen** (and is relative), so nothing may depend on it. The source path comes from the brief.
- **`dispatch_ended`.** Not measured whether Orca fills it for every settled worker, or the right time slack.
- **Sweep root.** The coordinator checkout is the sweep root only when the sweep runs from it; a sweep run elsewhere would not see the copies.
- **Unverified (coordinator's report):** whether `run-use` on a second Run releases the first at once; whether `inbox` pages beyond 100 rows; whether multi-Run worktrees were used by several Runs at the same time; whether a `worker_done` for an unbound Run is delivered anywhere but that Run's mailbox; which `worker-start` result field the Run ledger hook reads for the Run id (4 results had none on 2026-11-30). A live `worker_done` for the bound Run was not observed; the Run id evidence comes from 33 older `worker_done` rows.
- **Trust limit.** It cannot stop someone who can edit both the copy and its receipt. That is the same trust as a live contract today.
- **Where the command lives.** No `superclaude contract` command group exists yet; this is new code.

## Acceptance Criteria

- [ ] A valid copy with the original gone gives "finished", labelled as a kept copy.
- [ ] Each of these is refused with its own reason: one changed byte, wrong dispatch id, wrong run id, a prior dispatch's copy, `source_path` not named in the brief, a symlinked copy, a folder outside the root.
- [ ] An original that still exists wins over a copy.
- [ ] A kept `failed` or `blocked` contract is never finished.
- [ ] Orca `failed` with a `succeeded` copy gives a conflict row.
- [ ] The sweep writes no file.
- [ ] `contract keep --check` exits non-zero on a missing copy and on a changed original.
- [ ] The worker instruction text says never to run `orca worktree rm` before `--check` passes.
- [ ] A live run on a new Run, started after the change, shows finished rows for workers whose worktrees were removed.

## Out of Scope

It helps only Runs from the day the coordinator starts keeping copies. The 194 contracts already lost on `run_3c5063203944` stay lost, and those rows stay "could not determine". Reading removed worktrees' transcripts as a second proof is a different option that needs a spec amendment and an owner decision; it is not part of this issue.

## Components Affected (from `/sc:analyze`)

Standard-depth, read-only codebase pass; no source changes or tests were run. Codegraph MCP lookup tools and Auggie were unavailable in this session, so analysis used Glob, Grep and Read after the guarded CLI readiness check.

Codegraph: index_state=fresh, checked_at=2026-11-30T20:10:58Z; degraded: none (access=cli; worktree_root=/home/coder/workspaces/worktrees/IronClaude/Coordinator; structural analysis used Glob/Grep/Read).

- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/main.py`: registers CLI groups with `main.add_command`; register the new contract group here.
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/`: implement the new contract writer and pre-removal check here. Assumption: use a new `contract.py` module in this directory; the command group does not exist today.
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/probes.py`: discovers brief-named candidate paths and reads contracts. The inspected checkout skips absent candidates; add the removed-worktree reason and the checked fallback, keeping the existing bounded read behaviour.
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/models.py`: carries dispatch, Run and dispatch-window observations plus contract/source records; carry kept-copy identity and source information without losing the original dispatch association.
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/classify.py`: attaches contracts to workers by named path/report folder and worktree fallback; ensure dispatch-keyed kept copies attach to the correct row, and enforce the specified status/conflict rules.
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/report.py`: renders source coverage in text and JSON; show kept-copy provenance, skipped window checks and specific refusal reasons through those outputs.
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md`: coordinator opens contracts after `worker_done`, checks Task/Dispatch identity, and removes children after admit/merge; add keep-at-admit and the pre-removal gate without weakening existing removal guards.
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.gitignore`: add the local run-contract store's ignore rule without ignoring task packages.
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/sweep/test_probes_allowlist.py`, `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/sweep/test_classify.py`, `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/sweep/test_readonly.py`, `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/sweep/test_report.py`: extend reader, classification, no-write and provenance coverage.
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/cli/`: add command registration, writer, receipt and removal-check tests. Assumption: put them in a new `test_contract_keep.py` file; proposed file, not an existing test.

## Related Issues/PRs

- #766 — parent bug: sweep reports Orca workers as "could not determine"; stays open.
- #771 — post-merge closeout and the `/sc:worktrees` cleanup route.
- #881 — `/sc:worktrees` and finished worktrees.
- #800 — coordinator C19: settle each worker at the end, releasing or retaining its terminal.
- #755 — Run rule: coordinator created several Runs; relates to keep-at-admit binding.
- #786 — coordinator C5: Orca Run lifecycle, create once and rebind after a restart.
- #716 — coordinator umbrella.
- #590 — earlier sweep live-run classification limits and finished workers needing a contract.
- #534 — read-only sweep follow-ups, owner-ruled limitations and minor findings.
- #895 (closed) — Run ledger for `/sc:sweep`, selecting Runs with live work; related Run input, not contract retention.
- #937, #945, #948 — sweep fixes already in place for the supplied Run measurements.

The coordinator's overlap check on 2026-11-30 found no existing open or closed issue covering keeping the return contract before worktree removal. The scout's bounded searches are related matches, not confirmed duplicates, and may be incomplete.

## Priority

High: a documented command fails (`/sc:sweep` cannot call removed workers finished) and other work waits on it. Not Urgent: a manual copy of the contract before removal is a workaround, and the owner accepted the 194 contracts already lost on 2026-11-30.

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: integration.

Commands, in order: `/sc:workflow` for a standard-depth checked plan from this issue, then `/sc:implement` on the actual plan path once execution is requested, then `/sc:pr-submit --monitor 3` in an ordinary top-level session when the owner authorizes submission. These are future implementation steps, not actions authorized by this draft.

Steps, in order:

- Step 1: In `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/` and `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/main.py`, add the contract command group, byte-preserving keep operation, receipt fields, identity checks against Orca and `--check` failure behaviour. Use the brief for the source path, never `reportPath` or identity fields claimed by a contract. Add the ignore rule in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.gitignore`. Assumption: a new `contract.py` module is the smallest suitable home; final placement is confirmed in the checked plan.
- Step 2: Update `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md` so the coordinator keeps a contract when opening/admitting the bound Run's result and must pass the command check before removal. Preserve Task/Dispatch quarantine, existing merge/removal protections, coordinator-only writes, and the instruction never to run `orca worktree rm` before `--check` passes. Keep other Runs read-only; do not bind the sweep to them.
- Step 3: In `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/probes.py`, distinguish an original lost with a removed worktree from other missing/unreadable inputs and implement only the specified fallback. Validate every trust check, leave a live original first, and return a specific reason on refusal. In `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/models.py` and `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/classify.py`, preserve dispatch identity through attachment and prevent failed/blocked copies or Orca/copy conflicts from becoming finished. In `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/sweep/report.py`, expose the kept-copy source and skipped-window note without adding writes.
- Step 4: Add the automated checks below under `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/cli/` and `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/sweep/`. Then run the new-Run live check with authorized coordinator/worktree operations, retaining the recorded dispatch times to assess the unmeasured window/slack risk rather than silently inventing a tolerance.

## Test plan

- Tests to add or change: Assumption: create `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/cli/test_contract_keep.py` for group/help registration, exact byte copy and receipt fields, Run/dispatch/source identity, coordinator-bound-Run behaviour, and non-zero `--check` on missing copy or changed original. Add a rule-text assertion for the gate in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md` and a check that the run-contract store is ignored while task packages remain stageable.
- Extend `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/sweep/test_probes_allowlist.py` with a valid kept copy after original removal, changed byte, wrong dispatch, wrong Run, prior-dispatch copy, unnamed source path, symlink, outside-root folder, malformed copy, admitted-status mismatch, present-window rejection and absent-window labelled skip. Include shared-worktree/multi-Run fixtures and verify a live original always wins.
- Extend `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/sweep/test_classify.py` for correct dispatch attachment, kept `failed`/`blocked` never finished, Orca `failed` plus copy `succeeded` conflict, and no finished result from Orca outcome alone. Extend `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/sweep/test_report.py` for kept-copy labels, trust-failure reasons and skipped-window notes in text and JSON. Extend `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/sweep/test_readonly.py` so both successful fallback and refused copies leave the filesystem unchanged.
- Regression gate: from the implementation checkout, run `uv run pytest tests/sweep/ tests/cli/`, then the full `uv run pytest`, `make lint` and `make verify-sync`; all must pass. Refresh generated development copies only through the repository's sync workflow where applicable; never stage generated `.claude/` mirrors.
- How a reviewer verifies: run those gates and inspect the CLI fixtures for exact bytes, receipt fields and distinct refusal reasons. For the required live check, use a new Run after the change, admit a worker through the coordinator, confirm `superclaude contract keep --check` passes before authorized worktree removal, then run `superclaude sweep run` from the Coordinator checkout. A pass shows that removed worker as finished with a kept-copy label, shows conflicts/refusals without finishing them, writes nothing during the sweep, and leaves the 194 historically lost contracts unrecovered. Measure the live dispatch-window behaviour; no slack value is assumed here.

<!-- sc:issue:create template=issue-feature-simple -->
