# Summary: #949 [BUG] Issue claims at worktree and full levels leave a second coordinator in the new worktree instead of one primary coordinator owning all active work

- Issue: https://github.com/IronbellyOrg/IronClaude/issues/949
- Type: bug
- Complexity: complex (rubric: `refs/claim.md`)
- Effort estimate: 24 hours
- spec-route: brainstorm — Complex is always brainstorm; the channel by which the claim agent tells the primary coordinator, and the cleanup of two agents, are not decided

## What the issue asks for

For a watcher-triggered claim at level worktree or full, the owner wants the primary project coordinator, not a second launched agent, to own the active work in the new issue worktree. The claim agent would create the worktree and a restricted initial agent for setup and pre-flight only. The claim agent then tells the coordinator, the initial agent writes a handoff document and closes, the coordinator creates its own agent in the worktree, and both earlier agents are closed and cleaned up. The accuracy check found the premise partly off: the watcher launches the claim agent itself into the Coordinator worktree (it does not alert the coordinator), and it passes the Pipeline level from the Project, not always `none`.

## Relevant files and systems (cheatsheet)

| Path or system | Why it matters |
|---|---|
| `src/superclaude/core/WORKER-CONTRACT.md:309` | "Issue pipeline duties": the coordinator starts a worker only for level none; the other levels launch their own agent |
| `src/superclaude/skills/sc-issue-protocol/refs/claim.md:99` | Waves 7 and 8 create the worktree and launch the agent; none ends the claim; coordinator handoff paragraph at 101 |
| `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:636` | `worktree`, `launch` (1739), `pending` (1558) steps and the launch enforcement |
| `src/superclaude/cli/issue_watch/launch.py:121` | Builds the claim prompt and the `orca agent launch` argv into the Coordinator worktree |
| `src/superclaude/cli/issue_watch/cycle.py:1295` | Where the watcher launches the claim |
| `src/superclaude/cli/issue_pipeline/brief.py:52` | Worker brief builder; no level slot and no implement row |
| `tests/skills/test_issue_orca_worktree.py`, `tests/issue_watch/test_launch.py`, `tests/issue_watch/test_cycle.py` | Existing tests to extend |

## Analysis

- [analyze-issue_pipeline.md](/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/949/analysis/analyze-issue_pipeline.md)
