# Story InfraDocs#26: pve3: guest mm corruption on VM102 (coder) - host CPU on pre-mitigation microcode 0x123; boot disk failing (ISS-P05/ISS-P06)

You are the agent for this one story. Follow this file from top to bottom, in this session. Repository `IronbellyOrg/InfraDocs`, base branch `main`. Issue: https://github.com/IronbellyOrg/InfraDocs/issues/26

Epic E1 (Ryan): the coordinator skill is built and its person-facing views (dashboard, work report, contact agents) and closeout and worktree tooling work, so an approved issue reaches a merged pull request without a person passing it along (plus the claim-pipeline, watcher and workspace-platform issues assigned to Ryan on GitHub, the watcher setup runbook rewrite and the seven-day live review of the watcher, which waits until the watcher has run live, and a few unassigned ones that share files with his coordinator stories or were moved to him to balance the load; owner ruling 1 Dec: every IronOps and InfraDocs issue is his, because only the ironbelly account can push to those repositories, so the pve and claude-pve infrastructure issues of Iteration 4 and IronOps#3, IronOps#5 and InfraDocs#26 of Iteration 3 are his); since 4 Dec also the repository governance decision from Leandro that only an organization owner can apply (rulesets on the private repositories, #839), and his own open Iteration 3 issues carried into Iteration 4.
Feature: E1-F6 Proxmox infrastructure and the claude-pve wrapper. Story E1-F6-S10, number 30 in the epic's order of completion.

## This story

- **Issue:** [InfraDocs#26](https://github.com/IronbellyOrg/InfraDocs/issues/26) pve3: guest mm corruption on VM102 (coder) - host CPU on pre-mitigation microcode 0x123; boot disk failing (ISS-P05/ISS-P06)
- **Repository:** `IronbellyOrg/InfraDocs`, base branch `main`; story file `infradocs-26.md`
- **Feature:** E1-F6 Proxmox infrastructure and the claude-pve wrapper
- **Priority:** Low; **complexity:** not set on GitHub (counted as Medium); **kind:** bug-fix; **size:** XS
- **Lane:** E1-L26, story 1 of 1 (InfraDocs#26)
- **Start when:** start now.
- **Plan approval:** no (see Route).
- **When it is done** (merged and closed out, or closed by its route): it is the last story in its lane.

## Decided for this work

Append this block, word for word, to `.dev/issues/26/issue-summary.md` in step 4 below.

- **Question:** It is stale: ISS-P05 and ISS-P06 were closed on 2026-07-30 and the CPU was replaced (card, from InfraDocs `systems/pve3.md`). Only ISS-P07 (read the removed ADATA disk's label against serial 2I1120017618) remains, and it lives in the host record. The decision is to close the issue and keep the label check in `systems/pve3.md`. **Decided:** Close it as superseded by the host record, with the ISS-P07 label check kept in `systems/pve3.md`; no other issue changes.
- **How it is in Iteration 4:** Moved into Iteration 4 at the request of Clay on 4 Dec 2026, carried over from Iteration 3 (still open when Iteration 3 ends on 6 Dec, with or without a pull request); every open Iteration 3 issue moves into Iteration 4. Status on 4 Dec: stale; left: the closing note (superseded by the host record) and the close.
- **Take into account:** IronOps#6 (Ryan, Iteration 4): it adds `cpu.microcode` because `cpu.summary` omits the revision and `kernel.microcode` can be silent; this issue's verify step uses `kernel.microcode`, which only matters if the issue stays open
- **Take into account:** InfraDocs#25 (Ryan, Iteration 4): this issue's device-name drift (a disk once called `/dev/nvme1` now enumerates as `/dev/nvme2`) is the same "never infer from a device name" rule that `pci device-path` is built on. No decision to carry in either case.

## Expected route

**Route (replaces steps 5 to 10):** Verify and close, no new code. Read InfraDocs `systems/pve3.md` on `main` to confirm ISS-P05 and ISS-P06 are closed and the CPU was replaced, post a closing note that the issue is superseded by the host record (the ISS-P07 label check stays there), then close the issue. If the host record says otherwise, stop and report it.

## Your steps

The lead has already checked that this story may start and made this worktree. Run these steps in order (they keep the numbers of the story workflow in the epic file). If the Expected route above starts with **Route (replaces steps 5 to 10)**, run steps 3 and 4, then that paragraph instead of steps 5 to 10.

3. **Claim (agent).** If your Scope line names an open pull request that you continue, first run `gh pr checkout <number> --repo IronbellyOrg/InfraDocs` in this worktree, so you work on that pull request's branch. Then `/sc:issue --claim 26 --pipeline none`. It assigns the issue, checks the issue text against today's code, and writes `.dev/issues/26/issue-summary.md` and `.dev/issues/26/next-steps.md`.
4. **Decisions (agent).** Append the story's **Decided for this work** block, word for word, to the end of `.dev/issues/26/issue-summary.md` under the heading `## Decided for this work (iteration 4)`, with any answer the lead typed in for it. Every later step reads that file, so the decisions reach the plan. Do this before step 5.
5. **Next steps (agent).** If you continue an open pull request, first read its diff against the issue (`gh pr diff <number> --repo IronbellyOrg/InfraDocs`) and do only what it leaves undone. Open `next-steps.md`. Its first line names the model tier it was written for; if this session runs on a lower tier, say so and carry on. Run each step through the Skill tool, in order, in this session, up to and including the planning step; never run a step inside a subagent. `/sc:implement` is step 7: never run it from `next-steps.md` before step 6 is done. The story's explicit **Expected route**, decisions and gates are binding: brainstorm and design remain mandatory for new work, whatever its size. If generated `next-steps.md` omits a required stage, run the missing stage in the route's order rather than silently skipping it; record the discrepancy. An explicit **Route (replaces steps 5 to 10)** for existing or non-build work still governs instead. For a bug: if the diagnosis report is inconclusive, failed or blocked, do not plan or apply a fix; stop and report it.
6. **Plan (agent).** The planning step (`/sc:workflow`) required by the story's route, including a simple-bug route, prints a plan path, `.dev/tasks/to-do/<id>/<id>.md`, and an advisory check result. Read both. Fix every gap the check names before implementing. If the story says **Plan approval: yes**, stop here: say in the terminal that the plan at that path waits for approval, and wait for the owner's go.
7. **Implement (agent).** `/sc:implement <plan path>`. It implements each step, checks it against the plan's acceptance criteria and ends with an independent final review. If it stops with `E-RESUME-NEEDED`, run the same command again. If it stops with `E-HALT-QA` (a step still fails after its retries), stop and report the step and the progress file path: the owner either has the code fixed and the same command run again, or accepts the explained gap in this session, which `/sc:implement` records itself.
8. **Confirm (agent).** Read `progress.md` beside the plan and the final review. Every step must pass. Run the related tests yourself if nothing ran them.
9. **Commit and push (agent).** If you continue an open pull request: skip the next check, commit on its branch and push to that branch. Otherwise first check that no pull request exists for this branch: `gh pr list --repo IronbellyOrg/InfraDocs --head <branch> --state all` must print nothing; if one exists, stop and report it. Commit on a feature branch made from `main`, with a conventional-commit message (`type(scope): message`). Stage the changed files and `.dev/tasks`; never anything under `.claude/` or `.dev/issues/`. Push the feature branch to `origin`; never push `main` or any other base branch.
10. **Pull request (agent).** If you continue an open pull request: `/sc:pr-submit --monitor 3 --pr <number>`. Otherwise `/sc:pr-submit --monitor 3 --head <branch> --base main --title "<title>" --body "<body>"`. The body carries the story's **Decided for this work** block. Write `Fixes #26` only when the pull request delivers the whole issue; otherwise `Refs #26` and say what is left. Stay with it until every check is green and every review comment is handled, then report.

## When you finish, or stop

Write `.dev/issues/26/result.md` with exactly three lines: `outcome: succeeded` (or `failed`, `blocked` or `partial`), `artifacts: <repo-relative paths, comma separated>`, `pull_request: <number or none>`. Then say in your terminal, in a few lines, what you did, what is left and the pull request link; the lead reads it there. Never merge.
