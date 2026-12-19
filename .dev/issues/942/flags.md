# Flags decision

- Decided by: issue-worker-t2
- Depth: quick

| Field | Value | Reason |
|---|---|---|
| Mode | bug | Given by the user; coordinators reportedly mistake autocomplete suggestions for unfinished user input and refuse to prompt workers. |
| Type | core | The shared coordinator rules in /home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/core/WORKER-CONTRACT.md require an empty prompt for S3 and terminal sends for A3, making prompt interpretation a core orchestration concern. |
| Issue type | Bug | Derived from bug mode: the request describes incorrect existing behaviour. |
| Complexity | Simple | Follows quick depth (quick = simple). |
