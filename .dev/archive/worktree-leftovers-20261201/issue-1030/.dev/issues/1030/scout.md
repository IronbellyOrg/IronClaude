# Scout report

- Mode: claim
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Claim

- Issue: #1030
- url: https://github.com/IronbellyOrg/IronClaude/issues/1030
- is_pull_request: false
- State: OPEN
- Assignees: none
- Current login: ironbelly
- Earlier claim comment ID: none
- Earlier accuracy-check comment ID: none
- Created at: 2026-12-01T19:40:25Z

### Merged pull requests since creation

- Result truncated at the 200 limit: no (35 returned for the creation date; 9 merged after the creation timestamp).
- Full changed-file lists, including task artifacts, are in `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/f4243508-2d34-4861-b95b-8a2108d737b0/tool-results/bxuys9126.txt`; the table summarizes paths.

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| [#1033](https://github.com/IronbellyOrg/IronClaude/pull/1033) | docs(issue-890): mark the issue 890 reference files as local-only | 2026-12-01T21:52:01Z | `.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-083009/source.md`, `.dev/troubleshoot/bug-wonsol-severity-recall-numerator-20261201082802/remediation-source.md` |
| [#1032](https://github.com/IronbellyOrg/IronClaude/pull/1032) | feat(issue-templates): three issue template tiers, rule 10 by tier, and rewritten /sc:issue templates (#921) | 2026-12-01T21:37:21Z | Issue templates and protocol under `src/superclaude/`, related tests, documentation, changelog and task artifacts; full paths in capture. |
| [#1031](https://github.com/IronbellyOrg/IronClaude/pull/1031) | feat(issue-watch): alert on three bad cycles, read the audit tail in status, add the shadow check | 2026-12-01T21:35:54Z | `src/superclaude/cli/issue_watch/`, `tests/issue_watch/`, watcher documentation and task artifacts; full paths in capture. |
| [#1029](https://github.com/IronbellyOrg/IronClaude/pull/1029) | feat(issue-pipeline): worker brief gets Secrets, Issue line, Regression gate and round block; closeout audit flags a merged closing PR with items left | 2026-12-01T21:29:48Z | `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, `src/superclaude/skills/sc-closeout-protocol/SKILL.md`, `src/superclaude/skills/sc-closeout-protocol/refs/result.md`, `src/superclaude/skills/sc-closeout-protocol/refs/settle.md`, `tests/skills/test_closeout_protocol.py`, worker brief and other paths in capture. |
| [#1027](https://github.com/IronbellyOrg/IronClaude/pull/1027) | docs(issue-watcher): record the permission mode per session kind and drop the second-approver rule (issue 818, W10) | 2026-12-01T21:11:31Z | `docs/designs/issue-pipeline-fu1.md`, `docs/designs/issue-watcher-setup.md`, `docs/designs/issue-watcher.md`, task artifacts in capture. |
| [#1014](https://github.com/IronbellyOrg/IronClaude/pull/1014) | docs(eval): plan the blocking-recall numerator fix and joint-report input notes (issue 890) | 2026-12-01T21:10:25Z | Task and troubleshooting files; full paths in capture. |
| [#1012](https://github.com/IronbellyOrg/IronClaude/pull/1012) | feat(coordinator): post-merge finish rule, worktrees route, rule tests and the archive fix (issue 771) | 2026-12-01T21:09:26Z | Coordinator documentation, worktree command, worker contract, tests and task artifacts; full paths in capture. |
| [#1025](https://github.com/IronbellyOrg/IronClaude/pull/1025) | feat(plugin): ship the closeout command and skill in the plugin as byte copies (issue 970) | 2026-12-01T20:19:24Z | `plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, other plugin closeout files, documentation and tests; full paths in capture. |
| [#1024](https://github.com/IronbellyOrg/IronClaude/pull/1024) | docs(issue-916): correct the text made stale by moving the 12 sonnet agents to tier 1b | 2026-12-01T20:19:20Z | Model alias documentation, cleanup-audit and issue protocol files, tests and task artifacts; full paths in capture. |

### Commits on the default branch since creation

The requested `git log --since=2026-12-01T19:40:25Z --name-only origin/integration` was run after fetching origin. Merge commits have no paths in this default log output; complete non-merge commit paths can be retrieved with the same command. The specified branch is integration.

| Commit | Changed files |
|---|---|
| 2ebda77ef29863df13af0d70521417173c63622a, b5ce4122dff9fa62fdab66e96c60f26245735254, 3750b930585efceac118a6bfd30bf59e4c09eec7, 0396f87bc573f3c36eeaf0b6bf4a35489fcbfa70 | Merge commits #1033, #1032, #1031, #1029; no paths shown by default log. |
| 0084c215a1dfba47e6e74d42827163686e924158 | `src/superclaude/core/ISSUE-TIERS.md`, `tests/cli/test_issue_body_templates.py` |
| 57d6a5b8cee8d8f34af5402d31e25b20231ca41c, 586af64149e2432b8f3a2210706d94b114214bb4 | The two #1033 paths listed above. |
| d5a99a088b2e02184f8bd9056bd2d05ac1f163e5 | Issue template source, docs, tests and task artifacts; see #1032 capture. |
| 51fc6270156bf7cb090c991ecc562a51bb6bcb80, 4816e3f4f732e5915517f278e72dc1a766df300c, 16c5afe1157ced954fb2b300d288530bb81fbd32, 033a825272cd0763d42a272c806c72c7f3879575, 3b42fa07ed611019beb9016c684ce54eaeff5bee | Merge commits #1027, #1014, #1012, #1025, #1024; no paths shown by default log. |
| d18ac00e139d98a53812c272bc530d1e1297ecbc, 6bf6a56c1f9a297e7a48f868fa1841aaa070facd | `docs/designs/issue-watcher-setup.md` |
| 91622c30729b624c35afdb307ef67753ef5f7483 | Merge commit; no paths shown by default log. |
| 863fb2d6cef45ffe7eaff214fbeab2996a382491 | Watcher source, docs, tests and task artifacts; see #1031 capture. |

### First guesses

- Complexity: complex: guarding all applicable steps requires coordinating interfaces, ordering, contracts and regression tests across the closeout flow.
- Type: bug: direct closeout invocations can incorrectly proceed for an unmerged pull request.
