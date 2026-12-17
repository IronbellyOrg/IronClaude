# Scout report

- Mode: claim
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Claim

- Issue: #733
- url: https://github.com/IronbellyOrg/IronClaude/issues/733
- is_pull_request: false
- State: OPEN
- Assignees: clayphi
- Current login: ironbelly
- Earlier claim comment ID: none
- Earlier accuracy-check comment ID: none
- Created at: 2026-11-23T02:50:06Z

### Merged pull requests since creation

- Result truncated at the 200 limit: yes
- Selected related results below concern return contracts; truncation means older relevant PRs may be absent. The follow-up lookup timed out; details below come from the successful first lookup.

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| #1207 | Keep each worker's return contract before its worktree is removed | 2026-12-04T16:15:29Z | src/superclaude/cli/contract.py, src/superclaude/cli/main.py, src/superclaude/cli/sweep/classify.py, src/superclaude/cli/sweep/models.py, src/superclaude/cli/sweep/probes.py, src/superclaude/core/WORKER-CONTRACT.md, tests/cli/test_contract_keep.py, tests/skills/test_worker_contract.py, tests/sweep/test_classify.py, tests/sweep/test_probes_allowlist.py, tests/sweep/test_readonly.py, tests/sweep/test_report.py; also task files |
| #1200 | Reviewed plan for issue 954, keep each worker's return contract | 2026-12-04T07:31:35Z | task files |
| #1139 | Print the return contract block last | 2026-12-03T15:28:17Z | task files |
| #945 | Resolve a relative return-contract.yaml path against the worker's worktree | 2026-11-30T02:50:35Z | src/superclaude/cli/sweep/classify.py, src/superclaude/cli/sweep/models.py, src/superclaude/cli/sweep/probes.py, tests/sweep/test_classify.py, tests/sweep/test_probes_allowlist.py |

### Commits on the default branch since creation

Selected relevant commits; the full log contains many other changes.

| Commit | Changed files |
|---|---|
| bc58154d6 | src/superclaude/cli/contract.py, src/superclaude/cli/main.py, src/superclaude/cli/sweep/classify.py, src/superclaude/cli/sweep/models.py, src/superclaude/cli/sweep/probes.py, src/superclaude/core/WORKER-CONTRACT.md, related tests and task files (PR #1207) |
| e99b828ff | Reviewed-plan task files for keeping return contracts |
| 7a41b2a67 | Coordinator task files for printing the return contract last |

### First guesses

- Complexity: complex: The feature spans plan-review gating, unattended execution, returned statuses, validation and contract writing.
- Type: feature: The issue requests a new unattended mode and associated flags and helper.
