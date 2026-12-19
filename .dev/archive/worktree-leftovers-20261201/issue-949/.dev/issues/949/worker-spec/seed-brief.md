---
topic: "issue 949 @.dev/issues/949/issue-summary.md"
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: design
created: 2026-11-30T19:20:00Z
---

# Seed Brief: issue-949-single-coordinator-ownership

## Problem Statement

For a watcher-triggered claim at Pipeline level `worktree` or `full`, the claim agent (started by the watcher in the project's Coordinator worktree) creates the issue worktree and then launches a second, full agent into it (`orca_worktree.py launch`). That agent runs the stage chain and owns the work, so the project has two long-lived owners: the primary project coordinator and a launched agent. The owner wants the primary coordinator to own all active work in the new worktree. Target sequence (issue "Expected Behavior"): the claim agent creates the worktree and a restricted initial agent that only does setup and pre-flight; the claim agent tells the coordinator; the initial agent writes a handoff document and closes; the coordinator creates its own agent in the worktree; the claim agent and the initial agent are closed and cleaned up.

The accuracy check found the premise partly off: the watcher launches the claim agent itself (it does not alert the coordinator), and it passes the Pipeline level from the Project, not always `none`.

## Known Context

- Watcher: `src/superclaude/cli/issue_watch/cycle.py:1295` launches the claim; `launch.py:121`-`166` builds `/sc:issue --claim <N> --pipeline <none|worktree|full|full --submit> --stage <stage>` and runs `orca agent launch --agent claude --worktree path:<Coordinator worktree> --surface terminal --prompt <prompt>`. No coordinator message.
- `--pipeline none`: the claim ends after the comments (`refs/claim.md:99`); the coordinator adopts from the watcher store plus `issue-summary.md` and `next-steps.md`, runs the script's `worktree` step, then `worker-start --worktree path:<printed path>` with a brief from `issue_pipeline/brief.py` (`WORKER-CONTRACT.md` "Issue pipeline duties").
- `worktree` and `full`: claim Waves 7 and 8 (`refs/claim.md:103`-`141`) create or reuse `issue-<N>` (copy the issue folder, close the plain first tab), then `launch` (IR-4 preflight, L2 pre-push hook, launch record with nonce/level, `orca agent launch` of a new agent running the launch prompt). The coordinator starts no worker for these levels.
- Coordinator already reads files the launched agent writes (`stage.md`, `result.md`, `continue.md`) to move Status and to run `complete`.
- Enforcement is bound to the launch record/nonce the claim script publishes (`orca_worktree.py` `publish_pending`, `cmd_pending`; `brief.py` accepts a nonce). A coordinator-owned agent at a governed level needs the same binding.
- WC-13 forbids a supervised worker from `worker-start`, `dispatch`, `task-create`, `agent launch`, `worktree create --agent`. The claim agent's Wave 8 launch is outside that only because the claim agent is a person-style session, not a supervised worker.
- Ship gate: governed levels allowed (`GOVERNED_LEVELS_ALLOWED=True`), but many launch-level observations (OB-H1 items 2, 3, 4, 6 to 9, L2 live refusal) are not yet observed.
- Related issues: #891, #918, #772, #777, #774, #761.

## Constraints

- Preserve existing behaviour for `none` and `full submit` unless analysis shows a change is needed (issue assumption).
- Keep launch enforcement (guard, nonce record, L2 hook) and claim safety checks.
- Never hardcode `src/superclaude/` paths in installed primitives; edit `src/`, then `make sync-dev`.
- Owner rules: approvals only through chat or dashboard; no push/PR/comment from workers; Orca worktrees only through Orca; no Orca link flags.
- Each project has one coordinator; coordinator down means nothing starts.
- Closing Orca terminals of other sessions has no existing coordinator step.

## Success Criteria

- After a `worktree` or `full` claim, exactly one active agent works in `issue-<N>`, and the primary coordinator owns it.
- Claim agent and initial agent are closed and cleaned up (terminals and any launch/session records).
- Initial agent's scope is limited to setup and pre-flight and it writes a handoff document the coordinator's agent reads.
- Launch failure and retry never leave duplicate active work.
- Tests extended in `tests/skills/test_issue_orca_worktree.py`, `tests/issue_watch/test_launch.py`, `tests/issue_watch/test_cycle.py`; `uv run pytest`, `make lint`, `make verify-sync` pass.

## Open Questions

- Channel by which the claim agent tells the coordinator (Orca message, file in the issue folder, or watcher store entry), and what happens if the coordinator is down or never acts.
- How both earlier agents are closed and cleaned up, and by whom.
- Which of the three roles (claim agent, initial agent, coordinator-created agent) carries the launch nonce and enforcement level.
- Whether the initial agent is still needed, or the claim agent can do setup and pre-flight itself (smaller design).
- Whether `full` and `worktree` differ in who runs the stage chain after handoff.

## Enrichment Context

Codebase scan (quality_tier primary, full text in `enrichment/codebase-context.md`): `cmd_launch` publishes a nonce record and runs `orca agent launch` of a second agent, with an `already_launched` idempotence guard and a failure path that unlinks the pending record. The `none` path already has the coordinator adoption sequence (`adopt-create`, script `worktree` step, `worker-start --worktree path:`). An earlier review (finding W-01) notes the launched second agent is not Run-bound, so no sweep supervises it. Research enrichment was skipped: the topic names no outside framework.
