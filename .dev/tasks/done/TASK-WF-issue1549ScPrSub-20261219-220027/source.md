Inline prompt (verbatim): issue 1549: /sc:pr-submit: a pull request must never stay a draft forever; read gh issue 1549 on IronbellyOrg/IronClaude with its comments, and the description file /home/coder/workspaces/IronFlow/.dev/specs/release-pipeline-issues/12-pr-submit-draft-hold.md; obey its Build small section --depth standard --handoff none

The description file named by the prompt follows, byte for byte (the issue on GitHub carries the same text; its accuracy-check comment says every code claim below is still true on origin/integration 900a8f619).

---

Title: /sc:pr-submit: a pull request must never stay a draft forever

Sub-issue 12 of the release pipeline parent issue. Skill changed: `sc-pr-submit-protocol` (`refs/merge-guard.md`, `SKILL.md` where it names the held ends) and its code in `src/superclaude/pr_submit/` (`merge_guard.py` `final_release_decision`, `reviewers.py` `codex_security_review` and `fresh_poll_evidence`).

## Problem

At `--monitor 3` the skill holds the pull request as a draft and marks it ready in one place only. Pull requests are left as drafts that Ryan cannot merge, over things that are not the pull request's problem. On 19 Dec this happened four times: 1461 (the 6.5.0 prep pull request) and 1538 (a fix pull request of that release), and 1542 and 1543 of this parent issue, which the coordinator released by hand after a 20-minute wait. Clay, 19 Dec: "How are these getting left in draft?? This has to be fixed". In the release pipeline it is worse: the prep and fix pull requests are opened this way, so the pipeline would wait on a draft forever. (Promotion, release and merge-back use `--frozen-head`, which never toggles the draft, `SKILL.md` line 377.)

How a draft is left today (`refs/merge-guard.md` on `origin/integration`):
1. **Only the all-clean end marks it ready** (lines 179-185): "Every other end (the round cap, no review response, a human halt, a timeout, ...) never reaches it, so the draft stays held." A run that stops fixing at the round cap, with CI green and every finding answered, still leaves a draft.
2. **The security review must name the newest commit, with no time limit** (line 204): "a missing, incomplete or other-commit marker ... holds the release. There is no bounded wait." Every commit after Codex's last security review (merging the base branch in, a formatting fix) needs a new one; when Codex does not post it, the draft stays forever (1538, 1543).
3. **A finding about code the pull request did not change holds it** (lines 190-191): a verified Medium-or-higher finding that was not fixed stays an open blocking thread, even when it points at other code (1461).

## What to do

1. A run that ends with CI green on the newest commit, no conflict, and every bot finding replied to marks the pull request ready, also at the round cap and when a reviewer never answered. The result block and one pull request comment say which review is missing, if any.
2. The security review waits for Codex on the newest commit up to the skill's existing review deadline (no new timer or option). When none comes, the run goes on as in item 1 and the comment names the last commit Codex did review.
3. A verified finding about lines the pull request did not change gets a reply naming where it is and an issue (an existing one, or one filed with `/sc:issue --create`), and does not hold the draft.
4. Kept: a verified Medium-or-higher finding on the pull request's own changed lines that was neither fixed nor answered still holds the draft, and the run says so in one plain line.

## Reuse (search for anything else that already does this before writing code)

`final_release_decision` and the `FinalEvidence` facts as they are; the existing review deadline and `--poll-interval`; `scripts/set-draft-state.sh` for the ready call; `/sc:issue --create` for out-of-scope findings. No new wait loop, timer or flag.

## Acceptance criteria

- [ ] A run that ends at the round cap with CI green, no conflict and every finding replied to leaves the pull request ready.
- [ ] A missing Codex security review of the newest commit no longer holds the pull request after the existing deadline; the comment names the last commit Codex reviewed.
- [ ] A verified finding outside the pull request's changed lines gets a reply and an issue link and does not hold the pull request.
- [ ] A verified Medium-or-higher finding on the pull request's own changed lines that is neither fixed nor answered still holds it.
- [ ] Each of the four has one small test of `final_release_decision` with fake evidence, in the existing test file for it.

## Route and order

Simple change: no brainstorm, no design. Commands: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`. Starts at once: it changes only `sc-pr-submit-protocol` and `src/superclaude/pr_submit/`, which no other sub-issue touches. Sub-issue 11 (the rehearsal) waits for it.

## Build small: do not over-engineer (Clay's order; carry this section into the issue body word for word)

Clay, 18 Dec: "make sure as hell its told NOT to overengineer this thing. I am seeing other skills we recently created like ietration planning and clickup that have like 20k lines of tests, absured". And: "iteration plan and clickup are way over engineered. DO NOT follow those." This order binds the plan, the design and the pull request of this issue, and every agent brief for it.

Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup` in any way: not their file layout, their reference pages, their tests or their designs. The models for shape and size are the skills that are not over-built: `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`. Read those skill files themselves; never use a rules digest or a summary of rules.

Measured on `origin/integration`, 18 Dec: `/sc:iteration-plan` has 51 test files and 23,014 test lines; `/sc:iteration-clickup` has 111 and 28,906; `/sc:release-testing` already has 12 and 17,132 for 3,401 lines of scripts.

1. **Reuse, never rebuild.** The release stages, their scripts, their checks and their resume rules stay and are called. Copy no stage logic.
2. **Delete first.** Most of this work removes things. A pull request that removes a section also removes that section's tests.
3. **Smallest script that does the job.** Each new script does the one job its requirement names, with no framework, plugin layer, configuration file or option nobody asked for.
4. **One small test per behaviour.** Each behaviour the issue names gets one small test that fails if that behaviour breaks, added to an existing test file where one fits. Tests cover script behaviour only. No test pins the wording of skill or command prose, no test per error code, no "broken copy" test for every check, no matrix of every edge case, and no recorded fixture unless a script cannot run without one.
5. **Prose says what the session does.** Rules and decisions live in the scripts. Skill text says the steps and what to tell the person; it never restates a script verb by verb (no per-verb exit-code tables, no row-by-row error tables copied from code).
6. **Nothing beyond this issue.** No design or plan may add a requirement, a module or a test that this issue does not ask for, or build for a feature that is not built yet. Before a plan is approved, its module list and test list are compared with this issue and with the model skills, and anything extra is cut.
7. **Report the size.** The pull request states the lines it added and removed, code and tests apart.

Also:
- No new rules, and no new rules file, about how skills are designed.
- Before writing any code, search the repository (codegraph, Grep, the skill folders, `scripts/`) for anything that already does the job, and use it. The pull request names what was reused.
- One issue, one worktree, one pull request, opened with `/sc:pr-submit --monitor 3`. Never split the work into several pull requests.
- Plain English in every changed text; no em or en dashes.

## Revision 1

- Replaces package: TASK-WF-issue1549ScPrSub-20261219-211455 (archived under .dev/tasks/archive/TASK-WF-issue1549ScPrSub-20261219-211455/)
- Review report: .dev/reflect/pre-issue1549-20261219212000/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-issue1549ScPrSub-20261219-215229 (archived under .dev/tasks/archive/TASK-WF-issue1549ScPrSub-20261219-215229/)
- Review report: .dev/reflect/pre-issue1549-20261219212000/re-review-1/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
