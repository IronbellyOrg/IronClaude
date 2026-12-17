# Scout report

- Mode: claim
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Claim

- Issue: #1143
- url: https://github.com/IronbellyOrg/IronClaude/issues/1143
- is_pull_request: false
- State: OPEN
- Assignees: none
- Current login: ironbelly
- Earlier claim comment ID: none
- Earlier accuracy-check comment ID: none
- Created at: 2026-12-03T13:38:24Z
- Blocked by: none (dependency API returned an empty list)

### Merged pull requests since creation

- Result truncated at the 200 limit: no (27 results for the creation date; one merged after the creation timestamp)

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| [#1136](https://github.com/IronbellyOrg/IronClaude/pull/1136) | feat(closeout): refuse token-shaped strings in the closeout text gate (issue 802) | 2026-12-03T13:50:34Z | `.dev/reflect/pre-issueSummary-20261203121800/REPORT.md`, `.dev/reflect/pre-issueSummary-20261203121800/artifacts/calibration.md`, `.dev/reflect/pre-issueSummary-20261203121800/artifacts/evidence-validation.md`, `.dev/reflect/pre-issueSummary-20261203121800/artifacts/input-snapshot.txt`, `.dev/reflect/pre-issueSummary-20261203121800/rereview-1-report.md`, `.dev/reflect/pre-issueSummary-20261203121800/reviewer-briefs/rereview-1.md`, `.dev/reflect/pre-issueSummary-20261203121800/reviewer-briefs/reviewer-1.md`, `.dev/reflect/pre-issueSummary-20261203121800/reviewer-briefs/reviewer-2.md`, `.dev/reflect/pre-issueSummary-20261203121800/reviewer-cards/reviewer-1-card.md`, `.dev/reflect/pre-issueSummary-20261203121800/reviewer-cards/reviewer-2-card.md`, `.dev/tasks/archive/TASK-WF-issueSummary-20261203-121323/TASK-WF-issueSummary-20261203-121323.md`, `.dev/tasks/archive/TASK-WF-issueSummary-20261203-121323/artifacts/archive-undo.txt`, `.dev/tasks/archive/TASK-WF-issueSummary-20261203-121323/artifacts/codegraph-grounding.md`, `.dev/tasks/archive/TASK-WF-issueSummary-20261203-121323/return-contract.yaml`, `.dev/tasks/archive/TASK-WF-issueSummary-20261203-121323/source.md`, `.dev/tasks/archive/TASK-WF-issueSummary-20261203-122240/TASK-WF-issueSummary-20261203-122240.md`, `.dev/tasks/archive/TASK-WF-issueSummary-20261203-122240/artifacts/archive-undo.txt`, `.dev/tasks/archive/TASK-WF-issueSummary-20261203-122240/return-contract.yaml`, `.dev/tasks/archive/TASK-WF-issueSummary-20261203-122240/source.md`, `.dev/tasks/done/TASK-WF-issueSummary-20261203-122652/TASK-WF-issueSummary-20261203-122652.md`, `.dev/tasks/done/TASK-WF-issueSummary-20261203-122652/artifacts/codegraph.md`, `.dev/tasks/done/TASK-WF-issueSummary-20261203-122652/artifacts/old-plan.md`, `.dev/tasks/done/TASK-WF-issueSummary-20261203-122652/artifacts/plan.diff`, `.dev/tasks/done/TASK-WF-issueSummary-20261203-122652/artifacts/prior-findings.md`, `.dev/tasks/done/TASK-WF-issueSummary-20261203-122652/artifacts/retries/T1/notes.md`, `.dev/tasks/done/TASK-WF-issueSummary-20261203-122652/artifacts/retries/T1/prompt-1-1.md`, `.dev/tasks/done/TASK-WF-issueSummary-20261203-122652/artifacts/retries/T1/q0-head`, `.dev/tasks/done/TASK-WF-issueSummary-20261203-122652/artifacts/retries/T2/prompt-2-1.md`, `.dev/tasks/done/TASK-WF-issueSummary-20261203-122652/artifacts/retries/T2/q0-head`, `.dev/tasks/done/TASK-WF-issueSummary-20261203-122652/artifacts/retries/T3/prompt-3-1.md`, `.dev/tasks/done/TASK-WF-issueSummary-20261203-122652/artifacts/retries/T3/q0-head`, `.dev/tasks/done/TASK-WF-issueSummary-20261203-122652/artifacts/retries/T4/prompt-4-1.md`, `.dev/tasks/done/TASK-WF-issueSummary-20261203-122652/artifacts/retries/T4/q0-head`, `.dev/tasks/done/TASK-WF-issueSummary-20261203-122652/artifacts/retries/T5/prompt-5-1.md`, `.dev/tasks/done/TASK-WF-issueSummary-20261203-122652/artifacts/retries/T5/q0-head`, `.dev/tasks/done/TASK-WF-issueSummary-20261203-122652/artifacts/revision-log.md`, `.dev/tasks/done/TASK-WF-issueSummary-20261203-122652/progress.md`, `.dev/tasks/done/TASK-WF-issueSummary-20261203-122652/return-contract.yaml`, `.dev/tasks/done/TASK-WF-issueSummary-20261203-122652/source.md`, `plugins/superclaude/skills/sc-closeout-protocol/refs/done-check.md`, `plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md`, `plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, `src/superclaude/skills/sc-closeout-protocol/refs/done-check.md`, `src/superclaude/skills/sc-closeout-protocol/refs/settle.md`, `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, `tests/skills/test_closeout_protocol.py` |

### Commits on the default branch since creation

| Commit | Changed files |
|---|---|
| 27e91dc2d3e70d3da4e1c62e165f54983313793e | None shown by `git log --name-only` for merge commit #1136 |
| 08044ed1b7e6704febada3142c7d9ea35f63d4e0 | `tests/skills/test_closeout_protocol.py` |

### First guesses

- Complexity: complex: security-sensitive command guarding spans branch binding, forced adds and regression tests without widening other permission levels.
- Type: bug: existing full-submit restrictions permit unintended pushes and forced addition of ignored files.
