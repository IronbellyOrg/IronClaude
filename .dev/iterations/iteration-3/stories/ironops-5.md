# Story IronOps#5: pve5 collector suite: 10 failures from profiles missing a firmware field (STOR-016 gate)

You are the agent for this one story. Follow this file from top to bottom, in this session. Repository `IronbellyOrg/IronOps`, base branch `main`. Issue: https://github.com/IronbellyOrg/IronOps/issues/5

This story file lives in the IronClaude repository, not in `IronbellyOrg/IronOps`: your worktree has no copy of it. Your lead gave you the path of the file in the lead's IronClaude checkout; read it from there. Commands below that name `IronbellyOrg/IronOps` run in your worktree of that repository.

Epic E4B (swill-ib, addendum to Iteration 3): The pin-bump record, the command front-matter check, the pve5 test fixtures and three verify-and-close chores (Coder#544, IronOps#3 and InfraDocs#26) are done, each in its own repository, with nothing that waits on a condition, on Iteration 3 work of another person or on Ironeye.
Feature: E4B-F4 Proxmox infrastructure and the claude-pve wrapper. Story E4B-F4-S2, number 5 in the epic's order.

## This story

- **Issue:** [IronOps#5](https://github.com/IronbellyOrg/IronOps/issues/5) pve5 collector suite: 10 failures from profiles missing a firmware field (STOR-016 gate)
- **Feature:** E4B-F4 Proxmox infrastructure and the claude-pve wrapper
- **Priority:** Medium; **complexity:** not set; **kind:** test; **size:** S
- **Lane:** E4B-L4, story 1 of 1 (IronOps#5)
- **Start when:** now.
- **Plan approval:** no (see Route).
- **When it is done** (merged and closed out, or closed by its Route): it is the last story in its lane.

## Decided for this work

Append this block, word for word, to `.dev/issues/5/issue-summary.md` in step 4 below.

- **First:** run `pve/scripts/tests/test-pve5-storage-reconciliation-collector.sh` and read the first failing note. The issue says all ten failures are one cause (a profile with no firmware field makes the STOR-016 gate refuse with exit code 4), but the card notes the ten tests build synthetic profiles that already carry `DISK_n_FIRMWARE`, so the stated cause may be wrong (UNVERIFIED until the suite is run).
- **Scope (recommended answer, decided at the start by the owner of this story and recorded in the pull request):** fix test fixtures or the tests only: add the firmware field to the synthetic fixtures, or separate the hermetic tests from the STOR-016 gate (options 1 and 3 of the issue). Never edit the copied operator profiles under `pve/runbooks/pve5-onboard/`: InfraDocs wins on node history (`pve/runbooks/README.md`). Real operator profiles do not need a firmware field: the collector comments say firmware is absent by design and ignored outside test mode (card; read the comments to confirm).

## What other issues decide about the same subject

These are decisions made on other issues that this story must honor. They are not new requirements; where one conflicts with the issue text, follow the decision and say so in the pull request or the closing comment. A line that says an owner holds or approves something is not approval to do it.

- IronOps#3 (swill-ib, Iteration 3): the checked-in pve5 profiles and the collector are now IronOps copies of InfraDocs evidence, so this fix stays in fixtures or tests. If IronOps#3 were reverted to the two-root split, the fixture paths in this suite would change.

## Expected route

**Expected route:** Bug, simple (a failing test). The claim writes `next-steps.md`: `/sc:troubleshoot --depth quick` with the summary as context (no `--fix`), then `/sc:implement` the report it prints. Model line `claude-gw-tier2`.

## Your steps

The lead has already checked that this story may start and made this worktree. Run these steps in order (they keep the numbers of the story workflow in the epic file). If the Expected route above starts with **Route (replaces steps 5 to 10)**, run steps 3 and 4, then that paragraph instead of steps 5 to 10.

3. **Claim (agent).** If your Scope line names an open pull request that you continue, first run `gh pr checkout <number> --repo IronbellyOrg/IronOps` in this worktree, so you work on that pull request's branch. Then `/sc:issue --claim 5 --pipeline none`. It assigns the issue, checks the issue text against today's code, and writes `.dev/issues/5/issue-summary.md` and `.dev/issues/5/next-steps.md`.
4. **Decisions (agent).** Append the story's **Decided for this work** block, word for word, to the end of `.dev/issues/5/issue-summary.md` under the heading `## Decided for this work (iteration 3)`, with any answer the lead typed in for it. Every later step reads that file, so the decisions reach the plan. Do this before step 5.
5. **Next steps (agent).** If you continue an open pull request, first read its diff against the issue (`gh pr diff <number> --repo IronbellyOrg/IronOps`) and do only what it leaves undone. Open `next-steps.md`. Its first line names the model tier it was written for; if this session runs on a lower tier, say so and carry on. Run each step through the Skill tool, in order, in this session, up to and including the planning step; never run a step inside a subagent. `/sc:implement` is step 7: never run it from `next-steps.md` before step 6 is done. The story's **Expected route** says what the steps should look like; if `next-steps.md` differs, follow `next-steps.md` and note the difference in your report. For a bug: if the diagnosis report is inconclusive, failed or blocked, do not plan or apply a fix; stop and report it.
6. **Plan (agent).** For a simple bug there is no plan: the diagnosis report goes straight to step 7. Otherwise the planning step (`/sc:workflow`) prints a plan path, `.dev/tasks/to-do/<id>/<id>.md`, and an advisory check result. Read both. Fix every gap the check names before implementing. If the story says **Plan approval: yes**, stop here: say in the terminal that the plan at that path waits for approval, and wait for the owner's go.
7. **Implement (agent).** `/sc:implement <plan path>`. It implements each step, checks it against the plan's acceptance criteria and ends with an independent final review. If it stops with `E-RESUME-NEEDED`, run the same command again. If it stops with `E-HALT-QA` (a step still fails after its retries), stop and report the step and the progress file path: the owner either has the code fixed and the same command run again, or accepts the explained gap in this session, which `/sc:implement` records itself.
8. **Confirm (agent).** Read `progress.md` beside the plan and the final review. Every step must pass. Run the related tests yourself if nothing ran them.
9. **Commit and push (agent).** If you continue an open pull request: skip the next check, commit on its branch and push to that branch. Otherwise first check that no pull request exists for this branch: `gh pr list --repo IronbellyOrg/IronOps --head <branch> --state all` must print nothing; if one exists, stop and report it. Commit on a feature branch made from `main`, with a conventional-commit message (`type(scope): message`). Stage the changed files and `.dev/tasks`; never anything under `.claude/` or `.dev/issues/`. Push the feature branch to `origin`; never push `main` or `master`.
10. **Pull request (agent).** If you continue an open pull request: `/sc:pr-submit --monitor 3 --pr <number>`. Otherwise `/sc:pr-submit --monitor 3 --head <branch> --base main --title "<title>" --body "<body>"`. The body carries the story's **Decided for this work** block. Write `Fixes #5` only when the pull request delivers the whole issue; otherwise `Refs #5` and say what is left. Stay with it until every check is green and every review comment is handled, then report.

## When you finish, or stop

Write `.dev/issues/5/result.md` with exactly three lines: `outcome: succeeded` (or `failed`, `blocked` or `partial`), `artifacts: <repo-relative paths, comma separated>`, `pull_request: <number or none>`. Then say in your terminal, in a few lines, what you did, what is left and the pull request link; the lead reads it there. Never merge.
