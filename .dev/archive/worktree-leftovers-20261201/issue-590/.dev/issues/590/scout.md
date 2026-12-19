# Scout report

- Mode: claim
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Claim

- Issue: #590
- url: https://github.com/IronbellyOrg/IronClaude/issues/590
- is_pull_request: false
- State: OPEN
- Assignees: ironbelly
- Current login: ironbelly
- Earlier claim comment ID: none
- Earlier accuracy-check comment ID: none
- Created at: 2026-11-17T07:08:37Z

### Merged pull requests since creation

- Result truncated at the 200 limit: no (182 results in count-only lookup). The full lookup with files failed twice with `unexpected end of JSON input`; the filtered retry succeeded. The rows below are sweep-relevant, not a complete PR inventory. Date search includes the whole creation date; #579 predates creation.

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| #948 | Markdown-bracket contract paths and removed-worktree reason | 2026-11-30T19:12:40Z | src/superclaude/cli/sweep/models.py, src/superclaude/cli/sweep/probes.py, tests/sweep/test_probes_allowlist.py |
| #945 | Resolve relative contract paths | 2026-11-30T02:50:35Z | src/superclaude/cli/sweep/classify.py, src/superclaude/cli/sweep/models.py, src/superclaude/cli/sweep/probes.py, tests/sweep/test_classify.py, tests/sweep/test_probes_allowlist.py |
| #937 | Classify finished workers and read large Runs in full | 2026-11-29T12:44:57Z | src/superclaude/cli/sweep/classify.py, src/superclaude/cli/sweep/probes.py, src/superclaude/cli/sweep/report.py, tests/sweep/test_classify.py, tests/sweep/test_probes_allowlist.py, tests/sweep/test_report.py; also task records and artifacts |
| #579 | Restore working class with real Orca names | 2026-11-17T00:29:45Z | src/superclaude/cli/sweep/classify.py, src/superclaude/cli/sweep/models.py, src/superclaude/cli/sweep/probes.py, tests/sweep/test_classify.py, tests/sweep/test_cli_contract.py, tests/sweep/test_probes_allowlist.py; also task records, fixtures and design documentation; predates issue creation |

### Commits on the default branch since creation

- Full `git log --since=2026-11-17T07:08:37Z --name-only origin/integration` output was saved by the tool harness to `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/c7028013-f26f-4add-8af8-4c3e42eaf635/tool-results/b1gpxeede.txt`. The following rows are the sweep-source subset, not all commits.

| Commit | Changed files |
|---|---|
| 12e440692 | src/superclaude/cli/sweep/probes.py |
| 4b9720f20 | src/superclaude/cli/sweep/models.py |
| 985aa5be1, ab149ad47, 54059737f, 7799f0842 | src/superclaude/cli/sweep/models.py, src/superclaude/cli/sweep/probes.py |
| 381045fc1 | src/superclaude/cli/sweep/classify.py, src/superclaude/cli/sweep/models.py, src/superclaude/cli/sweep/probes.py |
| 663a80a0a | src/superclaude/cli/sweep/probes.py |
| fceddeb72 | src/superclaude/cli/sweep/classify.py, src/superclaude/cli/sweep/probes.py, src/superclaude/cli/sweep/report.py |
| f07f6d966, cbab5d757 | src/superclaude/cli/sweep/ledger.py |
| f71fed3a8 | src/superclaude/cli/sweep/commands.py, src/superclaude/cli/sweep/ledger.py, src/superclaude/cli/sweep/models.py, src/superclaude/cli/sweep/report.py |

### First guesses

- Complexity: medium: The issue needs evidence, classification and collection checks, and a live before/after comparison; subsequent fixes require verification against its acceptance criteria.
- Type: bug: The reported sweep fails to classify most sessions usefully.
