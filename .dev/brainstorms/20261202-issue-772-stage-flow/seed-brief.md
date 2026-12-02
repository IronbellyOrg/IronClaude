---
topic: "@.dev/issues/772/issue-summary.md (issue 772: stage flow through the watcher, what Pipeline Full means, and a build step)"
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-02T05:30:00+00:00
---

# Seed Brief: issue-772-stage-flow

## Problem Statement

Issue 772 asks the owner four questions (a to d) about how an issue moves between Research, Spec, Plan and Debug through the issue watcher, what Pipeline Full means, whether a build step exists, and whether a code check should hold a stage claim to its stage command. It also asks to fix texts that tell a person that moving the Status back relaunches a claimed issue, and a Worktree-versus-Plan wording clash in the launch prompt. The issue was written before issue 891 (PRs 944, 946) and PR 851, which already added the Implement stage, stage chains at levels full and full submit, a re-arm on a person's move to Implement, and opened the ship gate. The accuracy check says the issue is out of date: some questions are now partly answered by code, three are still open.

## Known Context

- Chains exist: at full levels, research alone; spec, plan, implement; plan, implement; implement alone; debug alone (design section 14.4, `refs/claim.md` Wave 5). The coordinator walks `STAGE_MOVES` (`WORKER-CONTRACT.md`, Stage progress).
- A `claimed` watcher entry is read once per cycle; only a person's move to Implement re-arms it. `pending` skips. `_RESETTABLE` is `abandoned` and `unknown` only (`record.py`). `END_STATUS` has five rows, all In review (`complete.py`).
- The relaunch sentence is still in `worker-brief.txt:17` and in the design at lines 66 and 80. It is gone from `WORKER-CONTRACT.md`. `tests/issue_pipeline/test_brief.py:313` pins the brief sentence.
- Pipeline Full has four descriptions: `issue.md:43-45`, the design table, the `launch-prompt.md` full block, and `claim.md` Wave 5.
- `orca_worktree.py` never reads `next-steps.md`; no test builds a stage claim and inspects it.
- `GOVERNED_LEVELS_ALLOWED` is now True; base branch is `integration`.
- Two items stay UNVERIFIED: what a real stage claim writes into `next-steps.md`, and the Pipeline field option text on the Project.
- Sources: `.dev/issues/772/issue-summary.md`, the analysis file at `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/772/analysis/analyze-issue_watch.md`, and the issue thread with its accuracy-check comment.

## Constraints

- Only the owner answers (a) to (d); the agent records them. The brainstorm recommends an answer to each; it decides none.
- Only the coordinator writes to the issue, labels or Projects. This stage writes no GitHub comment.
- Edit installed primitives under `src/superclaude/` and run `make sync-dev`; never stage `.claude/`. Never hardcode `src/superclaude/` paths inside installed primitives.
- Do not change the ship gate constant or its prerequisites (issues 442, 678, 722) as part of this issue.
- Changing the relaunch wording needs `test_brief.py` and `test_worker_contract.py` updated together.
- No `/sc:implement` or `/task` in this stage.

## Success Criteria

- Each of the four questions has two or three options, a recommended answer and the consequence of each.
- Every claim in the issue is marked still true, changed or gone against current code, so the design starts from facts.
- One meaning of Full is proposed that all four places can state identically, with any manual-claim versus watcher-claim difference named.
- A concrete place and shape for the stage-claim check (question c) is proposed, with the Spec brainstorm-then-design route kept allowed.
- The relaunch sentence fix is stated per Status (true only for Implement).

## Enrichment Context

Full notes: `.dev/brainstorms/20261202-issue-772-stage-flow/enrichment/codebase-context.md`. Key points: the brief's relaunch sentence is now at `worker-brief.txt:27` and is true only for Implement; `refs/chains.md` is a fifth place that states chains; `orca_worktree.py` does not name `next-steps`; the duties test pin at `test_worker_contract.py:3992` needs a fresh read against the contract source before editing.

## Open Questions

- (a) Is Status movement progress display only, or does it drive chaining? Code now chains at full levels; does the owner want that kept, and for Research and Debug also?
- (b) Does the existing Implement stage already answer "should a build step exist", or does the owner mean something more (for example level none)?
- (c) Where should the stage-claim check sit: in `orca_worktree.py`, in a new script, or only as a test over a rendered `next-steps.md`?
- (d) Which Full wording is intended: no commit (launch prompt), one local commit (design), or implements (command and claim)?
- Should the fix to the relaunch sentence say "only a move to Implement re-arms a claimed issue" or should other Statuses also re-arm?
