# Flags decision

- Decided by: issue-worker-t2
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | bug | Kept as given by the user; the description reports failed coordinator recovery and repeated unwanted session creation after restart. |
| Type | other | The described problem spans workspace restart recovery, an external coordinator launcher, scheduled Orca automation, and worktree ownership, rather than one command, skill, agent definition, hook, or package CLI. |
| Issue type | Bug | Derived by the orchestrator: mode bug gives Bug (refs/labels.md). |
| Complexity | Simple | Follows the requested quick depth, not an estimate of implementation scope. |

Related-issue review is blocked: Read found no file at `/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/issues/draft-20261215-144726-after-a-workspace-restart-the-standing-c/related-issues.md`. The area choice uses the description and scout as requested; no related-issue contents or source-code behaviour were independently verified.
