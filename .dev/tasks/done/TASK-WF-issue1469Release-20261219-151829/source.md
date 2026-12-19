"issue 1469: Release: no typed go, waits instead of stops, and a tail script; read gh issue 1469 on IronbellyOrg/IronClaude with all comments, and /home/coder/workspaces/IronFlow/.dev/specs/release-pipeline-issues/09-release-without-go.md"

Worker brief (the launch prompt): issue 1469 on IronbellyOrg/IronClaude, description file `09-release-without-go.md`; read every comment on the issue, the correction comments are part of it. The sub-issues it waited for have merged into integration (1473 one copy of the prep checks, 1474 prep writer, 1475 test runner, 1477 post-release cleanup): build on that code and reuse it. Route: `/sc:workflow` (standard depth, handoff none), then `/sc:implement`, then `/sc:pr-submit --monitor 3`. Rules of the brief: reuse first; delete first; smallest script; one small test per behaviour, script behaviour only (no prose-pinning tests, no test per error code, no broken-copy tests, no edge-case matrix); no new rules file; nothing beyond the issue; plain English, no em or en dashes in changed text; every `CHANGELOG.md` heading under `[Unreleased]` starts with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`. Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`; the models for shape and size are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.

## Issue 1469 text (read 2026-12-19 from the description file; the issue body is the same text)

Title: Release: no typed go, waits instead of stops, and a tail script

Sub-issue 9 of the release pipeline parent issue. Skill changed: `sc-release-protocol` (`SKILL.md`, `scripts/release.sh`, `templates/result.md`) and `src/superclaude/commands/release.md`; also `docs/developer-guide/release-procedure.md` (the go lines and REVIEW hand-offs).

### Problem

`/sc:release` asks for a typed `go release X.Y.Z at <sha8>` line, again after every restart, separately for the merge-back, and again before closing issues. It stops at REVIEW and tells a person to merge and run `/sc:release X.Y.Z` again. Clay, 18 Dec: Ryan does the merge, which needs no go line, and nothing tied to that line stays; no step prints a command for a person to run (16 Dec rule). The model also types the GitHub release, the merge-back merge and the issue closes by hand.

### What to do

1. **No go** (decision D5): `/sc:release` asks nothing. The commit it merges, tags and checks is the record commit `record.sh check` prints (`RECORD ok commit=<sha>`); `release.sh merge` and `tag` drop `--go`; the search for the release merge commit on master uses the record commit. In the tagged and finished states the commit comes from the tag, as today. Removed: the go prompt ("The go"), "Declined or unanswered go", the `go merge-back X.Y.Z at <sha8>` line, the go asked again before closing issues, the `--go` option and its `go_mismatch` stop, the `partial` result of a declined tag, and the REVIEW hand-off text. Review the untagged-merge handling (`untagged_merge=` keys of `state`, `before`, `open`; `find_untagged`): what exists only for a declined tag goes; what a tag step that failed after the merge still needs stays.
2. **Waits instead of stops**: where the stage stops at REVIEW today, it waits in the background on the pull request with `branch-landed.sh <n>` and reruns `release.sh state` to carry on. If someone other than the author approved it, `release.sh` makes its pinned merge as today; otherwise the wait is for Ryan's merge. After the release merge it tags and publishes at once, opens the merge-back, and after that merge posts the evidence and closes the issues.
3. **Tail script**: the commands typed today in waves 4 to 6 become `release.sh` subcommands, each safe to rerun: `publish` (notes from the merge commit to a private file; create the GitHub release with `--verify-tag` when missing), `back` (read the merge-back pull request and its CI with `poll-ci-checks.sh`; pinned merge when approved, otherwise report that it waits), `close` (fill the evidence from `templates/result.md`, post it once with its marker, read it back, close open test issues as "not planned", then the parent with the tag link).

### Reuse (search for anything else that already does this before writing code)

`sc-closeout-protocol/scripts/branch-landed.sh` (MERGED 0, OPEN 1, UNKNOWN 2, NONE 3, CLOSED 4) for every wait: no new wait script; `release.sh`'s existing readers and pinned merge; `poll-ci-checks.sh`; `record.sh check`.

### Acceptance criteria

- A release from an approved or hand-merged release pull request to a closed parent issue asks no question; Ryan's two merges are its only waits.
- Every check that runs before the merge and before the tag today still runs (record, master inside the tested commit, prep facts through `release_prep.py`, CI, merge shape).
- A rerun after any failure resumes from `release.sh state` with no typed input.
- The skill text holds no typed `gh release`, `gh pr merge`, `gh issue comment` or `gh issue close` line, and names no command for a person to type.
- `release.sh` has no `--go`; `publish`, `back` and `close` each have a test with fake GitHub answers, including a rerun after a stop half way.

### Route and order

Simple change: no brainstorm, no design. Commands: `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`. Starts after sub-issue 1 merges (both change `release.sh` and `test_release_protocol.py`).

### Build small: do not over-engineer (Clay's order)

Clay, 18 Dec: "make sure as hell its told NOT to overengineer this thing. I am seeing other skills we recently created like ietration planning and clickup that have like 20k lines of tests, absured". And: "iteration plan and clickup are way over engineered. DO NOT follow those." This order binds the plan, the design and the pull request of this issue, and every agent brief for it.

Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup` in any way: not their file layout, their reference pages, their tests or their designs. The models for shape and size are the skills that are not over-built: `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`. Read those skill files themselves; never use a rules digest or a summary of rules.

1. **Reuse, never rebuild.** The release stages, their scripts, their checks and their resume rules stay and are called. Copy no stage logic.
2. **Delete first.** Most of this work removes things. A pull request that removes a section also removes that section's tests.
3. **Smallest script that does the job.** Each new script does the one job its requirement names, with no framework, plugin layer, configuration file or option nobody asked for.
4. **One small test per behaviour.** Each behaviour the issue names gets one small test that fails if that behaviour breaks, added to an existing test file where one fits. Tests cover script behaviour only. No test pins the wording of skill or command prose, no test per error code, no "broken copy" test for every check, no matrix of every edge case, and no recorded fixture unless a script cannot run without one.
5. **Prose says what the session does.** Rules and decisions live in the scripts. Skill text says the steps and what to tell the person; it never restates a script verb by verb (no per-verb exit-code tables, no row-by-row error tables copied from code).
6. **Nothing beyond this issue.** No design or plan may add a requirement, a module or a test that this issue does not ask for, or build for a feature that is not built yet. Before a plan is approved, its module list and test list are compared with this issue and with the model skills, and anything extra is cut.
7. **Report the size.** The pull request states the lines it added and removed, code and tests apart.

Also: no new rules, and no new rules file, about how skills are designed. Before writing any code, search the repository (codegraph, Grep, the skill folders, `scripts/`) for anything that already does the job, and use it; the pull request names what was reused. One issue, one worktree, one pull request, opened with `/sc:pr-submit --monitor 3`. Plain English in every changed text; no em or en dashes.

## Corrections from spec review 2 (19 Dec), part of the issue

1. **An approved pull request must not stall the wait.** `branch-landed.sh` reads only the merge state, but `release.sh` merges an approved release pull request (pinned to the record commit) and `back` merges an approved merge-back. So the waits (W5 for the release pull request, W6 for the merge-back) read, on `OPEN`, the review decision too (`gh pr view <n> --repo <R> --json reviewDecision`); on `APPROVED` they rerun `release.sh merge` or `back`, which make the pinned merge. When Ryan merges by hand, the rerun of `release.sh state` goes on from the merge.
2. **Wait endings**: `CLOSED`, `NONE`, and `UNKNOWN` with a lasting reason (`usage`, `no_origin`, `foreign_repo`, `no_jq`) stop the stage with one line naming the pull request; other `UNKNOWN` reasons are read again. Each wait prints one line when it ends, merges nothing itself, and leaves nothing half-written if the session closes.
3. **Routing rows**: `src/superclaude/core/HOW-WE-WORK.md` lines 308-310 say `/sc:release` asks for `go release X.Y.Z at <sha8>`; update them in this change, with the go lines of `docs/developer-guide/release-procedure.md`. (Replaced by spec review 3 below.)
4. Every heading this change adds to `CHANGELOG.md` uses the five labels (`Breaking:`, `New:`, `Changed:`, `Removed:`, `Fixed:`).

## Correction from spec review 3 (19 Dec), part of the issue; replaces item 3 above

The `/sc:release` rows of `src/superclaude/core/HOW-WE-WORK.md` are lines 237 and 310 (lines 239 and 308 are release testing rows, which sub-issue 6 updates). Update 237 and 310, with the go lines of `docs/developer-guide/release-procedure.md`. Sub-issue 6 also edits `HOW-WE-WORK.md` and sub-issue 3 also edits `release-procedure.md` (Step 1): touch only your own rows and lines, and rebase on `integration` before opening the pull request.
