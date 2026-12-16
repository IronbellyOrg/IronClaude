# Story orchestrator-sandbox#1: Add a subtract function to calc.py

You are the agent for this one story. Follow this file from top to bottom, in this session. Repository `IronbellyOrg/orchestrator-sandbox`, base branch `main`. Issue: https://github.com/IronbellyOrg/orchestrator-sandbox/issues/1

Epic E2 (Clay): the claim and approval pipeline, the review panel and troubleshoot are dependable, all reflect work and the review rules around it are dependable (reflect, workflow surgical remediation, adversarial scoring, when a finding blocks; owner ruling 6 Dec: it all went to Clay; the spec-panel step of sc:design (#603) and the bounded recovery for a review agent that does not deliver its report (#465) came to Clay on 15 Dec), the coordinator runs reliably in workspaces (sweep, wake, restart), and the Orca build and Coder workspace platform stay current and keep our changes working (owner ruling 30 Nov: the whole Orca catch-up, the upstream sync assessment and the central upstream monitor, read together as one cluster in ORCA-UPSTREAM-CLUSTER.md), and ccsession and the model aliases and ids are consistent and documented (plus the release, Ironbrain, closeout, watcher and GFxAI issues already assigned to Clay, and no Ironeye issue: since the owner rule of 2 Dec every Ironeye issue is Ryan's); since 4 Dec also, from Leandro, the unattended mode of /sc:implement (read with #930), the IronFlow CI spec review and the llm-workflows new-project route, and his own open Iteration 3 issues carried into Iteration 4.
Feature: E2-F15 Issue watcher follow-ups and sandbox test fixtures. Story E2-F15-S1, number 71 in the epic's order of completion.

## This story

- **Issue:** [orchestrator-sandbox#1](https://github.com/IronbellyOrg/orchestrator-sandbox/issues/1) Add a subtract function to calc.py
- **Repository:** `IronbellyOrg/orchestrator-sandbox`, base branch `main`; story file `orchestrator-sandbox-1.md`
- **Feature:** E2-F15 Issue watcher follow-ups and sandbox test fixtures
- **Priority:** Low; **complexity:** not set on GitHub (counted as Medium); **kind:** test; **size:** XS
- **Lane:** E2-L51, story 1 of 1 (orchestrator-sandbox#1)
- **Start when:** start now.
- **Plan approval:** no: the agent runs through to the pull request.
- **When it is done** (merged and closed out, or closed by its route): it is the last story in its lane. It also unblocks orchestrator-sandbox#4 (not an Iteration 4 story).

## Decided for this work

Append this block, word for word, to `.dev/issues/1/issue-summary.md` in step 4 below.

- **Question:** A throwaway target for the `/sc:issue` plan and replan flow. It adds `subtract(a, b)` next to `add` in `calc.py` (the body ticks step 1, but `calc.py` on main still has only `add`, per the card). The round 2 plan adds `test_calc.py` with `test_subtract_returns_difference` and `test_add_unchanged`. **Decided:** The rehearsal owner decides at the start which of orchestrator-sandbox#1 and orchestrator-sandbox#4 owns the test file. Recommended: orchestrator-sandbox#1 lands subtract only, and orchestrator-sandbox#4 keeps the test, so the watcher rehearsal still has work to find; if orchestrator-sandbox#1 round 2 runs first, orchestrator-sandbox#4 must add a different case (for example a negative-number case).
- **Between people:** orchestrator-sandbox#1 and orchestrator-sandbox#2 edit the same file calc.py in the orchestrator-sandbox repository: run in sequence.
- **Take into account:** orchestrator-sandbox#4 (Ryan, Later): orchestrator-sandbox#4 asks for the same subtract test and needs subtract first | #770 and Iteration 3 #818 (W10): a sandbox issue can be the issue for the recorded live run, and orchestrator-sandbox#4 needs this issue first for that (W5 and W6 are closed, so they no longer need the run)
- **Take into account:** orchestrator-sandbox#2 (Ryan, Later): orchestrator-sandbox#2 and orchestrator-sandbox#3 also edit `calc.py`, so two live runs at once conflict
- **Take into account:** orchestrator-sandbox#3 (Ryan, Later): orchestrator-sandbox#2 and orchestrator-sandbox#3 also edit `calc.py`, so two live runs at once conflict
- **Take into account:** IronClaude#770 (Ryan, Iteration 4): #770 and Iteration 3 #818 (W10): a sandbox issue can be the issue for the recorded live run, and orchestrator-sandbox#4 needs this issue first for that (W5 and W6 are closed, so they no longer need the run)
- **Take into account:** IronClaude#818 (outside this planning set; read its current status): #770 and Iteration 3 #818 (W10): a sandbox issue can be the issue for the recorded live run, and orchestrator-sandbox#4 needs this issue first for that (W5 and W6 are closed, so they no longer need the run)
- **Take into account:** IronClaude#721 (outside this planning set; read its current status): #721: the plan and replan text reads the claim estimate rubric that #721 changes, so a replan after #721 may read differently

## Expected route

Feature, medium: `/sc:brainstorm --blind` on the summary, `/sc:design` from its merged requirements, `/sc:workflow --depth standard --handoff none` on the design, then `/sc:implement` the printed plan. Model line: `claude-gw-tier1b`. (The claim writes the real steps into `next-steps.md` from its chains, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`; `/sc:recommend` may adjust them.)

## Your steps

The lead has already checked that this story may start and made this worktree. Run these steps in order (they keep the numbers of the story workflow in the epic file). If the Expected route above starts with **Route (replaces steps 5 to 10)**, run steps 3 and 4, then that paragraph instead of steps 5 to 10.

3. **Claim (agent).** If your Scope line names an open pull request that you continue, first run `gh pr checkout <number> --repo IronbellyOrg/orchestrator-sandbox` in this worktree, so you work on that pull request's branch. Then `/sc:issue --claim 1 --pipeline none`. It assigns the issue, checks the issue text against today's code, and writes `.dev/issues/1/issue-summary.md` and `.dev/issues/1/next-steps.md`.
4. **Decisions (agent).** Append the story's **Decided for this work** block, word for word, to the end of `.dev/issues/1/issue-summary.md` under the heading `## Decided for this work (iteration 4)`, with any answer the lead typed in for it. Every later step reads that file, so the decisions reach the plan. Do this before step 5.
5. **Next steps (agent).** If you continue an open pull request, first read its diff against the issue (`gh pr diff <number> --repo IronbellyOrg/orchestrator-sandbox`) and do only what it leaves undone. Open `next-steps.md`. Its first line names the model tier it was written for; if this session runs on a lower tier, say so and carry on. Run each step through the Skill tool, in order, in this session, up to and including the planning step; never run a step inside a subagent. `/sc:implement` is step 7: never run it from `next-steps.md` before step 6 is done. The story's explicit **Expected route**, decisions and gates are binding: brainstorm and design remain mandatory for new work, whatever its size. If generated `next-steps.md` omits a required stage, run the missing stage in the route's order rather than silently skipping it; record the discrepancy. An explicit **Route (replaces steps 5 to 10)** for existing or non-build work still governs instead. For a bug: if the diagnosis report is inconclusive, failed or blocked, do not plan or apply a fix; stop and report it.
6. **Plan (agent).** The planning step (`/sc:workflow`) required by the story's route, including a simple-bug route, prints a plan path, `.dev/tasks/to-do/<id>/<id>.md`, and an advisory check result. Read both. Fix every gap the check names before implementing. If the story says **Plan approval: yes**, stop here: say in the terminal that the plan at that path waits for approval, and wait for the owner's go.
7. **Implement (agent).** `/sc:implement <plan path>`. It implements each step, checks it against the plan's acceptance criteria and ends with an independent final review. If it stops with `E-RESUME-NEEDED`, run the same command again. If it stops with `E-HALT-QA` (a step still fails after its retries), stop and report the step and the progress file path: the owner either has the code fixed and the same command run again, or accepts the explained gap in this session, which `/sc:implement` records itself.
8. **Confirm (agent).** Read `progress.md` beside the plan and the final review. Every step must pass. Run the related tests yourself if nothing ran them.
9. **Commit and push (agent).** If you continue an open pull request: skip the next check, commit on its branch and push to that branch. Otherwise first check that no pull request exists for this branch: `gh pr list --repo IronbellyOrg/orchestrator-sandbox --head <branch> --state all` must print nothing; if one exists, stop and report it. Commit on a feature branch made from `main`, with a conventional-commit message (`type(scope): message`). Stage the changed files and `.dev/tasks`; never anything under `.claude/` or `.dev/issues/`. Push the feature branch to `origin`; never push `main` or any other base branch.
10. **Pull request (agent).** If you continue an open pull request: `/sc:pr-submit --monitor 3 --pr <number>`. Otherwise `/sc:pr-submit --monitor 3 --head <branch> --base main --title "<title>" --body "<body>"`. The body carries the story's **Decided for this work** block. Write `Fixes #1` only when the pull request delivers the whole issue; otherwise `Refs #1` and say what is left. Stay with it until every check is green and every review comment is handled, then report.

## When you finish, or stop

Write `.dev/issues/1/result.md` with exactly three lines: `outcome: succeeded` (or `failed`, `blocked` or `partial`), `artifacts: <repo-relative paths, comma separated>`, `pull_request: <number or none>`. Then say in your terminal, in a few lines, what you did, what is left and the pull request link; the lead reads it there. Never merge.
