# Scout report

- Mode: claim
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Claim

- Issue: #980
- url: https://github.com/IronbellyOrg/IronClaude/issues/980
- is_pull_request: false
- State: OPEN
- Assignees: none
- Current login: ironbelly
- Earlier claim comment ID: none
- Earlier accuracy-check comment ID: none
- Created at: 2026-12-01T05:40:23Z

### Merged pull requests since creation

- Result truncated at the 200 limit: no (57 results, including four merged earlier on the creation date because the search is date-granular).
- Full returned PR titles, timestamps, URLs and file lists: `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/f4243508-2d34-4861-b95b-8a2108d737b0/tool-results/b09tis50p.txt`. GitHub's returned file lists for individual PRs reaching 100 files may themselves be truncated; do not treat those lists as complete.
- PRs returned: #1079, #1075, #1072, #1071, #1070, #1068, #1067, #1064, #1063, #1060, #1058, #1056, #1055, #1054, #1052, #1048, #1046, #1044, #1039, #1038, #1036, #1035, #1033, #1032, #1031, #1029, #1028, #1027, #1025, #1024, #1021, #1020, #1019, #1018, #1017, #1016, #1015, #1014, #1012, #990, #988, #987, #986, #983, #982, #981, #979, #978, #977, #972, #969, #968, #967, #966, #965, #964, #960. The last four were merged before issue creation.

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| #1036 | Show settled workers with no contract read as their own group | 2026-12-02T02:01:41Z | `src/superclaude/cli/sweep/probes.py`, `src/superclaude/cli/sweep/report.py`, `tests/sweep/test_cli_contract.py`, `tests/sweep/test_report.py` (relevant selection) |
| #1017 | Add C9 handoff rules to launch prompt | 2026-12-01T11:43:27Z | `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`, `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, related tests (relevant selection) |
| #981 | Log-only worker-stop guard skeleton | 2026-12-01T07:18:32Z | `src/superclaude/hooks/hooks.json`, `src/superclaude/hooks/scripts/worker-stop-guard.sh`, hook tests (relevant selection) |
| #968 | Coordinator-owned worker start and handoff record | 2026-12-01T07:18:11Z | `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/hooks/scripts/launch-level-guard.sh`, `src/superclaude/skills/sc-issue-protocol/SKILL.md` (relevant selection; returned list reached 100) |

### Commits on the default branch since creation

- Full `git log --since=2026-12-01T05:40:23Z --name-only origin/integration` output, including all commit IDs and changed files: `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/f4243508-2d34-4861-b95b-8a2108d737b0/tool-results/bz468uk8b.txt`.

| Commit | Changed files |
|---|---|
| `f92edf984` | Sweep settled-worker classification and reporting; see full log above for exact paths. |
| `5a61fb743` | Issue launch handoff prompt and related tests; see full log above for exact paths. |
| `1c934c220` | Worker-stop guard skeleton and related tests; see full log above for exact paths. |

### First guesses

- Complexity: complex: the fix spans worker contracts, launch paths, coordinator delivery and safety-net polling, plus real end-to-end tests.
- Type: bug: real owner decisions and terminal prompts can fail to reach the coordinator or be treated as already answered.
