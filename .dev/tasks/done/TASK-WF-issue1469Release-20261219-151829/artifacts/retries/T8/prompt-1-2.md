7952599f19dc1e04308337be5f315d3bd44072bb
Review one task for spec compliance.

Task brief: ## Task 8: Update the routing rows and the developer and user docs

Depends on: Task 7

Edit `src/superclaude/core/HOW-WE-WORK.md` lines 237 and 310 only (the `/sc:release` rows: they say one go from the owner, a stop at your hand merge, the same command again, and `go release X.Y.Z at <sha8>`; say instead that it asks nothing, waits in the background for the approval or the owner's merge, then tags, publishes, settles the merge-back and closes the issues), then copy the file byte for byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (the project rule in `CLAUDE.md`; the level table of `src/superclaude/core/CLAUDE.md` does not change). Edit the go lines of `docs/developer-guide/release-procedure.md`: line 131 (the skill stops and the owner runs the command again), line 158 (`then /sc:release X.Y.Z again`), the table rows at lines 212 and 213 (asks for the go again; the `go merge-back X.Y.Z at <sha8>` line and the `partial` result of a declined tag), line 223 (the merge-back paragraph: `merges by hand ... runs /sc:release X.Y.Z again` and `also done after an untagged merge when the owner declines the tag`) and line 245 (`then runs /sc:release X.Y.Z again`); keep the by-hand steps themselves and the fenced command lines that the page tests compare with the script. Edit `docs/developer-guide/release-pipeline.md` lines 128 and 137 (the `release.sh` usage line with `--go` and `--title`, the writer list, and the sentence that the go is one fixed sentence and the skill publishes the release) and `docs/user-guide/commands.md` line 113 and the `/sc:release` section (lines 504 to 530: "stops at your hand merge", "asks for one go", `go merge-back`, `DECISION NEEDED`, "only after your go"), so none of these pages says the go exists. In `tests/docs/test_release_procedure.py` delete or fix only the assertions that pin the removed text: the `go merge-back` assertion at line 250, `test_step5_says_the_merge_back_is_also_done_after_a_declined_tag`, and `test_the_owner_merges_by_hand_and_runs_the_skill_again` (the owner's hand merge stays in the by-hand steps; the "run again" wording goes); keep the table-row count test consistent with the rows you keep.

Acceptance criteria (ids added by the orchestrator):
- T8.AC1: `grep -rn 'go release X.Y.Z\|go merge-back' src docs/developer-guide docs/user-guide plugins tests --include='*.md' --include='*.py' --include='*.sh'` finds no hit outside the changelog and archived records.
- T8.AC2: `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` is byte-identical to `src/superclaude/core/HOW-WE-WORK.md` (`cmp` prints nothing); `uv run pytest tests/core/test_how_we_work_routing_table.py tests/docs/test_release_procedure.py -q` passes.
- T8.AC3: Only the `/sc:release` rows of `HOW-WE-WORK.md` and the go lines listed above changed; the release testing rows (lines 239 and 308) and Step 1 of `release-procedure.md` are untouched.
Global constraints: ## Constraints

- Build small (issue 1469, Clay's order): delete first, reuse first, smallest script that does the job, one small test per behaviour and script behaviour only. No test pins skill or command prose, no test per error code, no broken-copy test, no edge-case matrix, no recorded fixture. No new rules file. Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`.
- Reuse: `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` for every wait (no new wait script), the existing `release.sh` readers (`cmd_state`, `find_merged_pr`, `shape`, `record_gate`, `ancestor_gate`, `prep_check`, `checks`, `do_merge`, `tag_message_parent`), `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh` through the existing `checks`, `record.sh check` through the existing `record`, and `scripts/release_prep.py check` through the existing `prep_check`. Copy none of their logic.
- Nothing beyond the issue. The untagged-merge keys (`untagged_merge=` of `state`, `before`, `open`; `find_untagged`) stay in the script: a tag step that failed after the merge, followed by a moved staging branch, still needs them. Only the prose that names a declined tag goes.
- Plain English in every changed text; no em dashes and no en dashes. Every heading added under `[Unreleased]` in `CHANGELOG.md` starts with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`.
- Skill, command and docs text: no typed `gh release`, `gh pr merge`, `gh issue comment` or `gh issue close` line, and no command a person is told to type. Edit `src/superclaude/` only, never the `.claude/` mirror; run `make sync-dev` and `make verify-sync` at the end (`.claude/` is never staged).
- Touch only your own lines: `src/superclaude/core/HOW-WE-WORK.md` rows for `/sc:release` (the rows that name `go release X.Y.Z at <sha8>`; sub-issue 6 owns the release testing rows) and the go lines of `docs/developer-guide/release-procedure.md` (sub-issue 3 owns its Step 1). Rebase on `integration` before the pull request.
Start sha: 7952599f19dc1e04308337be5f315d3bd44072bb
Diff against the start snapshot: 
diff --git a/docs/developer-guide/release-pipeline.md b/docs/developer-guide/release-pipeline.md
index 2b088abb3..62da808c8 100644
--- a/docs/developer-guide/release-pipeline.md
+++ b/docs/developer-guide/release-pipeline.md
@@ -78,14 +78,14 @@ The hooks never read the file (comment at `tests/identity/test_github_files_and_
    owner says go or no-go, with the drift list (files changed since the docs update);
    the record is posted                                -> next: /sc:release X.Y.Z
 /sc:release X.Y.Z
-   release PR staging -> release (frozen head), one go, pinned merge, annotated tag,
+   release PR staging -> release (frozen head), pinned merge, annotated tag,
    GitHub release, merge-back PR release -> development, evidence on the parent issue
    no docs step                                         -> next: none
 ```
 
 `/sc:post-release vX.Y.Z` is a separate protocol and has no place in the chain above: it stays only as the repair after a tag, for a release prepped without the docs update or for docs that drifted.
 
-`/sc:release-prep`, `/sc:release-testing` and `/sc:release` are for a person or an orchestrator relaying the person's go, never a worker (`release-prep.md:16`, `release-testing.md:21`, `release.md:20`). Release prep ends at its open pull request and prints no command; release testing ends by printing the command that comes next (`sc-release-testing-protocol/SKILL.md`, the `RECORD ok` row); `/sc:release` ends with `next: none`.
+`/sc:release-prep`, `/sc:release-testing` and `/sc:release` are for a person (release testing also takes an orchestrator relaying the person's go), never a worker (`release-prep.md:16`, `release-testing.md:21`, `release.md:20`). Release prep ends at its open pull request and prints no command; release testing ends by printing the command that comes next (`sc-release-testing-protocol/SKILL.md`, the `RECORD ok` row); `/sc:release` ends with `next: none`.
 
 ### Stage 1: `/sc:release-prep`
 
@@ -125,7 +125,7 @@ Points a maintainer must know:
 
 ### Stage 3: `/sc:release`
 
-`release.sh <state|open|before|merge|tag> <X.Y.Z> [--go <sha8>] [--title "<text>"] [--kind release|back]` (`release.sh:2-5`). It writes no file in the checkout (line 8) and holds exactly two writer functions: `do_merge` and `do_tag` (lines 16-18). `open` also adds and removes its own temporary worktree (lines 16-18, 471-474).
+`release.sh <state|open|before|merge|tag|wait|publish|back|close> <X.Y.Z> [--kind release|back] [--pr <n>]` (the header of `release.sh`). It writes no file in the checkout and its writer functions are `do_merge`, `do_tag`, `do_release`, `do_comment` and `do_close`. `open` also adds and removes its own temporary worktree (lines 16-18, 471-474).
 
 - State is read from git and GitHub, never from a file. The words are `DONE`, `TAGGED`, `PR_OPEN`, `MERGED`, `NO_PR`, tried in that order (`release.sh:224-287`). A stray tag on a commit that is not a two-parent merge gives `NO_PR`, so the `before` legs can see it (lines 258-263).
 - Output is one line per check, `CHECK <name> pass|fail|stop code=<CODE> key=value`. A stop exits 1; an already-done act prints `CHECK already_final pass` and exits 0 (lines 3-9). There are nine check names and eight stop codes: `ORIGIN`, `RECORD`, `NOT_ANCESTOR`, `PREP`, `REVIEW`, `CHECKS`, `PR_SELECT`, `MERGE_SHAPE` (lines 52-65).
@@ -134,7 +134,7 @@ Points a maintainer must know:
 - `merge` requires exactly one open, non-draft, same-repository PR from staging to release whose head equals the record commit, an `APPROVED` review and green checks, then runs the one pinned merge (`release.sh:588-632`; `do_merge` at 581-584). Without approval it stops with `REVIEW`; the person merges by hand in GitHub with the Merge commit button and reruns the command (`sc-release-protocol/SKILL.md:81,68-71`).
 - `shape` is the merge-shape rule: the merge commit has exactly two parents, its second parent is the tested commit, its first parent is an ancestor of it, the two trees are equal, and it is reachable from the release tip (`release.sh:198-216`). A squash or rebase merge has no second parent and fails.
 - `do_tag` creates an annotated tag on the merge commit, compares, pushes, then proves the peel of the remote tag; it never deletes or moves a tag and never retries a refused push (`release.sh:634-650`).
-- The go is one fixed sentence, `go release X.Y.Z at <sha8>`; nothing else counts (`sc-release-protocol/SKILL.md:53-66`). The skill, not the script, then publishes the GitHub release from the merge commit, opens and settles the merge-back PR, and posts the evidence on the parent issue (`SKILL.md:31-51`).
+- There is no go: the skill asks nothing and waits in the background (`release.sh wait`) where a pull request needs an approval or the owner's merge. After the tag, `publish` makes the GitHub release, `back` merges the approved merge-back, and `close` posts the evidence on the parent issue and closes the issues; each is safe to rerun.
 - The release PR and the merge-back PR are opened through `/sc:pr-submit --monitor 3 --frozen-head` (`release.sh:537`).
 
 ## Where a change must be made together
diff --git a/docs/developer-guide/release-procedure.md b/docs/developer-guide/release-procedure.md
index af54671d0..12bb8cca0 100644
--- a/docs/developer-guide/release-procedure.md
+++ b/docs/developer-guide/release-procedure.md
@@ -128,7 +128,7 @@ Exit code 1 means the release branch holds a commit that staging lacks: stop and
 
 ## Step 4: Open the release PR, merge, tag and publish
 
-The agent path is `/sc:release X.Y.Z`, once the command is installed. A SuperClaude install or checkout older than the change that added `/sc:release` does not have it, and then the by-hand steps below are the whole procedure. The normal path has a hand merge in it: the release owner is the author and the only reviewer, so the release PR is merged by the owner in GitHub with the Merge commit button, using the bypass of the review rule. The skill stops with the pull request number and says so; after the owner's merge, run `/sc:release X.Y.Z` again and it resumes at the tag.
+The agent path is `/sc:release X.Y.Z`, once the command is installed. A SuperClaude install or checkout older than the change that added `/sc:release` does not have it, and then the by-hand steps below are the whole procedure. The normal path has a hand merge in it: the release owner is the author and the only reviewer, so the release PR is merged by the owner in GitHub with the Merge commit button, using the bypass of the review rule. The skill waits in the background on the pull request and says so; after the owner's merge it resumes at the tag.
 
 Open the release PR through pr-submit with a frozen head. First switch your own clone to the head branch (`git switch <staging>`), because pr-submit binds its local branch to the head by name:
 
@@ -155,7 +155,7 @@ gh pr view <n> --repo IronbellyOrg/IronClaude --json reviewDecision,mergeStateSt
 gh pr merge <n> --repo IronbellyOrg/IronClaude --merge --match-head-commit <reviewed-head-sha>
 ```
 
-`merge` must be `true`, or the run stops. `reviewDecision` must be `APPROVED` (a second reviewer approved the recorded head); `REVIEW_REQUIRED` means get that approval first, which here means the release owner's hand merge in GitHub, then `/sc:release X.Y.Z` again. `mergeStateStatus` must not be `BLOCKED`. Never use `--squash`, `--rebase`, `--delete-branch` or `--auto`. A blocked merge is a stop. The one command-line bypass is `--admin` by the release owner, and only after every read of Step 3 has passed and the review is the only thing missing; comment on the tracking issue with who, when and why, as `branch-protection.md` asks for each use of the admin bypass.
+`merge` must be `true`, or the run stops. `reviewDecision` must be `APPROVED` (a second reviewer approved the recorded head); `REVIEW_REQUIRED` means get that approval first, which here means the release owner's hand merge in GitHub, which the skill waits for. `mergeStateStatus` must not be `BLOCKED`. Never use `--squash`, `--rebase`, `--delete-branch` or `--auto`. A blocked merge is a stop. The one command-line bypass is `--admin` by the release owner, and only after every read of Step 3 has passed and the review is the only thing missing; comment on the tracking issue with who, when and why, as `branch-protection.md` asks for each use of the admin bypass.
 
 After the merge, capture what was merged:
 
@@ -209,8 +209,8 @@ If something goes wrong:
 
 | Situation | What to do |
 |---|---|
-| The release PR merged but no tag was made (untagged) | Run `/sc:release X.Y.Z` again: `state` prints `MERGED`, it asks for the go again and tags. By hand, run the tag lines above |
-| The merge is right and no tag is wanted (untagged) | Do not touch the release branch. Do the merge-back anyway: `/sc:release X.Y.Z` prints the merge-back hand-off after an untagged merge, and the owner merges it by hand in GitHub or gives the separate line `go merge-back X.Y.Z at <sha8>`; otherwise the next release stops at `NOT_ANCESTOR`. The result is `partial`. The parent issue stays open, and release-testing refuses the next candidate with `candidate_open` until the owner drops it or a later run tags it. A later tag is possible only while staging has not moved: once it moves, `state` prints `NO_PR` |
+| The release PR merged but no tag was made (untagged) | Run `/sc:release X.Y.Z` again: `state` prints `MERGED` and it tags with no question. By hand, run the tag lines above |
+| The merge is right but the tag step failed and could not be repeated (untagged) | Do not touch the release branch. Do the merge-back anyway: `/sc:release X.Y.Z` opens it after an untagged merge and waits for its merge; otherwise the next release stops at `NOT_ANCESTOR`. The result is `partial`. The parent issue stays open, and release-testing refuses the next candidate with `candidate_open` until the owner drops it or a later run tags it. A later tag is possible only while staging has not moved: once it moves, `state` prints `NO_PR` |
 | The merge-back is wrong | A revert pull request into `<development>`, led by a person. The next run's `NOT_ANCESTOR` shows whether `<development>` holds the release branch |
 | The merge is not a two-parent merge of the reviewed head (a squash or a rebase) | Never tag it. Repair with a revert PR, as PR 658 was repaired by PR 662, and take it to the release owner |
 | A defect is found after the merge and before the tag (untagged) | Fix forward: a fix PR into `<staging>`, a new record, and the same version number, because no tag exists. The new run starts only after the merge-back (Step 5) has carried the untagged merge into `<development>` and a promotion has put it into `<staging>`; otherwise the ancestry check of Step 3 refuses it |
@@ -220,7 +220,7 @@ If something goes wrong:
 
 ## Step 5: Merge the release branch back into the development branch
 
-The release PR put the merge commit on `<release>`. `<development>` must contain it, or the next release starts from a diverged history. The agent path is the same command (`/sc:release X.Y.Z` opens this PR and merges it when it is approved). With no approval the owner merges by hand in GitHub and runs `/sc:release X.Y.Z` again. The merge-back is also done after an untagged merge when the owner declines the tag. First check whether the merge-back is already done:
+The release PR put the merge commit on `<release>`. `<development>` must contain it, or the next release starts from a diverged history. The agent path is the same command (`/sc:release X.Y.Z` opens this PR and merges it when it is approved). With no approval the skill waits in the background and goes on after the owner's merge in GitHub. The merge-back is also done after an untagged merge, whose tag step failed. First check whether the merge-back is already done:
 
 ```bash
 git fetch origin <release> <development> --tags
@@ -242,7 +242,7 @@ gh pr view <m> --repo IronbellyOrg/IronClaude --json reviewDecision,mergeStateSt
 gh pr merge <m> --repo IronbellyOrg/IronClaude --merge --match-head-commit <head-sha>
 ```
 
-Stop at the first failure, with one exception: `gh pr checks` exits with a nonzero status and prints "no checks reported" when the PR has no checks. Record that and go on. Both checks come before the merge, because the merge command does not wait for a check and `<development>`'s ruleset does not require one. The merge-back PR needs the same review as the release PR: the `gh pr view ... reviewDecision,mergeStateStatus` line just before the merge must print `reviewDecision` `APPROVED` for the recorded `<head-sha>` (a push voids an approval) and a `mergeStateStatus` other than `BLOCKED`; on `REVIEW_REQUIRED` do not merge: the owner merges by hand in GitHub, then runs `/sc:release X.Y.Z` again (the command-line `--admin` merge stays the release owner's alone, under the conditions of Step 4). The first `gh pr view` line prints `<head-sha>`, the head the checks run on, and the merge line pins it with `--match-head-commit`, so GitHub refuses the merge if `<release>` has moved since. If it refuses, start again from the `gh pr view` line. A merge-back that carries content is expected when a fix PR went into `<staging>` after the first test: it brings those commits into `<development>`. If a check fails or the PR conflicts, do not merge: take it to the release owner. After the merge, fetch again and check that the first proof exits 0. The same ancestry fact, `git merge-base --is-ancestor origin/<release> origin/<development>`, is the precondition of the next release (the Step 2 precondition).
+Stop at the first failure, with one exception: `gh pr checks` exits with a nonzero status and prints "no checks reported" when the PR has no checks. Record that and go on. Both checks come before the merge, because the merge command does not wait for a check and `<development>`'s ruleset does not require one. The merge-back PR needs the same review as the release PR: the `gh pr view ... reviewDecision,mergeStateStatus` line just before the merge must print `reviewDecision` `APPROVED` for the recorded `<head-sha>` (a push voids an approval) and a `mergeStateStatus` other than `BLOCKED`; on `REVIEW_REQUIRED` do not merge: the owner merges by hand in GitHub and the skill goes on after it (the command-line `--admin` merge stays the release owner's alone, under the conditions of Step 4). The first `gh pr view` line prints `<head-sha>`, the head the checks run on, and the merge line pins it with `--match-head-commit`, so GitHub refuses the merge if `<release>` has moved since. If it refuses, start again from the `gh pr view` line. A merge-back that carries content is expected when a fix PR went into `<staging>` after the first test: it brings those commits into `<development>`. If a check fails or the PR conflicts, do not merge: take it to the release owner. After the merge, fetch again and check that the first proof exits 0. The same ancestry fact, `git merge-base --is-ancestor origin/<release> origin/<development>`, is the precondition of the next release (the Step 2 precondition).
 
 ## Step 6: Post-release follow-through
 
diff --git a/docs/user-guide/commands.md b/docs/user-guide/commands.md
index 19fd2b749..392bff343 100644
--- a/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -110,7 +110,7 @@ This page is the per-command reference: exact syntax, options, and what each com
 | [`/sc:closeout`](#sccloseout---settle-a-merged-pull-request) | Settle a merged pull request: decide whether its issue is done, settle the worker's Orca task, then release the finished worker's terminal after a done closeout | `closeout.md` | Yes (posts to GitHub: one note, then one close or one not-done note; updates the task; releases the terminal) |
 | [`/sc:release-testing`](#screlease-testing---test-a-release-candidate) | Put a chosen development commit on the staging branch through a pinned pull request, file and run the release regression tests, loop fixes, then record the owner's go or no-go for `/sc:release` (new in 6.4.0) | `release-testing.md` | Yes (opens and merges pull requests, files issues and posts comments on GitHub; writes a private temporary folder) |
 | [`/sc:release-prep`](#screlease-prep---prepare-a-release) | Prepare a release before testing: run the release page's prep items in a fixed order, run an early check, run the docs update, open the prep pull request and stop at your hand merge | `release-prep.md` | Yes (edits five files and commits them on the current branch, runs the docs update and commits it as a second commit, and opens a pull request through /sc:pr-submit) |
-| [`/sc:release`](#screlease---release-a-tested-candidate) | Release a tested candidate: open the release pull request, stop at your hand merge, ask for one go, then tag, publish the GitHub release and settle the merge-back | `release.md` | Yes (merges and tags only after your go; posts to GitHub; opens pull requests through /sc:pr-submit) |
+| [`/sc:release`](#screlease---release-a-tested-candidate) | Release a tested candidate: open the release pull request, wait in the background for its approval or merge, then tag, publish the GitHub release, settle the merge-back and close the issues; it asks nothing | `release.md` | Yes (merges and tags; posts to GitHub; opens pull requests through /sc:pr-submit) |
 | [`/sc:sweep`](#scsweep---read-only-run-worktree-and-session-report) | Read-only snapshot of a Run, its worktrees and person sessions | `sweep.md` | Report only (writes `.dev/sweeps/`) |
 | [`/sc:worktrees`](#scworktrees---remove-merged-worktrees) | List the git worktrees of our repos with the reason each is kept or removable, and remove the ones whose work is finished | `worktrees.md` | Yes with `--apply` (removes worktrees, closes their Orca terminals, writes to the evidence repo); without it plain `archive` writes to the evidence repo, `archive --as` does not (a dry run), and `prune` writes only its local report files |
 | `/sc:recommend` | Paste-ready prompt for the right command | `recommend.md` | Report only (inside an IronClaude checkout it writes its cache and telemetry under `.claude/cache/`) |
@@ -520,13 +520,13 @@ A bad version, `--pr` without a version, an unknown flag, a flag with no value o
 
 A bad version, an unknown flag or a repeated flag prints the usage only, with no result block and no write.
 
-**How a run goes:** the command reads where the last run stopped (`NO_PR`, `PR_OPEN`, `MERGED`, `TAGGED` or `DONE`) from git and GitHub, then checks the record, that the release branch holds nothing the candidate lacks, the release data and the CI checks. It opens the release pull request through `/sc:pr-submit --monitor 3 --frozen-head` and **stops at your hand merge**: the pull request needs an approval or your bypass, so you merge it yourself in GitHub with the Merge commit button and run the same command again. It then asks for one go, `go release X.Y.Z at <sha8>`, and only that reply counts. After the go it tags the merge commit (the script creates, compares, pushes and proves the tag), publishes the GitHub release from the merge commit's notes, opens the merge-back pull request (again your hand merge), posts the evidence on the parent issue and closes it.
+**How a run goes:** the command reads where the last run stopped (`NO_PR`, `PR_OPEN`, `MERGED`, `TAGGED` or `DONE`) from git and GitHub, then checks the record, that the release branch holds nothing the candidate lacks, the release data and the CI checks. It opens the release pull request through `/sc:pr-submit --monitor 3 --frozen-head` and **waits in the background** for an approval or your merge in GitHub (the Merge commit button); it asks nothing. It then tags the merge commit (the script creates, compares, pushes and proves the tag), publishes the GitHub release from the merge commit's notes, opens the merge-back pull request (and waits the same way for its merge), posts the evidence on the parent issue and closes the issues.
 
-**The result block:** one fixed YAML block printed after everything else the run prints, also after a stop; only the one `DECISION NEEDED:` line of an owner hand-off follows it, as the last line of the message. It holds the status (`complete`, `partial`, `stopped` or `checked`), the stop code, the record commit and parent issue, the release pull request, the merge commit and its two parents, the tag and what it points to, the GitHub release, the merge-back and one next step; a finished run ends with `next: none`. `next` is `none` only when the status is `complete`; after a stop or a failed read it holds the reason, and a declined tag leaves the status `partial`, where a separate reply `go merge-back X.Y.Z at <sha8>` alone allows the merge-back merge. When the run needs you, the last line of the message starts with `DECISION NEEDED:` (the go prompt and both `REVIEW` hand-offs, placed after the result block).
+**The result block:** one fixed YAML block printed after everything else the run prints, also after a stop. It holds the status (`complete`, `partial`, `stopped` or `checked`), the stop code, the record commit and parent issue, the release pull request, the merge commit and its two parents, the tag and what it points to, the GitHub release, the merge-back and one next step; a finished run ends with `next: none`. `next` is `none` only when the status is `complete`; after a stop or a failed read it holds the reason, and a tag that could not be made after the merge leaves the status `partial`.
 
-**Stops:** eight codes, `ORIGIN`, `RECORD`, `NOT_ANCESTOR`, `PREP`, `REVIEW`, `CHECKS`, `PR_SELECT` and `MERGE_SHAPE`. `REVIEW` is the normal hand-off to you, not a fault. A `PREP` stop tells you to run `/sc:release-prep X.Y.Z`.
+**Stops:** eight codes, `ORIGIN`, `RECORD`, `NOT_ANCESTOR`, `PREP`, `REVIEW`, `CHECKS`, `PR_SELECT` and `MERGE_SHAPE`. `REVIEW` means the pull request waits for an approval or your merge, not a fault. A `PREP` stop says the prep stage (`/sc:release-prep`) has to finish first.
 
-**What it writes:** only after your go, one merge commit pinned to the tested head (never a squash, a rebase or an administrator merge), one annotated tag, the GitHub release, comments and closes on the parent issue and its open row issues, and the temporary checkouts it makes for `/sc:pr-submit`. It never approves a pull request, never moves or deletes a tag and never runs `/sc:post-release`.
+**What it writes:** one merge commit pinned to the tested head (never a squash, a rebase or an administrator merge), one annotated tag, the GitHub release, comments and closes on the parent issue and its open row issues, and the temporary checkouts it makes for `/sc:pr-submit`. It never approves a pull request, never moves or deletes a tag and never runs `/sc:post-release`.
 
 **Examples:**
 
diff --git a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
index 5faea6379..9bef197b3 100644
--- a/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
+++ b/plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md
@@ -234,7 +234,7 @@ Select the whole requested outcome, not a generic phrase such as review, error,
 | Create an evaluation suite | `/sc:cli-eval create --name <stem> --from @<design>` preserves supplied name/design and optional agents. | Owned fresh-contract load, design/critique/debate/author/schema-validation/docs lifecycle. Stop at authored suite; no automatic suite run. |
 | Run an existing evaluation suite | `/sc:cli-eval run --suite <name> --eval <id>` retains supplied selectors; absent suite is an interactive selection. | Confirm invocation and safety controls, supervise real execution and report actual results/artifacts. No invented resume mode or claim of read-only execution. |
 | Release boundary assessment | `/sc:release-split <artifact>` needs identifiable scope. Preserve output, depth, interaction, no-split or validated-proposal resume-from input. | Neutral split/no-split decision and release artifacts/fidelity evidence. No product plan execution or Git operations. Release 2 planning stays gated on real Release 1 validation. |
-| Tag and publish a release | `/sc:release <X.Y.Z>` for a tested staging commit; `--check` is read-only. | One go from the owner covers the merge, the annotated tag, the GitHub release and the merge-back; an unapproved pull request stops at your hand merge and the same command resumes. For a person, never a worker. |
+| Tag and publish a release | `/sc:release <X.Y.Z>` for a tested staging commit; `--check` is read-only. | It asks nothing: it waits in the background for the approval or the owner's merge, then makes the merge, the annotated tag, the GitHub release and the merge-back and closes the issues. For a person, never a worker. |
 | Docs repair after a tag | `/sc:post-release <existing-tag>` with requested output, only as the repair after a tag; `/sc:release-prep` runs the docs update itself before its pull request, so a normal release needs no post-tag run. | Owned mutating lifecycle: docs and install/deploy surface with real validation. Preserve consolidated-plan and outward-action approvals; no unsupported install success claims. |
 | Release candidate testing | `/sc:release-testing [--commit <sha>] [--team <path>] [--coder-repo <owner/repo>] [--coder-workflow <file>]` runs after `sc:release-prep` and before `sc:release`, which ends with `next: none`. Without `--commit` it tests the merge commit of the merged prep pull request, which its first step checks; `--team` names the team file that proposes who each issue is assigned to; `--coder-repo` and `--coder-workflow` name the Coder repository and the workflow file that build the Coder test template. | Changes files and posts to GitHub, and asks first: who each issue is assigned to, and the owner's go or no-go. It puts one development commit on the staging branch through a pull request pinned to that commit, starts the Coder test template build for that commit and reports its version (a failed build is reported and the tests go on), files a parent issue and one issue per catalogue test, runs the `agent` and `live` tests and posts their evidence, loops fixes (at most 2 cycles), then posts the record that `sc:release` checks. It never runs a `human` test or waives a test without the owner's own words. For a person or the orchestrator, never a worker. |
 | Tier-rule validation | `/sc:validate-tests <YAML-file-or-directory>` retains verbose/summary/category/stop-on-fail/report controls. | Classification expectation results only, not application coverage or repairs. Verify the supplied/default suite exists; advertised default tests/sc-task is absent in this checkout. Report missing prerequisite, never illustrative test counts as results. |
@@ -307,7 +307,7 @@ Additional operations and explicit coordination choices. These entries can be re
 | `/sc:pm` | Explicit PM coordination with requested strategy/verbosity and available protocol/tools. It can write memory/docs; verify dependencies. Not a default planner, automatic-start guarantee or universal executor-resume method. |
 | `/sc:release-testing` | Test a release candidate (`/sc:release-testing`, with optional `--commit <sha>`, `--team <path>`, `--coder-repo <owner/repo>` and `--coder-workflow <file>`). Order: `sc:release-prep` (which runs the docs update), then `/sc:release-testing`, then `sc:release`. It puts one development commit on the staging branch through a pull request pinned to that commit, files a parent issue and one issue per catalogue test on GitHub, starts the Coder test template build for that commit and reports its version, runs the `agent` and `live` tests, loops fixes (at most 2 cycles), and posts the owner's go or no-go record that `sc:release` checks. It changes files and posts to GitHub; it asks first who each issue is assigned to, then asks for go or no-go once. A person or the orchestrator runs it, never a worker. |
 | `/sc:release-prep` | Prepare a release before testing (`/sc:release-prep [X.Y.Z]`; with no version it only proposes one): it runs the release page's prep items in a fixed order, runs an early check and makes one commit, runs the docs update itself and makes a second commit, opens the prep pull request through `/sc:pr-submit --monitor 3`, and stops at your hand merge; it ends at that open, green, clean pull request and is not run again after the merge, because release testing checks the merged pull request itself and tests its merge commit. The order is prep, then release testing, then release; the docs update is inside prep. Every backticked slash command in this table must have a command file, so release testing and release are named in plain words here. It is not `/sc:release-split`, which only plans a split. For a person, never a worker. |
-| `/sc:release` | Take a tested staging commit to a published release (`/sc:release X.Y.Z`; `--check` only reads): it checks the record, the ancestry and the prep data, opens the release pull request through `/sc:pr-submit --monitor 3`, stops at your hand merge, asks for one go (`go release X.Y.Z at <sha8>`), then tags, publishes the GitHub release and settles the merge-back; a rerun resumes where it stopped. It runs after `/sc:release-prep` and release testing, and it ends with `next: none`: it has no docs step. It is not `/sc:release-split`, which only plans a split. For a person, never a worker. |
+| `/sc:release` | Take a tested staging commit to a published release (`/sc:release X.Y.Z`; `--check` only reads): it checks the record, the ancestry and the prep data, opens the release pull request through `/sc:pr-submit --monitor 3`, waits in the background for the approval or the owner's merge (it asks nothing), then tags, publishes the GitHub release, settles the merge-back and closes the issues; a rerun resumes where it stopped. It runs after `/sc:release-prep` and release testing, and it ends with `next: none`: it has no docs step. It is not `/sc:release-split`, which only plans a split. For a person, never a worker. |
 | `/sc:sweep` | Read-only supervision snapshot of the bound Orca Run, its worktrees and person-started sessions. Writes one dated report under `.dev/sweeps/` and prints JSON; in the default folder it also rewrites `latest.json` in place with the same JSON (old content kept in `latest.json.bak`) and removes its own reports older than one hour; it changes nothing else and recommends nothing. Coordinator or person only, never a worker. |
 | `/sc:worktrees` | Remove git worktrees whose work is finished (`/sc:worktrees list`, `archive`, `retire` or `prune`): a worktree goes only when its own pull request is merged, nothing was added after it, its issues are closed, nothing unsaved is in it and it has been idle for 7 days. `list`, `retire` and `prune` are dry runs that list each worktree with its reason; `--apply` removes, and the `.dev` files are first saved to the evidence repo. `archive` is the one verb that writes without `--apply` (to the evidence repo only; it removes nothing). When to remove a worktree: after its pull request merges, the lessons are written (see Worktrees and branches below) and every rule of the cleanup holds. For a person, never a worker. |
 
diff --git a/src/superclaude/core/HOW-WE-WORK.md b/src/superclaude/core/HOW-WE-WORK.md
index 5faea6379..9bef197b3 100644
--- a/src/superclaude/core/HOW-WE-WORK.md
+++ b/src/superclaude/core/HOW-WE-WORK.md
@@ -234,7 +234,7 @@ Select the whole requested outcome, not a generic phrase such as review, error,
 | Create an evaluation suite | `/sc:cli-eval create --name <stem> --from @<design>` preserves supplied name/design and optional agents. | Owned fresh-contract load, design/critique/debate/author/schema-validation/docs lifecycle. Stop at authored suite; no automatic suite run. |
 | Run an existing evaluation suite | `/sc:cli-eval run --suite <name> --eval <id>` retains supplied selectors; absent suite is an interactive selection. | Confirm invocation and safety controls, supervise real execution and report actual results/artifacts. No invented resume mode or claim of read-only execution. |
 | Release boundary assessment | `/sc:release-split <artifact>` needs identifiable scope. Preserve output, depth, interaction, no-split or validated-proposal resume-from input. | Neutral split/no-split decision and release artifacts/fidelity evidence. No product plan execution or Git operations. Release 2 planning stays gated on real Release 1 validation. |
-| Tag and publish a release | `/sc:release <X.Y.Z>` for a tested staging commit; `--check` is read-only. | One go from the owner covers the merge, the annotated tag, the GitHub release and the merge-back; an unapproved pull request stops at your hand merge and the same command resumes. For a person, never a worker. |
+| Tag and publish a release | `/sc:release <X.Y.Z>` for a tested staging commit; `--check` is read-only. | It asks nothing: it waits in the background for the approval or the owner's merge, then makes the merge, the annotated tag, the GitHub release and the merge-back and closes the issues. For a person, never a worker. |
 | Docs repair after a tag | `/sc:post-release <existing-tag>` with requested output, only as the repair after a tag; `/sc:release-prep` runs the docs update itself before its pull request, so a normal release needs no post-tag run. | Owned mutating lifecycle: docs and install/deploy surface with real validation. Preserve consolidated-plan and outward-action approvals; no unsupported install success claims. |
 | Release candidate testing | `/sc:release-testing [--commit <sha>] [--team <path>] [--coder-repo <owner/repo>] [--coder-workflow <file>]` runs after `sc:release-prep` and before `sc:release`, which ends with `next: none`. Without `--commit` it tests the merge commit of the merged prep pull request, which its first step checks; `--team` names the team file that proposes who each issue is assigned to; `--coder-repo` and `--coder-workflow` name the Coder repository and the workflow file that build the Coder test template. | Changes files and posts to GitHub, and asks first: who each issue is assigned to, and the owner's go or no-go. It puts one development commit on the staging branch through a pull request pinned to that commit, starts the Coder test template build for that commit and reports its version (a failed build is reported and the tests go on), files a parent issue and one issue per catalogue test, runs the `agent` and `live` tests and posts their evidence, loops fixes (at most 2 cycles), then posts the record that `sc:release` checks. It never runs a `human` test or waives a test without the owner's own words. For a person or the orchestrator, never a worker. |
 | Tier-rule validation | `/sc:validate-tests <YAML-file-or-directory>` retains verbose/summary/category/stop-on-fail/report controls. | Classification expectation results only, not application coverage or repairs. Verify the supplied/default suite exists; advertised default tests/sc-task is absent in this checkout. Report missing prerequisite, never illustrative test counts as results. |
@@ -307,7 +307,7 @@ Additional operations and explicit coordination choices. These entries can be re
 | `/sc:pm` | Explicit PM coordination with requested strategy/verbosity and available protocol/tools. It can write memory/docs; verify dependencies. Not a default planner, automatic-start guarantee or universal executor-resume method. |
 | `/sc:release-testing` | Test a release candidate (`/sc:release-testing`, with optional `--commit <sha>`, `--team <path>`, `--coder-repo <owner/repo>` and `--coder-workflow <file>`). Order: `sc:release-prep` (which runs the docs update), then `/sc:release-testing`, then `sc:release`. It puts one development commit on the staging branch through a pull request pinned to that commit, files a parent issue and one issue per catalogue test on GitHub, starts the Coder test template build for that commit and reports its version, runs the `agent` and `live` tests, loops fixes (at most 2 cycles), and posts the owner's go or no-go record that `sc:release` checks. It changes files and posts to GitHub; it asks first who each issue is assigned to, then asks for go or no-go once. A person or the orchestrator runs it, never a worker. |
 | `/sc:release-prep` | Prepare a release before testing (`/sc:release-prep [X.Y.Z]`; with no version it only proposes one): it runs the release page's prep items in a fixed order, runs an early check and makes one commit, runs the docs update itself and makes a second commit, opens the prep pull request through `/sc:pr-submit --monitor 3`, and stops at your hand merge; it ends at that open, green, clean pull request and is not run again after the merge, because release testing checks the merged pull request itself and tests its merge commit. The order is prep, then release testing, then release; the docs update is inside prep. Every backticked slash command in this table must have a command file, so release testing and release are named in plain words here. It is not `/sc:release-split`, which only plans a split. For a person, never a worker. |
-| `/sc:release` | Take a tested staging commit to a published release (`/sc:release X.Y.Z`; `--check` only reads): it checks the record, the ancestry and the prep data, opens the release pull request through `/sc:pr-submit --monitor 3`, stops at your hand merge, asks for one go (`go release X.Y.Z at <sha8>`), then tags, publishes the GitHub release and settles the merge-back; a rerun resumes where it stopped. It runs after `/sc:release-prep` and release testing, and it ends with `next: none`: it has no docs step. It is not `/sc:release-split`, which only plans a split. For a person, never a worker. |
+| `/sc:release` | Take a tested staging commit to a published release (`/sc:release X.Y.Z`; `--check` only reads): it checks the record, the ancestry and the prep data, opens the release pull request through `/sc:pr-submit --monitor 3`, waits in the background for the approval or the owner's merge (it asks nothing), then tags, publishes the GitHub release, settles the merge-back and closes the issues; a rerun resumes where it stopped. It runs after `/sc:release-prep` and release testing, and it ends with `next: none`: it has no docs step. It is not `/sc:release-split`, which only plans a split. For a person, never a worker. |
 | `/sc:sweep` | Read-only supervision snapshot of the bound Orca Run, its worktrees and person-started sessions. Writes one dated report under `.dev/sweeps/` and prints JSON; in the default folder it also rewrites `latest.json` in place with the same JSON (old content kept in `latest.json.bak`) and removes its own reports older than one hour; it changes nothing else and recommends nothing. Coordinator or person only, never a worker. |
 | `/sc:worktrees` | Remove git worktrees whose work is finished (`/sc:worktrees list`, `archive`, `retire` or `prune`): a worktree goes only when its own pull request is merged, nothing was added after it, its issues are closed, nothing unsaved is in it and it has been idle for 7 days. `list`, `retire` and `prune` are dry runs that list each worktree with its reason; `--apply` removes, and the `.dev` files are first saved to the evidence repo. `archive` is the one verb that writes without `--apply` (to the evidence repo only; it removes nothing). When to remove a worktree: after its pull request merges, the lessons are written (see Worktrees and branches below) and every rule of the cleanup holds. For a person, never a worker. |
 
diff --git a/tests/docs/test_release_procedure.py b/tests/docs/test_release_procedure.py
index 4c5e2c80c..0e4f9aeda 100644
--- a/tests/docs/test_release_procedure.py
+++ b/tests/docs/test_release_procedure.py
@@ -239,7 +239,7 @@ def test_page_has_the_go_wrong_table():
     rows = [ln for ln in step4.splitlines() if ln.startswith("| ") and "---" not in ln]
     assert len(rows) - 1 == 8, "eight rows below the header"
     # The two rows of review B2 (design section 13): none of these words stood on the page before.
-    declined = next(r for r in rows if "no tag is wanted" in r)
+    declined = next(r for r in rows if "tag step failed" in r)
     for word in (
         "candidate_open",
         "partial",
@@ -247,24 +247,11 @@ def test_page_has_the_go_wrong_table():
         "staging has not moved",
     ):
         assert word in declined, word
-    assert "`go merge-back X.Y.Z at <sha8>`" in declined
     wrong = next(r for r in rows if "The merge-back is wrong" in r)
     assert "revert pull request" in wrong and "led by a person" in wrong
     assert "`NOT_ANCESTOR`" in wrong
 
 
-def test_step5_says_the_merge_back_is_also_done_after_a_declined_tag():
-    step5 = _section("Step 5")
-    assert "also done after an untagged merge when the owner declines the tag" in step5
-
-
-@pytest.mark.parametrize("step", ["Step 4", "Step 5"])
-def test_the_owner_merges_by_hand_and_runs_the_skill_again(step):
-    section = _section(step)
-    assert re.search(r"hand merge|merges by hand|by the owner", section), step
-    assert "`/sc:release X.Y.Z` again" in section, step
-
-
 def test_prep_stops_here_and_is_not_run_again_after_the_merge():
     step2 = _section("Step 2")
     assert "Prep stops here" in step2

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=docs/developer-guide/release-pipeline.md:81 anchor="so none of these pages says the go exists" chk=amiss=n,false=n,harm=n,constraint=y family=stale-go-pipeline fix=replace one go in the diagram line 81
F1.2 sev=blocking trigger=B4 ac=scope at=docs/developer-guide/release-pipeline.md:124 anchor="so none of these pages says the go exists" chk=amiss=n,false=n,harm=n,constraint=y family=stale-go-pipeline fix=reword the drift bullet
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
