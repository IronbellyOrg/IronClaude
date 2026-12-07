# Story IronOps#3: Split cross-repository test dependencies after InfraDocs→IronOps migration

You are the agent for this one story. Follow this file from top to bottom, in this session. Repository `IronbellyOrg/IronOps`, base branch `main`. Issue: https://github.com/IronbellyOrg/IronOps/issues/3

Epic E1 (Ryan): the coordinator skill is built and its person-facing views (dashboard, work report, contact agents) and closeout and worktree tooling work, so an approved issue reaches a merged pull request without a person passing it along (plus the claim-pipeline, watcher and workspace-platform issues assigned to Ryan on GitHub, the watcher setup runbook rewrite and the seven-day live review of the watcher, which waits until the watcher has run live, and a few unassigned ones that share files with his coordinator stories or were moved to him to balance the load; owner ruling 1 Dec: every IronOps and InfraDocs issue is his, because only the ironbelly account can push to those repositories, so the pve and claude-pve infrastructure issues of Iteration 4 and IronOps#3, IronOps#5 and InfraDocs#26 of Iteration 3 are his); since 4 Dec also the repository governance decision from Leandro that only an organization owner can apply (rulesets on the private repositories, #839), and his own open Iteration 3 issues carried into Iteration 4.
Feature: E1-F6 Proxmox infrastructure and the claude-pve wrapper. Story E1-F6-S9, number 29 in the epic's order of completion.

## This story

- **Issue:** [IronOps#3](https://github.com/IronbellyOrg/IronOps/issues/3) Split cross-repository test dependencies after InfraDocs→IronOps migration
- **Repository:** `IronbellyOrg/IronOps`, base branch `main`; story file `ironops-3.md`
- **Feature:** E1-F6 Proxmox infrastructure and the claude-pve wrapper
- **Priority:** Low; **complexity:** not set on GitHub (counted as Medium); **kind:** test; **size:** XS
- **Lane:** E1-L25, story 1 of 1 (IronOps#3)
- **Start when:** start now.
- **Plan approval:** no (see Route).
- **When it is done** (merged and closed out, or closed by its route): it is the last story in its lane.

## Decided for this work

Append this block, word for word, to `.dev/issues/3/issue-summary.md` in step 4 below.

- **Question:** Already resolved on 2026-07-31 by copying the node packages into IronOps and deriving the repository root from the test folder, not by the two-root split this issue proposed (comment by ironbelly). The rules it set: tooling and procedure live in IronOps, node evidence stays in InfraDocs, and InfraDocs wins on node history (`pve/runbooks/README.md`). Open: accept the copy design and close, or revert to the two-root split (the author says reverting is easy). A skipped assertion counting as absent coverage only matters if the split is revived. **Decided:** The owner of this story closes it as delivered by relocation after one run of both suites (the card expects 34 passed for onboarding), records in the closing note that the copy design is accepted, and points IronOps#5 at the README drift boundary so that fix touches fixtures only.
- **How it is in Iteration 4:** Moved into Iteration 4 at the request of Clay on 4 Dec 2026, carried over from Iteration 3 (still open when Iteration 3 ends on 6 Dec, with or without a pull request); every open Iteration 3 issue moves into Iteration 4. Status on 4 Dec: resolved on 31 Jul by relocation; left: one run of both suites, the closing note and the close.
- **Take into account:** IronOps#5 (Ryan, Iteration 4): the 10 leftover collector failures were split out of this issue, and the checked-in pve5 profiles are now IronOps copies of InfraDocs evidence, so its fix must stay in test fixtures and must not edit those profiles
- **Take into account:** InfraDocs#25 (Ryan, Iteration 4): it still assumes the wrapper source is in InfraDocs, while this migration moved tooling to IronOps (import commit 35e8d8a), so that code goes to IronOps and only evidence records stay in InfraDocs.

## Expected route

**Route (replaces steps 5 to 10):** Verify and close, no new code. Run both test suites once (the card expects 34 passed for onboarding), post a closing note on the issue with the command and its output, saying the copy design of 31 Jul is accepted and pointing IronOps#5 at the README drift boundary, then close the issue. If a suite fails, stop and report which.

## Your steps

The lead has already checked that this story may start and made this worktree. Run these steps in order (they keep the numbers of the story workflow in the epic file). If the Expected route above starts with **Route (replaces steps 5 to 10)**, run steps 3 and 4, then that paragraph instead of steps 5 to 10.

3. **Claim (agent).** If your Scope line names an open pull request that you continue, first run `gh pr checkout <number> --repo IronbellyOrg/IronOps` in this worktree, so you work on that pull request's branch. Then `/sc:issue --claim 3 --pipeline none`. It assigns the issue, checks the issue text against today's code, and writes `.dev/issues/3/issue-summary.md` and `.dev/issues/3/next-steps.md`.
4. **Decisions (agent).** Append the story's **Decided for this work** block, word for word, to the end of `.dev/issues/3/issue-summary.md` under the heading `## Decided for this work (iteration 4)`, with any answer the lead typed in for it. Every later step reads that file, so the decisions reach the plan. Do this before step 5.
5. **Next steps (agent).** If you continue an open pull request, first read its diff against the issue (`gh pr diff <number> --repo IronbellyOrg/IronOps`) and do only what it leaves undone. Open `next-steps.md`. Its first line names the model tier it was written for; if this session runs on a lower tier, say so and carry on. Run each step through the Skill tool, in order, in this session, up to and including the planning step; never run a step inside a subagent. `/sc:implement` is step 7: never run it from `next-steps.md` before step 6 is done. The story's explicit **Expected route**, decisions and gates are binding: brainstorm and design remain mandatory for new work, whatever its size. If generated `next-steps.md` omits a required stage, run the missing stage in the route's order rather than silently skipping it; record the discrepancy. An explicit **Route (replaces steps 5 to 10)** for existing or non-build work still governs instead. For a bug: if the diagnosis report is inconclusive, failed or blocked, do not plan or apply a fix; stop and report it.
6. **Plan (agent).** The planning step (`/sc:workflow`) required by the story's route, including a simple-bug route, prints a plan path, `.dev/tasks/to-do/<id>/<id>.md`, and an advisory check result. Read both. Fix every gap the check names before implementing. If the story says **Plan approval: yes**, stop here: say in the terminal that the plan at that path waits for approval, and wait for the owner's go.
7. **Implement (agent).** `/sc:implement <plan path>`. It implements each step, checks it against the plan's acceptance criteria and ends with an independent final review. If it stops with `E-RESUME-NEEDED`, run the same command again. If it stops with `E-HALT-QA` (a step still fails after its retries), stop and report the step and the progress file path: the owner either has the code fixed and the same command run again, or accepts the explained gap in this session, which `/sc:implement` records itself.
8. **Confirm (agent).** Read `progress.md` beside the plan and the final review. Every step must pass. Run the related tests yourself if nothing ran them.
9. **Commit and push (agent).** If you continue an open pull request: skip the next check, commit on its branch and push to that branch. Otherwise first check that no pull request exists for this branch: `gh pr list --repo IronbellyOrg/IronOps --head <branch> --state all` must print nothing; if one exists, stop and report it. Commit on a feature branch made from `main`, with a conventional-commit message (`type(scope): message`). Stage the changed files and `.dev/tasks`; never anything under `.claude/` or `.dev/issues/`. Push the feature branch to `origin`; never push `main` or any other base branch.
10. **Pull request (agent).** If you continue an open pull request: `/sc:pr-submit --monitor 3 --pr <number>`. Otherwise `/sc:pr-submit --monitor 3 --head <branch> --base main --title "<title>" --body "<body>"`. The body carries the story's **Decided for this work** block. Write `Fixes #3` only when the pull request delivers the whole issue; otherwise `Refs #3` and say what is left. Stay with it until every check is green and every review comment is handled, then report.

## When you finish, or stop

Write `.dev/issues/3/result.md` with exactly three lines: `outcome: succeeded` (or `failed`, `blocked` or `partial`), `artifacts: <repo-relative paths, comma separated>`, `pull_request: <number or none>`. Then say in your terminal, in a few lines, what you did, what is left and the pull request link; the lead reads it there. Never merge.
