# Story Ironbrain#4: Ironbrain: open decisions and remaining work after discovery (2026-11-02)

You are the agent for this one story. Follow this file from top to bottom, in this session. Repository `IronbellyOrg/Ironbrain`, base branch `main`. Issue: https://github.com/IronbellyOrg/Ironbrain/issues/4

Epic E2 (Clay): the claim and approval pipeline, the review panel and troubleshoot are dependable, all reflect work and the review rules around it are dependable (reflect, workflow surgical remediation, adversarial scoring, when a finding blocks; owner ruling 6 Dec: it all went to Clay; the spec-panel step of sc:design and the bounded recovery for a review agent that does not deliver stay with William), the coordinator runs reliably in workspaces (sweep, wake, restart), and the Orca build and Coder workspace platform stay current and keep our changes working (owner ruling 30 Nov: the whole Orca catch-up, the upstream sync assessment and the central upstream monitor, read together as one cluster in ORCA-UPSTREAM-CLUSTER.md), and ccsession and the model aliases and ids are consistent and documented (plus the release, Ironbrain, closeout, watcher and GFxAI issues already assigned to Clay, and no Ironeye issue: since the owner rule of 2 Dec every Ironeye issue is Ryan's); since 4 Dec also, from Leandro, the unattended mode of /sc:implement (read with #930), the IronFlow CI spec review and the llm-workflows new-project route, and his own open Iteration 3 issues carried into Iteration 4.
Feature: E2-F8 Ironbrain company knowledge base. Story E2-F8-S1, number 46 in the epic's order of completion.

## This story

- **Issue:** [Ironbrain#4](https://github.com/IronbellyOrg/Ironbrain/issues/4) Ironbrain: open decisions and remaining work after discovery (2026-11-02)
- **Repository:** `IronbellyOrg/Ironbrain`, base branch `main`; story file `ironbrain-4.md`
- **Feature:** E2-F8 Ironbrain company knowledge base
- **Priority:** Medium; **complexity:** not set on GitHub (counted as Medium); **kind:** decision; **size:** L
- **Lane:** E2-L32, story 1 of 1 (Ironbrain#4)
- **Start when:** start now; a gate or status note applies (shown on this story): read it before starting.
- **Plan approval:** no: the agent runs through to the pull request.
- **When it is done** (merged and closed out, or closed by its route): it is the last story in its lane. It also unblocks Ironbrain#2 (not an Iteration 4 story).

## Decided for this work

Append this block, word for word, to `.dev/issues/4/issue-summary.md` in step 4 below.

- **Gate or status note (overrides anything below):** Prepare the draft review and validation plan and the proposed answers. Approval, private-source connection, deployment and closure stay with the owner.
- **Question:** Eight owner decisions (approve the drafts; Langfuse, OpenFGA and the gateway; owners and dates; device and workload management; the actual version 1 containers; issues and merge; O-series disposition; codegraph in the comparison baseline) and four unstarted items (validate AnythingLLM, finish reading the evidence, codegraph telemetry off on other machines, independent review). The comment proposes a bounded runtime-validation plan with synthetic users before any real-source indexing. **Decided:** The owner of this story decides at the start with the recommendations written in the issue and records them: prepare the drafts for approval with the corrections of decision 6 (the owner approves), keep the historical positions on Langfuse, OpenFGA and the gateway as written, and do only the small items that need no approval (the codegraph telemetry check and writing the runtime-validation plan); nothing is built.
- **How it is in Iteration 4:** (an open question is answered inside the work)
- **Take into account:** Ironbrain#2 (Clay, Later): its items 1 to 6 stay required with owner revisions (decision 6), so approving the drafts must cover its retrieval, categorization, ingestion and freshness asks; item 11 (codegraph telemetry off on every machine that runs it) touches the Coder workspace image, which is not an issue of this set: its startup script sets `CODEGRAPH_TELEMETRY=0` for the version probe (startup.sh line 1094) and starts `codegraph-sweep` on every workspace (line 1448), and UNVERIFIED is whether the sweep also runs with telemetry off (read `/etc/skel/.aienv` in the image).

## Expected route

Feature, medium: `/sc:brainstorm --blind` on the summary, `/sc:design` from its merged requirements, `/sc:workflow --depth standard --handoff none` on the design, then `/sc:implement` the printed plan. Model line: `claude-gw-tier1b`. (The claim writes the real steps into `next-steps.md` from its chains, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`; `/sc:recommend` may adjust them.)

## Your steps

The lead has already checked that this story may start and made this worktree. Run these steps in order (they keep the numbers of the story workflow in the epic file). If the Expected route above starts with **Route (replaces steps 5 to 10)**, run steps 3 and 4, then that paragraph instead of steps 5 to 10.

3. **Claim (agent).** If your Scope line names an open pull request that you continue, first run `gh pr checkout <number> --repo IronbellyOrg/Ironbrain` in this worktree, so you work on that pull request's branch. Then `/sc:issue --claim 4 --pipeline none`. It assigns the issue, checks the issue text against today's code, and writes `.dev/issues/4/issue-summary.md` and `.dev/issues/4/next-steps.md`.
4. **Decisions (agent).** Append the story's **Decided for this work** block, word for word, to the end of `.dev/issues/4/issue-summary.md` under the heading `## Decided for this work (iteration 4)`, with any answer the lead typed in for it. Every later step reads that file, so the decisions reach the plan. Do this before step 5.
5. **Next steps (agent).** If you continue an open pull request, first read its diff against the issue (`gh pr diff <number> --repo IronbellyOrg/Ironbrain`) and do only what it leaves undone. Open `next-steps.md`. Its first line names the model tier it was written for; if this session runs on a lower tier, say so and carry on. Run each step through the Skill tool, in order, in this session, up to and including the planning step; never run a step inside a subagent. `/sc:implement` is step 7: never run it from `next-steps.md` before step 6 is done. The story's **Expected route** says what the steps should look like; if `next-steps.md` differs, follow `next-steps.md` and note the difference in your report. For a bug: if the diagnosis report is inconclusive, failed or blocked, do not plan or apply a fix; stop and report it.
6. **Plan (agent).** For a simple bug there is no plan: the diagnosis report goes straight to step 7. Otherwise the planning step (`/sc:workflow`) prints a plan path, `.dev/tasks/to-do/<id>/<id>.md`, and an advisory check result. Read both. Fix every gap the check names before implementing. If the story says **Plan approval: yes**, stop here: say in the terminal that the plan at that path waits for approval, and wait for the owner's go.
7. **Implement (agent).** `/sc:implement <plan path>`. It implements each step, checks it against the plan's acceptance criteria and ends with an independent final review. If it stops with `E-RESUME-NEEDED`, run the same command again. If it stops with `E-HALT-QA` (a step still fails after its retries), stop and report the step and the progress file path: the owner either has the code fixed and the same command run again, or accepts the explained gap in this session, which `/sc:implement` records itself.
8. **Confirm (agent).** Read `progress.md` beside the plan and the final review. Every step must pass. Run the related tests yourself if nothing ran them.
9. **Commit and push (agent).** If you continue an open pull request: skip the next check, commit on its branch and push to that branch. Otherwise first check that no pull request exists for this branch: `gh pr list --repo IronbellyOrg/Ironbrain --head <branch> --state all` must print nothing; if one exists, stop and report it. Commit on a feature branch made from `main`, with a conventional-commit message (`type(scope): message`). Stage the changed files and `.dev/tasks`; never anything under `.claude/` or `.dev/issues/`. Push the feature branch to `origin`; never push `main` or any other base branch.
10. **Pull request (agent).** If you continue an open pull request: `/sc:pr-submit --monitor 3 --pr <number>`. Otherwise `/sc:pr-submit --monitor 3 --head <branch> --base main --title "<title>" --body "<body>"`. The body carries the story's **Decided for this work** block. Write `Fixes #4` only when the pull request delivers the whole issue; otherwise `Refs #4` and say what is left. Stay with it until every check is green and every review comment is handled, then report.

## When you finish, or stop

Write `.dev/issues/4/result.md` with exactly three lines: `outcome: succeeded` (or `failed`, `blocked` or `partial`), `artifacts: <repo-relative paths, comma separated>`, `pull_request: <number or none>`. Then say in your terminal, in a few lines, what you did, what is left and the pull request link; the lead reads it there. Never merge.
