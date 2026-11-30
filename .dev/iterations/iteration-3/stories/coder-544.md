# Story Coder#544: [FEATURE] Ship version 2 of IronClaude's launch-level hooks (protect integration) to every workspace

You are the agent for this one story. Follow this file from top to bottom, in this session. Repository `IronbellyOrg/Coder`, base branch `main`. Issue: https://github.com/IronbellyOrg/Coder/issues/544

This story file lives in the IronClaude repository, not in `IronbellyOrg/Coder`: your worktree has no copy of it. Your lead gave you the path of the file in the lead's IronClaude checkout; read it from there. Commands below that name `IronbellyOrg/Coder` run in your worktree of that repository.

Epic E4B (swill-ib, addendum to Iteration 3): The pin-bump record, the command front-matter check, the pve5 test fixtures and three verify-and-close chores (Coder#544, IronOps#3 and InfraDocs#26) are done, each in its own repository, with nothing that waits on a condition, on Iteration 3 work of another person or on Ironeye.
Feature: E4B-F2 Worker safety: launch guard, worktree boundary and unattended running. Story E4B-F2-S1, number 2 in the epic's order.

## This story

- **Issue:** [Coder#544](https://github.com/IronbellyOrg/Coder/issues/544) [FEATURE] Ship version 2 of IronClaude's launch-level hooks (protect integration) to every workspace
- **Feature:** E4B-F2 Worker safety: launch guard, worktree boundary and unattended running
- **Priority:** Low; **complexity:** not set; **kind:** chore; **size:** XS
- **Lane:** E4B-L1, story 2 of 2 (#867, Coder#544)
- **Start when:** after IronClaude#867 is closed: `gh issue view 867 --repo IronbellyOrg/IronClaude --json state --jq .state` prints `CLOSED`.
- **Plan approval:** no (see Route).
- **When it is done** (merged and closed out, or closed by its Route): it is the last story in its lane.

## Decided for this work

Append this block, word for word, to `.dev/issues/544/issue-summary.md` in step 4 below.

- **Scope:** verify and close, no new code. The four done-when items: (1) the workspace template pins an IronClaude version at or after `2da1ed163` (card: pin `e20e8cce6` in `templates/VSCode-AIDev02/image/Dockerfile.coder`, Coder pull request 548; check with `git merge-base --is-ancestor 2da1ed163 e20e8cce6` in an IronClaude checkout); (2) the update path overwrites an older installed hook (card: `ironclaude/install.sh` passes `--force` when the pin SHA changes; read it again); (3) a note says when each existing workspace picks the hooks up; (4) the IronClaude switch `IR7_REFUSE` stays off until this is shown.
- **Who flips `IR7_REFUSE` and when (recommended answer applied, the owner may change it at the start):** nobody yet. It stays off. The owner flips it only after the workspaces run hook version 2 (a workspace that has not restarted still runs version 1), and the note says so. Do not edit IronClaude for it.
- **The note:** the pin result, that hooks are overwritten at the next update after a pin change, that a workspace picks the hooks up when it updates and restarts, and the line above about `IR7_REFUSE`. In your own workspace read the hook version marker lines and record what you see.

## What other issues decide about the same subject

These are decisions made on other issues that this story must honor. They are not new requirements; where one conflicts with the issue text, follow the decision and say so in the pull request or the closing comment. A line that says an owner holds or approves something is not approval to do it.

- IronClaude#867 (swill-ib, Iteration 3, first in this lane): it records the result of the same pin bump; its answer also answers done-when 1 here.
- IronClaude#902 and #678 (Leandro, Later): any further change to the guard needs another pin bump and a version-marker bump; the next change ships through this same path.
- IronClaude#322 (Leandro, Later): a new all-tool hook would reach workspaces the same way; its rule "live updates require a human-controlled restart or deployment" has to say when workspaces pick it up, as done-when 3 does here.
- Coder#419 (Clay, Later): the monitor that proposes new pins. IronClaude#442 (Iteration 3): live observations of the guard rollout.

## Expected route

**Route (replaces steps 5 to 10):** Verify and close, no new code. Check the four items against Coder `origin/main` and your workspace, post the note on the issue with the evidence for each item and close it. If one item fails, stop and report which.

## Your steps

The lead has already checked that this story may start and made this worktree. Run these steps in order (they keep the numbers of the story workflow in the epic file). If the Expected route above starts with **Route (replaces steps 5 to 10)**, run steps 3 and 4, then that paragraph instead of steps 5 to 10.

3. **Claim (agent).** If your Scope line names an open pull request that you continue, first run `gh pr checkout <number> --repo IronbellyOrg/Coder` in this worktree, so you work on that pull request's branch. Then `/sc:issue --claim 544 --pipeline none`. It assigns the issue, checks the issue text against today's code, and writes `.dev/issues/544/issue-summary.md` and `.dev/issues/544/next-steps.md`.
4. **Decisions (agent).** Append the story's **Decided for this work** block, word for word, to the end of `.dev/issues/544/issue-summary.md` under the heading `## Decided for this work (iteration 3)`, with any answer the lead typed in for it. Every later step reads that file, so the decisions reach the plan. Do this before step 5.
5. **Next steps (agent).** If you continue an open pull request, first read its diff against the issue (`gh pr diff <number> --repo IronbellyOrg/Coder`) and do only what it leaves undone. Open `next-steps.md`. Its first line names the model tier it was written for; if this session runs on a lower tier, say so and carry on. Run each step through the Skill tool, in order, in this session, up to and including the planning step; never run a step inside a subagent. `/sc:implement` is step 7: never run it from `next-steps.md` before step 6 is done. The story's **Expected route** says what the steps should look like; if `next-steps.md` differs, follow `next-steps.md` and note the difference in your report. For a bug: if the diagnosis report is inconclusive, failed or blocked, do not plan or apply a fix; stop and report it.
6. **Plan (agent).** For a simple bug there is no plan: the diagnosis report goes straight to step 7. Otherwise the planning step (`/sc:workflow`) prints a plan path, `.dev/tasks/to-do/<id>/<id>.md`, and an advisory check result. Read both. Fix every gap the check names before implementing. If the story says **Plan approval: yes**, stop here: say in the terminal that the plan at that path waits for approval, and wait for the owner's go.
7. **Implement (agent).** `/sc:implement <plan path>`. It implements each step, checks it against the plan's acceptance criteria and ends with an independent final review. If it stops with `E-RESUME-NEEDED`, run the same command again. If it stops with `E-HALT-QA` (a step still fails after its retries), stop and report the step and the progress file path: the owner either has the code fixed and the same command run again, or accepts the explained gap in this session, which `/sc:implement` records itself.
8. **Confirm (agent).** Read `progress.md` beside the plan and the final review. Every step must pass. Run the related tests yourself if nothing ran them.
9. **Commit and push (agent).** If you continue an open pull request: skip the next check, commit on its branch and push to that branch. Otherwise first check that no pull request exists for this branch: `gh pr list --repo IronbellyOrg/Coder --head <branch> --state all` must print nothing; if one exists, stop and report it. Commit on a feature branch made from `main`, with a conventional-commit message (`type(scope): message`). Stage the changed files and `.dev/tasks`; never anything under `.claude/` or `.dev/issues/`. Push the feature branch to `origin`; never push `main` or `master`.
10. **Pull request (agent).** If you continue an open pull request: `/sc:pr-submit --monitor 3 --pr <number>`. Otherwise `/sc:pr-submit --monitor 3 --head <branch> --base main --title "<title>" --body "<body>"`. The body carries the story's **Decided for this work** block. Write `Fixes #544` only when the pull request delivers the whole issue; otherwise `Refs #544` and say what is left. Stay with it until every check is green and every review comment is handled, then report.

## When you finish, or stop

Write `.dev/issues/544/result.md` with exactly three lines: `outcome: succeeded` (or `failed`, `blocked` or `partial`), `artifacts: <repo-relative paths, comma separated>`, `pull_request: <number or none>`. Then say in your terminal, in a few lines, what you did, what is left and the pull request link; the lead reads it there. Never merge.
