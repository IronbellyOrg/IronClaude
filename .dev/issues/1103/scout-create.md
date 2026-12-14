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

Searches: `sweep project filter`, `sweep coordinator scope`, and `"WC-19"` (no results for the last search). Results are merged below; search matches are not confirmed duplicates.

| Issue | Title | State | URL |
|---|---|---|---|
| #1094 | [BUG] Coordinators read terminals, worktrees and inbox messages of every project on the host: no project scope in the contract or the launch prompt | OPEN | https://github.com/IronbellyOrg/IronClaude/issues/1094 |
| #757 | [FEATURE] Run the coordinator sweep outside the session and wake it only on change | OPEN | https://github.com/IronbellyOrg/IronClaude/issues/757 |
| #409 | [FEATURE] TUI Dashboard to Manage Orchestration at Scale | OPEN | https://github.com/IronbellyOrg/IronClaude/issues/409 |
| #769 | [FEATURE] Trim Startup token costs | OPEN | https://github.com/IronbellyOrg/IronClaude/issues/769 |
| #571 | Release 6.0.0: remove headless CLI families, swarm and retired commands from IronClaude (plan for review) | CLOSED | https://github.com/IronbellyOrg/IronClaude/issues/571 |
| #603 | [FEATURE] Incorporate spec-panel to Add a review, QA and enrichment phase at the end of sc:design | OPEN | https://github.com/IronbellyOrg/IronClaude/issues/603 |
| #575 | [FEATURE] Install and evaluate jev-pruner (HOLD: no live testing yet) | CLOSED | https://github.com/IronbellyOrg/IronClaude/issues/575 |
| #954 | [FEATURE] Keep each worker's return contract before its worktree is removed (superclaude contract keep) | OPEN | https://github.com/IronbellyOrg/IronClaude/issues/954 |
| #770 | [FEATURE] The watcher hands each claim to the coordinator, and results come back to it | OPEN | https://github.com/IronbellyOrg/IronClaude/issues/770 |
| #989 | [FEATURE] Outstanding-decision ledger: keep the owner's unresolved questions on disk and show only those | OPEN | https://github.com/IronbellyOrg/IronClaude/issues/989 |
| #980 | [BUG] Asks from terminals with no Orca Dispatch fail to reach the coordinator | OPEN | https://github.com/IronbellyOrg/IronClaude/issues/980 |
| #767 | Coordinator is compacting convrsation too often | OPEN | https://github.com/IronbellyOrg/IronClaude/issues/767 |
| #939 | [FEATURE] Make superclaude sweep run print a short result and stop the sweep report repeating the same text | OPEN | https://github.com/IronbellyOrg/IronClaude/issues/939 |
| #755 | Coordinator created multiple Orca Runs by default; find why, set a Run rule, compare one Run per project vs many | OPEN | https://github.com/IronbellyOrg/IronClaude/issues/755 |
| #771 | [FEATURE] Wire `/sc:closeout` and `/sc:worktrees` into the coordinator's finish, and give a "not done" result somewhere to go | OPEN | https://github.com/IronbellyOrg/IronClaude/issues/771 |

#1094 addresses the project-scope contract and explicitly assumes no sweep CLI change; #757 addresses an external sweep scheduler and excludes changing sweep probes. They are related, not confirmed duplicates. #1087 was checked: it is an unrelated pull request about command frontmatter, not an issue about project scope.
