# Scout report

- Mode: create
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Create

### Repo labels

bug
documentation
duplicate
enhancement
good first issue
help wanted
invalid
question
wontfix
issue-watch:trigger

### Repo issue types

Task
Bug
Feature
Test
Command

### Complexity field

- Field id: 49604587 (node id: IFSS_kgDOAvTn6w)
- Data type: single_select
- Options: Complex, Medium, Simple
- Lookup: ok

### Possible duplicates

| Issue | Title | State | URL |
|---|---|---|---|
| #394 | [FEATURE] Hook that enforces the launch level of claim-launched agents | CLOSED | https://github.com/IronbellyOrg/IronClaude/issues/394 |
| #950 | [FEATURE] A Stop hook for workers that blocks ending a turn without worker_done or ask, so every worker works through its coordinator | OPEN | https://github.com/IronbellyOrg/IronClaude/issues/950 |
| #949 | [BUG] Issue claims at worktree and full levels leave a second coordinator in the new worktree instead of one primary coordinator owning all active work | CLOSED | https://github.com/IronbellyOrg/IronClaude/issues/949 |
| #733 | [FEATURE] Unattended mode for /sc:implement | OPEN | https://github.com/IronbellyOrg/IronClaude/issues/733 |
| #1007 | [Review Panel RP-10] Reflect `panel` engine, opt-in | OPEN | https://github.com/IronbellyOrg/IronClaude/issues/1007 |
| #1077 | [FEATURE] Watcher: run an unattended implement at level none (option b2 of issue 772) | OPEN | https://github.com/IronbellyOrg/IronClaude/issues/1077 |

- #394 established launch-level enforcement for claim-launched agents; related guard background, not the requested coordinator delegation.
- #950 addresses worker-to-coordinator communication and guard coexistence, not spawning a replacement session.
- #949 addresses coordinator ownership of worktree agents; related ownership and handoff context, not the same blocked-process request.
- #733 covers coordinator-launched unattended implement workers, an adjacent implementation flow.
- #1007 requires a headless-related live quality evaluation; the issue body and retrieved comments do not establish that its G-Q1 run was INVALID because process launch was blocked. That claimed incident remains unverified.
- #1077 starts an unattended implement worker at pipeline level none; it relates to worker launch policy but does not specify delegation of blocked subprocesses.

The five requested searches each returned at most ten results; several reached the limit, so results may omit related issues. #1078 concerns the provenance of owner approvals relayed by a coordinator, rather than blocked process spawning, and is not a plausible duplicate.
