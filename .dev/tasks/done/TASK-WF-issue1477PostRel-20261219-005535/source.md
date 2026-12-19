issue 1477: Post-release: remove the helper-agent rule and leave .dev/ out of the change lists; read gh issue 1477 on IronbellyOrg/IronClaude, and its description file /home/coder/workspaces/IronFlow/.dev/specs/release-pipeline-issues/02-post-release-cleanup.md. Build small: no new modules, one drift test, delete the tests that pin the removed lines, add a CHANGELOG entry under [Unreleased] with a Removed:/Changed: label.

--- Issue 1477 text (copied from its description file, the same text that was filed) ---

Title: Post-release: remove the helper-agent rule and leave .dev/ out of the change lists

Sub-issue 2 of the release pipeline parent issue. Skill changed: `sc-post-release-protocol` (`refs/fan-out-pattern.md`, `refs/additive-diff.md`, `scripts/resolve.py`) and its test `tests/skills/test_post_release_contract.py`.

## Problem

1. Post-release refuses to start its reading helpers (`audit-scanner`) when any file sits under any `.claude/agents` folder in the repository. IronClaude holds two under `.dev/archive/`, so the helpers never start there. Claude Code reads such folders only on the path from the working folder up to the repository root, so those two files could never replace the helper. The rule came from Augment and Codex review comments on pull request 1404 (commits `e45fb63d1` and `7d811ec22`, 15 Dec, issue 1386). Clay, 18 Dec: no rule may stop helper agents from doing what the work requires; "this needs to be gone".
2. The docs update works from a change list that includes `.dev/` working files: the 6.4.1 run counted 1,701 changed files, about 1,500 of them `.dev/` records (`docs/testing/v6.4.1/post-release-report.md`). The drift list counts them too.

## What to do

Removed (Clay agreed, decisions D12 and D13):
- In `refs/fan-out-pattern.md`, the Profile bullet's checks: listing every `.claude/agents` folder and refusing helpers when one holds a file; the check that the installed helper type has exactly three tools, with its inline fallback; the two report lines "scanner profile shadowed by a project agent, scanned inline" and "scanner profile unavailable, scanned inline". The rest of the helper pattern stays (helpers read; one step merges their findings; writers edit after the plan).
- In `tests/skills/test_post_release_contract.py`, the asserts that pin those lines (lines 461 to 475 on `origin/integration`, 18 Dec).

Changed:
- `refs/additive-diff.md`, Step 1: the diff command leaves out every path under `.dev/`, and the "every diff entry is categorized" rule applies to what is left.
- `scripts/resolve.py drift` leaves `.dev/` paths out of its lines and counts.

## Acceptance criteria

- [ ] `refs/fan-out-pattern.md` holds no condition under which helpers are not started.
- [ ] A post-release run in IronClaude starts helpers when a workstream needs them.
- [ ] The additive procedure's diff command excludes `.dev/`.
- [ ] One drift test with a changed `.dev/` file lists nothing for it.

## Route and order

Simple change: no brainstorm, no design. Commands: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`. Waits for nothing.

## Build small: do not over-engineer (Clay's order)

Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup` in any way. The models for shape and size are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.

1. Reuse, never rebuild.
2. Delete first. A pull request that removes a section also removes that section's tests.
3. Smallest script that does the job.
4. One small test per behaviour. Tests cover script behaviour only. No test pins the wording of skill or command prose, no test per error code, no matrix of edge cases.
5. Prose says what the session does; rules live in the scripts.
6. Nothing beyond this issue: no module or test the issue does not ask for.
7. Report the size: the pull request states the lines added and removed, code and tests apart, and names what was reused.

Also: no new rules file about how skills are designed. Plain English in every changed text; no em or en dashes. Every heading added to `CHANGELOG.md` under `[Unreleased]` starts with one of `Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`.

## Revision 1

- Replaces package: TASK-WF-issue1477PostRel-20261219-005155 (archived under .dev/tasks/archive/TASK-WF-issue1477PostRel-20261219-005155/)
- Review report: .dev/tasks/archive/TASK-WF-issue1477PostRel-20261219-005155/artifacts/reflect-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
