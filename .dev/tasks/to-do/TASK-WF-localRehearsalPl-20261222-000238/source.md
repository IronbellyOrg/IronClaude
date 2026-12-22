# Issue 1476: rehearse the release pipeline entirely locally (revision 2, Clay's ruling of 21 Dec)

Source of truth: `gh issue view 1476 --repo IronbellyOrg/IronClaude --comments`. The comment "Correction from Clay, 21 Dec, before the rehearsal runs" replaces the rehearsal part of the body and of every earlier correction. Clay's words: "A test run should be done entirely locally, we do not need another github account etc ... Then we will do a real run as the test if all those local tests passes".

## What changed

- No scratch GitHub repository, no second GitHub account, no GitHub Project, no Actions, no Coder template build, no pipeline session on GitHub. Make no more change to `IronbellyOrg/rehearsal-release-pipeline-20261221` or Project 9; leave them as they are.
- The rehearsal runs the pipeline's stages in order against local bare git repositories standing in for `origin`, and a `gh` stand-in that answers reads and logs every write. Reuse the pattern the release-testing tests already use: `tests/skills/release_testing_fakes.py` (`ScratchRepo`, `FakeGh`, `FakePrepare`, the thin `git` wrapper). Build no new framework and no new test suite.
- The first real release is the real test. A person starts it later. This run never starts it and never merges anything on IronClaude.

## What stays

- The fix of the stale Coder Dockerfile path in `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md` (now `templates/VSCode-AIDev02/image/Dockerfile.coder`) is already applied in the issue-1476 worktree and stays.
- Status file `.dev/issues/1476/worker-status.md`: first line is the model, one line per step.
- One pull request through `/sc:pr-submit --monitor 3`, base `integration`, head `clayphi/issue-1476`, with `Refs #1476` in the commit body (never `Fixes`: the real release is still to run). It holds the local run record and only the fixes the run needed. Never merge.

## What the local run must show

Run the real stage scripts in this order, in a throwaway folder outside the repository, with the stand-ins:

1. The version pick: `scripts/release_prep.py propose` with no version, from a prep checkout, and its reader of the prep pull request.
2. Prep and the prep pull request step: the prep checkout, the prep request opened (the stand-in logs the write), and `release.sh state` for the version.
3. W1, the wait for the prep merge: `release.sh wait X.Y.Z --pr <n>` while the request is open. Stop, then start again and show that the resume table of `src/superclaude/skills/sc-release-pipeline-protocol/SKILL.md` ("Open prep: Prep merge wait only") is the row the evidence picks, and that nothing was done twice (one prep request, one prep checkout, no second write in the stand-in log).
4. Promotion into staging, the test issues and the scripted tests: `promote.sh`, `file-tests.sh`, `run-test.sh` and `record.sh` of `sc-release-testing-protocol`, with the candidate parent issue and its rows.
5. W2, the wait for the approval of the promotion request: `promote.sh` prints `WAITING needs_approval`. Stop, then start again and show that the table picks "Open parent without valid GO: Testing with its X", and that no second candidate issue, promotion branch or promotion request was made.
6. Each stage's reader (`release.sh state`, `record.sh check`, the candidate lookup) read at each stop, and the row of the resume table each one gives.

The stage bodies that need a model or the network (the docs update and planning commands inside release prep, the review loop of `/sc:pr-submit`, the live tests, the Coder template build, the Coder pin pull request) cannot run locally. The record names them and leaves them to the real release.

## Output

- One record, `.dev/issues/1476/local-rehearsal-record.md`: setup, the commands run, each stop and resume with the table row chosen and the evidence that nothing was done twice, what could not run locally, and every defect or surprise with its evidence and whether a fix is in this pull request.
- The throwaway driver and its log live in `.dev/issues/1476/local-rehearsal/` (not in `src/`, not in `tests/`).
- Fix only the defects the run finds, in the file the record names, with the smallest change; a fix may add one test. `docs/testing/release/rehearsal.md` is not edited.

## Constraints

- Plain English; no em or en dashes in changed text; no prose-pinning tests; CHANGELOG headings, if touched, start with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`.
- Use `uv run`, never bare `python`. Never stage `.claude/` contents. `.dev/tasks` is always staged.
- Never write to `IronbellyOrg/IronClaude` or `IronbellyOrg/Coder` except the one pull request. Build small.

## Revision 1

- Replaces package: TASK-WF-localRehearsalPl-20261221-234118 (archived under .dev/tasks/archive/TASK-WF-localRehearsalPl-20261221-234118/)
- Review report: .dev/reflect/pre-localRehearsalPl-20261221234259/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-localRehearsalPl-20261221-234629 (archived under .dev/tasks/archive/TASK-WF-localRehearsalPl-20261221-234629/)
- Review report: .dev/reflect/pre-localRehearsalPl-20261221234259/re-review-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 3

- Replaces package: TASK-WF-localRehearsalPl-20261221-235118 (archived under .dev/tasks/archive/TASK-WF-localRehearsalPl-20261221-235118/)
- Review report: .dev/reflect/pre-localRehearsalPl-20261221234259/re-review-2/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
