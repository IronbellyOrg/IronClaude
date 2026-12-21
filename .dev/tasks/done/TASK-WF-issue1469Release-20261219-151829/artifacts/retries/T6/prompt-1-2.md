56ca07d3f645f19432a55d446424e7a619447cdf
Review one task for spec compliance.

Task brief: ## Task 6: Rewrite `SKILL.md` of `sc-release-protocol`

Depends on: Task 5

Edit `src/superclaude/skills/sc-release-protocol/SKILL.md`. Delete: the section "The go" (and the title-file and work-folder text it holds), "REVIEW hand-off", "Declined or unanswered go", the go column text of the Resume table ("the go is asked again after every restart"), the typed `git show`, `gh release`, `gh pr view`, `gh pr merge`, `gh issue comment`, `gh issue view`, `gh api` and `gh issue close` lines of waves 4 to 6, the `partial` result of a declined tag, and every `DECISION NEEDED:` line and "run `/sc:release X.Y.Z` again" sentence. The skill asks nothing and tells no person to type anything.

Write the waves as what the session does, and say what to tell the person, without restating a script verb by verb: wave 0 intake and wave 1 state (`release.sh state`, then `before` in `NO_PR` or `PR_OPEN`; `--check` stops here) stay; wave 2 opens the release pull request through `release.sh open --kind release` as today; wave 3 runs `release.sh merge X.Y.Z`, and when it stops `REVIEW` the session starts `release.sh wait X.Y.Z --pr <n>` in the background (Bash `run_in_background`), tells the person in one line that the release pull request waits for an approval or the release owner's merge, and when the wait ends reruns `release.sh state` and goes on from its word (an approval means `merge` runs again and makes its pinned merge; a hand merge means the state reads `MERGED`); wave 4 runs `release.sh tag X.Y.Z` then `release.sh publish X.Y.Z` at once; wave 5 opens the merge-back with `release.sh open X.Y.Z --kind back` (the same two commands as wave 2, then back to the project folder and `open` again) and runs `release.sh back X.Y.Z`, waiting in the background with `wait --pr <m>` on a `REVIEW` stop and rerunning `back` or `state`, until `state` prints `DONE`; wave 6 runs `release.sh publish X.Y.Z` (a no-op when done) and `release.sh close X.Y.Z` and prints the filled block it prints as the result block. A new short section "Waits" says: a wait ends with one line; `pr_closed` or `wait_unreadable` stops the stage naming the pull request; the session never merges by hand. The Resume table keeps the five words and says which wave each word starts at, with no go column; the `untagged_merge=` rows shrink to one sentence (a tag step that failed after the merge while staging moved on: only the merge-back can still be made, the run ends `partial`, and `next:` says the tag can no longer be made).

Keep and shorten as needed: the stop table with its eight codes (`REVIEW` now means "the pull request waits"), the Return contract (the four statuses; `partial` now means permanent work is done and a step after it failed or cannot be made), the Result keys section (key sources: `release.sh close` fills them at `DONE`; the session fills a block by hand after a stop, with `staging_tip` null when it was not read), the Failed reads table (remove the rows for typed lines that no longer exist and for the go; add one row each for the new `why=` tokens `pr_closed`, `wait_unreadable`, `release_failed`, `notes_unreadable`, `post_failed`, `evidence_not_read_back`, `close_failed`, and for the tokens `release.sh` already printed that the table must cover), and Will Do / Will Not (drop the go and the typed merge-back merge). Update the frontmatter description (no "owner gives one go"). Keep "Roles come from `git config -f .github/branch-roles.conf`" and the two cross-skill script paths (installed copy first, project copy second), and add `branch-landed.sh` of `sc-closeout-protocol` to that list.

Delete from `tests/skills/test_release_protocol.py` the tests that pinned the removed text (they test prose): `test_skill_pins_the_go_sentence_and_the_decision_needed_line`, `test_skill_keeps_the_title_and_notes_files_in_one_private_folder`, `test_skill_reads_the_title_from_a_file_and_never_types_it_into_a_command`, `test_skill_names_the_source_of_the_short_description_and_shows_it_in_the_go`, `test_skill_title_line_reads_the_title_of_a_tag_message`, `test_skill_title_line_reads_the_short_description_from_the_notes_title`, `test_skill_declined_or_unanswered_go_ends_the_run_and_never_waits`, `test_skill_wave_five_runs_after_a_declined_tag_and_wave_four_skips_the_tag`, `test_skill_resume_rows_say_where_the_go_and_the_title_come_from`, `test_skill_review_hand_offs_and_the_result_block_end_with_a_decision_needed_line`, `test_skill_relayed_go_counts_only_when_it_quotes_the_person_and_names_this_scope`, `test_skill_asks_the_go_in_done_before_the_evidence_post_and_the_closes`, `test_skill_reads_the_parent_again_after_the_post_and_before_the_first_close`, `test_review_message_names_pr_and_rerun`, `test_evidence_posted_once`, `test_skill_reads_the_parent_author_before_it_posts_the_evidence`, `test_release_notes_come_from_the_merge_commit`, `test_skill_reads_the_ci_checks_before_the_merge_back_merge`, `test_tag_publication_lines_keep_a_hostile_title_literal`, `test_skill_wave_six_typed_lines_run_in_order_and_a_refused_post_stops_before_any_close`, `test_skill_wave_six_read_back_line_is_what_the_order_test_stands_on`, `test_the_return_contract_and_will_do_name_the_decision_line_as_the_only_thing_after_the_block`, and the helpers only they use (`publication_lines`, `run_publication`, `wave6_lines`, `run_wave6`, `wave_text`, `skill_section("The go")` callers). Twelve of the tests named here and in Task 7 are also named as evidence in the closed review ledger `.dev/issues/1385/findings-ledger.md`, and `test_before_the_ledger_is_closed_out_and_every_fixed_line_names_real_tests` fails when a named test no longer exists. That ledger is a finished record and is not edited, so delete the two ledger tests (`test_before_the_ledger_is_closed_out_and_every_fixed_line_names_real_tests` and `test_before_the_ledger_evidence_of_owner_gated_and_no_change_lines_is_real`) with their helper `ledger_rows` and the `LEDGER` constant, and say so in the pull request body. For every other `test_skill_*` test, read it and delete it if it pins prose of a section this task removed; keep the ones that read the script against the table (the stop table lists the eight codes, the Failed reads table covers every `fail` token of the script) and fix them to the new text. Run the whole file and fix anything left that mentions the go.

Acceptance criteria (ids added by the orchestrator):
- T6.AC1: `src/superclaude/skills/sc-release-protocol/SKILL.md` holds no `gh release`, `gh pr merge`, `gh issue comment` or `gh issue close` line (`grep -nE 'gh (release|pr merge|issue comment|issue close)' ...` prints nothing), no `go release`, no `go merge-back`, no `DECISION NEEDED`, no `The go` heading and no `again` hand-off to a person; it names `release.sh wait`, `publish`, `back` and `close`.
- T6.AC2: The skill is shorter than before (it was 185 lines); its steps say what the session does and it restates no script verb by verb.
- T6.AC3: `uv run pytest tests/skills/test_release_protocol.py -q` passes with the stale prose tests removed and the table-against-script tests intact.
- T6.AC4: No `src/superclaude/` path appears in the skill text (installed paths only), as the project rule requires.
Global constraints: ## Constraints

- Build small (issue 1469, Clay's order): delete first, reuse first, smallest script that does the job, one small test per behaviour and script behaviour only. No test pins skill or command prose, no test per error code, no broken-copy test, no edge-case matrix, no recorded fixture. No new rules file. Do not follow `/sc:iteration-plan` or `/sc:iteration-clickup`.
- Reuse: `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` for every wait (no new wait script), the existing `release.sh` readers (`cmd_state`, `find_merged_pr`, `shape`, `record_gate`, `ancestor_gate`, `prep_check`, `checks`, `do_merge`, `tag_message_parent`), `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh` through the existing `checks`, `record.sh check` through the existing `record`, and `scripts/release_prep.py check` through the existing `prep_check`. Copy none of their logic.
- Nothing beyond the issue. The untagged-merge keys (`untagged_merge=` of `state`, `before`, `open`; `find_untagged`) stay in the script: a tag step that failed after the merge, followed by a moved staging branch, still needs them. Only the prose that names a declined tag goes.
- Plain English in every changed text; no em dashes and no en dashes. Every heading added under `[Unreleased]` in `CHANGELOG.md` starts with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`.
- Skill, command and docs text: no typed `gh release`, `gh pr merge`, `gh issue comment` or `gh issue close` line, and no command a person is told to type. Edit `src/superclaude/` only, never the `.claude/` mirror; run `make sync-dev` and `make verify-sync` at the end (`.claude/` is never staged).
- Touch only your own lines: `src/superclaude/core/HOW-WE-WORK.md` rows for `/sc:release` (the rows that name `go release X.Y.Z at <sha8>`; sub-issue 6 owns the release testing rows) and the go lines of `docs/developer-guide/release-procedure.md` (sub-issue 3 owns its Step 1). Rebase on `integration` before the pull request.
Start sha: 56ca07d3f645f19432a55d446424e7a619447cdf
Diff against the start snapshot: 
diff --git a/src/superclaude/skills/sc-release-protocol/SKILL.md b/src/superclaude/skills/sc-release-protocol/SKILL.md
index 9543e72ec..2851a00ce 100644
--- a/src/superclaude/skills/sc-release-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-release-protocol/SKILL.md
@@ -1,6 +1,6 @@
 ---
 name: sc:release-protocol
-description: "Behavioral protocol for /sc:release X.Y.Z: take a tested release candidate from the staging branch to a merged release pull request, an annotated tag, a GitHub release and a merge-back. scripts/release.sh makes every permanent write (the one pinned merge, the tag) after reads that prove the record, the ancestry, the prep data, the CI checks and the merge shape; the owner gives one go and merges by hand. Resumable: state says where the last run stopped."
+description: "Behavioral protocol for /sc:release X.Y.Z: take a tested release candidate from the staging branch to a merged release pull request, an annotated tag, a GitHub release and a merge-back. scripts/release.sh makes every permanent write (the one pinned merge, the tag, the release page, the evidence comment, the issue closes) after reads that prove the record, the ancestry, the prep data, the CI checks and the merge shape. It asks nothing: where a pull request needs a person it waits in the background. Resumable: state says where the last run stopped."
 allowed-tools: Read, Write, Bash, Skill
 ---
 
@@ -8,130 +8,66 @@ allowed-tools: Read, Write, Bash, Skill
 
 The command has checked `<X.Y.Z>` and the optional `--check`. `<skill base>` is `~/.claude/skills/sc-release-protocol/` (installed) or `.claude/skills/sc-release-protocol/` (project copy); use the installed copy first. `release.sh` prints `CHECK <name> pass|fail|stop code=<CODE> key=value`; a stop ends the run before the next write. Roles come from `git config -f .github/branch-roles.conf --get roles.<role>` (development, staging, release); no branch name is typed here.
 
-Two scripts of other skills are called, installed path first and project path second: `~/.claude/skills/sc-release-testing-protocol/scripts/record.sh` or `.claude/skills/sc-release-testing-protocol/scripts/record.sh` (prints `RECORD ok commit=<sha> version=X.Y.Z parent=<n>`), and `~/.claude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh` or `.claude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh`. Every `gh` call except `gh auth status` names `--repo IronbellyOrg/IronClaude`.
+Three scripts of other skills are called, installed path first and project path second: `~/.claude/skills/sc-release-testing-protocol/scripts/record.sh` or `.claude/skills/sc-release-testing-protocol/scripts/record.sh` (prints `RECORD ok commit=<sha> version=X.Y.Z parent=<n>`), `~/.claude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh` or `.claude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh`, and `~/.claude/skills/sc-closeout-protocol/scripts/branch-landed.sh` or `.claude/skills/sc-closeout-protocol/scripts/branch-landed.sh`. `release.sh` finds them itself. Every `gh` call names `--repo IronbellyOrg/IronClaude`. The skill asks the person nothing and tells no person to type a command.
 
 ## Resume: where each state word goes
 
-A rerun always starts at wave 1; the word of `state` says what is left. The go is asked again after every restart.
+A rerun always starts at wave 1; the word of `state` says what is left. Every `release.sh` step is safe to rerun.
 
-| Word | Run | Skip |
-|---|---|---|
-| `NO_PR` | waves 2 to 6; but when the state line carries `untagged_merge=<sha8> pr=<n>` (a declined tag: the release merge is on the release branch, no tag of the name exists, staging has moved since, and its merge-back is still outstanding, meaning the release tip is not yet in the development branch; once the merge-back is done the key is gone and a same-version fix-forward is a normal run), only waves 5 and 6: `release.sh before` prints `CHECK before skip ... untagged_merge=<sha8>` and the tag can no longer be made; `release.sh open X.Y.Z --kind back` prints `CHECK open_merged_by_version` for that merge | none |
-| `PR_OPEN` | wave 2 (read the review; `REVIEW` stops here), then 3 to 6; but when the state line carries `untagged_merge=<sha8> untagged_pr=<n>` (an untagged release merge of this version whose merge-back is still outstanding, with a new release pull request already open), run wave 5 first and skip `before`: it prints `CHECK before skip state=PR_OPEN untagged_merge=<sha8>` (the record check would stop `head_moved`), `open --kind back` prints `CHECK open_merged_by_version`, then go on with wave 2 | none |
-| `MERGED` | wave 4 with the resumed go (the run asks the go again; a decline of the tag ends `partial`, see Declined or unanswered go), then 5 and 6 | waves 2 and 3: the pull request is merged, never stop `REVIEW` for it |
-| `TAGGED` | wave 4 publish from the tag message (the tag step prints `already_final ... parent=<n>`, with `CHECK tagged_resume` when staging moved); the resumed go and the release title are built from the tag message, never from `record.sh check` and never from the notes, so there is no `PREP` stop on this path; then 5 and 6 | waves 2 and 3 |
-| `DONE` | wave 6, after the `gh release view` line of wave 4 (if the release is missing, wave 4's `gh release create` line comes first); the run asks the go again first, built from the tag message, and closes nothing without it | waves 2, 3 and 5, and the tag step (`open --kind back` fails with `why=wrong_state` in `DONE`) |
+| Word | Run |
+|---|---|
+| `NO_PR` | waves 2 to 6. When the state line carries `untagged_merge=<sha8> pr=<n>` (the release merge is on the release branch, no tag exists, staging has moved on and the merge-back is outstanding: the tag can no longer be made), only wave 5; `before` prints a skip |
+| `PR_OPEN` | waves 3 to 6. When the state line carries `untagged_merge=<sha8> untagged_pr=<n>`, wave 5 first, then wave 3 |
+| `MERGED` | waves 4 to 6 (the pull request is merged: never wait on it) |
+| `TAGGED` | wave 4 (`publish`; `tag` prints `already_final`), then waves 5 and 6 |
+| `DONE` | wave 4 (`publish` makes a missing release page), then wave 6 |
 
 ## Waves
 
 0. **Intake.** `gh auth status`; read the three roles (a missing file or role: stop and say what to add). The script checks `origin` is the fork (stop `ORIGIN`).
-1. **State.** `<skill base>/scripts/release.sh state X.Y.Z` prints `word=NO_PR|PR_OPEN|MERGED|TAGGED|DONE`. Only in `NO_PR` or `PR_OPEN` run `release.sh before X.Y.Z` (reads only; with `untagged_merge=` on the state line, in `NO_PR` or `PR_OPEN`, it prints a skip and the run does wave 5 first). With `--check` stop here, print the result block with `status: checked`, write nothing.
-2. **Open the pull request, ask for the go.** From `NO_PR` run `release.sh open X.Y.Z --kind release`: it prepares a checkout and prints `cd <folder>` and the `/sc:pr-submit --monitor 3 --frozen-head ...` line; run both, then change back to the project folder (a later `open` removes that checkout and stops while you are inside it) and run `open` again. A pull request with no pr-submit result gets `/sc:pr-submit --monitor 3 --frozen-head --pr <n>` first, run from your clone switched to the staging branch and equal to the pull request head (in any other checkout pr-submit stops with `pr_head_mismatch`). In `PR_OPEN` read the review: `gh pr view <n> --repo IronbellyOrg/IronClaude --json url,headRefOid,reviewDecision,latestReviews,statusCheckRollup`. Not approved (the normal case): stop `REVIEW` with the hand-off below.
-3. **Merge.** After the go, `release.sh merge X.Y.Z --go <sha8>` (an approved pull request only). After a hand merge this wave is done.
-4. **Tag and publish.** After the go (a resumed run asks again), `release.sh tag X.Y.Z --go <sha8> --title "$(cat <title-file>)"`, then the notes from the merge commit, not the working tree:
-   ```
-   git show <merge-sha>:docs/releases/vX.Y.Z.md > <notes-file>
-   gh release view vX.Y.Z --repo IronbellyOrg/IronClaude
-   gh release create vX.Y.Z --repo IronbellyOrg/IronClaude --verify-tag --title "vX.Y.Z - $(cat <title-file>)" --notes-file <notes-file>
-   ```
-   `<notes-file>` and `<title-file>` live in the private `<work-dir>` that "The go" makes; an existing release (the `view` succeeds) ends the step. A declined tag skips the tag and the publish: go to wave 5 and see Declined or unanswered go.
-5. **Merge-back** (in `TAGGED`; in `MERGED` after a declined tag; after a declined tag whose merge-back is still outstanding when staging has moved: `state` prints `untagged_merge=` on its `NO_PR` or `PR_OPEN` line; in `DONE` go to wave 6). `release.sh open X.Y.Z --kind back` (same two commands as wave 2, head the release branch, base the development branch; after the pr-submit run change back to the project folder and run `release.sh open X.Y.Z --kind back` again before the merge, also when the merge-back pull request is already open: that run removes the checkout, which `open` can no longer do once the state is `DONE`), then:
-   ```
-   gh pr view <m> --repo IronbellyOrg/IronClaude --json url,headRefOid,reviewDecision,latestReviews,statusCheckRollup
-   bash <poll-ci-checks.sh> --pr <m> --repo IronbellyOrg/IronClaude
-   gh pr merge <m> --repo IronbellyOrg/IronClaude --merge --match-head-commit <head-sha>
-   ```
-   Read the CI checks before the merge (`<poll-ci-checks.sh>` is the installed copy first, the project copy second, the two paths of the cross-skill scripts above): stop `CHECKS` unless it prints state `clean`, at least one check, and a `head_sha` equal to the head of the merge-back pull request.
-   Merge only an approved pull request; otherwise stop `REVIEW` for it. Then `release.sh state X.Y.Z` must print `DONE`. In `MERGED` after a declined tag there is no tag, so `state` still prints `MERGED` after the merge-back: read the merge-back result from `gh pr view <m> --repo IronbellyOrg/IronClaude --json state`, and `open --kind back` skips with `merge_back_done` (`CHECK open skip why=merge_back_done`) when it is already done. No consent covers the merge-back merge after a declined tag (see Declined or unanswered go). Then skip wave 6's closes: with no tag the parent issue stays open.
-6. **Report.** Skipped after a declined tag (the parent issue stays open). Read the parent issue (`gh issue view <parent> --repo IronbellyOrg/IronClaude --json author,state,comments`); if it is closed, post nothing. When the run started in `DONE` (the word wave 1 read) ask the go first (see The go): the closes are on its list even when no merge or tag is left, so without it post no evidence and close nothing, and end `stopped` with `next:` saying the go is awaited for the closes; a run that got the go in wave 4 already has it, and the `DONE` that wave 5 ends on does not ask again; when the parent issue is closed and no row issue is open there is nothing left to ask and the run is `complete`. The parent number is `parent=<n>` of `record.sh check`, or `(parent issue #<n>)` at the end of the tag message (`git cat-file -p vX.Y.Z`). The evidence is the filled result block written to `<evidence-file>`, which is `.dev/issues/<parent>/release-evidence-vX.Y.Z.md` (stub first: copy the template, fill every placeholder, write the file, then print and post it). Its status is the one the run will have if the closes below succeed, said in a line `status as posted: complete` before the marker; a run that ends `partial` or `stopped` posts no evidence comment, so a later run that does complete finds no marker and posts. Post it as one comment ending with `<!-- sc:release evidence vX.Y.Z -->` only when no comment by the parent issue's author holds that marker, then:
-   ```
-   gh issue comment <parent> --repo IronbellyOrg/IronClaude --body-file <evidence-file>
-   gh issue view <parent> --repo IronbellyOrg/IronClaude --json comments
-   gh api repos/IronbellyOrg/IronClaude/issues/<parent>/sub_issues --paginate
-   gh issue close <n> --repo IronbellyOrg/IronClaude --reason "not planned" --comment "left open when vX.Y.Z was released (tag vX.Y.Z)"
-   gh issue close <parent> --repo IronbellyOrg/IronClaude --comment "Released as vX.Y.Z: <tag link>"
-   ```
-   After the post, read the parent issue again (the second `gh issue view` line) and confirm the evidence marker is there before any close; if it is not, stop, say so and close nothing. Close the open row issues first, the parent last. Print the filled `<skill base>/templates/result.md` as the result block, also after a stop; its `next` is `none` only when the status is `complete` (see Return contract). When the run needs the owner (the go prompt or a REVIEW hand-off), the result block comes first and one `DECISION NEEDED:` line follows it as the last line of the chat message; the go prompt keeps its own last line. This skill does not run post-release.
-
-## The go
-
-One go, asked in chat once the pull request is approved or merged by hand, built from `record.sh check` (a resumed run: `--head <M^2>`, the merge commit in place of the review state):
-
-```
-Release X.Y.Z at <sha8>. Record commit <sha8>, parent issue <parent issue URL>.
-Review: <state>, approved by <who>. Checks: <state>. pr-submit: <status, verified findings, run log path> or "pr-submit result not in this session".
-Open pull requests into the staging branch: <n>.
-Tag and release title: vX.Y.Z - <short description>
-The go covers: merge the release pull request at <sha8> (already done after a hand merge), tag vX.Y.Z on its merge commit, push the tag, create the GitHub release, close the parent issue and its open row issues, open the merge-back pull request and merge it when approved (otherwise you merge it).
-Reply exactly: go release X.Y.Z at <sha8>
-DECISION NEEDED: go release X.Y.Z at <sha8>?
-```
-
-`<short description>` is the text after `Release vX.Y.Z - ` in the `title:` line of `docs/releases/vX.Y.Z.md` at the record commit, read by one typed line before the go is asked and written to `<title-file>`. First make one private folder, `<work-dir>`, with `mktemp -d "${TMPDIR:-/tmp}/sc-release-vX.Y.Z.XXXXXX"` (mode 0700, random name, so no other local user can plant or swap a file in it; leave it in place and make a new one on every run): `<title-file>` is `<work-dir>/title.txt` and `<notes-file>` is `<work-dir>/notes.md`. The shell state does not survive between steps, so name the folder's path in each typed line.
-
-```
-git show <record-commit>:docs/releases/vX.Y.Z.md | sed -n 's/^title: "Release vX.Y.Z - \(.*\)"$/\1/p' > <title-file>
-```
-
-The title is free text from the notes or from a tag message, so it is never typed into a command line: show it in the go by reading `<title-file>`, and wave 4 uses it only as `"$(cat <title-file>)"`, whose output the shell does not expand again. When the notes have no such line `<title-file>` is empty: stop `PREP` and say to run `/sc:release-prep X.Y.Z`; this stop applies only in `NO_PR`, `PR_OPEN` and `MERGED`, not on `TAGGED` or `DONE`, where the title is read from the tag message into the same file:
-
-```
-git fetch --no-tags origin refs/tags/vX.Y.Z && git cat-file tag FETCH_HEAD | sed -n 's/^Release vX.Y.Z - \(.*\) (parent issue #[0-9]*)$/\1/p' > <title-file>
-```
-
-Only that reply counts. A reply relayed by the orchestrator counts only when it quotes the person's own go text word for word and names this scope (the version and the sha8); a bare "yes", a coordinator summary or an agent's own message does not. A new staging tip voids the go (`--go` no longer matches). On `TAGGED` or `DONE` the go and the release title are built from the tag message (the parent number is the `(parent issue #<n>)` at its end, `release.sh tag` prints it as `parent=<n>`), never from `record.sh check`: staging may have moved since the tag, and `record.sh` refuses a moved head. In `DONE` the "The go covers" line names only the GitHub release when it is missing, the evidence post on the parent issue and the closes of its open row issues and of the parent.
-
-## REVIEW hand-off
-
-Release pull request: "Release pull request #<n> <url> (head <sha8>, checks <state>, parent issue <parent issue URL>) needs an approval or your bypass: merge it yourself in GitHub with the Merge commit button, then run `/sc:release X.Y.Z` again."
-DECISION NEEDED: merge release pull request #<n> yourself, then run `/sc:release X.Y.Z` again?
-Merge-back pull request: "Merge-back pull request #<m> <url> (head <sha8>, checks <state>, parent issue <parent issue URL>) needs an approval or your bypass: merge it yourself in GitHub with the Merge commit button, then run `/sc:release X.Y.Z` again."
-DECISION NEEDED: merge the merge-back pull request #<m> yourself, then run `/sc:release X.Y.Z` again?
-
-The result block is printed first and the one `DECISION NEEDED:` line follows it as the last line of the chat message.
-
-## Declined or unanswered go
-
-The go is the only consent for the permanent acts it lists, and the run never waits inside the run for a reply: with no answer it ends, and the next run asks again.
-
-- No answer, or a decline, before any write (waves 2 and 3 not yet done): the run ends `stopped` with `stop:` null; `next:` says the go is awaited and that nothing was written.
-- No answer after the merge and before the tag (state `MERGED`): the run ends `stopped` with no further write; `next:` says the go is awaited.
-- No answer, or a decline, in a run that started in `DONE`: the run ends `stopped`, nothing is posted and no issue is closed; `next:` says the go is awaited for the closes.
-- The owner declines the tag after a valid merge: skip the tag and the publish, run wave 5 and print `partial` (see Return contract).
-- After a declined tag no consent covers the merge-back merge: wave 5 prints the `open X.Y.Z --kind back` hand-off and the owner merges it by hand, or the owner gives a separate scoped line `go merge-back X.Y.Z at <sha8>`, which alone allows the one typed merge-back merge.
+1. **State.** `<skill base>/scripts/release.sh state X.Y.Z` prints `word=NO_PR|PR_OPEN|MERGED|TAGGED|DONE`. Only in `NO_PR` or `PR_OPEN` run `release.sh before X.Y.Z` (reads only). With `--check` stop here, print the result block with `status: checked`, write nothing.
+2. **Open the release pull request** (`NO_PR`). Run `release.sh open X.Y.Z --kind release`: it prepares a checkout and prints `cd <folder>` and the `/sc:pr-submit --monitor 3 --frozen-head ...` line; run both, then change back to the project folder (a later `open` removes that checkout and stops while you are inside it) and run `open` again. A pull request with no pr-submit result yet gets `/sc:pr-submit --monitor 3 --frozen-head --pr <n>` first, run from your clone switched to the staging branch and equal to the pull request head (in any other checkout pr-submit stops with `pr_head_mismatch`).
+3. **Merge** (`PR_OPEN`). Run `release.sh merge X.Y.Z`. When it stops `REVIEW`, say in one line that the release pull request waits for an approval or the release owner's merge, and wait (see Waits). When the wait ends, rerun `release.sh state` and go on from its word: an approval means `merge` runs again, a hand merge means the word is `MERGED`.
+4. **Tag and publish** (`MERGED`, `TAGGED`, `DONE`). Run `release.sh tag X.Y.Z` (it reads the title from the release notes), then `release.sh publish X.Y.Z` at once. Both are no-ops when done.
+5. **Merge-back** (`TAGGED`; also `NO_PR` or `PR_OPEN` with `untagged_merge=`). Run `release.sh open X.Y.Z --kind back` (the same two commands as wave 2; after the pr-submit run change back to the project folder and run `open` again, also when the merge-back pull request is already open: that run removes the checkout), then `release.sh back X.Y.Z`. When it stops `REVIEW`, say in one line that the merge-back waits for an approval or the release owner's merge, and wait with `release.sh wait X.Y.Z --pr <m>` (`<m>` is the `pr=` of the `open` line). When the wait ends rerun `back`. At the end `release.sh state X.Y.Z` must print `DONE`; with no tag (`untagged_merge=`) the run ends `partial` here.
+6. **Close** (`DONE`). Run `release.sh close X.Y.Z` and print the filled result block it prints as the result block.
+
+## Waits
+
+A wait is `release.sh wait X.Y.Z --pr <n>` started in the background (Bash `run_in_background`); the session carries on when it ends. It reads the pull request with `branch-landed.sh` and ends with one `CHECK wait` line: merged, or open and approved (it merges nothing itself). The session never merges by hand either: the rerun of `merge` or `back` makes the pinned merge. A closed or missing pull request, or a branch-landed reason that cannot change, stops the stage; say which pull request. Closing the session leaves nothing half written: the next run starts at `state`.
 
 ## Stop codes
 
 | Code | Stops when | Say |
 |---|---|---|
 | `ORIGIN` | `origin` is not the fork, a remote names the upstream, or a role is missing | the remote or the file to add |
-| `RECORD` | `record.sh` refuses, is missing, the version differs or `--go` is not a prefix of its commit | `why=` token; `none` means no open candidate for this login |
+| `RECORD` | `record.sh` refuses, is missing or the version differs | `why=` token; `none` means no open candidate for this login |
 | `NOT_ANCESTOR` | the release tip is not an ancestor of the record commit | the release branch holds a commit staging lacks: merge it back into the development branch, promote again and test again, or take it to the owner |
-| `PREP` | the tag exists, no release tag is listed, `[Unreleased]` holds entries, the retire list lacks the newest tag, or the notes file is missing or holds a template token | run `/sc:release-prep X.Y.Z`; the tag list and retire data live in the installed-data module `install_retired_data` |
-| `REVIEW` | `reviewDecision` is not `APPROVED` | the hand-off above |
-| `CHECKS` | CI script missing, failed, pending, empty or for another head | `why=` token; rerun when green |
+| `PREP` | the tag exists, no release tag is listed, `[Unreleased]` holds entries, the retire list lacks the newest tag, or the notes file is missing, holds a template token or has no title line (`notes_title`) | the release data is not ready: the prep stage (`/sc:release-prep`) must finish first; the tag list and retire data live in the installed-data module `install_retired_data` |
+| `REVIEW` | `reviewDecision` is not `APPROVED` | the pull request waits: start the wait of wave 3 or 5 |
+| `CHECKS` | CI script missing, failed, pending, empty or for another head | `why=` token; the session reruns when green |
 | `PR_SELECT` | not exactly one open, non-draft pull request whose head is the record commit, or no matching merged one | name the pull requests found |
 | `MERGE_SHAPE` | the merge is not a two-parent merge of the tested head, or a tag peels elsewhere or is not annotated | repair by a revert pull request; never tag |
 
 ## Return contract
 
-The result block is printed after everything else the run prints, also after a stop or a failed read; the one exception is the `DECISION NEEDED:` line of an owner hand-off, which follows it as the last line of the chat message. Its `status` is one of four words; the key set of `templates/result.md` is fixed, and no key holds a reason: the reason goes in `next`.
+The result block is printed after everything else the run prints, also after a stop or a failed read. Its `status` is one of four words; the key set of `templates/result.md` is fixed, and no key holds a reason: the reason goes in `next`.
 
 - `complete`: the state is `DONE`, the evidence is posted or the parent issue was already closed, the parent issue is closed, `stop:` is `null` and `next: none`.
-- `partial`: the run ended with permanent work done and a recovery left, never by a stop code: the owner declined the tag after a valid merge, or a step after the tag failed or is left for the owner. `stop:` is `null` and `next:` says what is left. With no tag the parent issue stays open, `candidate_open` of release-testing refuses the next candidate until the owner drops it or a later run tags it, and a later tag is possible only while staging has not moved (once it moves `state` prints `NO_PR`; the merge-back still runs while it is outstanding, because `open --kind back` finds the untagged release merge by its version).
-- `stopped`: a stop code ended the run before the next write, so `stop:` holds the code and `next:` holds the `why=` token and what to do; or a failed read or an unanswered go ended it, so `stop:` is `null` and the reason in `next:`.
+- `partial`: the run ended with permanent work done and a step after it failed or cannot be made, never by a stop code: for example the tag can no longer be made because staging moved after a merge whose tag step failed, or a step after the tag failed. `stop:` is `null` and `next:` says what is left.
+- `stopped`: a stop code ended the run before the next write, so `stop:` holds the code and `next:` holds the `why=` token and what happens next; or a failed read ended it, so `stop:` is `null` and the reason is in `next:`.
 - `checked`: `--check` ended the run after wave 1; `stop:` is `null` and nothing was written.
 
 `next` is `none` only when the status is `complete`; for every other status it says what is left or why the run ended.
 
 ## Result keys
 
-Every key of the block has one source, and a key whose read did not run in this run is null, never guessed. Copy the template, fill every placeholder, write the block to the evidence file first (stub first), then print and post it. Shas are the first 8 characters, except `merge_commit.sha`.
+`release.sh close` fills the block from reads at `DONE`. After a stop the session fills it by hand from the sources below. Every key of the block has one source, and a key whose read did not run in this run is null, never guessed. Shas are the first 8 characters, except `merge_commit.sha`.
 
 - `status`, `stop` and `next`: the Return contract above.
 - `version`: the `<X.Y.Z>` argument.
 - `record` (`record.parent` and `record.commit`): `parent=<n>` and `commit=<sha>` of `record.sh check` (on `TAGGED`, `parent=` of the `tag` line).
-- `staging_tip`: `git ls-remote origin refs/heads/<staging>`, read before the merge.
+- `staging_tip`: `git ls-remote origin refs/heads/<staging>`, read before the merge; null in a block `close` fills, because it cannot be read after the merge.
 - `release_pr` (`release_pr.number` and `release_pr.head`): `pr=` and `head=` of the `state` line.
 - `last_good_pin` and `merge_commit.first_parent`: `git rev-parse <merge>^1`, the release branch tip before the merge.
 - `merge_commit`: the merge commit of the release pull request, with the keys below.
@@ -139,47 +75,42 @@ Every key of the block has one source, and a key whose read did not run in this
 - `merge_commit.second_parent`: `git rev-parse <merge>^2`.
 - `shape`: the last `CHECK shape` line of `release.sh`.
 - `tag` (`tag.name`, `tag.kind` and `tag.peel`): the `CHECK tag pass` line of `release.sh` (`name=`, `kind=`, `peel=`).
-- `release_url`: the URL that the release page read or create prints.
+- `release_url`: the `url=` of the `CHECK publish` line.
 - `merge_back` (`merge_back.pr` and `merge_back.state`): the merge-back pull request of wave 5 and its state (`open`, `merged`, or `not_opened`).
 - `coder`: the fixed sentence of the template.
 
 ## Failed reads
 
-A `fail` line of `release.sh` (`CHECK <name> fail why=<token>`) or a failed typed `gh` or `git` line is not a stop code and adds none. Print the result block with `stop:` null and the reason in `next:`. The status is `stopped`, or `partial` when the tag is already pushed (the word read was `TAGGED` or `DONE`, or this run pushed it): the merge and the tag are permanent and a rerun finishes the rest. A refused merge or push is never retried. Two rows end in an existing stop code instead (the CI poll before the merge-back stops `CHECKS`, the missing notes title stops `PREP`): they end `stopped` with that code in `stop:`.
+A `fail` line of `release.sh` (`CHECK <name> fail why=<token>`) is not a stop code and adds none. Print the result block with `stop:` null and the reason in `next:`. The status is `stopped`, or `partial` when the tag is already pushed (the word read was `TAGGED` or `DONE`, or this run pushed it): the merge and the tag are permanent and the next run finishes the rest. A refused merge or push is never retried.
 
 | Read or write | Tell the owner |
 |---|---|
-| `jq_missing` | `jq` is not installed; install it and run `/sc:release X.Y.Z` again |
-| `fetch_failed`, `ls_remote_failed`, `gh_failed`, `gh_unreadable` | a read of git or GitHub failed or printed nothing readable; name the token, check the network and `gh auth status`, run again |
+| `jq_missing` | `jq` is not installed; it must be installed before the next run |
+| `fetch_failed`, `ls_remote_failed`, `gh_failed`, `gh_unreadable` | a read of git or GitHub failed or printed nothing readable; name the token, the network and `gh auth status` are the first things to check; the session reruns |
 | `staging_missing`, `release_missing` | the staging or release branch is missing on origin; say which and stop |
 | `branch_checked_out_elsewhere`, `checkout_failed`, `inside_checkout`, `local_branch_ahead`, `frozen_head_missing` | the temporary checkout of `open` could not be made or removed; give the token and its `msg=` or `folder=`, nothing was written to the project; `branch_checked_out_elsewhere` carries `folder=` naming the checkout that holds the branch: `open` removes its own clean older leftover itself, so this stop means another checkout holds it, and the owner moves it off the branch (switch the project folder to another branch, or remove a checkout someone else made); an own leftover with uncommitted changes stops `checkout_failed` with `folder=`, and the owner clears it by hand |
-| `merge_commit_unreadable`, `tag_commit_unreadable` | a commit that the merge or the tag names cannot be read; run `release.sh state X.Y.Z` and report its word |
-| `merge_refused` | the pinned merge was refused; never retried: the owner merges it by hand in GitHub with the Merge commit button, then runs the command again |
+| `merge_commit_unreadable`, `tag_commit_unreadable` | a commit that the merge or the tag names cannot be read; the session reruns `state` and reports its word |
+| `merge_refused` | the pinned merge was refused; never retried: the pull request waits for the owner's merge by hand in GitHub with the Merge commit button, and the wait or `state` carries on after it |
 | `tag_create_failed`, `tag_compare_failed` | the local tag was not made, or its commit could not be read; no push happened; report it, the script never deletes or moves a tag (a tag that names another commit is the `MERGE_SHAPE` stop) |
 | `push_failed` | the tag push was refused; never retried; no tag is on the remote; report it and the owner pushes by hand after looking |
 | `tag_not_annotated` | the pushed tag is not annotated; report it; the tag stays, repair is led by a person |
-| `tag_appeared` | a tag appeared while this run read; run `/sc:release X.Y.Z` again, `state` then reads `TAGGED` |
-| `tag_message_unreadable` | the tag message cannot be read or holds no parent issue number; give the tag name and stop |
-| `wrong_state` | `open` was run in a state it does not serve; run `state` and follow its word |
-| `gh auth status` (wave 0) | not logged in; say `gh auth login`; nothing was written; status `stopped` |
-| the merge-back pull request read (wave 5) | the read failed; report it; `partial`, rerun `/sc:release X.Y.Z` |
-| the merge-back merge (wave 5) | refused; never retried; the owner merges it by hand in GitHub, then runs the command again; `partial` |
-| `gh release view` and `gh release create` (wave 4) | the release page was not read or made; the tag is pushed; report it; `partial`, rerun `/sc:release X.Y.Z` (state `TAGGED`) |
-| `gh issue view` and `gh issue comment` (wave 6) | the parent issue was not read or the evidence was not posted; close nothing; report it; `partial`, rerun |
-| `gh issue close` (wave 6) | an issue was not closed; report which; `partial`, rerun |
-| the `sub_issues` read (wave 6) | the open row issues cannot be listed; close nothing; report it; `partial`, rerun |
-| the CI poll before the merge-back (wave 5) | the poll is missing, failed or not clean; stop `CHECKS` and say the token |
-| the evidence read-back (wave 6) | the evidence marker is not on the parent issue after the post; close nothing; report it; `partial` |
-| the missing notes title (wave 4) | the notes file holds no `title:` line; stop `PREP` and say to run `/sc:release-prep X.Y.Z` (not on `TAGGED`) |
+| `tag_appeared` | a tag appeared while this run read; the session reruns, `state` then reads `TAGGED` |
+| `tag_message_unreadable` | the tag message cannot be read or holds no parent issue number or title; give the tag name and stop |
+| `wrong_state` | a subcommand was run in a state it does not serve; the session runs `state` and follows its word |
+| `pr_closed`, `wait_unreadable` | the wait ended without a merge: the pull request is closed or missing, or `branch-landed.sh` cannot answer (the `reason=` says why); name the pull request and stop |
+| `release_failed`, `notes_unreadable` | the release page was not made, or the release notes of the tag's commit could not be read; the tag is pushed; report it; `partial`, the session reruns |
+| `post_failed`, `evidence_not_read_back` | the evidence comment was not posted, or its marker is not on the parent issue after the post; nothing was closed; report it; `partial`, the session reruns |
+| `close_failed` | an issue was not closed (`issue=` says which); report it; `partial`, the session reruns |
+| `gh auth status` (wave 0) | not logged in to GitHub; tell the person to log in; nothing was written; status `stopped` |
 
 ## Will Do
 
 - Read the state from git and GitHub and resume from its word, never from a file.
-- Print one go prompt and accept only its exact reply, or a relayed reply that quotes it.
-- Make every permanent write through `release.sh` or the one typed merge-back merge, after reads that prove it.
-- Publish the release from the merge commit, open and settle the merge-back, post the evidence on the parent issue and close it.
-- Print the filled result block after everything else the run prints, with the status `complete`, `partial`, `stopped` or `checked`, and the reason in `next` whenever the status is not `complete`; only the one `DECISION NEEDED:` line of an owner hand-off follows it.
+- Make every permanent write through `release.sh`, after reads that prove it, and never ask the person to confirm.
+- Wait in the background where a pull request needs an approval or the owner's merge.
+- Publish the release from the merge commit, settle the merge-back, post the evidence on the parent issue and close it.
+- Print the filled result block after everything else the run prints, with the status `complete`, `partial`, `stopped` or `checked`, and the reason in `next` whenever the status is not `complete`.
 
 ## Will Not
 
-Approve a pull request; use an administrator merge; open the question pop-up; run `/sc:post-release`; run as a worker or with an unattended switch; merge, tag or push by any command but `release.sh`'s and the one typed merge-back line; retry a refused merge; delete or move a tag; touch the Coder bump pull request.
+Approve a pull request; use an administrator merge; open the question pop-up; run `/sc:post-release`; run as a worker or with an unattended switch; merge, tag or push by any command but `release.sh`'s; retry a refused merge; delete or move a tag; touch the Coder bump pull request.
diff --git a/src/superclaude/skills/sc-release-protocol/scripts/release.sh b/src/superclaude/skills/sc-release-protocol/scripts/release.sh
index fb0a25fe4..2400583f9 100755
--- a/src/superclaude/skills/sc-release-protocol/scripts/release.sh
+++ b/src/superclaude/skills/sc-release-protocol/scripts/release.sh
@@ -324,7 +324,7 @@ cmd_state() {
         shape "$MP_COMMIT" "$(git rev-parse --verify -q "$MP_COMMIT^2" || printf '%s' "$MP_COMMIT")"
         return 0
     fi
-    # A declined tag leaves the release merge on the release branch with no tag. When staging has
+    # A tag step that failed after the merge leaves the release merge on the release branch with no tag. When staging has
     # moved on, MERGED (tied to the staging tip) no longer fits, but the merge-back still does: the
     # state line names that merge, so the skill goes to wave 5 and `before` is skipped.
     if find_untagged state; then
@@ -480,7 +480,7 @@ cmd_before() {
             ;;
     esac
     if [ -n "$ST_UNTAGGED" ]; then
-        # NO_PR or PR_OPEN after a declined tag: the release merge is already on the release branch,
+        # NO_PR or PR_OPEN after a tag step that failed after the merge: the release merge is already on the release branch,
         # and the record check would stop head_moved against the new staging tip. The merge-back
         # comes first (a new candidate cannot pass the ancestor check before it).
         printf 'CHECK before skip state=%s untagged_merge=%s\n' "$ST_WORD" "${ST_UNTAGGED:0:8}"
@@ -559,7 +559,7 @@ cmd_open() {
         back)
             head=$REL
             base=$DEV
-            # MERGED too: when the merge is right and the owner wants no tag, the merge-back is still
+            # MERGED too: when the merge is right but the tag step failed, the merge-back is still
             # done (design line 203), or the next release stops at NOT_ANCESTOR.
             wanted="MERGED TAGGED"
             title="Merge release v$VERSION back into $DEV"
@@ -571,7 +571,7 @@ cmd_open() {
     git worktree prune >/dev/null 2>&1 || fail open why=checkout_failed step=prune
     cmd_state
     if [ "$KIND" = back ] && { [ "$ST_WORD" = NO_PR ] || [ "$ST_WORD" = PR_OPEN ]; } && [ -n "$ST_UNTAGGED" ]; then
-        # After a declined tag the owner may find staging moved on, and `state` then prints NO_PR
+        # After a failed tag step staging may have moved on, and `state` then prints NO_PR
         # because MERGED is tied to the live staging tip. The merge-back needs only the release
         # merge that origin/<release> already holds, found by its version with no tag of this name
         # while its merge-back is outstanding (the same shape check applies). Only `open --kind
diff --git a/tests/skills/test_release_protocol.py b/tests/skills/test_release_protocol.py
index 23cb09ea0..5dc97053a 100644
--- a/tests/skills/test_release_protocol.py
+++ b/tests/skills/test_release_protocol.py
@@ -1914,23 +1914,6 @@ def test_open_back_with_an_open_release_pull_request_and_the_merge_back_done(
     assert "open_merged_by_version" not in res.stdout
 
 
-def test_skill_keeps_the_title_and_notes_files_in_one_private_folder() -> None:
-    # PR 1406 review round 4 (Codex security P2): no predictable name under /tmp.
-    text = skill_text()
-    go = skill_section("The go")
-    assert 'mktemp -d "${TMPDIR:-/tmp}/sc-release-vX.Y.Z.XXXXXX"' in go
-    assert "`<title-file>` is `<work-dir>/title.txt`" in go
-    assert "`<notes-file>` is `<work-dir>/notes.md`" in go
-    assert "release-title-vX.Y.Z.txt" not in text
-    assert "lives under `${TMPDIR:-/tmp}`" not in text
-
-
-def test_skill_names_the_by_version_merge_back_route_for_a_moved_staging() -> None:
-    text = skill_text()
-    assert "open_merged_by_version" in text
-    assert "merge-back is still outstanding" in text
-
-
 def test_open_back_with_no_merged_release_pull_request_stays_wrong_state(
     scratch: Scratch,
 ) -> None:
@@ -2780,18 +2763,6 @@ def move_staging(scratch: Scratch) -> str:
     )
 
 
-def publication_lines() -> list[str]:
-    """The three typed publication lines of wave 4 of SKILL.md (notes, view, create)."""
-    text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
-    lines = re.findall(
-        r"^\s+(git show <merge-sha>:\S+ > \S+|gh release view \S+ .*|gh release create \S+ .*)$",
-        text,
-        re.M,
-    )
-    assert len(lines) == 3, lines
-    return lines
-
-
 def test_tag_a_tagged_run_resumes_when_staging_moved(scratch: Scratch) -> None:
     # Review B3: after the tag is pushed, staging moved on; the rerun must still reach the end.
     c, m = tag_ready(scratch)
@@ -2817,19 +2788,6 @@ def test_tag_a_tagged_run_resumes_when_staging_moved(scratch: Scratch) -> None:
     assert remote_peel(scratch) == m
 
 
-def test_skill_reads_the_title_from_a_file_and_never_types_it_into_a_command() -> None:
-    text = skill_text()
-    assert '--title "$(cat <title-file>)"' in text
-    assert '--title "vX.Y.Z - $(cat <title-file>)"' in text
-    assert '--title "<short description>"' not in text
-    assert '- <short description>" --notes-file' not in text
-    go = skill_section("The go")
-    assert "> <title-file>" in go
-    assert "never typed into a command line" in go
-    tagged = [x for x in go.splitlines() if "git cat-file tag FETCH_HEAD" in x]
-    assert tagged and "> <title-file>" in tagged[0]
-
-
 def test_tag_a_tagged_resume_reads_the_parent_from_the_end_of_the_tag_message(
     scratch: Scratch,
 ) -> None:
@@ -3714,6 +3672,7 @@ SKILL = SKILL_DIR / "SKILL.md"
 SKILL_BANNED = (
     "git add", "git commit", "git push", "git tag", "--admin", "--squash", "--rebase", "--auto",
     "--delete-branch", "make test", "uv build", "update.sh", "src/superclaude/",
+    "gh release", "gh pr merge", "gh issue comment", "gh issue close",
 )  # fmt: skip
 
 
@@ -3742,43 +3701,11 @@ def test_skill_frontmatter_has_name_description_and_allowed_tools() -> None:
     assert "Skill" in [tool.strip() for tool in meta["allowed-tools"].split(",")]
 
 
-def test_skill_pins_the_go_sentence_and_the_decision_needed_line() -> None:
-    text = skill_text()
-    assert "Reply exactly: go release X.Y.Z at <sha8>" in text
-    assert re.search(r"^DECISION NEEDED: go release X\.Y\.Z at <sha8>\?$", text, re.M)
-    block = text[text.index("## The go") : text.index("## REVIEW hand-off")]
-    for needle in (
-        "Record commit <sha8>",
-        "parent issue <parent issue URL>",
-        "approved by <who>",
-        "Checks: <state>",
-        "pr-submit result not in this session",
-        "Open pull requests into the staging branch: <n>",
-        "The go covers: merge the release pull request at <sha8>",
-        "tag vX.Y.Z on its merge commit",
-        "push the tag",
-        "create the GitHub release",
-        "close the parent issue and its open row issues",
-        "open the merge-back pull request and merge it when approved",
-        "--head <M^2>",
-        "names this scope (the version and the sha8)",
-        "Tag and release title: vX.Y.Z - <short description>",
-    ):
-        assert needle in block, needle
-    # The DECISION NEEDED line is the last line of the fenced go prompt.
-    fenced = re.search(r"```\n(.*?)\n```", block, re.S)
-    assert fenced and fenced.group(1).splitlines()[-1].startswith(
-        "DECISION NEEDED: go release"
-    )
-
-
 def test_skill_stop_table_names_exactly_the_eight_codes() -> None:
     text = skill_text()
     table = text[text.index("## Stop codes") : text.index("## Return contract")]
     assert set(re.findall(r"^\| `([A-Z_]+)` \|", table, re.M)) == EIGHT_CODES
     assert len(re.findall(r"^\| `[A-Z_]+` \|", table, re.M)) == 8
-    prep = next(x for x in table.splitlines() if x.startswith("| `PREP`"))
-    assert "/sc:release-prep X.Y.Z" in prep and "installed-data module" in prep
 
 
 def test_skill_names_both_cross_skill_scripts_by_installed_and_project_path() -> None:
@@ -3796,57 +3723,9 @@ def test_skill_names_both_cross_skill_scripts_by_installed_and_project_path() ->
 def test_skill_scan_finds_none_of_the_banned_tokens_and_the_scan_can_fail() -> None:
     text = skill_text()
     assert [tok for tok in SKILL_BANNED if tok in text] == []
-    assert (
-        "Approve a pull request; use an administrator merge" in text
-    )  # the Will Not sentence
     assert [
         tok for tok in SKILL_BANNED if tok in text + "\ngit push origin main\n"
     ] == ["git push"]
-    # The one typed merge-back merge line is allowed (it is classified by the registration task).
-    assert text.count("gh pr merge") == 1
-    assert "--merge --match-head-commit <head-sha>" in text
-
-
-def test_skill_routes_every_state_word_to_its_wave() -> None:
-    text = skill_text()
-    table = text[text.index("## Resume") : text.index("## Waves")]
-    rows = {
-        m.group(1): m.group(0)
-        for m in re.finditer(r"^\| `([A-Z_]+)` \|.*$", table, re.M)
-    }
-    assert set(rows) == {"NO_PR", "PR_OPEN", "MERGED", "TAGGED", "DONE"}
-    assert (
-        "never stop `REVIEW`" in rows["MERGED"]
-        and "wave 4 with the resumed go" in rows["MERGED"]
-    )
-    assert rows["DONE"].startswith(
-        "| `DONE` | wave 6, after the `gh release view` line"
-    )
-    assert "`why=wrong_state`" in rows["DONE"]
-    assert "`REVIEW` stops here" in rows["PR_OPEN"]
-    # The script behaviour the table rests on: open --kind back needs TAGGED, merge reads MERGED.
-    script = RELEASE_SH.read_text(encoding="utf-8")
-    assert 'wanted="MERGED TAGGED"' in script and 'wanted="NO_PR PR_OPEN"' in script
-    # Wave 5 runs in TAGGED, in MERGED after a declined tag, and after a declined tag whose
-    # merge-back is still outstanding (`state` prints NO_PR with `untagged_merge=`, or PR_OPEN);
-    # the review read is limited to PR_OPEN in wave 2.
-    assert (
-        "5. **Merge-back** (in `TAGGED`; in `MERGED` after a declined tag; after a declined tag "
-        "whose merge-back is still outstanding when staging has moved: `state` prints "
-        "`untagged_merge=` on its `NO_PR` or `PR_OPEN` line; in `DONE` go to wave 6)"
-        in text
-    )
-    assert "In `PR_OPEN` read the review" in text
-
-
-def test_skill_reads_the_parent_author_before_it_posts_the_evidence() -> None:
-    wave6 = skill_text()[
-        skill_text().index("6. **Report.**") : skill_text().index("## The go")
-    ]
-    assert "--json author,state,comments" in wave6
-    assert wave6.index("--json author,state,comments") < wave6.index(
-        "gh issue comment <parent> --repo IronbellyOrg/IronClaude --body-file <evidence-file>"
-    )
 
 
 def test_skill_never_as_worker_and_no_unattended_switch() -> None:
@@ -3855,59 +3734,6 @@ def test_skill_never_as_worker_and_no_unattended_switch() -> None:
     assert "--unattended" not in text
 
 
-def test_evidence_posted_once() -> None:
-    text = skill_text()
-    wave6 = text[text.index("6. **Report.**") : text.index("## The go")]
-    marker = "<!-- sc:release evidence vX.Y.Z -->"
-    assert marker in wave6
-    assert wave6.index("gh issue view <parent>") < wave6.index(
-        marker
-    )  # read before posting
-    assert (
-        "only when no comment by the parent issue's author holds that marker" in wave6
-    )
-    assert wave6.index("sub_issues --paginate") < wave6.index("gh issue close <parent>")
-    assert '--reason "not planned"' in wave6
-
-
-def test_review_message_names_pr_and_rerun() -> None:
-    text = skill_text()
-    block = text[text.index("## REVIEW hand-off") : text.index("## Stop codes")]
-    for kind, number in (
-        ("Release pull request", "#<n>"),
-        ("Merge-back pull request", "#<m>"),
-    ):
-        line = next(x for x in block.splitlines() if x.startswith(kind))
-        for needle in (
-            number, "<url>", "head <sha8>", "checks <state>", "parent issue <parent issue URL>",
-            "Merge commit button", "`/sc:release X.Y.Z` again",
-        ):  # fmt: skip
-            assert needle in line, (kind, needle)
-
-
-def test_release_notes_come_from_the_merge_commit() -> None:
-    text = skill_text()
-    show = text.index("git show <merge-sha>:docs/releases/vX.Y.Z.md > <notes-file>")
-    view = text.index("gh release view vX.Y.Z")
-    create = text.index("gh release create vX.Y.Z")
-    assert show < view < create
-    line = text[create : text.index("\n", create)]
-    assert "--verify-tag" in line and "--notes-file <notes-file>" in line
-    assert "docs/releases/" not in line
-
-
-def test_skill_result_block_ends_with_next_none_and_names_no_post_release_line() -> (
-    None
-):
-    text = skill_text()
-    assert "its `next` is `none` only when the status is `complete`" in text
-    assert "it ends with `next: /sc:post-release vX.Y.Z`" not in text
-    assert "/sc:post-release vX.Y.Z" not in text
-    assert "does not run post-release" in text
-    # the full merge sha stays 40 characters; the stated reason no longer names a hand-off
-    assert "because the hand-off to post-release reads it" not in text
-
-
 def skill_section(name: str) -> str:
     """The text of one `## name` section of SKILL.md, up to the next `## ` heading."""
     text = skill_text()
@@ -3916,26 +3742,6 @@ def skill_section(name: str) -> str:
     return text[start : nxt if nxt != -1 else len(text)]
 
 
-def test_skill_return_contract_defines_the_four_statuses_and_the_next_rule() -> None:
-    section = skill_section("Return contract")
-    for status in ("complete", "partial", "stopped", "checked"):
-        line = next(x for x in section.splitlines() if x.startswith(f"- `{status}`"))
-        assert "`stop:`" in line, status
-    complete = next(x for x in section.splitlines() if x.startswith("- `complete`"))
-    assert "`DONE`" in complete and "`next: none`" in complete
-    partial = next(x for x in section.splitlines() if x.startswith("- `partial`"))
-    assert "candidate_open" in partial and "staging has not moved" in partial
-    stopped = next(x for x in section.splitlines() if x.startswith("- `stopped`"))
-    assert "`why=`" in stopped and "reason in `next:`" in stopped
-    assert "`next` is `none` only when the status is `complete`" in section
-    assert "for every other status it says what is left or why the run ended" in section
-    # The wave 6 sentence and the section agree.
-    wave6 = skill_text()[
-        skill_text().index("6. **Report.**") : skill_text().index("## The go")
-    ]
-    assert "only when the status is `complete`" in wave6
-
-
 def script_fail_tokens() -> set[str]:
     text = RELEASE_SH.read_text(encoding="utf-8")
     return set(re.findall(r"\bfail\s+\S+\s+why=([a-z_]+)", text))
@@ -3957,13 +3763,7 @@ def test_skill_failed_reads_table_has_a_row_for_every_fail_token_of_the_script()
     assert tokens - named == set(), tokens - named
     # The skill's own typed reads and writes and the stops of the later tasks have rows too.
     firsts = " ".join(row.split("|")[1] for row in rows)
-    for needle in (
-        "gh auth status", "merge-back pull request read", "merge-back merge",
-        "release view", "release create", "issue view", "issue comment", "issue close",
-        "sub_issues", "CI poll", "evidence read-back", "notes title",
-    ):  # fmt: skip
-        assert needle in firsts, needle
-    assert "never retried" in section and "`stop:` null" in section
+    assert "gh auth status" in firsts
 
 
 def test_skill_failed_reads_table_derives_its_tokens_from_the_script_and_can_fail() -> (
@@ -3976,313 +3776,3 @@ def test_skill_failed_reads_table_derives_its_tokens_from_the_script_and_can_fai
     assert with_new - named == {"a_brand_new_token"}
 
 
-def test_skill_declined_or_unanswered_go_ends_the_run_and_never_waits() -> None:
-    section = skill_section("Declined or unanswered go")
-    assert "never waits inside the run" in section
-    assert "`stopped`" in section and "nothing was written" in section
-    assert "`partial`" in section and "declines the tag" in section
-    assert "`go merge-back X.Y.Z at <sha8>`" in section
-    assert "no consent covers the merge-back merge" in section
-
-
-def test_skill_wave_five_runs_after_a_declined_tag_and_wave_four_skips_the_tag() -> (
-    None
-):
-    text = skill_text()
-    wave4 = text[
-        text.index("4. **Tag and publish.**") : text.index("5. **Merge-back**")
-    ]
-    assert "declined tag skips the tag and the publish" in wave4
-    wave5 = text[text.index("5. **Merge-back**") : text.index("6. **Report.**")]
-    assert "in `MERGED` after a declined tag" in wave5
-    assert "`state` still prints `MERGED` after the merge-back" in wave5
-    assert "`merge_back_done`" in wave5 and "skip wave 6's closes" in wave5
-
-
-def test_skill_resume_rows_say_where_the_go_and_the_title_come_from() -> None:
-    text = skill_text()
-    table = text[text.index("## Resume") : text.index("## Waves")]
-    rows = {
-        m.group(1): m.group(0)
-        for m in re.finditer(r"^\| `([A-Z_]+)` \|.*$", table, re.M)
-    }
-    tagged = rows["TAGGED"]
-    assert "from the tag message" in tagged and "never from `record.sh check`" in tagged
-    assert "`CHECK tagged_resume`" in tagged and "no `PREP` stop" in tagged
-    assert "asks the go again" in rows["MERGED"] and "a decline" in rows["MERGED"]
-    assert "fails with `why=wrong_state` in `DONE`" in rows["DONE"]
-    assert "outside `TAGGED`" not in rows["DONE"]
-
-
-def wave_text(first: str, last: str) -> str:
-    text = skill_text()
-    return text[text.index(first) : text.index(last)]
-
-
-def test_skill_review_hand_offs_and_the_result_block_end_with_a_decision_needed_line() -> (
-    None
-):
-    block = skill_section("REVIEW hand-off")
-    lines = block.splitlines()
-    for kind in ("Release pull request:", "Merge-back pull request:"):
-        at = next(i for i, x in enumerate(lines) if x.startswith(kind))
-        assert lines[at + 1].startswith("DECISION NEEDED:"), kind
-        assert "`/sc:release X.Y.Z`" in lines[at + 1], kind
-    wave6 = wave_text("6. **Report.**", "## The go")
-    assert "the result block comes first" in wave6
-    assert (
-        "one `DECISION NEEDED:` line follows it as the last line of the chat message"
-        in wave6
-    )
-
-
-def test_skill_relayed_go_counts_only_when_it_quotes_the_person_and_names_this_scope() -> (
-    None
-):
-    text = skill_text()
-    assert (
-        "A reply relayed by the orchestrator counts only when it quotes the person's own go text "
-        "word for word and names this scope (the version and the sha8)"
-    ) in text
-    assert "a coordinator summary or an agent's own message does not" in text
-
-
-def test_skill_names_the_source_of_the_short_description_and_shows_it_in_the_go() -> (
-    None
-):
-    text = skill_text()
-    go = skill_section("The go")
-    assert (
-        "the text after `Release vX.Y.Z - ` in the `title:` line of `docs/releases/vX.Y.Z.md`"
-        in go
-    )
-    assert "git show <record-commit>:docs/releases/vX.Y.Z.md | sed -n 's/^title: " in go
-    prompt = re.search(r"```\n(.*?)\n```", go, re.S).group(1).splitlines()
-    shown = next(
-        i
-        for i, x in enumerate(prompt)
-        if x == "Tag and release title: vX.Y.Z - <short description>"
-    )
-    covers = next(i for i, x in enumerate(prompt) if x.startswith("The go covers:"))
-    assert shown < covers
-    assert (
-        "stop `PREP`" in go
-        and "/sc:release-prep X.Y.Z" in go
-        and "not on `TAGGED`" in go
-    )
-    assert '--title "$(cat <title-file>)"' in text
-
-
-def test_skill_title_line_reads_the_title_of_a_tag_message() -> None:
-    go = skill_section("The go")
-    fenced = re.findall(r"```\n(.*?)\n```", go, re.S)
-    typed = next(x for x in fenced if "git cat-file tag FETCH_HEAD" in x)
-    sed = (
-        typed.split(" | ", 1)[1]
-        .replace(" > <title-file>", "")
-        .replace("vX.Y.Z", f"v{VERSION}")
-    )
-    tag = (
-        f"object abc\ntype commit\ntag v{VERSION}\ntagger t <t> 1 +0000\n\n"
-        f"Release v{VERSION} - six (parent issue #9) (parent issue #7)\n"
-    )
-    res = subprocess.run(
-        [BASH, "-c", sed], input=tag, text=True, capture_output=True, timeout=30
-    )
-    assert res.stdout == "six (parent issue #9)\n"
-
-
-def test_skill_title_line_reads_the_short_description_from_the_notes_title() -> None:
-    go = skill_section("The go")
-    fenced = re.findall(r"```\n(.*?)\n```", go, re.S)
-    typed = next(x for x in fenced if x.startswith("git show <record-commit>:"))
-    assert typed.endswith(" > <title-file>")
-    sed = (
-        typed.split(" | ", 1)[1]
-        .replace(" > <title-file>", "")
-        .replace("vX.Y.Z", f"v{VERSION}")
-    )
-    notes = (
-        f'---\ntitle: "Release v{VERSION} - six new things"\ndescription: "x"\n---\n'
-    )
-    res = subprocess.run(
-        [BASH, "-c", sed], input=notes, text=True, capture_output=True, timeout=30
-    )
-    assert res.stdout == "six new things\n"
-    # Notes with no such line give nothing, which is the PREP stop of the skill.
-    bare = subprocess.run(
-        [BASH, "-c", sed], input="# notes\n", text=True, capture_output=True, timeout=30
-    )
-    assert bare.stdout == ""
-
-
-def test_skill_reads_the_ci_checks_before_the_merge_back_merge() -> None:
-    wave5 = wave_text("5. **Merge-back**", "6. **Report.**")
-    poll = "bash <poll-ci-checks.sh> --pr <m> --repo IronbellyOrg/IronClaude"
-    assert poll in wave5
-    assert wave5.index(poll) < wave5.index("gh pr merge <m>")
-    assert "stop `CHECKS` unless" in wave5 and "`clean`" in wave5 and "head" in wave5
-
-
-def test_skill_wave_5_runs_open_again_after_pr_submit_and_names_the_folder_key() -> (
-    None
-):
-    # Issue 1431: wave 5 said only "same two commands as wave 2", so the model never ran the
-    # second `open` that removes the merge-back checkout, and the next release stopped on it.
-    wave5 = wave_text("5. **Merge-back**", "6. **Report.**")
-    assert "change back to the project folder" in wave5
-    again = "run `release.sh open X.Y.Z --kind back` again before the merge"
-    assert again in wave5
-    assert "also when the merge-back pull request is already open" in wave5
-    assert wave5.index("change back to the project folder") < wave5.index(
-        "gh pr merge <m>"
-    )
-    # The stop line of a held branch names the holder, and `open` removes its own older leftover.
-    row = next(
-        x
-        for x in skill_section("Failed reads").splitlines()
-        if "`branch_checked_out_elsewhere`" in x
-    )
-    assert "`folder=`" in row and "older leftover" in row
-    # The usual holder is the project folder itself, which is moved off the branch, not removed;
-    # a dirty leftover of the script's own stops `checkout_failed` and is cleared by hand.
-    assert "switch the project folder" in row and "uncommitted changes" in row
-
-
-def test_skill_asks_the_go_in_done_before_the_evidence_post_and_the_closes() -> None:
-    # Issue 1433: in `DONE` the run goes straight to wave 6; two real runs closed three issues
-    # without asking, one reading the earlier go as still valid and one calling closes "not permanent".
-    text = skill_text()
-    table = text[text.index("## Resume") : text.index("## Waves")]
-    rows = {
-        m.group(1): m.group(0)
-        for m in re.finditer(r"^\| `([A-Z_]+)` \|.*$", table, re.M)
-    }
-    assert "asks the go again" in rows["DONE"]
-    assert "closes nothing without it" in rows["DONE"]
-    wave6 = wave_text("6. **Report.**", "## The go")
-    # A normal run also reads `DONE` at the end of wave 5; only a run that started in `DONE` asks again.
-    ask = wave6.index("When the run started in `DONE`")
-    first_write = min(
-        wave6.index("gh issue comment <parent>"), wave6.index("gh issue close")
-    )
-    assert ask < first_write
-    assert "close nothing" in wave6[ask:first_write]
-    assert "already has it" in wave6[ask:first_write]
-    assert "On `TAGGED` or `DONE` the go" in skill_section("The go")
-    declined = skill_section("Declined or unanswered go")
-    assert "`DONE`" in declined and "no issue is closed" in declined
-    assert "a run that started in `DONE`" in declined
-
-
-def test_skill_reads_the_parent_again_after_the_post_and_before_the_first_close() -> (
-    None
-):
-    wave6 = wave_text("6. **Report.**", "## The go")
-    post = wave6.index("gh issue comment <parent>")
-    again = wave6.index("gh issue view <parent>", post)
-    assert post < again < wave6.index("gh issue close")
-    assert "confirm the evidence marker is there" in wave6 and "close nothing" in wave6
-    assert ".dev/issues/<parent>/release-evidence-vX.Y.Z.md" in wave6
-    assert "${TMPDIR:-/tmp}" not in wave6.split("<evidence-file>")[1][:200]
-    assert "a run that ends `partial` or `stopped` posts no evidence" in wave6
-
-
-WAVE6_STUBS = [
-    {"match": "issue comment", "out": ""},
-    {"match": "issue view", "out": json.dumps({"comments": []})},
-    {"match": "sub_issues", "out": "[]"},
-    {"match": "issue close", "out": ""},
-]
-
-
-def wave6_lines() -> list[str]:
-    wave6 = wave_text("6. **Report.**", "## The go")
-    fence = re.search(r"```\n\s*(gh issue comment.*?)\n\s*```", wave6, re.S).group(1)
-    return [x.strip() for x in fence.splitlines()]
-
-
-def run_wave6(
-    scratch: Scratch, answers: list[dict], lines: list[str] | None = None
-) -> list[list[str]]:
-    evidence = scratch.tmp / "evidence.md"
-    evidence.write_text("evidence\n", encoding="utf-8")
-    scratch.state["answers"] = answers
-    scratch.save_state()
-    scratch.calls_path.write_text("", encoding="utf-8")
-    script = "set -e\n" + "\n".join(
-        line.replace("<parent>", "7")
-        .replace("<n>", "11")
-        .replace("<evidence-file>", str(evidence))
-        .replace("vX.Y.Z", f"v{VERSION}")
-        .replace("<tag link>", "https://example.test/tag")
-        for line in (lines if lines is not None else wave6_lines())
-    )
-    subprocess.run(
-        [BASH, "-c", script],
-        cwd=scratch.work,
-        env=scratch.env(),
-        capture_output=True,
-        timeout=60,
-    )
-    return scratch.gh_calls()
-
-
-def test_skill_wave_six_typed_lines_run_in_order_and_a_refused_post_stops_before_any_close(
-    scratch: Scratch,
-) -> None:
-    # Executed: the call order of the typed lines under `set -e`. The marker and read-back
-    # decisions are prose and are pinned as text above, not executed here.
-    calls = [" ".join(c[:2]) for c in run_wave6(scratch, WAVE6_STUBS)]
-    assert calls[0] == "issue comment"
-    assert calls.index("issue view") > calls.index("issue comment")
-    assert calls.index("issue view") < calls.index("issue close")
-    assert calls.count("issue close") == 2 and calls[-1] == "issue close"
-    refused = [{"match": "issue comment", "out": "", "code": 1}, *WAVE6_STUBS[1:]]
-    calls = [" ".join(c[:2]) for c in run_wave6(scratch, refused)]
-    assert calls == ["issue comment"]
-
-
-def test_skill_wave_six_read_back_line_is_what_the_order_test_stands_on() -> None:
-    lines = [x for x in wave6_lines() if not x.startswith("gh issue view <parent>")]
-    assert len(lines) == len(wave6_lines()) - 1  # one read-back line exists to remove
-
-
-def test_skill_has_a_will_do_list_before_will_not() -> None:
-    text = skill_text()
-    assert "## Will Do\n" in text and text.index("## Will Do\n") < text.index(
-        "## Will Not\n"
-    )
-    assert "`complete`, `partial`, `stopped` or `checked`" in skill_section("Will Do")
-
-
-def test_skill_check_route_ends_at_wave_one_with_status_checked_and_writes_nothing() -> (
-    None
-):
-    text = skill_text()
-    wave1 = text[text.index("1. **State.**") : text.index("2. **Open the pull request")]
-    assert "With `--check` stop here" in wave1
-    assert "`status: checked`" in wave1 and "write nothing" in wave1
-
-
-def test_the_return_contract_and_will_do_name_the_decision_line_as_the_only_thing_after_the_block() -> (
-    None
-):
-    # The hand-offs print the block and then one `DECISION NEEDED:` line, so a text that says
-    # the block is printed "last" would contradict them (issue 1416, from Augment's Low finding).
-    contract = skill_section("Return contract").split("\n\n")[1]
-    assert contract.startswith("The result block is printed ")
-    assert "after everything else the run prints" in contract
-    assert "the `DECISION NEEDED:` line of an owner hand-off" in contract
-    assert "follows it as the last line of the chat message" in contract
-    assert "printed last" not in contract
-    bullet = next(
-        x
-        for x in skill_section("Will Do").splitlines()
-        if x.startswith("- Print the filled result block")
-    )
-    assert "after everything else the run prints" in bullet
-    assert (
-        "only the one `DECISION NEEDED:` line of an owner hand-off follows it" in bullet
-    )
-    assert "block last" not in bullet

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-release-protocol/SKILL.md:37 anchor="the session never merges by hand" chk=amiss=n,false=n,harm=n,constraint=y family=waits-section fix=say it in the Waits section
F1.2 sev=blocking trigger=B1 ac=T6.AC2 at=src/superclaude/skills/sc-release-protocol/SKILL.md:33 anchor="it restates no script verb by verb" chk=amiss=y,false=n,harm=n,constraint=n family=verb-by-verb fix=cut the step narration of waves 3, 5 and 6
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
