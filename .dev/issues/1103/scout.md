# Scout report

- Mode: claim
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Claim

- Issue: #1103
- url: https://github.com/IronbellyOrg/IronClaude/issues/1103
- is_pull_request: false
- State: OPEN
- Assignees: none
- Current login: ironbelly
- Earlier claim comment ID: 7355036851 (issue #1094, comment 1094#issuecomment-7355036851)
- Earlier accuracy-check comment ID: 7355036057 (issue #1094, comment 1094#issuecomment-7355036057)
- Created at: 2026-12-02T21:03:42Z

### Merged pull requests since creation

Search window: merged:>=2026-12-02 (issue created 2026-12-02T21:03:42Z); 32 PRs merged that day, of which these touch the sweep code, the sweep skill/command, WORKER-CONTRACT.md or HOW-WE-WORK.md. PR #1100 merged 20:53:40Z, ten minutes before issue creation, and is the direct source of the WC-19 rule this issue implements, so it is listed for context.

- Result truncated at the 200 limit: no

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| #1100 | feat(coordination): coordinators read only their own project (#1094) | 2026-12-02T20:53:40Z | src/superclaude/core/WORKER-CONTRACT.md, src/superclaude/core/HOW-WE-WORK.md, plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md |
| #1036 | feat(sweep): show settled workers with no contract read as their own group | 2026-12-02T02:01:41Z | src/superclaude/cli/sweep/probes.py, src/superclaude/cli/sweep/report.py, src/superclaude/commands/sweep.md |
| #1066 | feat(issue-watch): claim a Ready issue with no --stage (issue 1057) | 2026-12-02T16:40:45Z | src/superclaude/core/WORKER-CONTRACT.md |
| #1065 | feat(coordination): peer-first read-only question rule (WC-18) and tests (#725) | 2026-12-02T17:56:46Z | src/superclaude/core/WORKER-CONTRACT.md, src/superclaude/core/HOW-WE-WORK.md, plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md |

No PR merged after 2026-12-02T21:03:42Z (all 32 same-day merges precede the issue's creation except none after it; latest is #1100 at 20:53:40Z).

### Commits on the default branch since creation

| Commit | Changed files |
|---|---|
| none | git log --since=2026-12-02T21:03:42Z origin/integration is empty (fetched from origin) |

### First guesses

- Complexity: medium: a filter across probes.collect, commands.py flags, report.py and contract/docs updates with a two-project fixture test — more than a one-file fix, less than a cross-cutting redesign.
- Type: feature: the issue asks for new filtering capability and a new flag surface in the sweep CLI, labelled [FEATURE]/enhancement.
