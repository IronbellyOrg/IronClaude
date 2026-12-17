# Scout report

- Mode: claim
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Claim

- Issue: #1210
- url: https://github.com/IronbellyOrg/IronClaude/issues/1210
- is_pull_request: false
- State: OPEN
- Assignees: ironbelly
- Current login: ironbelly
- Earlier claim comment ID: none
- Earlier accuracy-check comment ID: none
- Created at: 2026-12-04T16:08:34Z

### Merged pull requests since creation

- Result truncated at the 200 limit: no (66 returned; search is date-based and may include earlier merges on the creation date).
- The following are the PRs in the returned list touching sweep or asks paths. Other PRs and complete changed-file lists are in the captured full lookup: `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/9615084a-588d-47bf-b5df-b3194f226c9c/tool-results/bs7ezuh5i.txt`.

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| #1274 | fix(asks): find the project's Run when no Run is bound (issue 1263) | 2026-12-10T21:06:25Z | `src/superclaude/cli/asks/commands.py`, `src/superclaude/cli/asks/relay.py`, `tests/asks/test_run_discovery.py`, and other files in full lookup |
| #1211 | feat(sweep): write latest.json in place and put ask coverage in the sweep JSON (issue 757) | 2026-12-05T00:11:17Z | `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/observe/sweepfile.py`, `src/superclaude/cli/sweep/commands.py`, `src/superclaude/cli/sweep/report.py`, sweep and asks tests, and other files in full lookup |
| #1207 | feat(sweep): keep each worker's return contract before its worktree is removed | 2026-12-04T16:15:29Z | `src/superclaude/cli/sweep/classify.py`, `models.py`, `probes.py`, sweep tests, and other files in full lookup |

### Commits on the default branch since creation

The table lists commits touching the issue's sweep, asks and sweepfile paths and related tests. The complete unfiltered log is in `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/9615084a-588d-47bf-b5df-b3194f226c9c/tool-results/b6tp145yf.txt`.

| Commit | Changed files |
|---|---|
| 2bd8c1d3f | `src/superclaude/cli/asks/commands.py`, `tests/asks/test_run_discovery.py` |
| 9701f1c15 | `src/superclaude/cli/asks/commands.py`, `src/superclaude/cli/asks/relay.py`, `tests/asks/test_run_discovery.py` |
| 2459f63fb | `src/superclaude/cli/asks/commands.py`, `src/superclaude/cli/asks/relay.py`, `tests/asks/test_run_discovery.py` |
| 7fe2e84dc | `src/superclaude/cli/sweep/probes.py`, `tests/sweep/test_probes_allowlist.py` |
| 21f661224 | `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/sweep/models.py`, `src/superclaude/cli/sweep/probes.py`, `tests/asks/test_asks.py`, `tests/sweep/test_asks.py`, `tests/sweep/test_probes_allowlist.py` |
| 27931c3a1 | `src/superclaude/cli/sweep/commands.py`, `tests/sweep/test_cli_contract.py` |
| ea2e13d4c | Merge commit; no paths listed by the filtered log |
| 6544e37dc | `src/superclaude/cli/asks/relay.py`, `src/superclaude/cli/observe/sweepfile.py`, `src/superclaude/cli/sweep/commands.py`, `src/superclaude/cli/sweep/report.py`, `tests/asks/test_asks.py`, `tests/sweep/test_cli_contract.py`, `tests/sweep/test_readonly.py`, `tests/sweep/test_report.py` |

### First guesses

- Complexity: complex: The proposed engine changes scheduling, state and safety boundaries across two existing modules while requiring unchanged behavior.
- Type: feature: The issue requests a new shared engine and module interface.
