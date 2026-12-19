# Scout report

- Mode: claim
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Claim

- Issue: #1010
- url: https://github.com/IronbellyOrg/IronClaude/issues/1010
- is_pull_request: false
- State: OPEN
- Assignees: ironbelly
- Current login: ironbelly
- Earlier claim comment ID: none
- Earlier accuracy-check comment ID: none
- Created at: 2026-12-01T08:20:18Z
- Project Status: Research
- Project Pipeline: Full Submit

### Merged pull requests since creation

- Result truncated at the 200 limit: no (48 results, date-inclusive search).
- Complete PR numbers, titles, merge times, URLs and changed paths are in the raw lookup output: `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/f4243508-2d34-4861-b95b-8a2108d737b0/tool-results/b1bm57ww0.txt`. The date-inclusive search can include merges before the issue's creation time.

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| All 48 | See full lookup output above | See full lookup output above | See full lookup output above |

### Commits on the default branch since creation

The requested comparison branch is `origin/integration`; `git fetch origin` succeeded before the log. Complete commit IDs and changed paths from `git log --since=2026-12-01T08:20:18Z --name-only origin/integration` are in `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/f4243508-2d34-4861-b95b-8a2108d737b0/tool-results/bjiebnexa.txt`.

| Commit | Changed files |
|---|---|
| All since creation | See full log output above |

### First guesses

- Complexity: complex: the conditional proven-design route crosses the shared panel core and blind-scored evaluation, though the current inventory suggests the shorter none-proven path.
- Type: feature: the issue asks to incorporate and evaluate proven designs, or close with an inventory-backed finding.

### Dependencies and owner decisions

- RP-3, #1000, PR #1064: the inventory at `.dev/research/review-panel-unify/rp-3-tasklist-experiment-inventory.md` is currently only on `origin/ironbelly/issue-1000`, not integration. Its counted experiments are 0 proven, 9 not proven, 1 untested; three older background rows are excluded. RP-13 says to close none proven with the inventory link and class counts if this remains true. This is a branch finding, not a merged result.
- RP-4, #1001, PR #1067: `.dev/research/review-panel-unify/rp-4-unification-plan.md` is only on `origin/ironbelly/issue-1001`. Section 6.3 names the RP-3 inventory as the durable place, leaves existing evidence read-only, and routes any proven design into the shared core followed by a G-Q2 re-test against 16 defects. If a proven design requires a tasklist host, ask D4 again.
- Parent #992 D4-a, owner words “D4-A Drop it”, 2026-12-02: tasklist is not a panel caller; its designs enter through RP-3 and RP-13, not discarded.
- D7-a, owner words “D7-A”, 2026-12-02: quality evaluations use the existing hand-run rig now and #487 later.
- D8-a, owner words “D8-A”, 2026-12-02: the headless-Claude backlog rule covers #487 only; hand-run rig and reflect live runs are allowed. These answers do not themselves start a run.
- Conditional proven-design re-tests use live models and cost money. The none-proven route needs no such re-test. For any G-Q2 run, the issue requires regrading the 44-defect ledger, fixing the rule, bar and minimum detectable effect beforehand, blind scoring, and excluding unserved, substituted or unknown served models.
- The issue requires RP-12/#1009 closed with its gate and its PR merged into integration before proceeding. PR #1074 was open at lookup, so this prerequisite is not established; do not treat a branch-only plan as a completed prior step.

### Open branch-only pull requests

At lookup, each of these PRs was OPEN, with its PR changes on its named branch rather than merged into integration: #1074 / #1009 `ironbelly/issue-1009`; #1073 / #1007 `ironbelly/issue-1007`; #1072 / #1006 `ironbelly/issue-1006`; #1071 / #1004 `ironbelly/issue-1004`; #1070 / #1003 `ironbelly/issue-1003`; #1068 / #1002 `ironbelly/issue-1002`; #1067 / #1001 `ironbelly/issue-1001`; #1064 / #1000 `ironbelly/issue-1000`. The full open-PR lookup, including all changed paths, is `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/f4243508-2d34-4861-b95b-8a2108d737b0/tool-results/b58elh6a8.txt`. Open state alone does not prove that no individual changed file exists independently on integration.
