# Scout report

- Mode: claim
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Claim

- Issue: #1183
- url: https://github.com/IronbellyOrg/IronClaude/issues/1183
- is_pull_request: false
- State: OPEN
- Assignees: ironbelly
- Current login: ironbelly
- Earlier claim comment ID: none
- Earlier accuracy-check comment ID: none
- Created at: 2026-12-03T23:35:37Z

### Merged pull requests since creation

- Result truncated at the 200 limit: no (67 results for the date-based query; 23 merged after creation).
- Complete PR records including every changed file: `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/645713cf-ca31-4608-ae8b-4aac642bfa8c/tool-results/b4ahnwwm3.txt`. The date-based query also includes PRs merged earlier on the creation date; filter `mergedAt` against the timestamp above.

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| [#1181](https://github.com/IronbellyOrg/IronClaude/pull/1181) | Switch the claim to the evidence-based estimate and adopt the class figure | 2026-12-04T00:12:39Z | Relevant: `src/superclaude/cli/estimate/cli.py`, `estimate_table.py`, `rebuild.py`, `transcripts.py`; `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `data/estimate-table.json`, `refs/claim.md`, `refs/estimate.md`, `scripts/estimate_lookup.py`, `templates/issue-summary.md`; `tests/cli/test_estimate_registered.py`, `tests/estimate/test_estimate_table.py`, `test_estimator_status.py`, `test_rebuild.py`. Full paths and other changed files in the complete records above. |

Other post-creation merged PRs: #1204, #1202, #1201, #1200, #1198, #1197, #1196, #1195, #1194, #1193, #1192, #1191, #1190, #1187, #1186, #1185, #1184, #1182, #1180, #1179, #1178, #1176. Their titles, merge times, URLs and changed files are in the complete records above.

### Commits on the default branch since creation

- `git fetch origin` succeeded. Full `git log --since=2026-12-03T23:35:37Z --name-only origin/integration` output, including commit metadata and changed files: `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/645713cf-ca31-4608-ae8b-4aac642bfa8c/tool-results/b9b25fsem.txt`.
- A path-limited log for `scripts/estimate_lookup.py`, `src/superclaude/cli/estimate`, and `src/superclaude/skills/sc-issue-protocol` returned no commits in that interval on the fetched `origin/integration`. PR #1181 is merged according to GitHub; its presence on the specified branch is not established by that path-limited check.

### First guesses

- Complexity: complex: Several estimator and claim-routing follow-ups span code, tests, evidence, and owner decisions.
- Type: bug: The issue identifies incorrect claim routing and misleading estimator output.
