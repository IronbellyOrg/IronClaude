issue 1471: Release testing: run without stops (preflight, no assignments, waits, Medium findings as issues, GO from the verdict); read gh issue 1471 on IronbellyOrg/IronClaude with all comments, and its description file /home/coder/workspaces/IronFlow/.dev/specs/release-pipeline-issues/06-release-testing-no-stops.md

## Snapshot of the issue text the prompt names (taken 2026-12-19 from the description file and from `gh issue view 1471 --repo IronbellyOrg/IronClaude --comments`; the accuracy-check and claim comments are left out, they hold no requirement)

Title: Release testing: run without stops (preflight, no assignments, waits, Medium findings as issues, GO from the verdict)

Sub-issue 6 of the release pipeline parent issue. Skill changed: `sc-release-testing-protocol` (`SKILL.md`, `refs/run.md`, `refs/helpers.md`, `refs/promote.md`, `refs/record.md`, `refs/result.md`, `scripts/file-tests.sh`, `scripts/promote.sh` reactions, `scripts/record.sh`, `templates/parent-body.md`, `templates/assignees.md`) and `src/superclaude/commands/release-testing.md`; new `scripts/preflight.sh`.

### Problem

Release testing stops for a person five times that Clay cut on 18 Dec: an assignment question ("cut the release testing issue assignments"), "waiting for approval, run me again" after the promotion merge and after each fix merge, an optional follow-up question for Medium findings ("they should open issues with sc:issue but only certain things should cause a no-go"), and the GO or NO-GO question (a PASS is a GO). Its first wave and first step also run several typed commands that one script can run.

### What to do

1. **Preflight script** (`scripts/preflight.sh`): reads `origin` (refusing the public upstream), the three branch roles, `gh auth status` and `jq`; makes the private temp folder; reads the version; runs `release_prep.py propose` and `check --pr` on the merged prep pull request, as step 0 does today; prints one line with the repository, the roles, the version, the commit to test and the temp folder, or one refusal. The skill reads only that line.
2. **No assignments**: every issue, the parent included, is filed unassigned (the issue settings helper's `--no-assign`). Removed: the assignee question (wave 1 step b), `templates/assignees.md`, the `--team` and `--assignees` options, the team-file proposal, the assignee block reader and writer in `file-tests.sh`, the `{{ASSIGNEES}}` slot of `templates/parent-body.md`, and `file-tests.sh propose` with its `ASSIGNEES confirmed` resume line (without assignees it only repeats `promote.sh check`, which `open` already runs).
3. **Waits instead of stops**: when `promote.sh run` or `merge` prints `WAITING needs_approval pr=<n>`, the session waits in the background with `branch-landed.sh <n>` and, on MERGED, runs the same command again (both already read before they write). For a fix, it first finds the fix agent's pull request into staging by branch (`gh pr list --head <branch>`), then waits the same way. A pull request closed without a merge stops the stage and names it. Removed: the "ask the owner and run again" reactions.
4. **Medium findings as issues**: grading does not change; only Blocking fails a test. Each Medium finding gets its own issue through `/sc:issue --create`, filed without asking; two findings with one cause are one issue. Removed: the `QUESTION follow_up` line of `record.sh build` and the follow-up question; the record's `follow_up` field lists the filed issues.
5. **GO from the verdict**: on PASS the stage runs `record.sh post --decision GO` (it already refuses GO over anything but PASS) and `record.sh check`. FAIL goes to the fix loop (at most two rounds, as today); after two failed rounds the run stops for the owner, as today: the one decision stop left. Removed: the GO or NO-GO question in wave 4 and the `VERDICT` reaction that asks it. The drift list is still shown, as information.

### Reuse (search for anything else that already does this before writing code)

`common.sh` (`origin_repo` and the other readers); `sc-closeout-protocol/scripts/branch-landed.sh` (prints MERGED 0, OPEN 1, UNKNOWN 2, NONE 3, CLOSED 4) for every merge wait: no new wait script; the issue settings helper's `--no-assign`; `record.sh post` and `check` as they are.

### Acceptance criteria

- The checks of wave 0 and step 0 are all made by the preflight; one test covers a pass and one refusal.
- `file-tests.sh open` and `rows` file every issue without an assignee table; the parent is still found by title, marker and author.
- No message asks a person to tell the session to run again.
- A run with Medium findings files one issue per cause, posts the record with their links, and asks nothing; a Medium finding never changes the verdict.
- A PASS run posts GO with no question; the escalation is the only place the stage waits for the owner.

### Route and order

Simple change: no brainstorm, no design. Commands: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`. Starts after sub-issue 1 merges (both change the release testing test files).

### Build small: do not over-engineer (Clay's order; it binds the plan, the design and the pull request of this issue)

Clay, 18 Dec: "make sure as hell its told NOT to overengineer this thing. I am seeing other skills we recently created like ietration planning and clickup that have like 20k lines of tests, absured". And: "iteration plan and clickup are way over engineered. DO NOT follow those."

Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup` in any way: not their file layout, their reference pages, their tests or their designs. The models for shape and size are the skills that are not over-built: `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`. Read those skill files themselves; never use a rules digest or a summary of rules.

Measured on `origin/integration`, 18 Dec: `/sc:release-testing` already has 12 test files and 17,132 test lines for 3,401 lines of scripts.

1. **Reuse, never rebuild.** The release stages, their scripts, their checks and their resume rules stay and are called. Copy no stage logic.
2. **Delete first.** Most of this work removes things. A pull request that removes a section also removes that section's tests.
3. **Smallest script that does the job.** Each new script does the one job its requirement names, with no framework, plugin layer, configuration file or option nobody asked for.
4. **One small test per behaviour.** Each behaviour the issue names gets one small test that fails if that behaviour breaks, added to an existing test file where one fits. Tests cover script behaviour only. No test pins the wording of skill or command prose, no test per error code, no "broken copy" test for every check, no matrix of every edge case, and no recorded fixture unless a script cannot run without one.
5. **Prose says what the session does.** Rules and decisions live in the scripts. Skill text says the steps and what to tell the person; it never restates a script verb by verb (no per-verb exit-code tables, no row-by-row error tables copied from code).
6. **Nothing beyond this issue.** No design or plan may add a requirement, a module or a test that this issue does not ask for, or build for a feature that is not built yet. Before a plan is approved, its module list and test list are compared with this issue and with the model skills, and anything extra is cut.
7. **Report the size.** The pull request states the lines it added and removed, code and tests apart.

Also: no new rules, and no new rules file, about how skills are designed. Before writing any code, search the repository for anything that already does the job, and use it; the pull request names what was reused. One issue, one worktree, one pull request, opened with `/sc:pr-submit --monitor 3`. Plain English in every changed text; no em or en dashes.

## Corrections from the comments of the issue (part of the issue; they win over the text above where they differ)

**Corrections from spec review 2 (19 Dec).**

1. **Order**: this sub-issue starts after sub-issue 1 and sub-issue 7 (the test runner) merge: 7 also changes `refs/run.md`.
2. **An approved pull request must not stall the wait.** `branch-landed.sh` reads only the merge state, but `promote.sh` merges a pull request itself once someone other than the author approves it. So the wait (W2 for the promotion, W4 for each fix) reads, on `OPEN`, the review decision too (`gh pr view <n> --repo <R> --json reviewDecision`); on `APPROVED` it reruns `promote.sh run` or `merge`, which makes its pinned merge. On `MERGED` it reruns it too.
3. **Wait endings**: `CLOSED`, `NONE`, and `UNKNOWN` with a lasting reason (`usage`, `no_origin`, `foreign_repo`, `no_jq`) stop the stage with one line naming the pull request; other `UNKNOWN` reasons are read again. Every `gh` call names the repository (`gh pr list --repo <R> --head <branch>` for the fix pull request).
4. **Slow CI**: when `promote.sh` stops `checks_not_green` because CI had not finished within its bound, the stage reruns it (it is safe to rerun); a red check stops as today.
5. **Waits, acceptance**: each wait prints one line when it ends (what it watched, how it ended), merges and approves nothing itself, and leaves nothing half-written if the session closes.
6. **The release stage is named in words.** Run by itself, release testing ends after its record check, and its `next` says in words that the release stage is next; it names no command to type (`SKILL.md` `RECORD ok` row and `templates/result.md`, which today say `/sc:release X.Y.Z`).
7. **Routing rows**: replaced by review 3 item 1 below.
8. Every heading this change adds to `CHANGELOG.md` uses the five labels (`Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`).

**Correction from spec review 3 (19 Dec); it replaces item 7 above.**

1. **The right routing rows.** The release testing rows of `src/superclaude/core/HOW-WE-WORK.md` are lines 239 and 308 (line 237 and line 310 are `/sc:release` rows, which sub-issue 9 updates). Update 239 and 308 only.
2. **A fix agent that opens no pull request must not stall W4.** If the fix agent's session ends without opening a pull request, W4 ends with one line naming the agent, and that fix round counts as failed.

**Correction from spec review 4 (19 Dec); it refines item 2 of review 3.**

An Orca agent does not exit when it finishes: it goes idle or done. So W4 ends, with one line naming the agent and the fix round counted as failed, when the fix agent's Orca state is idle or done (`orca agent list --json`) and it has opened no pull request.

**Correction from the security review of pull request 1483 (19 Dec).**

The preflight script must not run the operator's working-tree `scripts/release_prep.py`. A later development commit in the working tree could otherwise run with the operator's credentials and forge a pass (Codex P1 and Augment high security findings on pull request 1483, sub-issue 1473). Run `release_prep.py propose` and `check --pr` with the copy in the merged prep commit instead: a private temporary detached checkout of that commit (`git worktree add --detach` under a `mktemp -d` folder), removed afterwards. Reuse whatever helper pull request 1483 adds for this in `promote.sh` (it lands first); do not write a second one.

## Revision 1

- Replaces package: TASK-WF-issue1471Release-20261219-151718 (archived under .dev/tasks/archive/TASK-WF-issue1471Release-20261219-151718/)
- Review report: .dev/reflect/pre-issue1471Release-20261219152326/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-issue1471Release-20261219-152354 (archived under .dev/tasks/archive/TASK-WF-issue1471Release-20261219-152354/)
- Review report: .dev/reflect/pre-issue1471Release-20261219152326/REPORT-review2.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
