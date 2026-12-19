# Scout report

- Mode: claim
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Claim

- Issue: #751
- url: https://github.com/IronbellyOrg/IronClaude/issues/751
- is_pull_request: false
- State: OPEN
- Assignees: ironbelly
- Current login: ironbelly
- Earlier claim comment ID: none
- Earlier accuracy-check comment ID: none
- Created at: 2026-11-23T22:02:54Z

### Merged pull requests since creation

Note: the search used the creation date only (merged:>=2026-11-23), so the PRs below merged earlier the same day (all before 22:02:54Z) are included; none merged after issue creation. No issue-watch code paths appear in the changed files.

- Result truncated at the 200 limit: no (20 results)

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| #750 | docs(swarm): clarify retained artifacts and resume checks (slice 12/12) | 2026-11-23T21:36:14Z | docs/testing/v5.0.0/user/D14-swarm.md, tests/swarm/test_battle_resume_20261120.py, tests/swarm/test_raw_retention.py |
| #749 | test(swarm): cover accepted empty-prompt resume parity (slice 10/12) | 2026-11-23T21:35:32Z | tests/swarm/test_battle_resume_20261120.py |
| #748 | fix(swarm): clear unavailable successful output paths (slice 9/12) | 2026-11-23T21:34:55Z | src/superclaude/cli/swarm/normalize.py, tests/swarm/test_battle_resume_20261120.py |
| #747 | fix(swarm): reject contradictory completed final evidence (slice 8/12) | 2026-11-23T21:34:02Z | src/superclaude/cli/swarm/commands.py, tests/swarm/test_battle_resume_20261120.py |
| #746 | fix(swarm): discover saved custom output layouts (slice 7/12) | 2026-11-23T21:33:02Z | src/superclaude/cli/swarm/*, tests/swarm/* |
| #745 | fix(swarm): reject unsafe and duplicate resume artifacts (slice 6/12) | 2026-11-23T21:31:38Z | src/superclaude/cli/swarm/*, tests/swarm/* |
| #744 | fix(swarm): preserve resumed normalization provenance (slice 5/12) | 2026-11-23T21:31:33Z | src/superclaude/cli/swarm/*, tests/swarm/* |
| #743 | fix(swarm): restore provider inputs and worker policy (slice 4/12) | 2026-11-23T21:31:27Z | src/superclaude/cli/swarm/*, tests/swarm/* |
| #742 | fix(swarm): refresh legacy resume next-command inputs (slice 3/12) | 2026-11-23T21:31:21Z | src/superclaude/cli/swarm/*, tests/swarm/* |
| #741 | fix(swarm): retain raw artifacts and saved output policy | 2026-11-23T21:31:09Z | src/superclaude/cli/swarm/*, tests/swarm/* |
| #740 | fix(swarm): retain dashboard workers across incremental polls | 2026-11-23T21:31:55Z | src/superclaude/cli/swarm/tui.py |
| #739 | fix(swarm): preserve accepted context across resume | 2026-11-23T21:30:58Z | src/superclaude/cli/swarm/*, tests/swarm/* |
| #738 | fix(ccsession): fail over to the next model when a text-only model rejects an image | 2026-11-23T19:08:50Z | src/superclaude/skills/ccsession-tag/*, tests/unit/test_ccsession_tiers.py |
| #736 | docs(worker-contract): a coordinator need not be person-opened | 2026-11-23T19:06:27Z | docs/*, src/superclaude/core/*, tests/* |
| #735 | docs(worker-contract): one coordinator per project, not per host | 2026-11-23T18:06:37Z | docs/*, src/superclaude/core/*, tests/* |
| #732 | docs(issue-watcher): comparison file says PRs 686 and 690 were closed, not drafts | 2026-11-23T02:13:23Z | .dev/releases/backlog/issue-watcher-zero-setup/design-comparison-655.md |
| #730 | docs(observe): keep the research package, redesign spec and review records for #409 and #606 | 2026-11-23T02:12:52Z | .dev/issues/409/*, .dev/brainstorms/20261108-132433-orca-observer-mvp/*, .dev/issues/691/* |
| #729 | docs(issue-watcher): record R38, the merged watcher is the design; comparison with issue 655 | 2026-11-23T01:51:59Z | .dev/releases/backlog/issue-watcher-zero-setup/* |
| #728 | docs(dev): keep the raw logs of the issue 691 live OB-H2 rerun | 2026-11-23T01:51:43Z | .dev/issues/691/ob-h2-rerun-logs/* |
| #724 | docs(worker-contract): owner records given in chat; bound the Full Submit push go (X06) | 2026-11-23T01:38:31Z | docs/*, src/superclaude/core/*, src/superclaude/hooks/*, plugins/*, tests/* |

Full unique changed-file list across these PRs is dominated by .dev/issues/409 and .dev/issues/691 artifacts, .dev/brainstorms/20261108-132433-orca-observer-mvp, swarm source/tests (src/superclaude/cli/swarm/, tests/swarm/), ccsession-tag skill, worker-contract docs, hooks (require-orca-worktree-agent.sh), and issue-watcher backlog docs. No file under src/superclaude/cli/issue_watch/ was changed.

### Commits on the default branch since creation

None: `git log --since=2026-11-23T22:02:54Z --name-only origin/master` returned no commits after `git fetch origin`.

### First guesses

- Complexity: medium: retry logic in dispatch.py/first_run.py plus distinguishing unfinished setup from intentional disable, with test coverage across three test files, but a bounded, well-localized change.
- Type: bug: a documented automatic initialization path fails and leaves the config disabled until manual intervention, labeled `bug`.
