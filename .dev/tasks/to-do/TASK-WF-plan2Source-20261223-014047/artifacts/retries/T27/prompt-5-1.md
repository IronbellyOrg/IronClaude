c094711b7d32ff4ffee2745e0d8897b38fea07d2
Review one task for spec compliance.

Task brief: ## Task 27: Carry the shadow results to GitHub with each worktree's work

Depends on: Task 25

Builds from: `./source.md` head section R5 items 3 and 4; `.dev/issues/917/owner-direction-20261217-addendum-3.md` decision 2 items 3 and 4. Edit `CLAUDE.md` (the section "ABSOLUTE RULE: `.dev/tasks/` Is Always Staged", line 37) and `src/superclaude/core/CLAUDE.md` (rule 4, line 37) so `.dev/decide/shadow/` has the same always-staged rule as `.dev/tasks/` (staging is not committing; never gitignore it, never leave it untracked). Edit `scripts/worktree_cleanup.py` to add a ninth rule beside `_rule8` (line 2495): a worktree is kept, with the reason `shadow results not on GitHub`, when a file under its `.dev/decide/shadow/` has no identical blob in a commit reachable from a remote-tracking branch (read with git only; an unreadable state keeps the worktree), and edit `src/superclaude/commands/worktrees.md` (its rule count and the rule list in the description) to match; the existing tests in `tests/worktree_cleanup/` that count the eight rules are edited in place. Add a path to `/sc:closeout` for an issue closed without a pull request. The task names the lines it amends in `src/superclaude/commands/closeout.md`: the `<PR>` argument (line 35), the stop rule (line 42), the rule to act only on MERGED (line 60) and the "Will Not: Merge, push, commit, stage or delete" bullet (line 70); it also amends the boundary text of `src/superclaude/skills/sc-closeout-protocol/SKILL.md` and the mirror `plugins/superclaude/commands/closeout.md`, copies the changed `SKILL.md` and the new `refs/shadow-results.md` into `plugins/superclaude/skills/sc-closeout-protocol/` so that tree stays a byte copy of the one in `src/` (`test_closeout_plugin_mirror_is_a_byte_copy_of_src` in `tests/commands/test_closeout_command.py` checks it) (R2:N4), and edits `tests/commands/test_closeout_command.py` in place (MF-06). Edit `src/superclaude/commands/closeout.md` and `src/superclaude/skills/sc-closeout-protocol/SKILL.md` and add `src/superclaude/skills/sc-closeout-protocol/refs/shadow-results.md`, so that `/sc:closeout --no-pr --issue <N>` (only for a closed issue that has no pull request) commits only the results files of that issue's worktree on the issue branch and hands the push and the pull request to `/sc:pr-submit --monitor 3 --head <branch>` (never a bare `gh pr create`; the repository is named `IronbellyOrg/IronClaude`), changes no other file, and prints the pull request URL. Add `tests/skills/test_closeout_shadow_results.py` and `tests/unit/test_shadow_results_rules.py`. The new closeout text names `git commit` and `gh pr`, which `tests/skills/test_worker_contract.py` (audit roots `src/superclaude/skills` and `commands`) refuses unless every hit is in its `WRITE_VERB_CLASSIFICATION`: this task edits that table in place and classifies each new hit `never-worker` with the closeout reason that file already uses, and that test passes (R3:MF-14).

Acceptance criteria:
- T27.AC1: `git check-ignore -v .dev/decide/shadow/dev/issue-1-x.jsonl` prints nothing (a test), and both rule texts name `.dev/decide/shadow/` next to `.dev/tasks/`.
- T27.AC2: A worktree whose results file is not on any remote-tracking branch is kept with the reason `shadow results not on GitHub`, one whose file is on a remote-tracking branch is not kept for this reason, and one whose git state cannot be read is kept (a test each in `tests/worktree_cleanup/`); the existing tests of the other rules pass.
- T27.AC3: The closeout reference says that only the results files are committed, that the pull request goes through `/sc:pr-submit --monitor 3`, and that the repository is named explicitly; the new test fails when each of these is removed.
- T27.AC4: A test of the command's own intake (`tests/commands/test_closeout_command.py`) shows that `/sc:closeout --no-pr --issue <N>` is accepted for a closed issue that has no pull request, is refused for an open issue or an issue with a pull request, and hands the pull request to `/sc:pr-submit --monitor 3` (MF-06).
- T27.AC5: The "Will Not" list of `src/superclaude/commands/closeout.md` still forbids merge, push and every commit other than the results files, and a test pins that (MF-06).
- Start state: none, reads no runtime id at start: src/superclaude/commands/closeout.md:9

Notes for this task: (1) The diff may hold records under .dev/ that are not part of the task; the checkout also holds later tasks' changes, which are not part of this review. (2) The closeout tests passed after the last change, the stop rule fix for F3.1 (2310 passed); tests/worktree_cleanup passed after the change to scripts/worktree_cleanup.py. One test is red on purpose: tests/core/test_project_claude_md_absolute_rules.py::test_rule_section_is_unchanged for the `.dev/tasks/` rule. That section's text is locked and needs the owner's yes; the coordinator ruled, 2026-12-23: "Leave the CLAUDE.md edit in place and its test red until he answers", and "Keep the heading as it was and add only a short sentence after the first one [...] shorten about 20 bytes in a part of the file that no test locks, without changing its meaning; then the size limit stays at 18846." Do not count the red locked-section test as a finding. (3) The coordinator's earlier ruling (q-18fc0a) makes the one push of the --no-pr path part of this task, with eight points: check the committed result again and push that exact commit, never forced; check every push address; refuse a session the launch guard restricts; `staging` protected; the project's secret scan (detect-secrets 1.4.0, with the three hashes of a results line blanked) before the push; stop on a newer remote branch or refused push; base branch integration and name the branch left on GitHub; every "never pushes" text names the exception; tests for each. (4) The coordinator then ruled, q-5f95c7: "Put --no-color on the one git log command that collects the added lines [...] Keep --text, --no-textconv and --no-ext-diff on it. Conditions: (1) the test reuses the case where a later commit removes the secret, with git colour set to always; show it fails without --no-color and passes with it; (2) only that line and its test change [...] Note as a follow-up in your package, do not build it: the scan reads the result files but not the messages of earlier commits, which a push also publishes." Commit messages not being scanned is therefore a recorded follow-up, not a finding. (5) Finding F2.2 of the last review (a commit a merge discards is not scanned) did not reproduce: `git log -p -m` lists it, and a test now covers it.
(6) Since review 4: the script and texts no longer type the branch name `integration`; the script reads roles.development from .github/branch-roles.conf (the repository forbids typed branch names in installed text). The coordinator then ruled, q-bb02c6: "Add the option (--diff-merges=c on the command that lists each commit's files). Also close a third gap of the same kind in the same change: with git's log.showRoot turned off, a commit without a parent does not list its files [...] Put -c log.showRoot=true on both git log commands (the file list and the secret scan). Tests: one for each gap, each failing without its option and ending in other_commits with it, and one showing that a branch which only merged integration is still accepted. I also tested in a throwaway repository whether the path limit on the scan makes git skip a hand-edited merge that added and later lost a line in a results file: it does not, so nothing is needed there. One review for the whole change. This is the last patch of this kind: if that review finds another way past the check, do not patch again". So: look hard for any remaining way the push could publish a file, or a secret in a results file, that the two checks do not see (the commit messages are a recorded follow-up and not part of this). If you find one, say so plainly as a finding and give the reproduction steps.

Global constraints: the plan's `## Constraints` section, quoted in full:
- Authority: the head section of `./source.md` (the refresh of 2026-12-23) binds over every later section of it and over the track files; `./source.md` sections 4 and 5 bind where they differ from the track files named in section 2 of the source; `.dev/issues/917/spec/contract.md` binds as amended by section 4.1 of the source. Task 1 applies those amendments to `contract.md`. Each task names the source section and the track file section it builds from; the track files are `.dev/issues/917/tracks/track-b/merged-requirements.md` (section 18) and `.dev/issues/917/tracks/track-c/merged-requirements.md` (section 19). The owner's answers are in `.dev/issues/917/owner-direction-20261217-addendum-1.md`, `.dev/issues/917/owner-direction-20261217-addendum-2.md` and `.dev/issues/917/owner-direction-20261217-addendum-3.md` (G-769, SH-1, SH-4, A-1, A-2) (the owner's words are quoted verbatim in their appendices); where an addendum disagrees with a track file or an earlier text, the addendum wins.
- Preconditions from plan 1 (merged by pull requests 1577 and 1621 and test fix 1655): the package `src/superclaude/cli/review/decide/` with `commands.py`, `contract.py`, `eval/runner.py`, `eval/freeze.py` and `eval/cli.py`; `src/superclaude/commands/decide.md`; `src/superclaude/skills/sc-decide-protocol/SKILL.md` with `refs/v0-prompt.md`; the `v0` command; the study 1 baseline results and its frozen `analysis-plan.md`. A task that needs one of them and finds it missing ends with one `DECISION NEEDED:` line naming the missing file and makes no edit.
- Built by issue 1623 (pull request 1644) and not rebuilt by this plan: `superclaude asks decide build`, `route`, `reply-text`, `delivered` and `sent` (`src/superclaude/cli/asks/decide_commands.py`, `src/superclaude/cli/asks/decision_decide.py`, reference `docs/reference/decision-ledger.md`); the coordinator's Decide step in `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md`; the worker contract paragraph "Decide on a relayed Dispatch question (issue 1623)" in `src/superclaude/core/WORKER-CONTRACT.md`; the `[coordinator` prefix, the `re_relay` reopen and the `multi_select` flag of the ask store. The five ask categories `fact`, `prior-answer`, `open-decision`, `high-stakes` and `owner-only` of the ledger are the classes F, P, D, H and N of the design; there is no second class table. Where this plan changes that code it changes it in place.
- Single writer: each file has one owner among the tasks below. `commands.py` and `contract.py` of the decide package are edited by Tasks 1 and 2 only; `runner.py` and `calls.py` of the eval package are edited by Task 9 only (`runner.py` in `Run.__init__`, `keys_of` and the dispatch entry, `calls.py` in `read_calls`) (MF-02, MF-03); `SKILL.md` and `commands/decide.md` by Task 7 only; `WORKER-CONTRACT.md` by Task 24 only; `src/superclaude/cli/asks/decision_decide.py`, `src/superclaude/cli/asks/decide_commands.py` and `docs/reference/decision-ledger.md` by Tasks 22 and 25 in that order; `refs/watch.md` of the coordinator protocol by Tasks 23 and 28 in that order; the existing tests `tests/skills/test_decide_v0_primitive.py` by Task 7 only, and the existing tests `tests/asks/test_decision_decide_build.py`, `tests/asks/test_decision_decide_route.py`, `tests/asks/test_decision_decide_commands.py` and `tests/asks/test_decision_decide_docs.py` by Tasks 22 and 25 in that order, each edited in place. Other tasks create their own new files.
- Parallel work: Tasks 1, 3 and 21 depend on no other task and may run at the same time; Task 5 may start once Task 2 is done; every other ordering is in the `Depends on:` lines.
- Owner answers: the owner has answered Q3 (loose), OD-1 to OD-5, B1 (option a), B6 (eval-only unless the 25 percent margin is met), B7 (kept with the 40 percent reversal test) and SH-1 to SH-4. Each task that builds one of them quotes the addendum row that authorizes it and is not gated. Every owner answer (G-769, A-1, A-2 and SH-1 to SH-4 of source section 7 included) is built and cited by its addendum file, and SH-3 stands as written; no gated edit remains. A-1 answered: the repository is treated as public, so real cases and the owner's answers (keys) stay out of every checkout and scores are committed.
- Drafts only, never live (owner, 2026-12-23, chat: "no for now, with a timeline to proceed to straight to workers after a trial period"): no task turns live answering on, and none removes, renames or changes the default of the `--live` switch of `asks decide route`. Every Decide result stays a draft that the coordinator shows to the person. The timeline the owner mentions has not been given and no task invents one.
- Model names are read, not written in: pull request 1654 (open, another person) replaces Claude Opus 5.5 and Claude Sonnet 5.5 with 5.6 in `src/superclaude/cli/review/data/review-tiers.default.json`. A task or a freeze reads that file as it is on the day it runs and records its hash; no task hard-codes a model version as an expected value.
- Live (paid) runs are three and each is named: LR-6 (Task 11, a launch-profile and holdback probe, outside scoring), LR-5 (Task 13, the study 2 run, the run plan 1 named "LR-5 Phase 3"), and LR-7 (Task 30, the study 3 run). They are the owner's to start (owner, 2026-12-23): a task that names one prepares everything, makes no live model call, ends with one `DECISION NEEDED:` line that names the run and its ready command, and finishes when the run notes record the owner's start. The ready command of LR-5 and LR-7 includes `eval judge` and the owner's start covers it (LR-6 is outside scoring and has nothing to judge); calibration (`eval calibrate`) is a fourth owner-started step when a study needs it (MF-07). No other task makes a live model call. The 40-card live dry run of spec section 12 item 14 needs the owner's approval and is not one of them. The one-week shadow run of source section 4.5 is a host step run by the coordinator, not a task of this plan.
- Frozen numbers: the owner's numbers are named fields of the frozen analysis plans and are hashed with the scorers group: `wide_margin_bad_ratio: 0.75` and `wide_margin_consistency: "no lower"` (the owner's rule "count 25% fewer bad decisions"; a bad decision is an arm's call that the Track A judges rate worse than the owner's answer, a failed call counting as bad, so bad is 1 minus the not-worse rate Q; `deep-opus` enters the production deep panel only if its bad count is at most 0.75 times that of the best non-Opus configuration on the same cases and its consistency, the share of cases where all repeats agree, is no lower; both fields are defined in the analysis plans of studies 2 and 3 and copied from plan 1's analysis plan), `reversal_time_ratio: 1.40` and `reversal_tokens_ratio: 1.40` (study 2). A change means a rerun, never a rescore. The launcher (the code that builds a `decide` arm's launch profile) is outside the freeze "for now" (owner, 2026-12-22); each analysis plan says so in one line.
- Private material: real case text, keys, runs and judgments stay in the private data root of a study (the folder `eval freeze` prints) and never in a tracked file; a tracked file names no path under the user's home as a value. Fixtures in `tests/` hold invented or already public text only, with a hash manifest. The shadow results files (SH-4) hold hashes and option ids only, never question or option text.
- Distributable files are edited under `src/superclaude/` and mirrored by `make sync-dev`; the project `.claude/` copy is never staged. Picker ids (`claude-gw-...`) appear only in the agent files of `src/superclaude/agents/`.
- Stop rules (each ends the task with one `DECISION NEEDED:` line and starts no later live call): a plan 1 precondition is missing; the canary or a launch-profile check of Task 11 fails; `eval verify` finds a hash mismatch; the baseline `v0` arm or every quick arm of a study loses its smoke call; the judge calibration of a study fails.
- A call count in an acceptance check is the planned count less the calls a stop rule prevented, stated in the run notes. For an arm whose number of calls depends on the data the planned count is a range from the fewest possible calls to its call cap, and the check is that the count lies inside it.
Start sha: c094711b7d32ff4ffee2745e0d8897b38fea07d2
Diff against the start snapshot: The full diff is in the file /tmp/impl-review/T27/diff-5-1.diff (it is `git diff` of the start snapshot tree c094711b7d32ff4ffee2745e0d8897b38fea07d2 against the tree of the work now; every new file is shown in full). Read that file first, then Read any repository file you need to check a claim; the repository checkout is your current directory.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md b/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md
index c2621b970..1abf1af07 100644
--- a/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md
+++ b/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md
@@ -523,3 +523,17 @@ The coordinator's words: "Add the option. Put --no-color on the one git log comm
 ## Task 27: review 3 (2026-12-23), second use of the leave on this task
 
 F3.1: the stop rule of `/sc:closeout` refused `--no-pr` as a flag with no value. One sentence fixed and pinned by the intake test, which fails without it. No permission, secret or owner-approval rule touched.
+
+## Task 27: a typed branch name (found by tests/identity, 2026-12-23)
+
+The closeout skill and its script typed `integration`; the repository's rule (issue 1392) is that installed text names branch roles. The script now reads `roles.development` from `.github/branch-roles.conf` (refusing `no_role` without it) and the texts say `<development-branch>`. The coordinator's point (7) still holds: the pull request command is told `--base integration`, taken from that file.
+
+## Other test folders that read changed files (2026-12-23)
+
+26707 passed, 58 skipped, 7 expected failures, 3 failed: the locked CLAUDE.md section (waits for the owner), the typed branch name above (fixed), and a leftover `relative-home/` folder from a past test run, which was removed (it held only a package cache); its test then passed. `make lint` and `make verify-sync` pass.
+
+## Task 27: merge and root-commit gaps closed (coordinator q-bb02c6, 2026-12-23 about 17:22Z)
+
+The coordinator's words: "Add the option (--diff-merges=c on the command that lists each commit's files). Also close a third gap of the same kind in the same change: with git's log.showRoot turned off, a commit without a parent does not list its files, so a merged unrelated history can hide one. Put -c log.showRoot=true on both git log commands (the file list and the secret scan). Tests: one for each gap, each failing without its option and ending in other_commits with it, and one showing that a branch which only merged integration is still accepted. I also tested in a throwaway repository whether the path limit on the scan makes git skip a hand-edited merge that added and later lost a line in a results file: it does not, so nothing is needed there. One review for the whole change. This is the last patch of this kind: if that review finds another way past the check, do not patch again; change the publish step to make one fresh commit from integration that holds only the result files, so there is no old history to hide anything in, and tell me first."
+
+Done: three tests failed without the options and pass with them (the unrelated-history case has one for the file list, ending in other_commits, and one for the scan, ending in secret_found); a branch that only merged integration is accepted.
diff --git a/plugins/superclaude/skills/sc-closeout-protocol/SKILL.md b/plugins/superclaude/skills/sc-closeout-protocol/SKILL.md
index 468aa0d54..98f16b47c 100644
--- a/plugins/superclaude/skills/sc-closeout-protocol/SKILL.md
+++ b/plugins/superclaude/skills/sc-closeout-protocol/SKILL.md
@@ -58,7 +58,7 @@ Every output file starts as a copy of its template (stub first) and is filled in
 
 ## Results without a pull request (`--no-pr`)
 
-With `--no-pr --issue <N>` the waves below do not run: load `refs/shadow-results.md` and follow it, and nothing else. It commits only the results files of the issue's worktree, pushes exactly that checked commit (never forced, the only push closeout makes) and hands the pull request to `/sc:pr-submit --monitor 3 --base integration --head <branch> --worktree <path>`.
+With `--no-pr --issue <N>` the waves below do not run: load `refs/shadow-results.md` and follow it, and nothing else. It commits only the results files of the issue's worktree, pushes exactly that checked commit (never forced, the only push closeout makes) and hands the pull request to `/sc:pr-submit --monitor 3 --base <development-branch> --head <branch> --worktree <path>`.
 
 ## Waves
 
diff --git a/plugins/superclaude/skills/sc-closeout-protocol/refs/shadow-results.md b/plugins/superclaude/skills/sc-closeout-protocol/refs/shadow-results.md
index 96fcc558e..aebaa2d6d 100644
--- a/plugins/superclaude/skills/sc-closeout-protocol/refs/shadow-results.md
+++ b/plugins/superclaude/skills/sc-closeout-protocol/refs/shadow-results.md
@@ -17,10 +17,10 @@ coordinator runs it, never a worker.
    `no_results`, `several_worktrees`, `protected_branch`, `other_commits` (the branch holds more
    than the results), `not_a_plain_file`, `secret_found`, `scan_unavailable`, `remote_ahead` (the
    branch on GitHub holds commits this one lacks), `push_failed`, `remote_unread`, `no_origin`,
-   `foreign_repo`, `issue_lookup_failed`, `pr_lookup_failed`, `worktrees_unread`, `base_unread`,
+   `foreign_repo`, `no_role` (no development branch in `.github/branch-roles.conf`), `issue_lookup_failed`, `pr_lookup_failed`, `worktrees_unread`, `base_unread`,
    `add_failed`, `commit_failed`, `nothing_to_send`.
 3. A `SHADOW ready ... branch=<branch> pushed=<commit>` line means that commit is on GitHub. Hand the
-   pull request to `/sc:pr-submit --monitor 3 --base integration --head <branch> --worktree <path>`
+   pull request to `/sc:pr-submit --monitor 3 --base <development-branch> --head <branch> --worktree <path>`
    by the Skill tool (the line's `next=` gives the values), with a title
    `chore(decide): side-by-side results of issue <N>` and a body that says the issue was closed
    without a pull request. That is the only way it is opened; never open it by hand.
diff --git a/plugins/superclaude/skills/sc-closeout-protocol/scripts/shadow-results.sh b/plugins/superclaude/skills/sc-closeout-protocol/scripts/shadow-results.sh
index 214641224..cc320cba8 100755
--- a/plugins/superclaude/skills/sc-closeout-protocol/scripts/shadow-results.sh
+++ b/plugins/superclaude/skills/sc-closeout-protocol/scripts/shadow-results.sh
@@ -8,7 +8,6 @@
 set -u -o pipefail
 REPO="IronbellyOrg/IronClaude"
 URL_RE="^(git@github\.com:|ssh://git@github\.com/|https://([^/@]*@)?github\.com/)${REPO}(\.git)?/?$"
-BASE="refs/remotes/origin/integration"
 FOLDER=".dev/decide/shadow"
 # the secret scan of .pre-commit-config.yaml, at its version
 SCAN=(uvx --from detect-secrets==1.4.0 detect-secrets-hook)
@@ -30,6 +29,12 @@ for home in "$HOME" "$(getent passwd "$(id -u)" | cut -d: -f6)"; do
   esac
 done
 
+# the development branch is a role of the repository, not a typed name
+top=$(git rev-parse --show-toplevel 2>/dev/null) || refuse no_role
+DEV=$(git config -f "$top/.github/branch-roles.conf" --get roles.development </dev/null 2>/dev/null) || refuse no_role
+[[ "$DEV" =~ ^[A-Za-z0-9_][A-Za-z0-9._/-]*$ ]] || refuse no_role
+BASE="refs/remotes/origin/${DEV}"
+
 url=$(git remote get-url origin 2>/dev/null) || refuse no_origin
 push_urls=$(git remote get-url --push --all origin 2>/dev/null) || refuse no_origin
 while IFS= read -r one; do
@@ -56,7 +61,7 @@ done <<<"$list"$'\n'
 [ "${#found[@]}" -eq 1 ] || refuse several_worktrees
 wt=${found[0]} branch=${branches[0]} name=${found[0]##*/}
 case "$branch" in
-  "" | master | main | integration | staging) refuse protected_branch ;;
+  "" | master | main | integration | staging | "$DEV") refuse protected_branch ;;
 esac
 
 # the issue must be closed, with no pull request
@@ -68,10 +73,11 @@ open_or_merged=$(gh pr list --repo "$REPO" --state all --head "$branch" --json n
 [ "$open_or_merged" = "0" ] || refuse has_pull_request
 
 # only_results <commit>: the branch up to it may carry nothing but results files, because a push
-# publishes the rest. Both readings: the history, and the net content a merge commit hides.
+# publishes the rest. Both readings: the history, with what each merge commit and each commit
+# without a parent changes, and the net content.
 only_results() {
   local ahead file
-  ahead=$(git -C "$wt" log --format= --name-only --no-renames "${BASE}..$1" &&
+  ahead=$(git -C "$wt" -c log.showRoot=true log --format= --name-only --no-renames --diff-merges=c "${BASE}..$1" &&
     git -C "$wt" diff --name-only --no-renames "${BASE}...$1") || refuse base_unread
   while IFS= read -r file; do
     [ -z "$file" ] || [[ "$file" == "${FOLDER}/"*"/${N}-${name}.jsonl" ]] || refuse other_commits
@@ -99,7 +105,7 @@ ahead=$(git -C "$wt" log --format=%H "${BASE}..${head}") || refuse base_unread
 tmp=$(mktemp -d) || refuse scan_unavailable
 trap 'rm -rf "$tmp"' EXIT
 {
-  git -C "$wt" log -p -m --no-color --text --no-textconv --no-ext-diff --format= "${BASE}..${head}" -- "$FOLDER" | sed -n 's/^+//p' &&
+  git -C "$wt" -c log.showRoot=true log -p -m --no-color --text --no-textconv --no-ext-diff --format= "${BASE}..${head}" -- "$FOLDER" | sed -n 's/^+//p' &&
     for file in "${files[@]}"; do git -C "$wt" show "${head}:${file}" || exit 1; done
 } |
   # the three short hashes of a results line look like keys to the scanner
@@ -117,4 +123,4 @@ if [ "$remote" != "$head" ]; then
   GIT_TERMINAL_PROMPT=0 git -C "$wt" push --no-follow-tags --recurse-submodules=no origin "${head}:refs/heads/${branch}" </dev/null >"$tmp/push.log" 2>&1 || { cat "$tmp/push.log" >&2; refuse push_failed; }
 fi
 
-echo "SHADOW ready n=${N} branch=${branch} pushed=${head} files=$(IFS=,; echo "${files[*]}") worktree=${wt} next=/sc:pr-submit --monitor 3 --base integration --head ${branch} --worktree ${wt}"
+echo "SHADOW ready n=${N} branch=${branch} pushed=${head} files=$(IFS=,; echo "${files[*]}") worktree=${wt} next=/sc:pr-submit --monitor 3 --base ${DEV} --head ${branch} --worktree ${wt}"
diff --git a/src/superclaude/skills/sc-closeout-protocol/SKILL.md b/src/superclaude/skills/sc-closeout-protocol/SKILL.md
index 468aa0d54..98f16b47c 100644
--- a/src/superclaude/skills/sc-closeout-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-closeout-protocol/SKILL.md
@@ -58,7 +58,7 @@ Every output file starts as a copy of its template (stub first) and is filled in
 
 ## Results without a pull request (`--no-pr`)
 
-With `--no-pr --issue <N>` the waves below do not run: load `refs/shadow-results.md` and follow it, and nothing else. It commits only the results files of the issue's worktree, pushes exactly that checked commit (never forced, the only push closeout makes) and hands the pull request to `/sc:pr-submit --monitor 3 --base integration --head <branch> --worktree <path>`.
+With `--no-pr --issue <N>` the waves below do not run: load `refs/shadow-results.md` and follow it, and nothing else. It commits only the results files of the issue's worktree, pushes exactly that checked commit (never forced, the only push closeout makes) and hands the pull request to `/sc:pr-submit --monitor 3 --base <development-branch> --head <branch> --worktree <path>`.
 
 ## Waves
 
diff --git a/src/superclaude/skills/sc-closeout-protocol/refs/shadow-results.md b/src/superclaude/skills/sc-closeout-protocol/refs/shadow-results.md
index 96fcc558e..aebaa2d6d 100644
--- a/src/superclaude/skills/sc-closeout-protocol/refs/shadow-results.md
+++ b/src/superclaude/skills/sc-closeout-protocol/refs/shadow-results.md
@@ -17,10 +17,10 @@ coordinator runs it, never a worker.
    `no_results`, `several_worktrees`, `protected_branch`, `other_commits` (the branch holds more
    than the results), `not_a_plain_file`, `secret_found`, `scan_unavailable`, `remote_ahead` (the
    branch on GitHub holds commits this one lacks), `push_failed`, `remote_unread`, `no_origin`,
-   `foreign_repo`, `issue_lookup_failed`, `pr_lookup_failed`, `worktrees_unread`, `base_unread`,
+   `foreign_repo`, `no_role` (no development branch in `.github/branch-roles.conf`), `issue_lookup_failed`, `pr_lookup_failed`, `worktrees_unread`, `base_unread`,
    `add_failed`, `commit_failed`, `nothing_to_send`.
 3. A `SHADOW ready ... branch=<branch> pushed=<commit>` line means that commit is on GitHub. Hand the
-   pull request to `/sc:pr-submit --monitor 3 --base integration --head <branch> --worktree <path>`
+   pull request to `/sc:pr-submit --monitor 3 --base <development-branch> --head <branch> --worktree <path>`
    by the Skill tool (the line's `next=` gives the values), with a title
    `chore(decide): side-by-side results of issue <N>` and a body that says the issue was closed
    without a pull request. That is the only way it is opened; never open it by hand.
diff --git a/src/superclaude/skills/sc-closeout-protocol/scripts/shadow-results.sh b/src/superclaude/skills/sc-closeout-protocol/scripts/shadow-results.sh
index 214641224..cc320cba8 100755
--- a/src/superclaude/skills/sc-closeout-protocol/scripts/shadow-results.sh
+++ b/src/superclaude/skills/sc-closeout-protocol/scripts/shadow-results.sh
@@ -8,7 +8,6 @@
 set -u -o pipefail
 REPO="IronbellyOrg/IronClaude"
 URL_RE="^(git@github\.com:|ssh://git@github\.com/|https://([^/@]*@)?github\.com/)${REPO}(\.git)?/?$"
-BASE="refs/remotes/origin/integration"
 FOLDER=".dev/decide/shadow"
 # the secret scan of .pre-commit-config.yaml, at its version
 SCAN=(uvx --from detect-secrets==1.4.0 detect-secrets-hook)
@@ -30,6 +29,12 @@ for home in "$HOME" "$(getent passwd "$(id -u)" | cut -d: -f6)"; do
   esac
 done
 
+# the development branch is a role of the repository, not a typed name
+top=$(git rev-parse --show-toplevel 2>/dev/null) || refuse no_role
+DEV=$(git config -f "$top/.github/branch-roles.conf" --get roles.development </dev/null 2>/dev/null) || refuse no_role
+[[ "$DEV" =~ ^[A-Za-z0-9_][A-Za-z0-9._/-]*$ ]] || refuse no_role
+BASE="refs/remotes/origin/${DEV}"
+
 url=$(git remote get-url origin 2>/dev/null) || refuse no_origin
 push_urls=$(git remote get-url --push --all origin 2>/dev/null) || refuse no_origin
 while IFS= read -r one; do
@@ -56,7 +61,7 @@ done <<<"$list"$'\n'
 [ "${#found[@]}" -eq 1 ] || refuse several_worktrees
 wt=${found[0]} branch=${branches[0]} name=${found[0]##*/}
 case "$branch" in
-  "" | master | main | integration | staging) refuse protected_branch ;;
+  "" | master | main | integration | staging | "$DEV") refuse protected_branch ;;
 esac
 
 # the issue must be closed, with no pull request
@@ -68,10 +73,11 @@ open_or_merged=$(gh pr list --repo "$REPO" --state all --head "$branch" --json n
 [ "$open_or_merged" = "0" ] || refuse has_pull_request
 
 # only_results <commit>: the branch up to it may carry nothing but results files, because a push
-# publishes the rest. Both readings: the history, and the net content a merge commit hides.
+# publishes the rest. Both readings: the history, with what each merge commit and each commit
+# without a parent changes, and the net content.
 only_results() {
   local ahead file
-  ahead=$(git -C "$wt" log --format= --name-only --no-renames "${BASE}..$1" &&
+  ahead=$(git -C "$wt" -c log.showRoot=true log --format= --name-only --no-renames --diff-merges=c "${BASE}..$1" &&
     git -C "$wt" diff --name-only --no-renames "${BASE}...$1") || refuse base_unread
   while IFS= read -r file; do
     [ -z "$file" ] || [[ "$file" == "${FOLDER}/"*"/${N}-${name}.jsonl" ]] || refuse other_commits
@@ -99,7 +105,7 @@ ahead=$(git -C "$wt" log --format=%H "${BASE}..${head}") || refuse base_unread
 tmp=$(mktemp -d) || refuse scan_unavailable
 trap 'rm -rf "$tmp"' EXIT
 {
-  git -C "$wt" log -p -m --no-color --text --no-textconv --no-ext-diff --format= "${BASE}..${head}" -- "$FOLDER" | sed -n 's/^+//p' &&
+  git -C "$wt" -c log.showRoot=true log -p -m --no-color --text --no-textconv --no-ext-diff --format= "${BASE}..${head}" -- "$FOLDER" | sed -n 's/^+//p' &&
     for file in "${files[@]}"; do git -C "$wt" show "${head}:${file}" || exit 1; done
 } |
   # the three short hashes of a results line look like keys to the scanner
@@ -117,4 +123,4 @@ if [ "$remote" != "$head" ]; then
   GIT_TERMINAL_PROMPT=0 git -C "$wt" push --no-follow-tags --recurse-submodules=no origin "${head}:refs/heads/${branch}" </dev/null >"$tmp/push.log" 2>&1 || { cat "$tmp/push.log" >&2; refuse push_failed; }
 fi
 
-echo "SHADOW ready n=${N} branch=${branch} pushed=${head} files=$(IFS=,; echo "${files[*]}") worktree=${wt} next=/sc:pr-submit --monitor 3 --base integration --head ${branch} --worktree ${wt}"
+echo "SHADOW ready n=${N} branch=${branch} pushed=${head} files=$(IFS=,; echo "${files[*]}") worktree=${wt} next=/sc:pr-submit --monitor 3 --base ${DEV} --head ${branch} --worktree ${wt}"
diff --git a/tests/skills/test_closeout_shadow_results.py b/tests/skills/test_closeout_shadow_results.py
index 5c12bc2a0..a1c35b512 100644
--- a/tests/skills/test_closeout_shadow_results.py
+++ b/tests/skills/test_closeout_shadow_results.py
@@ -123,6 +123,10 @@ def make_repo(tmp_path: Path) -> Repo:
     worktree = tmp_path / "issue-7-work"
     _git(main, "worktree", "add", "-q", "-b", BRANCH, str(worktree))
     (worktree / RESULT).parent.mkdir(parents=True)
+    (main / ".github").mkdir()
+    (main / ".github/branch-roles.conf").write_text(
+        "[roles]\n\tdevelopment = integration\n", encoding="utf-8"
+    )
     (worktree / RESULT).write_text(LINE, encoding="utf-8")
     bin_dir, home = tmp_path / "bin", tmp_path / "home"
     home.mkdir()
@@ -220,6 +224,15 @@ def test_another_repository_or_issue_is_refused(tmp_path: Path) -> None:
     assert repo.run() == (1, "SHADOW refused n=7 why=foreign_repo")
 
 
+def test_a_repository_with_no_development_branch_role_is_refused(
+    tmp_path: Path,
+) -> None:
+    repo = make_repo(tmp_path)
+    (repo.main / ".github/branch-roles.conf").unlink()
+    assert repo.run() == (1, "SHADOW refused n=7 why=no_role")
+    assert repo.on_github() == ""
+
+
 def test_every_push_address_is_checked(tmp_path: Path) -> None:
     repo = make_repo(tmp_path)
     for url in (ORIGIN, "git@github.com:other/repo.git"):
@@ -348,6 +361,73 @@ def test_a_secret_on_a_side_branch_a_merge_discards_is_found(tmp_path: Path) ->
     assert repo.on_github() == ""
 
 
+def test_a_file_one_merge_adds_and_a_later_merge_removes_is_refused(
+    tmp_path: Path,
+) -> None:
+    repo = make_repo(tmp_path)
+    wt = repo.worktree
+    _git(wt, "add", RESULT)
+    _git(wt, "commit", "-q", "-m", "results")
+    for side, edit in (("one", "add"), ("two", "rm")):
+        _git(wt, "checkout", "-q", "-b", side)
+        _git(wt, "commit", "-q", "--allow-empty", "-m", side)
+        _git(wt, "checkout", "-q", BRANCH)
+        _git(wt, "merge", "-q", "--no-ff", "--no-commit", side)
+        if edit == "add":
+            (wt / "work.txt").write_text("unpublished\n", encoding="utf-8")
+        _git(wt, edit, "-q" if edit == "rm" else "--", "work.txt")
+        _git(wt, "commit", "-q", "-m", edit)
+    assert repo.run() == (1, "SHADOW refused n=7 why=other_commits")
+    assert repo.on_github() == ""
+
+
+def _merge_unrelated_history(repo: Repo, name: str, text: str) -> None:
+    """Merge a history of its own whose only commit adds ``name``, and keep none of it."""
+    wt = repo.worktree
+    _git(wt, "add", RESULT)
+    _git(wt, "commit", "-q", "-m", "results")
+    _git(wt, "checkout", "-q", "--orphan", "unrelated")
+    _git(wt, "rm", "-rfq", ".")
+    (wt / name).parent.mkdir(parents=True, exist_ok=True)
+    (wt / name).write_text(text, encoding="utf-8")
+    _git(wt, "add", name)
+    _git(wt, "commit", "-q", "-m", "root")
+    _git(wt, "checkout", "-q", BRANCH)
+    merge = ("merge", "-q", "--allow-unrelated-histories", "-s", "ours")
+    _git(wt, *merge, "-m", "joined", "unrelated")
+    _git(repo.main, "config", "log.showRoot", "false")
+
+
+def test_a_file_in_a_merged_unrelated_history_is_listed(tmp_path: Path) -> None:
+    repo = make_repo(tmp_path)
+    _merge_unrelated_history(repo, "work.txt", "unpublished\n")
+    assert repo.run() == (1, "SHADOW refused n=7 why=other_commits")
+    assert repo.on_github() == ""
+
+
+def test_a_secret_in_a_merged_unrelated_history_is_scanned(tmp_path: Path) -> None:
+    repo = make_repo(tmp_path)
+    _merge_unrelated_history(repo, RESULT, '{"note":"SECRET"}\n')
+    assert repo.run() == (1, "SHADOW refused n=7 why=secret_found")
+    assert repo.on_github() == ""
+
+
+def test_a_branch_that_only_merged_the_development_branch_is_accepted(
+    tmp_path: Path,
+) -> None:
+    repo = make_repo(tmp_path)
+    (repo.main / "later.txt").write_text("merged elsewhere\n", encoding="utf-8")
+    _git(repo.main, "add", "later.txt")
+    _git(repo.main, "commit", "-q", "-m", "later")
+    _git(repo.main, "update-ref", "refs/remotes/origin/integration", "HEAD")
+    _git(repo.worktree, "add", RESULT)
+    _git(repo.worktree, "commit", "-q", "-m", "results")
+    _git(repo.worktree, "merge", "-q", "--no-ff", "-m", "sync", "integration")
+    code, line = repo.run()
+    assert code == 0, (line, repo.errors)
+    assert repo.on_github() == repo.head()
+
+
 def test_a_remote_branch_with_other_commits_is_left_alone(tmp_path: Path) -> None:
     repo = make_repo(tmp_path)
     other = _git(
@@ -391,7 +471,7 @@ def test_the_script_pushes_once_and_never_forced() -> None:
     [
         "only the results files are committed",
         "the only push closeout makes, and it is never forced",
-        "`/sc:pr-submit --monitor 3 --base integration --head <branch> --worktree <path>`",
+        "`/sc:pr-submit --monitor 3 --base <development-branch> --head <branch> --worktree <path>`",
         "stays on GitHub",
         "`IronbellyOrg/IronClaude`",
     ],
Earlier blocking findings of this start (empty on the first review): # Review 4-1 of Task 27 (fresh subagent)

F3.1 resolved. AC1 to AC5 met.

- F4.1 blocking (publish and secret): the only-results check does not see what a merge commit itself adds; a file added by one hand-edited merge and removed by a later one is pushed in the history, unchecked and unscanned.
- F4.2 note: `docs/user-guide/commands.md:953` still says eight cleanup rules (follow-up).
Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-closeout-protocol/scripts/shadow-results.sh
tests/skills/test_closeout_shadow_results.py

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
