# Story IronFlow#4: Review and approve the draft spec for IronFlow CI, tests and PR review

You are the agent for this one story. Follow this file from top to bottom, in this session. Repository `IronbellyOrg/IronFlow`, base branch `main`. Issue: https://github.com/IronbellyOrg/IronFlow/issues/4

Epic E2 (Clay): the claim and approval pipeline, the review panel and troubleshoot are dependable, all reflect work and the review rules around it are dependable (reflect, workflow surgical remediation, adversarial scoring, when a finding blocks; owner ruling 6 Dec: it all went to Clay; the spec-panel step of sc:design (#603) and the bounded recovery for a review agent that does not deliver its report (#465) came to Clay on 15 Dec), the coordinator runs reliably in workspaces (sweep, wake, restart), and the Orca build and Coder workspace platform stay current and keep our changes working (owner ruling 30 Nov: the whole Orca catch-up, the upstream sync assessment and the central upstream monitor, read together as one cluster in ORCA-UPSTREAM-CLUSTER.md), and ccsession and the model aliases and ids are consistent and documented (plus the release, Ironbrain, closeout, watcher and GFxAI issues already assigned to Clay, and no Ironeye issue: since the owner rule of 2 Dec every Ironeye issue is Ryan's); since 4 Dec also, from Leandro, the unattended mode of /sc:implement (read with #930), the IronFlow CI spec review and the llm-workflows new-project route, and his own open Iteration 3 issues carried into Iteration 4.
Feature: E2-F12 IronFlow repository, CI and harness packaging. Story E2-F12-S1, number 66 in the epic's order of completion.

## This story

- **Issue:** [IronFlow#4](https://github.com/IronbellyOrg/IronFlow/issues/4) Review and approve the draft spec for IronFlow CI, tests and PR review
- **Repository:** `IronbellyOrg/IronFlow`, base branch `main`; story file `ironflow-4.md`
- **Feature:** E2-F12 IronFlow repository, CI and harness packaging
- **Priority:** Medium; **complexity:** not set on GitHub (counted as Medium); **kind:** decision; **size:** S
- **Lane:** E2-L47, story 1 of 1 (IronFlow#4)
- **Start when:** start now; a gate or status note applies (shown on this story): read it before starting.
- **Plan approval:** no: the agent runs through to the pull request.
- **When it is done** (merged and closed out, or closed by its route): it is the last story in its lane.

## Decided for this work

Append this block, word for word, to `.dev/issues/4/issue-summary.md` in step 4 below.

- **Gate or status note (overrides anything below):** A draft approval request, not an approval. The separate-agent-account route is an option only if 722 selects it. Costs are estimates from the draft. Settings, billing and approvals stay with the named human owners. Resolve the 11 panel findings before any implementation.
- **Question:** Approve or change the draft spec for IronFlow CI, tests and PR review: five yes or no questions (the Team plan at about USD 52 a month; spending up to about USD 10 over the included credit with a hard stop; whether ironbelly approves Clay's own pull requests and those of Clay's agents that use the same login; protecting release tags; the agent merge key must not change repository settings), plus 11 open panel findings, including who may merge when Augment stays silent. **Decided:** The owner of this story prepares the review and a corrected proposal from the draft and resolves the 11 panel findings first. The five questions are requests for the named human approvals (the spend and the settings belong to the organization owner), and the draft's recommendations are proposals, not answers. A separate agent account with the Write role is an option only if #722 selects it; until then promise no identity-separated approval, agent merging or account change.
- **How it is in Iteration 4:** (an open question is answered inside the work)
- **Take into account:** IronClaude#839 (Ryan, Iteration 4): the same Team-plan decision, one answer for both (recorded link-only)
- **Take into account:** IronClaude#722 (Clay, Later): it decides how to tell the owner's approval from an AI helper on one shared login and whether master needs one required approval; question 3 and question 5 here follow it, and #722 lists "review bots (Augment, Codex) staying silent on a new account" as a risk, the same case as the open finding on who may merge when Augment stays silent.

## Expected route

Feature, medium: `/sc:brainstorm --blind` on the summary, `/sc:design` from its merged requirements, `/sc:workflow --depth standard --handoff none` on the design, then `/sc:implement` the printed plan. Model line: `claude-gw-tier1b`. (The claim writes the real steps into `next-steps.md` from its chains, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`; `/sc:recommend` may adjust them.)

## Your steps

The lead has already checked that this story may start and made this worktree. Run these steps in order (they keep the numbers of the story workflow in the epic file). If the Expected route above starts with **Route (replaces steps 5 to 10)**, run steps 3 and 4, then that paragraph instead of steps 5 to 10.

3. **Claim (agent).** If your Scope line names an open pull request that you continue, first run `gh pr checkout <number> --repo IronbellyOrg/IronFlow` in this worktree, so you work on that pull request's branch. Then `/sc:issue --claim 4 --pipeline none`. It assigns the issue, checks the issue text against today's code, and writes `.dev/issues/4/issue-summary.md` and `.dev/issues/4/next-steps.md`.
4. **Decisions (agent).** Append the story's **Decided for this work** block, word for word, to the end of `.dev/issues/4/issue-summary.md` under the heading `## Decided for this work (iteration 4)`, with any answer the lead typed in for it. Every later step reads that file, so the decisions reach the plan. Do this before step 5.
5. **Next steps (agent).** If you continue an open pull request, first read its diff against the issue (`gh pr diff <number> --repo IronbellyOrg/IronFlow`) and do only what it leaves undone. Open `next-steps.md`. Its first line names the model tier it was written for; if this session runs on a lower tier, say so and carry on. Run each step through the Skill tool, in order, in this session, up to and including the planning step; never run a step inside a subagent. `/sc:implement` is step 7: never run it from `next-steps.md` before step 6 is done. The story's explicit **Expected route**, decisions and gates are binding: brainstorm and design remain mandatory for new work, whatever its size. If generated `next-steps.md` omits a required stage, run the missing stage in the route's order rather than silently skipping it; record the discrepancy. An explicit **Route (replaces steps 5 to 10)** for existing or non-build work still governs instead. For a bug: if the diagnosis report is inconclusive, failed or blocked, do not plan or apply a fix; stop and report it.
6. **Plan (agent).** The planning step (`/sc:workflow`) required by the story's route, including a simple-bug route, prints a plan path, `.dev/tasks/to-do/<id>/<id>.md`, and an advisory check result. Read both. Fix every gap the check names before implementing. If the story says **Plan approval: yes**, stop here: say in the terminal that the plan at that path waits for approval, and wait for the owner's go.
7. **Implement (agent).** `/sc:implement <plan path>`. It implements each step, checks it against the plan's acceptance criteria and ends with an independent final review. If it stops with `E-RESUME-NEEDED`, run the same command again. If it stops with `E-HALT-QA` (a step still fails after its retries), stop and report the step and the progress file path: the owner either has the code fixed and the same command run again, or accepts the explained gap in this session, which `/sc:implement` records itself.
8. **Confirm (agent).** Read `progress.md` beside the plan and the final review. Every step must pass. Run the related tests yourself if nothing ran them.
9. **Commit and push (agent).** If you continue an open pull request: skip the next check, commit on its branch and push to that branch. Otherwise first check that no pull request exists for this branch: `gh pr list --repo IronbellyOrg/IronFlow --head <branch> --state all` must print nothing; if one exists, stop and report it. Commit on a feature branch made from `main`, with a conventional-commit message (`type(scope): message`). Stage the changed files and `.dev/tasks`; never anything under `.claude/` or `.dev/issues/`. Push the feature branch to `origin`; never push `main` or any other base branch.
10. **Pull request (agent).** If you continue an open pull request: `/sc:pr-submit --monitor 3 --pr <number>`. Otherwise `/sc:pr-submit --monitor 3 --head <branch> --base main --title "<title>" --body "<body>"`. The body carries the story's **Decided for this work** block. Write `Fixes #4` only when the pull request delivers the whole issue; otherwise `Refs #4` and say what is left. Stay with it until every check is green and every review comment is handled, then report.

## When you finish, or stop

Write `.dev/issues/4/result.md` with exactly three lines: `outcome: succeeded` (or `failed`, `blocked` or `partial`), `artifacts: <repo-relative paths, comma separated>`, `pull_request: <number or none>`. Then say in your terminal, in a few lines, what you did, what is left and the pull request link; the lead reads it there. Never merge.
