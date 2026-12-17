# Analysis for #949 (deep, static; Grep, Read and git show on origin/integration 8920e4c9b; codegraph and Auggie not used)

Scope: how a watcher-triggered claim at levels worktree and full ends with a second agent owning the work, and where a handoff to the primary coordinator would have to be added.

## What the code does today

1. The watcher (`src/superclaude/cli/issue_watch/cycle.py:1295`) re-reads the Project item and builds the prompt `/sc:issue --claim <N> --pipeline <none|worktree|full|full --submit> --stage <stage>` (`launch.py:121`-`142`). The `--pipeline` text comes from the Project Pipeline field (`launch.py:64`), so it is not always `none`.
2. The watcher then runs `orca agent launch --agent claude --worktree path:<Coordinator worktree> --surface terminal --prompt <prompt>` (`launch.py:145`-`166`). It does not message the coordinator. The claim agent therefore runs in the project's Coordinator worktree.
3. For `none`, claim.md ends the claim after the comments (`refs/claim.md:99`). The coordinator adopts it from the watcher store plus `next-steps.md`, runs the worktree step, and starts a worker with `worker-start --worktree path:<printed path>` (`WORKER-CONTRACT.md:313`-`316`, `refs/claim.md:101`).
4. For `worktree` and `full`, the claim agent runs Wave 7 (`orca_worktree.py worktree`: create or reuse `issue-<N>`, copy the issue folder, close the plain first tab) and Wave 8 (`orca_worktree.py launch`: IR-4 preflight, L2 pre-push hook, launch record, `orca agent launch` of a new agent running the launch prompt; `refs/claim.md:103`-`139`, `orca_worktree.py:636`, `:1739`, `:1826`). The new agent runs the stage chain and owns the worktree. The coordinator starts no worker (`WORKER-CONTRACT.md:314`).
5. After a stage ends, the coordinator moves the Status by reading `stage.md` and `result.md` in the worktree (`WORKER-CONTRACT.md:322`) and continues Implement through `continue.md` (`:324`). So the coordinator already reads files written by the launched agent; it does not own the agent.

## Findings

- The issue's premise "watcher alerts the coordinator; a claim worker handles the claim" does not match the code. The claim agent is started by the watcher in the Coordinator worktree; there is no alert and no coordinator-spawned claim worker.
- The first agent (claim agent, Coordinator worktree) and the second agent (launched into `issue-<N>`) both exist today. The issue wants a third state: the second agent limited to setup and pre-flight, writing a handoff, closing, and the primary coordinator creating its own agent in the worktree. That is the `none` path (coordinator runs `worker-start --worktree path:`) applied to worktree and full.
- Launch enforcement (guard, nonce record, L2 hook) is bound to the launch nonce the claim script publishes (`orca_worktree.py:1531` publish_pending, `:1558` cmd_pending, `brief.py:52` accepts a nonce). A coordinator-owned agent in a governed level needs the same binding, so the coordinator path must call `pending` as the none-level brief already allows.
- WC-13 forbids a worker session from calling `worker-start`, `dispatch`, `task-create` or `agent launch`; the claim agent's Wave 8 `orca agent launch` already sits outside that because the claim agent is a person-style session, not a supervised worker. A change must keep that distinction.
- `predicates.py:347` cited by the issue is `implement_source_check`; candidate ordering is `eligibility_order` at `predicates.py:433`. Neither needs to change for this issue.

## Touched paths for a fix

- `src/superclaude/core/WORKER-CONTRACT.md:309`-`324` (Issue pipeline duties: Status to command, Worktree then worker, stage progress).
- `src/superclaude/skills/sc-issue-protocol/refs/claim.md:99`-`139` (Waves 7 and 8, coordinator handoff).
- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` (launch, pending, prompt) and `templates/launch-prompt.md`.
- `src/superclaude/cli/issue_pipeline/brief.py` (brief rows; no implement and no level slot today).
- `src/superclaude/cli/issue_watch/launch.py:34`-`166` and `cycle.py:1172`-`1300` only if the watcher must alert the coordinator instead of launching the claim agent itself.
- Tests: `tests/skills/test_issue_orca_worktree.py`, `tests/issue_watch/test_launch.py`, `tests/issue_watch/test_cycle.py`, `tests/hooks/test_launch_level_observations.py` (coupling with the ship gate).

## Risks

- Several subsystems and a documented ship gate (`GOVERNED_LEVELS_ALLOWED`, observations OB-H1 items 2 to 9 not yet observed) are involved; a change to who launches the governed agent changes what the enforcement hook has been observed on.
- Cleanup of the claim agent and the initial agent needs a way to close Orca terminals from another session; no such coordinator step exists today.
- Which party notifies the coordinator (claim agent message, file, or watcher) is undecided; the issue states the outcome but not the channel.

Assumption: the issue's "coordinator" in the current-behavior text means "an agent in charge of the work". Limits: static reading only, no live reproduction.
