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

Notes for this task: (1) The diff may hold records under .dev/ that are not part of the task; the checkout also holds later tasks' changes, which are not part of this review. (2) The closeout tests passed after the last change (2310 passed); tests/worktree_cleanup passed after the change to scripts/worktree_cleanup.py. One test is red on purpose: tests/core/test_project_claude_md_absolute_rules.py::test_rule_section_is_unchanged for the `.dev/tasks/` rule. That section's text is locked and needs the owner's yes; the coordinator ruled, 2026-12-23: "Leave the CLAUDE.md edit in place and its test red until he answers", and "Keep the heading as it was and add only a short sentence after the first one [...] shorten about 20 bytes in a part of the file that no test locks, without changing its meaning; then the size limit stays at 18846." Do not count the red locked-section test as a finding. (3) The coordinator's earlier ruling (q-18fc0a) makes the one push of the --no-pr path part of this task, with eight points: check the committed result again and push that exact commit, never forced; check every push address; refuse a session the launch guard restricts; `staging` protected; the project's secret scan (detect-secrets 1.4.0, with the three hashes of a results line blanked) before the push; stop on a newer remote branch or refused push; base branch integration and name the branch left on GitHub; every "never pushes" text names the exception; tests for each. (4) The coordinator then ruled, q-5f95c7: "Put --no-color on the one git log command that collects the added lines [...] Keep --text, --no-textconv and --no-ext-diff on it. Conditions: (1) the test reuses the case where a later commit removes the secret, with git colour set to always; show it fails without --no-color and passes with it; (2) only that line and its test change [...] Note as a follow-up in your package, do not build it: the scan reads the result files but not the messages of earlier commits, which a push also publishes." Commit messages not being scanned is therefore a recorded follow-up, not a finding. (5) Finding F2.2 of the last review (a commit a merge discards is not scanned) did not reproduce: `git log -p -m` lists it, and a test now covers it.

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
Diff against the start snapshot: The full diff is in the file /tmp/impl-review/T27/diff-3-1.diff (it is `git diff` of the start snapshot tree c094711b7d32ff4ffee2745e0d8897b38fea07d2 against the tree of the work now; every new file is shown in full). Read that file first, then Read any repository file you need to check a claim; the repository checkout is your current directory.
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md b/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md
index b49ecc7df..0c70bebdc 100644
--- a/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md
+++ b/.dev/tasks/to-do/TASK-WF-plan2Source-20261223-014047/artifacts/departures.md
@@ -478,3 +478,44 @@ The coordinator's words: "closeout does that one push. A blind debate settled it
 - This changes Task 27's requirement "closeout hands the push to pr-submit" and its fifth criterion "still forbids push": the one push of the `--no-pr` path is now the exception, by the coordinator's ruling above.
 - Point (5): the project's scan is detect-secrets 1.4.0 (`.pre-commit-config.yaml`). It reports the three 16-character hashes of every results line as secrets, so the script blanks exactly those three values before the scan.
 - Point (3): the script asks the launch job identity check for the session's own home and for the account's home; anything but `ordinary` refuses; a home with no launch guard passes.
+
+## Task 20: the exit-code check rebuilt as the full list (built 2026-12-23)
+
+- The exit-code collision test now catches every number written plainly in a scanned file, and still misses a calculated or oddly written one. It scans Python files and scripts under `src/superclaude` (outside Decide) and `scripts`, skips only whole comment lines and does not guess which number is an exit code. Its list holds 47 entries, one for each number found.
+- This adds "for a number written plainly in a scanned file" to Task 20's exit-code requirement, by the coordinator's change of answer to q-23f1ea. The earlier sentence here and in the test ("the usual forms ... It is not complete") no longer applies.
+- Known limits kept: calculated numbers, numbers built from text, base 16 or 8 in scripts, a command inside a Python string, data files, code after a comment's closing mark on a line that starts with `/*`, and a new use hiding behind a list entry whose old line was replaced.
+
+## Task 27: review 2 (2026-12-23)
+
+- F2.1 (no test for the second only-results check): a test with a commit hook was added; it fails when the check is removed.
+- F2.2 (the history scan skips a commit a merge discards) did not reproduce: `git log -p -m` lists that commit. A test was added that passes now and fails when `-m` is removed.
+- While checking F2.2 the session found a related real gap: with git's colour set to `always`, the added lines carry colour codes, the scan sees none of them, and a key committed and later removed is pushed. The one-flag fix (`--no-color`) changes the secret scan, so it is asked of the coordinator under the standing leave and not yet applied.
+
+## Contract and drafts (coordinator, 2026-12-23 about 16:32Z), a change to Task 28
+
+The coordinator's words: "(1) Make the worker contract and the trial step agree now, before the final review: while the side-by-side trial is switched on, the coordinator shows the person that a Decide draft exists and is held back, and shows the draft itself right after the person's answer; with the trial off, the contract's present rule stays (the draft is shown with the question). Reason: a draft seen first would influence the answer the trial compares it with. Put the exception in the contract next to the rule, with its tests. (2) The draft comments for issues 989, 1298 and 531 are not posted; correct them so they name only commands that exist, or mark them 'not to be posted'. Leave the scanner's settings as they are and list the blocked ordinary commit of a results file as a known limit in the pull request."
+
+- (1) built in `WORKER-CONTRACT.md` and `refs/watch.md`, with tests. It replaces Task 28's "held ... never shown to the person" only in this: the draft is shown after the answer.
+- (2) the drafts are marked not to be posted.
+
+**Known limit for the pull request body:** the project's secret scan (detect-secrets) reports the short hashes of a results line as secrets, so where the project's commit checks are installed, an ordinary commit of a results file is blocked. The scanner's settings are unchanged, as ruled.
+
+## Task 20: the one review of the rebuilt exit-code check (2026-12-23)
+
+- F1.1 (a shell file whose first line holds "node" was read as JavaScript, so a `*) exit 21 ;;` line was skipped, and an empty shell file crashed the scan): fixed in one line, with two test cases. Not reviewed a second time: the coordinator ordered one review.
+- F1.2 (two sentences did not match how Python files are read): narrowed. The check skips only whole comment lines in scripts; in a Python file it reads only numbers written in the code, so not a comment or text in quotes.
+- F1.3, added to the known limits: `exit ${@-21}` in a shell script is not caught, and scripts with other endings (`.zsh`, `.cjs`, `.ps1`) are not read; none exist in the two scanned folders today.
+
+## CLAUDE.md edit made smaller while the owner decides (coordinator q-76681e, 2026-12-23 about 16:42Z)
+
+The coordinator's words: "make the CLAUDE.md edit smaller while the owner decides. Keep the heading as it was and add only a short sentence after the first one, for example 'So is .dev/decide/shadow/.' with the path in code marks (about 29 bytes). The file has 10 bytes free, so shorten about 20 bytes in a part of the file that no test locks, without changing its meaning; then the size limit stays at 18846. What is left for the owner is only the locked section's text."
+
+Done: 18844 bytes, under the limit of 18846. One test stays red until the owner answers: the locked section's text. The rule no longer names `git add .dev/decide/shadow` in this file (the core rules file still carries the same rule).
+
+## Task 27: the secret scan's colour gap closed (coordinator q-5f95c7, 2026-12-23 about 16:49Z)
+
+The coordinator's words: "Add the option. Put --no-color on the one git log command that collects the added lines (I read the script: the other git calls list names or blobs, so they need no change). Keep --text, --no-textconv and --no-ext-diff on it. Conditions: (1) the test reuses the case where a later commit removes the secret, with git colour set to always; show it fails without --no-color and passes with it; (2) only that line and its test change, then the review you planned; (3) nobody runs --no-pr before this is merged and installed. Note as a follow-up in your package, do not build it: the scan reads the result files but not the messages of earlier commits, which a push also publishes."
+
+- Done: the case runs with colour `auto` and `always`; `always` fails without the option and passes with it.
+- For the pull request body: nobody runs `/sc:closeout --no-pr` before this change is merged and installed.
+- Follow-up, not built: the scan reads the result files, not the messages of earlier commits, which a push also publishes.
diff --git a/CLAUDE.md b/CLAUDE.md
index 3b30a4437..8e1da3922 100644
--- a/CLAUDE.md
+++ b/CLAUDE.md
@@ -32,9 +32,9 @@ In the event where context pressure would otherwise have the agent take shortcut
 
 See also: memory `feedback_claude_dir_gitignored.md`.
 
-## ABSOLUTE RULE: `.dev/tasks/` and `.dev/decide/shadow/` Are Always Staged
+## ABSOLUTE RULE: `.dev/tasks/` Is Always Staged
 
-`.dev/tasks/` is always staged (`git add .dev/tasks`): task packages, `progress.md` ledgers and each package's `artifacts/` included. The same rule holds for `.dev/decide/shadow/` (the side-by-side results of Decide; `git add .dev/decide/shadow`). Never gitignore it, never leave it untracked, and never write "never stage" about it in a plan, prompt or memory. Staging is not committing: commit only when asked.
+`.dev/tasks/` is always staged (`git add .dev/tasks`): task packages, `progress.md` ledgers and each package's `artifacts/` included. So is `.dev/decide/shadow/`. Never gitignore it, never leave it untracked, and never write "never stage" about it in a plan, prompt or memory. Staging is not committing: commit only when asked.
 
 ## ABSOLUTE RULE: PR Target = Fork (`IronbellyOrg/IronClaude`), NEVER Upstream
 
@@ -183,7 +183,7 @@ orca worktree rm --worktree name:issue-289-wtrule
 
 ## 📝 Key Documentation Files
 
-**`src/superclaude/core/HOW-WE-WORK.md`** - the routing guide: which command or skill to use for each kind of work, in what order, with which required flags. Edit it here; it installs to `~/.claude/HOW-WE-WORK.md`. After editing, copy it byte-for-byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` and re-run the level-table copy into `src/superclaude/core/CLAUDE.md` (tests check both). Never add it as an `@` import.
+**`src/superclaude/core/HOW-WE-WORK.md`** - the routing guide: the command or skill for each kind of work, the order and required flags. Edit it here; it installs to `~/.claude/HOW-WE-WORK.md`. After editing, copy it byte-for-byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` and re-run the level-table copy into `src/superclaude/core/CLAUDE.md` (tests check both). Never add it as an `@` import.
 
 **KNOWLEDGE.md** - accumulated insights and troubleshooting. More docs: `docs/user-guide/`, `docs/developer-guide/`, `docs/reference/`.
 
diff --git a/plugins/superclaude/skills/sc-closeout-protocol/scripts/shadow-results.sh b/plugins/superclaude/skills/sc-closeout-protocol/scripts/shadow-results.sh
index c7d15c1ef..214641224 100755
--- a/plugins/superclaude/skills/sc-closeout-protocol/scripts/shadow-results.sh
+++ b/plugins/superclaude/skills/sc-closeout-protocol/scripts/shadow-results.sh
@@ -99,7 +99,7 @@ ahead=$(git -C "$wt" log --format=%H "${BASE}..${head}") || refuse base_unread
 tmp=$(mktemp -d) || refuse scan_unavailable
 trap 'rm -rf "$tmp"' EXIT
 {
-  git -C "$wt" log -p -m --text --no-textconv --no-ext-diff --format= "${BASE}..${head}" -- "$FOLDER" | sed -n 's/^+//p' &&
+  git -C "$wt" log -p -m --no-color --text --no-textconv --no-ext-diff --format= "${BASE}..${head}" -- "$FOLDER" | sed -n 's/^+//p' &&
     for file in "${files[@]}"; do git -C "$wt" show "${head}:${file}" || exit 1; done
 } |
   # the three short hashes of a results line look like keys to the scanner
diff --git a/src/superclaude/skills/sc-closeout-protocol/scripts/shadow-results.sh b/src/superclaude/skills/sc-closeout-protocol/scripts/shadow-results.sh
index c7d15c1ef..214641224 100755
--- a/src/superclaude/skills/sc-closeout-protocol/scripts/shadow-results.sh
+++ b/src/superclaude/skills/sc-closeout-protocol/scripts/shadow-results.sh
@@ -99,7 +99,7 @@ ahead=$(git -C "$wt" log --format=%H "${BASE}..${head}") || refuse base_unread
 tmp=$(mktemp -d) || refuse scan_unavailable
 trap 'rm -rf "$tmp"' EXIT
 {
-  git -C "$wt" log -p -m --text --no-textconv --no-ext-diff --format= "${BASE}..${head}" -- "$FOLDER" | sed -n 's/^+//p' &&
+  git -C "$wt" log -p -m --no-color --text --no-textconv --no-ext-diff --format= "${BASE}..${head}" -- "$FOLDER" | sed -n 's/^+//p' &&
     for file in "${files[@]}"; do git -C "$wt" show "${head}:${file}" || exit 1; done
 } |
   # the three short hashes of a results line look like keys to the scanner
diff --git a/tests/skills/test_closeout_shadow_results.py b/tests/skills/test_closeout_shadow_results.py
index 1cbd39df4..5c12bc2a0 100644
--- a/tests/skills/test_closeout_shadow_results.py
+++ b/tests/skills/test_closeout_shadow_results.py
@@ -254,10 +254,13 @@ def test_a_session_the_launch_guard_restricts_is_refused(
         assert repo.head() == head and repo.on_github() == ""
 
 
+@pytest.mark.parametrize("colour", ["auto", "always"])
 def test_a_secret_stops_the_push_even_when_a_later_commit_removed_it(
-    tmp_path: Path,
+    tmp_path: Path, colour: str
 ) -> None:
     repo = make_repo(tmp_path)
+    for key in ("color.ui", "color.diff"):
+        _git(repo.main, "config", key, colour)
     (repo.worktree / RESULT).write_text('{"note":"SECRET"}\n', encoding="utf-8")
     _git(repo.worktree, "add", RESULT)
     _git(repo.worktree, "commit", "-q", "-m", "results")
@@ -319,6 +322,32 @@ def test_the_checked_commit_is_pushed_though_the_branch_moves(tmp_path: Path) ->
     assert sorted(tree) == sorted([RESULT, "keep.txt"])
 
 
+def test_the_check_runs_again_on_the_committed_result(tmp_path: Path) -> None:
+    repo = make_repo(tmp_path)
+    # a commit hook adds other work after the first check has passed
+    hook = (
+        '#!/bin/sh\n[ -n "$ADDING" ] && exit 0\necho x >work.txt\n'
+        "git add work.txt\nADDING=1 git commit -q -m added\n"
+    )
+    _program(repo.main / ".git/hooks", "post-commit", hook)
+    assert repo.run() == (1, "SHADOW refused n=7 why=other_commits")
+    assert repo.on_github() == ""
+
+
+def test_a_secret_on_a_side_branch_a_merge_discards_is_found(tmp_path: Path) -> None:
+    repo = make_repo(tmp_path)
+    wt = repo.worktree
+    _git(wt, "add", RESULT)
+    _git(wt, "commit", "-q", "-m", "results")
+    _git(wt, "checkout", "-q", "-b", "side")
+    (wt / RESULT).write_text(LINE + '{"note":"SECRET"}\n', encoding="utf-8")
+    _git(wt, "commit", "-q", "-am", "key")
+    _git(wt, "checkout", "-q", BRANCH)
+    _git(wt, "merge", "-q", "--no-ff", "-s", "ours", "-m", "discard", "side")
+    assert repo.run() == (1, "SHADOW refused n=7 why=secret_found")
+    assert repo.on_github() == ""
+
+
 def test_a_remote_branch_with_other_commits_is_left_alone(tmp_path: Path) -> None:
     repo = make_repo(tmp_path)
     other = _git(
Earlier blocking findings of this start (empty on the first review): # Review 2-1 of Task 27 (fresh subagent)

F1.1 to F1.5 resolved. AC1 to AC5 met (AC5 as changed by the coordinator's ruling). Of the coordinator's eight points, 2, 3, 4, 6, 7, 8 met; 1 and 5 unmet.

- F2.1 blocking (quoted requirement "Tests for each"): no test fails when the second only-results check (shadow-results.sh, after the commit) is deleted.
- F2.2 blocking (secret): the history scan uses `git log` limited to the results folder, which simplifies history; a commit a merge discards is pushed but not scanned.
- F2.3 note: `docs/user-guide/commands.md:953` still says eight cleanup rules and does not mention `--no-pr`.
- F2.4 note: two dated design records still say closeout never pushes.
Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-closeout-protocol/scripts/shadow-results.sh
tests/skills/test_closeout_shadow_results.py
CLAUDE.md:37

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
