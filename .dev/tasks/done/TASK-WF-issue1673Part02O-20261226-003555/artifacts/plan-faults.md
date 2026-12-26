# Faults and gaps found in the frozen plan

The frozen plan is `.dev/eval-workspaces/exp-claim-preflight/plan.md`. It is not edited. Each fault or gap found while the collector is built is recorded here and reported to the coordinator. Later tasks add their own entries below.

## Task 4: when a pull request's file list counts as lost for one case

- Found: 2026-12-26, in the review of Task 4.
- What the plan says: part 8.2, row `files_state` (`.dev/eval-workspaces/exp-claim-preflight/plan.md:317`), says that a list whose state is `ok` also counts as lost for one case when "no commit in `commits` is dated at or before that case's T (2.5)". T is the claim moment of the case.
- The fault: `commits` holds every commit that was read, with its parents, so it also holds merge commits (commits with more than one parent). Part 2.5 (`.dev/eval-workspaces/exp-claim-preflight/plan.md:109`) says that merge commits are skipped. The two parts disagree when the only commits dated at or before T are merge commits. Read literally, part 8.2 calls that list not lost, although no commit is left whose files may be used. The result would be an empty file list with the state `ok`, which looks like "no shared file".
- What the code does: `files_for_case` in `collect.py` follows part 2.5 and the text of Task 4. It first leaves out merge commits and commits written after T. When nothing is left, the list is lost for that case. The test `test_t4_only_a_merge_commit_before_t_is_lost_for_that_case` holds this.
- What it changes: when the issue names a path to compare and no stronger answer applies, such a case gets "needs a look" because its file list is lost, instead of being treated as having no shared file. The hold may then be exempt under pass line 5 (`.dev/eval-workspaces/exp-claim-preflight/plan.md:238`), which uses the same wording about commits dated at or before T.
- What is left to do: the decision function and the scorer, built in later parts, must use the same reading. The saved `files_state` stays `ok` for such a pull request, because it describes the whole read and not one case. The frozen plan is unchanged; any change to its wording follows the rule for plan changes in its section 5.

## Task 6: a branch made after the cutoff still shows in a reader case file (D-M1)

- Found: 2026-12-26, in the plan review of part 02; recorded while Task 6 was built.
- What the plan says: section 4, "Fixed values" (`.dev/eval-workspaces/exp-claim-preflight/plan.md:200`), says the collector leaves out of the reader case files every event, comment, pull request state change and commit dated after the cutoff. Part 8.4 (`.dev/eval-workspaces/exp-claim-preflight/plan.md:336`) says Block 5 lists the branches that carry `issue-<N>`.
- The gap: no saved reply holds the date a branch was made. The collector therefore cannot leave out a branch that was made after the cutoff.
- What the code does: a pull request created after the cutoff has no entry in Block 4, and its number, title and text appear nowhere in the file. Its branch name, when it carries `issue-<N>`, still appears in Block 5. The test `test_t6_nothing_dated_after_the_cutoff_is_in_a_reader_case_file` holds both.
- What it changes: a reader may see from Block 5 that a branch for the issue exists, without knowing whether it existed at the cutoff. A branch is a sign of work (section 3 of the frozen plan), so this can move a label from "neither: no worker start seen" to a good start in progress.

## Task 6: which date an `integration` commit has (M4)

- Found: 2026-12-26, in the plan review of part 02; recorded while Task 6 was built.
- What the plan says: part 8.4 (`.dev/eval-workspaces/exp-claim-preflight/plan.md:337`) says Block 6 lists the commits on `integration` whose message carries `#<N>`, and section 4 says commits dated after the cutoff are left out. The plan does not say which date of a commit is meant.
- The gap: a commit written on a side branch before the cutoff can reach `integration` only after it. Its own dates would then show work on `integration` that was not there at the cutoff.
- What the code does: the date shown in Block 6 and compared with the cutoff is the committer date of the main-line (first-parent) commit that brought the commit into `integration`. The function `integration_commits` in `collect.py` computes it from the saved commit list. A commit written before the cutoff and brought in after it is left out.
- What it changes: Block 6 shows what was on `integration` at the cutoff, as far as the saved commit list tells. A rebase or a forced update of `integration` would change these dates; none is expected on this branch.

## Task 7: the local `integration` branch is not fetched by the collector (M9)

- Found: 2026-12-26, in the plan review of part 02; recorded while Task 7 was built.
- What the plan says: part 8.4 (`.dev/eval-workspaces/exp-claim-preflight/plan.md:337`) says Block 6 lists the commits on `integration` whose message carries `#<N>`. The plan does not say how the collector makes sure that the local copy of `integration` is the one GitHub holds.
- The gap: the collector only reads the local repository. A local `origin/integration` that is behind GitHub would leave commits out of Block 6 without any sign.
- What the code does: `round1` never fetches and never changes the repository. It makes two fixed read-only calls of the git program (the names of the remote branches and the commit list of `origin/integration`), reads the tip of `integration` as GitHub reports it, saves both tips in `raw/integration-tips.json`, and stops with an error when that read fails or the two tips differ.
- What it changes: the fetch itself belongs to part 03 (the first real collection). Whoever runs `round1` there fetches `origin` first; when the fetch was forgotten or `integration` moved in between, `round1` stops and is run again.

## Task 8: which timed read of the open list enters the time of a case (M11)

- Found: 2026-12-26, in the plan review of part 02; recorded while Task 8 was built.
- What the plan says: the time line of part 8.7 (`.dev/eval-workspaces/exp-claim-preflight/plan.md:397`) counts "one timed read of the open pull request list" for a case. The plan does not say which one when both rounds time that read.
- The gap: round 1 times the read once, and every case holds it as `open_pr_list` in `read_seconds`. Round 2 times it again for the scored cases. The plan leaves open which of the two values enters the time sum.
- What the code does: `derive` keeps `open_pr_list` (round 1) on every case and adds `open_pr_list_round2` to `read_seconds` of every scored case once round 2 has made its reads. The round 2 value is only recorded. The time sum of part 04 is to use `open_pr_list`, the value every case holds.
- What it changes: the time of a case does not depend on whether the case was drawn. Whoever writes the report of part 04 must take `open_pr_list` and not add both values.

## Review of pull request 1923: a failed read of a pull request created after T

- Found: 2026-12-26, by a reviewer of pull request 1923 (second review round).
- What the plan says: section 2 (`.dev/eval-workspaces/exp-claim-preflight/plan.md:38`) says the replay answers "with only what was true at or before T". T is the claim moment of the case. Step 5 of part 2.4 (`.dev/eval-workspaces/exp-claim-preflight/plan.md:103`) says the answer is unknown when a needed fact "is lost or failed to read (for example the pull request list or the blocker list)".
- The gap: the frozen plan never says whether a pull request created after T is a needed fact. The task file of part 02 (Task 5, line 112) sets the flag `pr_list` "when the saved read of a pull request of this case, or of its event list, is not `complete`", which includes pull requests created after T.
- What the code does: `derive` in `collect.py` sets `pr_list` for a failed pull request read only when that pull request was not created after T. A pull request whose creation time is unknown, or equal to T, still sets the flag. This departs from the sentence of the task file and follows section 2 of the frozen plan. The tests `test_t5_only_a_failed_pull_request_created_up_to_t_flags_the_case` and `test_t5_a_failed_pull_request_of_unknown_creation_time_flags_the_case` hold this.
- What it changes: a case no longer becomes "unknown" in the replay because of a pull request that did not exist at T. The label readers still see "This read is missing." for that pull request in Block 4. Whoever writes the result report must not take `read_failed` as the list of every failed read: a failed read of a later pull request is visible only in `prs.jsonl` and in the reader file.

## Review of pull request 1923: the comments of a related pull request in Block 4

- Found: 2026-12-26, by a reviewer of pull request 1923 (second review round).
- What the plan says: part 8.4 (`.dev/eval-workspaces/exp-claim-preflight/plan.md:335`) says Block 4 holds "each related pull request with its text, times, state and branch". Question 4 of section 3 (`.dev/eval-workspaces/exp-claim-preflight/plan.md:168`) accepts "a comment, a close reason or pull request text" as the written record, and the worked histories of part 9 put a pull request comment into Block 4.
- The gap: the layout line does not name the comments of a pull request, although the label rules rely on them.
- What the code does: `_pull_block` in `collect.py` shows, under a `Comments:` line, the comments of the pull request dated at or before the cutoff, taken from its saved event list. A comment without a date is named as missing and its words are not shown. The test `test_t6_block_4_shows_the_comments_of_a_related_pull_request` holds this.
- What is left out: review texts and line comments on code are other kinds of entries and are not shown. An issue's close reason is not shown either. A pull request whose creation time is unknown shows no comments.

## Review of pull request 1923: the author of a related pull request in Block 4

- Found: 2026-12-26, by a reviewer of pull request 1923 (third review round).
- What the plan says: part 8.4 (`.dev/eval-workspaces/exp-claim-preflight/plan.md:335`) says Block 4 holds "each related pull request with its text, times, state and branch". The worked histories of part 9, which are shown "in the full layout of part 8.4" (`.dev/eval-workspaces/exp-claim-preflight/plan.md:466`), name the author in Block 4, for example "pull request 9101 by `worker-a`" (`.dev/eval-workspaces/exp-claim-preflight/plan.md:473`). Questions 1 and 3 of section 3 turn on whether a pull request is the claim's own work or another one.
- The gap: the layout line does not name the author, although the worked histories show it and the label questions need it.
- What the code does: `_pull_block` in `collect.py` prints one line `Author: <login>` before the title of each related pull request whose read succeeded, taken from the pull request read of round 1. A deleted account gives `Author: unknown` and is not a failed read. The author is not a field of a `prs.jsonl` line (part 8.2 fixes those fields). The test `test_t6_block_4_names_the_author_of_a_related_pull_request` holds this.
- What is left out: the login is the one GitHub gives on the collection date; an account renamed since the claim is not handled. How GitHub reports the author of a pull request opened by an app is proven on real replies in part 03.

## Review of pull request 1923: a failed file read of a merge commit

- Found: 2026-12-26, by a reviewer of pull request 1923 (the automatic review after the fourth round).
- What the plan says: part 2.5 (`.dev/eval-workspaces/exp-claim-preflight/plan.md:109`) says "Commits with more than one parent (merge commits) are skipped." Part 8.2 (`.dev/eval-workspaces/exp-claim-preflight/plan.md:317`) says `files_state` is `unreadable` when "a read failed or a list could not be shown complete".
- The gap: the plan does not say whether a failed file read of a commit that is skipped anyway makes the whole pull request unreadable. Read word for word, line 317 says yes; then a fact the replay never uses can add a hold.
- What the code does: `saved_commits` in `collect.py` leaves the file-read state of a merge commit out of the states that `files_state` tests, so only commits whose files can be used decide. The commit list itself and the number of commits GitHub reports are still tested with every commit, merge commits included. The test `test_t8_a_failed_file_read_of_a_merge_commit_leaves_the_list_readable` holds this. The same rule now applies to the line `trial-unmerged` prints.
- What is left out: the collector still asks GitHub for the files of a merge commit and saves the reply. A `prs.jsonl` line can therefore hold a merge commit with an empty or short `files` list; no rule reads it.
