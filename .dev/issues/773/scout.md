# Scout report

- Mode: claim
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Claim

- Issue: #773
- url: https://github.com/IronbellyOrg/IronClaude/issues/773
- is_pull_request: false
- State: OPEN
- Assignees: ironbelly
- Current login: ironbelly
- Earlier claim comment ID: none
- Earlier accuracy-check comment ID: none
- Created at: 2026-11-24T18:27:54Z

### Merged pull requests since creation

- Result truncated at the 200 limit: yes. The successful response reached 200; an initial attempt and a later retry returned HTTP 502. This table summarizes selected relevant PRs from that response, not the complete list. Paths are selected relevant non-`.dev/` files.

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| [#1191](https://github.com/IronbellyOrg/IronClaude/pull/1191) | Read-only watcher SLO | 2026-12-04T03:06:32Z | src/superclaude/cli/issue_watch/audit.py, src/superclaude/cli/issue_watch/cli.py, src/superclaude/cli/issue_watch/cycle.py |
| [#1181](https://github.com/IronbellyOrg/IronClaude/pull/1181) | Evidence-based claim estimate | 2026-12-04T00:12:39Z | src/superclaude/skills/sc-issue-protocol/SKILL.md, src/superclaude/skills/sc-issue-protocol/refs/claim.md, src/superclaude/skills/sc-issue-protocol/refs/estimate.md, src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py |
| [#1130](https://github.com/IronbellyOrg/IronClaude/pull/1130) | Stage-claim check and corrected relaunch | 2026-12-03T13:01:10Z | src/superclaude/commands/issue.md, src/superclaude/skills/sc-issue-protocol/SKILL.md, src/superclaude/skills/sc-issue-protocol/refs/claim.md, src/superclaude/cli/issue_pipeline/stage_steps.py |
| [#1125](https://github.com/IronbellyOrg/IronClaude/pull/1125) | Open full-submit level | 2026-12-03T11:53:14Z | src/superclaude/commands/issue.md, src/superclaude/skills/sc-issue-protocol/refs/claim.md, src/superclaude/cli/issue_pipeline/brief.py, src/superclaude/cli/issue_pipeline/handoff.py |
| [#1066](https://github.com/IronbellyOrg/IronClaude/pull/1066) | Claim a Ready issue without stage | 2026-12-02T16:40:45Z | src/superclaude/cli/issue_pipeline/claim_status.py, src/superclaude/cli/issue_pipeline/complete.py, src/superclaude/cli/issue_watch/cycle.py, src/superclaude/skills/sc-issue-protocol/refs/claim.md |
| [#1032](https://github.com/IronbellyOrg/IronClaude/pull/1032) | Rewrite issue template tiers | 2026-12-01T21:37:21Z | src/superclaude/commands/issue.md, src/superclaude/skills/sc-issue-protocol/SKILL.md, src/superclaude/skills/sc-issue-protocol/refs/create.md |
| [#968](https://github.com/IronbellyOrg/IronClaude/pull/968) | Coordinator-owned worker start and handoff | 2026-12-01T07:18:11Z | src/superclaude/cli/issue_pipeline/handoff.py, src/superclaude/commands/issue.md, src/superclaude/skills/sc-issue-protocol/SKILL.md |
| [#967](https://github.com/IronbellyOrg/IronClaude/pull/967) | Check existing issues before create | 2026-12-01T06:42:41Z | src/superclaude/commands/issue.md, src/superclaude/skills/sc-issue-protocol/refs/create.md, src/superclaude/skills/sc-issue-protocol/refs/labels.md |
| [#938](https://github.com/IronbellyOrg/IronClaude/pull/938) | Release worker requires live approval row | 2026-11-29T14:05:22Z | src/superclaude/cli/issue_pipeline/cli.py, src/superclaude/cli/issue_pipeline/release.py, src/superclaude/cli/issue_pipeline/stage_predicates.py |
| [#850](https://github.com/IronbellyOrg/IronClaude/pull/850) | Stop claim on open blocker | 2026-11-25T22:37:05Z | src/superclaude/commands/issue.md, src/superclaude/skills/sc-issue-protocol/SKILL.md, src/superclaude/skills/sc-issue-protocol/refs/claim.md |

### Commits on the default branch since creation

`git fetch origin` succeeded. The full default-branch log is large; these are selected relevant changes, not a complete list.

| Commit | Changed files |
|---|---|
| 1f9c5aac7, bc5a7a435 | src/superclaude/skills/sc-issue-protocol/SKILL.md, refs/claim.md, refs/estimate.md, scripts/estimate_lookup.py; claim estimates |
| 86d3cfa21 | src/superclaude/commands/issue.md, src/superclaude/skills/sc-issue-protocol/refs/claim.md, src/superclaude/cli/issue_pipeline/stage_steps.py; stage claim |
| 83eaa6b7b | src/superclaude/cli/issue_pipeline/claim_status.py, complete.py, src/superclaude/cli/issue_watch/cycle.py, src/superclaude/skills/sc-issue-protocol/refs/claim.md; Ready claims |
| 6131cce2d | src/superclaude/commands/issue.md, src/superclaude/skills/sc-issue-protocol/refs/create.md, refs/labels.md; related issue lookup |
| 92337992f | src/superclaude/cli/issue_pipeline/claim_status.py, complete.py, src/superclaude/cli/issue_watch/cycle.py, src/superclaude/skills/sc-issue-protocol/refs/claim.md; Status movement |
| c739bc035 | src/superclaude/cli/issue_pipeline/release.py, stage_predicates.py; release approval |

The issue comment of 2026-12-02 records that the owner said an agent may assign, add the trigger label, and set Status and Pipeline on the owner's chat yes; Approved remains the owner's own step. The whole-chain review is folded into #777; project/field IDs and non-admin write permissions remain open according to that comment.

### First guesses

- Complexity: medium: The proposal affects multiple issue-protocol steps and GitHub Project writes, with configuration and permission dependencies.
- Type: feature: It proposes new watcher setup behavior in the issue command.
