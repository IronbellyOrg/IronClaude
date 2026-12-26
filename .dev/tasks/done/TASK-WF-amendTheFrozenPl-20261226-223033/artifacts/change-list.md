# Change list: the amended analysis plan of the claim pre-check experiment (issue 1673)

## In plain words

Background: The analysis plan of the experiment (`.dev/eval-workspaces/exp-claim-preflight/plan.md`) was frozen before the collector was built. Building the collector (part 02, pull request 1923) showed twelve places where the plan was silent or disagreed with itself. The owner allowed the plan to be amended for these gaps and frozen again (in chat on 2026-12-26 at 22:03 UTC: "B4 - yes", relayed by the coordinator in message `msg_102457061986`). This file lists every change, the old and the new fingerprint, and what was left out on purpose.

What each answer does:
- Accept: the new fingerprint stands, and the coordinator decides when it is committed. Part 03 (the first real collection) still waits for the coordinator's word.
- Ask for a change: the plan is edited again, and a new fingerprint is written by the same rule (section 5 of the plan).

Risks: Each new sentence describes what the merged collector does; if a sentence is wrong, readers of the plan are misled, but no code and no pass number depends on it. No row was scored and no real data was collected under the old fingerprint, so nothing has to be redone.

## Fingerprints (sha256 of the plan)

- Old: `b535e15be2703fc62e33cd682828a5fdf3aa3d2e396f77b258d01ac1b6fb2cce` (kept in `.dev/tasks/done/TASK-WF-subIssue1855Part-20261225-155530/artifacts/plan.sha256`).
- New: `4195e8ec75df0d511f6330db01c605d738aaf1872c2d294a124251da9eb7b164` (the single line of `artifacts/plan.sha256` in this package, `TASK-WF-amendTheFrozenPl-20261226-223033`).

No pass number and no pass line changed. `collect.py` and `test_collect.py` did not change. Nothing was committed or uploaded.

## The twelve changes

"Plan-faults" means `.dev/tasks/done/TASK-WF-issue1673Part02O-20261226-003555/artifacts/plan-faults.md`, entries counted from the top. "Part 02 report" means the worker's report on the task plan of part 02 (`.dev/issues/1673/worker-spec/part02-plan-report.md`, not kept in git). Line numbers are those of the amended plan. The numbers 1 to 12 are the same as in the "Plan changes" entry of 2026-12-26 in the plan (its lines 28 to 40).

- Change 1. Part 2.6, line 146. Old: "It is checked by reading 30 randomly chosen presumed-good claims." New, added after it: the collector has no command that picks these 30 claims, and its `draw` command stops with an error when a presumed-good claim carries a wasted label while any claim is still unread. Reason: the plan named the check without saying that no program carries it out. No plan-faults entry (part 02 report, gap (e)).
- Change 2. Section 4, "Collection date", line 216. Old: silent on text edited after the cutoff. New, added: the title and body of an issue or of a pull request, and the words of every comment that is shown, are shown as they read when they are collected, so an edit made after the cutoff is not undone. Reason: the plan said what is left out after the cutoff and not what happens to edited text. No plan-faults entry (part 02 report, P1).
- Change 3. Section 4, "Collection date", line 216. Old: silent on branches. New, added: no saved reply holds the date a branch was made, so a branch made after the cutoff still appears in Block 5 of a reader case file, while a pull request whose creation time was read and lies after the cutoff has no entry in Block 4. Reason: the collector cannot date a branch. Plan-faults entry 2 (part 02 report, P2).
- Change 4. Part 8.2, row `files_state`, line 333. Old: `unreadable` means "a read failed or a list could not be shown complete". New, added: a failed file read of a merge commit (a commit with more than one parent), which part 2.5 skips, does not make the state `unreadable`; the commit list and the number of commits GitHub reports are still tested with every commit. Reason: the plan did not say whether a failed read of a commit that is skipped anyway counts. Plan-faults entry 9.
- Change 5. Part 8.2, row `text_last_edited`, line 331. Old: "Time of the last edit of title or body, or `null` when it could not be read". New: the time of the last change of title or body, which is the later of the last edit of the text and the last title change; a title and body that were never changed carry the creation time; `null` when it could not be read. Reason: the row could not record "never edited". No plan-faults entry (part 02 report, gap (i)). The sentence of part 8.6 that a `null` value counts as edited is unchanged.
- Change 6. Part 8.4, Block 6, line 353. Old: "the commits on `integration` whose message carries `#<N>`". New, added: the date shown for a commit and compared with the cutoff is the committer date of the main-line (first-parent) commit that brought it into `integration`, so a commit written before the cutoff and brought in after it is left out. Reason: the plan did not say which date of a commit is meant. Plan-faults entry 3.
- Change 7. Part 8.7, "Time of a case", line 413. Old: "plus one timed read of the open pull request list". New, added in brackets: the read of round 1, held as `open_pr_list` in `read_seconds` of every case; the read of round 2 is only recorded, as `open_pr_list_round2` in `read_seconds` of every scored case. Reason: both rounds time that read and the plan did not say which one counts. Plan-faults entry 5.
- Change 8. Part 2.5, the bullet on a lost file list, line 129, and part 8.2, row `files_state`, line 333. Old: a list is lost "when no commit dated at or before T remains", and in 8.2 "no commit in `commits` is dated at or before that case's T". New: merge commits, which are skipped, do not count as remaining commits; in 8.2 "no commit in `commits` with at most one parent is dated at or before that case's T". Reason: part 8.2 disagreed with part 2.5. Plan-faults entry 1.
- Change 9. Part 2.7, "Round 1", line 165. Old: silent on how the local copy of `integration` is checked. New, added: round 1 reads the commit list of the local `origin/integration` and the names of the remote branches as the local repository holds them; it never fetches, and its two git calls only read. It then reads the tip of `integration` as GitHub reports it and stops with an error when that read fails; otherwise it saves both tips in `raw/integration-tips.json` and stops with an error when the two tips differ. Reason: a local copy behind GitHub would leave commits out of Block 6 without any sign. Plan-faults entry 4.
- Change 10. Part 2.5, a new bullet, line 131. Old: nothing. New: a failed read of a related pull request that was created after T is not a needed fact, so by itself it sets no failed-read flag (`pr_list`) for the case; a failed read of a related pull request whose creation time is unknown, or equal to T, still sets it. Reason: the plan never said whether a pull request created after T is a needed fact. Plan-faults entry 6.
- Change 11. Part 8.4, Block 4, line 351. Old: "each related pull request with its text, times, state and branch". New, added: under a `Comments:` line the block shows the comments of the pull request dated at or before the cutoff, taken from its saved event list when that list was read completely; the line is absent when there is no comment to show; a comment without a date is named as missing and its words are not shown; review texts and line comments on code are not shown. Reason: the layout line did not name the comments, although the label rules rely on them. Plan-faults entry 7.
- Change 12. Part 8.4, Block 4, line 351. Old: the same line. New, added: for each related pull request that has an entry and whose read succeeded, one line `Author: <login>` stands before its title; a deleted account gives `Author: unknown`; the author is not a field of a `prs.jsonl` line. Reason: the layout line did not name the author, although the made-up histories show it and the label questions need it. Plan-faults entry 8.

Besides these twelve, the section "Status of this plan" changed: its first paragraph (line 15) names this package as the holder of the current fingerprint and says the first package keeps the earlier one, and the "Plan changes" list has the new entry of 2026-12-26 (lines 28 to 42).

## The comment list figure

The comment list that round 1 reads (every issue and pull request comment last updated since 2026-11-04, from which the claim comments are picked) held 8,503 comments on 2026-12-26 at 22:10 UTC and grows by about 570 a day. The collector can read fewer than 20,000 of them (`COMMENT_PAGES = 200` in `collect.py`, 100 comments a page). Round 1 of part 03 must therefore run by 2027-01-15, or the limit must be raised first, which is a collector change and a new plan change. The count must be measured again right before any real collection.

## Left out on purpose

- No rule for picking the 30 presumed-good claims was added. The coordinator ruled that this rule is new behaviour and belongs to the plan of part 03.
- "Rules for line 5" in section 6 was not reworded, although it uses the same words about commits "dated at or before T" as the line changed by change 8.
- The fetch before round 1 stays a step of whoever runs part 03; the plan describes only what the collector does.

## Notes of the reviews (none blocks)

- Line 28 of the plan: the bracket "(coordinator message `msg_102457061986`)" stands right after "the coordinator's question" and can be read as the id of the question; it is the id of the coordinator's message that relayed the owner's answer.
- Line 165: the words "tip" and "fetches" are not explained where they first appear, and the sentence does not say that round 1 also stops when the local repository cannot be read or its commit list is empty.
- Line 333: a saved file list of a merge commit that holds an entry without a file name still makes the state `unreadable`; that is a malformed reply, not a failed read.
