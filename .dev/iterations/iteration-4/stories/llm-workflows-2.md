# Story llm-workflows#2: Script to setup new project

You are the agent for this one story. Follow this file from top to bottom, in this session. Repository `IronbellyOrg/llm-workflows`, base branch `main`. Issue: https://github.com/IronbellyOrg/llm-workflows/issues/2

Epic E2 (Clay): the claim and approval pipeline, the review panel and troubleshoot are dependable, all reflect work and the review rules around it are dependable (reflect, workflow surgical remediation, adversarial scoring, when a finding blocks; owner ruling 6 Dec: it all went to Clay; the spec-panel step of sc:design (#603) and the bounded recovery for a review agent that does not deliver its report (#465) came to Clay on 15 Dec), the coordinator runs reliably in workspaces (sweep, wake, restart), and the Orca build and Coder workspace platform stay current and keep our changes working (owner ruling 30 Nov: the whole Orca catch-up, the upstream sync assessment and the central upstream monitor, read together as one cluster in ORCA-UPSTREAM-CLUSTER.md), and ccsession and the model aliases and ids are consistent and documented (plus the release, Ironbrain, closeout, watcher and GFxAI issues already assigned to Clay, and no Ironeye issue: since the owner rule of 2 Dec every Ironeye issue is Ryan's); since 4 Dec also, from Leandro, the unattended mode of /sc:implement (read with #930), the IronFlow CI spec review and the llm-workflows new-project route, and his own open Iteration 3 issues carried into Iteration 4.
Feature: E2-F12 IronFlow repository, CI and harness packaging. Story E2-F12-S2, number 67 in the epic's order of completion.

## This story

- **Issue:** [llm-workflows#2](https://github.com/IronbellyOrg/llm-workflows/issues/2) Script to setup new project
- **Repository:** `IronbellyOrg/llm-workflows`, base branch `main`; story file `llm-workflows-2.md`
- **Feature:** E2-F12 IronFlow repository, CI and harness packaging
- **Priority:** Low; **complexity:** not set on GitHub (counted as Medium); **kind:** enhancement; **size:** M
- **Lane:** E2-L48, story 1 of 1 (llm-workflows#2)
- **Start when:** start now; a gate or status note applies (shown on this story): read it before starting.
- **Plan approval:** no: the agent runs through to the pull request.
- **When it is done** (merged and closed out, or closed by its route): it is the last story in its lane.

## Decided for this work

Append this block, word for word, to `.dev/issues/2/issue-summary.md` in step 4 below.

- **Gate or status note (overrides anything below):** An installation-route decision, not a finished replacement. Prepare the comparison. Propose closure only after the packaging route is decided and the replacement is named.
- **Question:** Which install route: a symlink install script run from a central llm-workflows checkout (this issue), or IronFlow's plugin packaging (IronFlow's CLAUDE.md calls the final distribution layout a Track 4 packaging decision). Also an update script. If the plugin route wins, this issue becomes a close candidate. **Decided:** The owner of this story prepares a comparison of the two install routes (a symlink script, or IronFlow plugin packaging) and records the route once the packaging decision is made. Propose closure as superseded only after that decision, naming the replacement; if the script is kept, it must target IronFlow, not llm-workflows. The old README and the age of the issue do not decide it.
- **How it is in Iteration 4:** (an open question is answered inside the work)
- **Take into account:** IronFlow#2 (Ryan, Iteration 4): none found that decides the route: IronFlow has no other open issue about packaging (only IronFlow#2 and IronFlow#4 are open there, neither is about it)
- **Take into account:** IronFlow#4 (Clay, Iteration 4): none found that decides the route: IronFlow has no other open issue about packaging (only IronFlow#2 and IronFlow#4 are open there, neither is about it)
- **Take into account:** IronClaude#553 (Clay, Iteration 4): Precedent only, #553: IronClaude installs default plugins through a pinned marketplace entry (a reviewed tag and commit, updated by Renovate), and its open owner question is pinned versus unpinned; if IronFlow ships as a plugin the same pattern is the install path (UNVERIFIED relevance: the one check is the IronFlow Track 4 decision)

## Expected route

Feature, medium: `/sc:brainstorm --blind` on the summary, `/sc:design` from its merged requirements, `/sc:workflow --depth standard --handoff none` on the design, then `/sc:implement` the printed plan. Model line: `claude-gw-tier1b`. (The claim writes the real steps into `next-steps.md` from its chains, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`; `/sc:recommend` may adjust them.)

## Your steps

The lead has already checked that this story may start and made this worktree. Run these steps in order (they keep the numbers of the story workflow in the epic file). If the Expected route above starts with **Route (replaces steps 5 to 10)**, run steps 3 and 4, then that paragraph instead of steps 5 to 10.

3. **Claim (agent).** If your Scope line names an open pull request that you continue, first run `gh pr checkout <number> --repo IronbellyOrg/llm-workflows` in this worktree, so you work on that pull request's branch. Then `/sc:issue --claim 2 --pipeline none`. It assigns the issue, checks the issue text against today's code, and writes `.dev/issues/2/issue-summary.md` and `.dev/issues/2/next-steps.md`.
4. **Decisions (agent).** Append the story's **Decided for this work** block, word for word, to the end of `.dev/issues/2/issue-summary.md` under the heading `## Decided for this work (iteration 4)`, with any answer the lead typed in for it. Every later step reads that file, so the decisions reach the plan. Do this before step 5.
5. **Next steps (agent).** If you continue an open pull request, first read its diff against the issue (`gh pr diff <number> --repo IronbellyOrg/llm-workflows`) and do only what it leaves undone. Open `next-steps.md`. Its first line names the model tier it was written for; if this session runs on a lower tier, say so and carry on. Run each step through the Skill tool, in order, in this session, up to and including the planning step; never run a step inside a subagent. `/sc:implement` is step 7: never run it from `next-steps.md` before step 6 is done. The story's explicit **Expected route**, decisions and gates are binding: brainstorm and design remain mandatory for new work, whatever its size. If generated `next-steps.md` omits a required stage, run the missing stage in the route's order rather than silently skipping it; record the discrepancy. An explicit **Route (replaces steps 5 to 10)** for existing or non-build work still governs instead. For a bug: if the diagnosis report is inconclusive, failed or blocked, do not plan or apply a fix; stop and report it.
6. **Plan (agent).** The planning step (`/sc:workflow`) required by the story's route, including a simple-bug route, prints a plan path, `.dev/tasks/to-do/<id>/<id>.md`, and an advisory check result. Read both. Fix every gap the check names before implementing. If the story says **Plan approval: yes**, stop here: say in the terminal that the plan at that path waits for approval, and wait for the owner's go.
7. **Implement (agent).** `/sc:implement <plan path>`. It implements each step, checks it against the plan's acceptance criteria and ends with an independent final review. If it stops with `E-RESUME-NEEDED`, run the same command again. If it stops with `E-HALT-QA` (a step still fails after its retries), stop and report the step and the progress file path: the owner either has the code fixed and the same command run again, or accepts the explained gap in this session, which `/sc:implement` records itself.
8. **Confirm (agent).** Read `progress.md` beside the plan and the final review. Every step must pass. Run the related tests yourself if nothing ran them.
9. **Commit and push (agent).** If you continue an open pull request: skip the next check, commit on its branch and push to that branch. Otherwise first check that no pull request exists for this branch: `gh pr list --repo IronbellyOrg/llm-workflows --head <branch> --state all` must print nothing; if one exists, stop and report it. Commit on a feature branch made from `main`, with a conventional-commit message (`type(scope): message`). Stage the changed files and `.dev/tasks`; never anything under `.claude/` or `.dev/issues/`. Push the feature branch to `origin`; never push `main` or any other base branch.
10. **Pull request (agent).** If you continue an open pull request: `/sc:pr-submit --monitor 3 --pr <number>`. Otherwise `/sc:pr-submit --monitor 3 --head <branch> --base main --title "<title>" --body "<body>"`. The body carries the story's **Decided for this work** block. Write `Fixes #2` only when the pull request delivers the whole issue; otherwise `Refs #2` and say what is left. Stay with it until every check is green and every review comment is handled, then report.

## When you finish, or stop

Write `.dev/issues/2/result.md` with exactly three lines: `outcome: succeeded` (or `failed`, `blocked` or `partial`), `artifacts: <repo-relative paths, comma separated>`, `pull_request: <number or none>`. Then say in your terminal, in a few lines, what you did, what is left and the pull request link; the lead reads it there. Never merge.
