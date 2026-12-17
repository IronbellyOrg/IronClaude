# Scout report

- Mode: claim
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Claim

- Issue: #954
- url: https://github.com/IronbellyOrg/IronClaude/issues/954
- is_pull_request: false
- State: OPEN
- Assignees: ironbelly
- Current login: ironbelly
- Earlier claim comment ID: none
- Earlier accuracy-check comment ID: none
- Created at: 2026-11-30T20:14:46Z

### Merged pull requests since creation

- Result truncated at the 200 limit: no (140 returned, including same-date results before the exact creation time). Initial lookup timed out; retry succeeded.
- Relevant selection below; full returned list, including titles, times, URLs and non-`.dev/` paths, is in `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/f4243508-2d34-4861-b95b-8a2108d737b0/tool-results/bbnsigrxf.txt`. The table is not exhaustive.

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| #1178 | Sweep latest.json with history and observer integration | 2026-12-03T23:49:04Z | src/superclaude/cli/sweep/commands.py, src/superclaude/cli/sweep/report.py, tests/sweep/test_cli_contract.py, tests/sweep/test_readonly.py, tests/sweep/test_report.py, observer files |
| #1177 | Stop sends and advances for a changed issue | 2026-12-03T23:28:56Z | src/superclaude/core/WORKER-CONTRACT.md, tests/skills/test_worker_contract.py, docs/designs/issue-watcher-status-pipelines.md |
| #1165 | Write standing orders into worker contract | 2026-12-03T19:33:58Z | src/superclaude/core/WORKER-CONTRACT.md, coordinator protocol files, tests/skills/test_worker_contract.py |
| #1135 | Validate worker contracts in the sweep | 2026-12-03T13:17:56Z | src/superclaude/cli/sweep/classify.py, models.py, probes.py, report.py; tests/sweep/test_classify.py, test_probes_allowlist.py, test_report.py |
| #1124 | Add coordinator protocol skeleton | 2026-12-03T14:56:47Z | src/superclaude/core/WORKER-CONTRACT.md, src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md, other coordinator protocol files |
| #1119 | Read only the project of sweep root | 2026-12-03T08:20:26Z | src/superclaude/cli/sweep/commands.py, models.py, probes.py, report.py, scope.py; src/superclaude/core/WORKER-CONTRACT.md; tests/sweep/ |
| #1036 | Show settled workers with no contract read as their own group | 2026-12-02T02:01:41Z | src/superclaude/cli/sweep/probes.py, report.py; tests/sweep/test_cli_contract.py, test_report.py; src/superclaude/commands/sweep.md |
| #1012 | Post-merge finish rule and worktrees route | 2026-12-01T21:09:26Z | src/superclaude/core/WORKER-CONTRACT.md, src/superclaude/commands/worktrees.md, tests/skills/test_worker_contract.py, related documentation and tests |

### Commits on the default branch since creation

`git fetch origin` succeeded. The full `git log --since=2026-11-30T20:14:46Z --name-only origin/integration` output is large and is retained at `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/f4243508-2d34-4861-b95b-8a2108d737b0/tool-results/blo2umkqj.txt`. It includes changes across documentation and task artifacts. A path-limited log of the sweep, worker contract, sweep tests and `.gitignore` returned no matching commits on this branch; the merged PR list above is not restricted to the default branch.

| Commit | Changed files |
|---|---|
| 262627a14 | docs/designs/issue-watcher-setup.md |
| a9926e5ba | docs/designs/issue-watcher-setup.md |
| f55e9dbec | docs/designs/issue-watcher-setup.md and task artifacts |

### First guesses

- Complexity: complex: New command, trust validation, sweep changes and worktree lifecycle span multiple components and tests.
- Type: feature: The issue requests a new contract retention command and read-only fallback.
