# Scout report

- Mode: claim
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Claim

- Issue: #1108
- url: https://github.com/IronbellyOrg/IronClaude/issues/1108
- is_pull_request: false
- State: OPEN
- Assignees: ironbelly
- Current login: ironbelly
- Earlier claim comment ID: none
- Earlier accuracy-check comment ID: none
- Created at: 2026-12-02T23:26:05Z

### Merged pull requests since creation

- Result truncated at the 200 limit: no (93 returned for the date search, 60 merged after creation).
- The table highlights overlapping changes; other merged PRs are listed below. Paths omit `.dev/`. The GitHub file lists can be incomplete: #1107 returned only `.dev/` paths, so its code files cannot be inferred from that response.

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| #1107 | Refuse a feature claim whose steps skip brainstorm and design | 2026-12-03T15:30:10Z | No non-.dev paths returned; file list may be incomplete |
| #1125 | Approve amendment A5, open level full-submit | 2026-12-03T11:53:14Z | src/superclaude/cli/issue_pipeline/handoff.py; src/superclaude/skills/sc-issue-protocol/refs/claim.md; tests/issue_pipeline/test_handoff_cli.py; tests/skills/test_worker_contract.py and related files |
| #1130 | Stage-claim check, one Full meaning and corrected relaunch rule | 2026-12-03T13:01:10Z | src/superclaude/skills/sc-issue-protocol/refs/claim.md, refs/chains.md, templates/launch-prompt.md; tests/skills/test_issue_protocol.py; src/superclaude/cli/issue_pipeline/ and related tests |
| #1149 | Correct stale A5 sentences | 2026-12-03T15:30:39Z | src/superclaude/skills/sc-issue-protocol/refs/claim.md; tests/skills/test_issue_protocol.py; src/superclaude/core/WORKER-CONTRACT.md |
| #1161 | Bind full-submit pushes to issue branch | 2026-12-03T17:54:12Z | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py; src/superclaude/hooks/scripts/; tests/hooks/; tests/skills/test_issue_orca_worktree.py |
| #1181 | Evidence-based claim estimate | 2026-12-04T00:12:39Z | src/superclaude/skills/sc-issue-protocol/refs/claim.md; src/superclaude/cli/estimate/; tests/estimate/ |
| #952 | Require fresh integration-protecting guard | 2026-12-03T08:13:48Z | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py; src/superclaude/hooks/scripts/launch-level-guard.sh; tests/skills/test_issue_orca_worktree.py |

Other merged PRs: #1195, #1194, #1193, #1192, #1191, #1190, #1187, #1186, #1185, #1184, #1182, #1180, #1179, #1178, #1177, #1176, #1175, #1167, #1166, #1165, #1164, #1160, #1156, #1151, #1148, #1146, #1145, #1139, #1137, #1136, #1135, #1134, #1133, #1132, #1131, #1129, #1128, #1127, #1126, #1124, #1123, #1122, #1121, #1119, #1117, #1116, #1114, #1113, #1111, #1110, #1109, #1106, #1073. Their returned non-.dev paths cover documentation, watcher, coordinator, observer, sweep, agent and test areas; some returned no non-.dev paths.

### Commits on the default branch since creation

`git fetch origin` succeeded. The requested log produced a large history covering watcher, coordinator, agents, tests, documentation and task artifacts; examples are below. A path-filtered log for the five issue-listed files returned no commits. Do not infer that merged PRs did not touch those files: git commit timestamps and PR merge timestamps are different filters, and branch reachability needs checking.

| Commit | Changed files |
|---|---|
| 262627a14 | docs/designs/issue-watcher-setup.md |
| a9926e5ba | docs/designs/issue-watcher-setup.md |
| f55e9dbec | docs/designs/issue-watcher-setup.md and task artifacts |

### First guesses

- Complexity: complex: Multiple findings span enforcement, tests and documentation, including a design decision and coordinator pre-start path.
- Type: bug: The issue describes route-floor enforcement gaps and incorrect tests and wording.
