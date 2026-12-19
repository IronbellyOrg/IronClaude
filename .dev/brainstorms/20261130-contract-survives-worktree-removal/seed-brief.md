---
topic: "How can a worker's return-contract.yaml survive its worktree being removed, so sweep can still classify the worker as finished? (issue 766, option b)"
domain: process
strategy: systematic
depth: quick
proposals_target: 2
handoff_target: none
created: 2026-11-30T13:10:00Z
---

# Seed Brief: contract-survives-worktree-removal

## Problem Statement

`superclaude sweep` classifies an Orca worker as "finished" only from a parsed `return-contract.yaml`. On run_3c5063203944, 194 of 195 worker contracts were written inside worker worktrees that were later removed (`orca worktree rm`). They are in no git ref, so the sweep can only report "could not determine" for those workers (1 finished, 343 could not determine). A way is needed to keep each contract, or a trusted record of it, before its worktree is removed.

## Known Context

- A worker writes `<report-dir>/return-contract.yaml`, sends `worker_done --report-path <path>`, and Orca does not open the file; the coordinator opens it (WORKER-CONTRACT.md WC-4, WC-5, section 4).
- A worker's WC-5 steps already say: stage `git add -- <paths>` plus `.dev/tasks`, commit with `git commit --only -- <paths>` and give the commit ID in the `worker_done` body. In the Run examined only 8 of 165 succeeded rows named a commit and none held its contract in a commit.
- After a child result is admitted, the coordinator merges the child branch, then `orca worktree rm`; it must not remove a worktree holding "a report it has not read" (WORKER-CONTRACT.md around lines 254-255).
- HOW-WE-WORK: `/sc:worktrees` saves a worktree's lessons to an evidence repo before removal; a person runs it.
- The sweep is read-only and reads contracts only from the sweep root and the worktrees listed by `orca worktree ps`; candidates are checked against allowed roots first. A removed worktree path now reads "worktree removed: contract gone".
- Contract paths come from the brief (`--report-dir`, relative or absolute path); all 195 briefs named a candidate path.

## Constraints

- Only the coordinator writes to issues, labels and Projects; a worker never does.
- `.dev/issues/` is never committed; `.dev/tasks/` is always staged (`git add .dev/tasks`); `.claude/` mirrors are never staged.
- The sweep stays read-only; it must not copy or repair files.
- Workers must not create worktrees or start other workers (WC-13).
- A copied file is a copy: the sweep must not trust it as the worker's own report without a check (hash, path, dispatch id).
- No change to the owner rulings already accepted for issue 766 (independent proof keeps the class; Orca outcome alone is not proof).

## Success Criteria

- For a Run where worktrees are removed after settlement, the sweep can still read each worker's contract and classify "finished" when the contract says so.
- Nothing needs a person to remember a manual step per worker.
- The sweep cannot be made to report "finished" by a forged or stale copy.
- The design names who writes the copy, where it lives, when, and how the sweep finds it.

## Open Questions

- Where does the copy live: the sweep root (a tracked or untracked folder), the Coordinator's `.dev/issues/<N>/`, a ledger of contract hashes, or Orca task result data?
- Who copies it: the worker at `worker_done` (commit on its branch), the coordinator when it admits the result, or a pre-removal step in the coordinator's removal routine?
- Is a copy or a recorded digest enough for "finished", and how does the sweep tell a copy from the original?
