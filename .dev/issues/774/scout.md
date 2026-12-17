# Scout report

- Mode: claim
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Claim

- Issue: #774
- url: https://github.com/IronbellyOrg/IronClaude/issues/774
- is_pull_request: false
- State: OPEN
- Assignees: ironbelly
- Current login: ironbelly
- Earlier claim comment ID: none
- Earlier accuracy-check comment ID: none
- Created at: 2026-11-24T18:28:15Z
- GitHub blocked by: #772, CLOSED, https://github.com/IronbellyOrg/IronClaude/issues/772. The dependency still appears in the API list despite being closed.
- Owner answers recorded in issue comments: retain design and use one docs-only change set; keep backlog requirements with a historical note. The December 2 owner-answer record says allow restart of a dead worker with positive Orca stall proof, no hourly limit and a limit of five restarts per worker; a sleeping worker is not dead and a stalled live worker waits for a person. It also assigns additional R38 and approver-rule wording to this issue, and says #772 owns c3 and c7 and the wait for #772 was lifted.

### Merged pull requests since creation

- Result truncated at the 200 limit: no (178 results). Date-based search includes earlier merges on the creation date. Full numbers, titles, merge times, URLs and changed files are in the captured command output: `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/f4243508-2d34-4861-b95b-8a2108d737b0/tool-results/bt2axagwn.txt`.

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| #1130 | feat(issue-pipeline): stage-claim check, one Full meaning and a corrected relaunch rule (issue 772) | 2026-12-03T13:01:10Z | `docs/designs/issue-watcher-status-pipelines.md`, `docs/designs/sc-issue-claim-pipeline-flag.md`, `docs/designs/sc-issue-command.md`, `docs/user-guide/commands.md`, `src/superclaude/cli/issue_pipeline/cli.py`, `src/superclaude/cli/issue_pipeline/stage_steps.py`, `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/commands/issue.md`, `src/superclaude/core/WORKER-CONTRACT.md`, `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`, `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, related tests and `.dev/` task artifacts; complete list in captured output. |
| All other results | See captured output | See captured output | See captured output |

PR #1130 says it aligned Full wording and corrected the relaunch rule; it leaves other docs saying the watcher always passes `--pipeline none` for #774. Its real watcher-claim checks remain unverified according to its body. Reconcile overlapping acceptance criteria against the merged changes rather than assuming all remain outstanding.

### Commits on the default branch since creation

- Fetched origin successfully. Complete `git log --since=2026-11-24T18:28:15Z --name-only origin/integration`, including commit details and changed files, is in `/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-Coordinator/f4243508-2d34-4861-b95b-8a2108d737b0/tool-results/bw1snd4j2.txt`.

| Commit | Changed files |
|---|---|
| See captured output | See captured output |

### First guesses

- Complexity: medium: Coordinated wording changes span multiple documents and a worker contract, with overlapping recently merged changes to reconcile.
- Type: feature: The issue is filed as a feature requesting a documentation refresh without behavior changes.
