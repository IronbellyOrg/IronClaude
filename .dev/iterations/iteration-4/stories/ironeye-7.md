# Story Ironeye#7: [feat] Goal Oriented Reporting

You are the agent for this one story. Follow this file from top to bottom, in this session. Repository `IronbellyOrg/Ironeye`, base branch `main`. Issue: https://github.com/IronbellyOrg/Ironeye/issues/7

Epic E1 (Ryan): the coordinator skill is built and its person-facing views (dashboard, work report, contact agents) and closeout and worktree tooling work, so an approved issue reaches a merged pull request without a person passing it along (plus the claim-pipeline, watcher and workspace-platform issues assigned to Ryan on GitHub, the watcher setup runbook rewrite and the seven-day live review of the watcher, which waits until the watcher has run live, and a few unassigned ones that share files with his coordinator stories or were moved to him to balance the load; owner ruling 1 Dec: every IronOps and InfraDocs issue is his, because only the ironbelly account can push to those repositories, so the pve and claude-pve infrastructure issues of Iteration 4 and IronOps#3, IronOps#5 and InfraDocs#26 of Iteration 3 are his); since 4 Dec also the repository governance decision from Leandro that only an organization owner can apply (rulesets on the private repositories, #839), and his own open Iteration 3 issues carried into Iteration 4.
Feature: E1-F11 Ironeye team AI-activity reporting. Story E1-F11-S1, number 44 in the epic's order of completion.

## This story

- **Issue:** [Ironeye#7](https://github.com/IronbellyOrg/Ironeye/issues/7) [feat] Goal Oriented Reporting
- **Repository:** `IronbellyOrg/Ironeye`, base branch `main`; story file `ironeye-7.md`
- **Feature:** E1-F11 Ironeye team AI-activity reporting
- **Priority:** Medium; **complexity:** not set on GitHub (counted as Medium); **kind:** enhancement; **size:** M
- **Lane:** E1-L38, story 1 of 1 (Ironeye#7)
- **Start when:** start now.
- **Plan approval:** no: the agent runs through to the pull request.
- **When it is done** (merged and closed out, or closed by its route): it is the last story in its lane.

## Decided for this work

Append this block, word for word, to `.dev/issues/7/issue-summary.md` in step 4 below.

- **Question:** Which Level 1 goals and KPIs count (the first deliverable, not yet named, and it belongs to the assignee); the Level, goal and KPI model; a new report template and its criteria; whether the KPIs need new metrics in the `clean.py` rollup; who receives the reports (team leaders). **Decided:** The owner of this story decides at the start and records it in the pull request: a small Level 1 list of goals and KPIs built from the weekly rollup fields that already exist; the leader report written to the `.runs/` folder of #40009 and kept to one short page of tables; any committed digest is a separate redacted file gated on the Ironeye access answer.
- **How it is in Iteration 4:** (an open question is answered inside the work)
- **Between people:** Ironeye#7 and #40009 edit the same Ironeye skill: land #40009 first.
- **Take into account:** Ironeye#9 (closed or outside this plan; read its current status): it moves the skill output to `./.runs/` and ignores it, and the raw logs hold named-individual reviews and possible secrets (card), so leader-facing reports follow the same never-committed rule unless a redacted copy is chosen
- **Take into account:** Coder#432 (Clay, Iteration 4): Clay's general note asks that recurring reports stay short ("nothing daily over half a page, tables weekly at most"), and the Ironeye access list asked there (who can read the repository, Clay's push access "if the weekly digest is to be committed there") decides whether a digest can be committed (UNVERIFIED that its digest is this report: read the Q38 to Q40 answers of Coder#432)
- **Take into account:** Ironeye#8 (Ryan, Later): it ingests these reports and KPI data, so the report must keep a machine-readable data part
- **Take into account:** Ironeye#5 (Ryan, Later): it would supply failure signals for the KPIs.

## Expected route

Feature, medium: `/sc:brainstorm --blind` on the summary, `/sc:design` from its merged requirements, `/sc:workflow --depth standard --handoff none` on the design, then `/sc:implement` the printed plan. Model line: `claude-gw-tier1b`. (The claim writes the real steps into `next-steps.md` from its chains, `src/superclaude/skills/sc-issue-protocol/refs/chains.md`; `/sc:recommend` may adjust them.)

## Your steps

The lead has already checked that this story may start and made this worktree. Run these steps in order (they keep the numbers of the story workflow in the epic file). If the Expected route above starts with **Route (replaces steps 5 to 10)**, run steps 3 and 4, then that paragraph instead of steps 5 to 10.

3. **Claim (agent).** If your Scope line names an open pull request that you continue, first run `gh pr checkout <number> --repo IronbellyOrg/Ironeye` in this worktree, so you work on that pull request's branch. Then `/sc:issue --claim 7 --pipeline none`. It assigns the issue, checks the issue text against today's code, and writes `.dev/issues/7/issue-summary.md` and `.dev/issues/7/next-steps.md`.
4. **Decisions (agent).** Append the story's **Decided for this work** block, word for word, to the end of `.dev/issues/7/issue-summary.md` under the heading `## Decided for this work (iteration 4)`, with any answer the lead typed in for it. Every later step reads that file, so the decisions reach the plan. Do this before step 5.
5. **Next steps (agent).** If you continue an open pull request, first read its diff against the issue (`gh pr diff <number> --repo IronbellyOrg/Ironeye`) and do only what it leaves undone. Open `next-steps.md`. Its first line names the model tier it was written for; if this session runs on a lower tier, say so and carry on. Run each step through the Skill tool, in order, in this session, up to and including the planning step; never run a step inside a subagent. `/sc:implement` is step 7: never run it from `next-steps.md` before step 6 is done. The story's explicit **Expected route**, decisions and gates are binding: brainstorm and design remain mandatory for new work, whatever its size. If generated `next-steps.md` omits a required stage, run the missing stage in the route's order rather than silently skipping it; record the discrepancy. An explicit **Route (replaces steps 5 to 10)** for existing or non-build work still governs instead. For a bug: if the diagnosis report is inconclusive, failed or blocked, do not plan or apply a fix; stop and report it.
6. **Plan (agent).** The planning step (`/sc:workflow`) required by the story's route, including a simple-bug route, prints a plan path, `.dev/tasks/to-do/<id>/<id>.md`, and an advisory check result. Read both. Fix every gap the check names before implementing. If the story says **Plan approval: yes**, stop here: say in the terminal that the plan at that path waits for approval, and wait for the owner's go.
7. **Implement (agent).** `/sc:implement <plan path>`. It implements each step, checks it against the plan's acceptance criteria and ends with an independent final review. If it stops with `E-RESUME-NEEDED`, run the same command again. If it stops with `E-HALT-QA` (a step still fails after its retries), stop and report the step and the progress file path: the owner either has the code fixed and the same command run again, or accepts the explained gap in this session, which `/sc:implement` records itself.
8. **Confirm (agent).** Read `progress.md` beside the plan and the final review. Every step must pass. Run the related tests yourself if nothing ran them.
9. **Commit and push (agent).** If you continue an open pull request: skip the next check, commit on its branch and push to that branch. Otherwise first check that no pull request exists for this branch: `gh pr list --repo IronbellyOrg/Ironeye --head <branch> --state all` must print nothing; if one exists, stop and report it. Commit on a feature branch made from `main`, with a conventional-commit message (`type(scope): message`). Stage the changed files and `.dev/tasks`; never anything under `.claude/` or `.dev/issues/`. Push the feature branch to `origin`; never push `main` or any other base branch.
10. **Pull request (agent).** If you continue an open pull request: `/sc:pr-submit --monitor 3 --pr <number>`. Otherwise `/sc:pr-submit --monitor 3 --head <branch> --base main --title "<title>" --body "<body>"`. The body carries the story's **Decided for this work** block. Write `Fixes #7` only when the pull request delivers the whole issue; otherwise `Refs #7` and say what is left. Stay with it until every check is green and every review comment is handled, then report.

## When you finish, or stop

Write `.dev/issues/7/result.md` with exactly three lines: `outcome: succeeded` (or `failed`, `blocked` or `partial`), `artifacts: <repo-relative paths, comma separated>`, `pull_request: <number or none>`. Then say in your terminal, in a few lines, what you did, what is left and the pull request link; the lead reads it there. Never merge.
