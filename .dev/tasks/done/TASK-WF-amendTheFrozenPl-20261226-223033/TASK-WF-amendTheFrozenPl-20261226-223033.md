---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: quick
slug: TASK-WF-amendTheFrozenPl-20261226-223033
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Amend the frozen analysis plan of the claim pre-check experiment and freeze it again

Source: ./source.md
Goal: `.dev/eval-workspaces/exp-claim-preflight/plan.md` says what the merged collector (`.dev/eval-workspaces/exp-claim-preflight/collect.py`) does for every gap found while the collector was built, its change record lists each change with its reason, and a new fingerprint is on record before any real data is collected or scored.

## Constraints

- The only delivery file is `.dev/eval-workspaces/exp-claim-preflight/plan.md` ("the plan" below). `collect.py` and `test_collect.py` in the same folder are read and never changed. Nothing under `src/` or `.claude/` is touched.
- Group B of the Source (Tasks 3 to 7) is in scope. The Source makes it depend on the coordinator's word, and the coordinator gave it on 2026-12-26 at 22:16 UTC (message msg_28beca8aab1b): "ALL. Amend the plan for entries one, four, six, seven and eight of plan-faults.md too, so the new freeze matches the merged collector." Each of Tasks 3 to 7 changes its own lines only, so any one of them can be left out without touching Tasks 1 and 2.
- The coordinator's conditions, word for word: "each amended sentence says what the merged code does and nothing more (no new behaviour, no code change in this step); the change record lists every one of the changes with its reason and its plan-faults entry; state that no row was scored under the old freeze; the comment-list figure (8,503 at 22:10 UTC, about 570 a day, limit 20,000) goes into the record with the date by which part 03 must have collected or the limit must be raised."
- Before writing a sentence, read the function of `collect.py` the task names and write only what that function does. When the code and the wording given in a task disagree, the code wins and the difference is reported, not papered over.
- No pass number and no pass line changes: nothing in section 6 of the plan and nothing in "Rules for line 5" is edited.
- `plan_texts` in `collect.py` copies these parts of the plan word for word into reader case files: the "Claim moment (T)" line of section 1 ("Words used"), the first paragraph and the first nine bullets of section 3 (the label questions and rules), and the six fields of the answer form. None of these lines is changed, and no line is added to those sections.
- "plan-faults" means `.dev/tasks/done/TASK-WF-issue1673Part02O-20261226-003555/artifacts/plan-faults.md`; its nine entries are counted from the top. "the report" means `.dev/issues/1673/worker-spec/part02-plan-report.md`, section "Gaps of the frozen analysis plan of part 01".
- No commit, no upload to GitHub and no GitHub read or write. `.dev/tasks` is staged as usual; staging is not committing.
- The plan must keep its plain style: full sentences, no dash characters other than the hyphen, every term explained where it first appears.

## Phase 1: Amend the text

## Task 1: Amend the rules of sections 2 and 4 (four gaps of group A)

In the plan, make these four changes. Each adds or extends one sentence and removes nothing else.

- Gap (e) of the report, part 2.6, the paragraph that starts "To save labelling" (line 130). After the sentence "It is checked by reading 30 randomly chosen presumed-good claims." add what `draw` in `collect.py` does (its lines 2174 to 2209): the collector has no command that picks these 30 claims, and its `draw` command stops when a presumed-good claim carries a wasted label while any claim is still unread. Do not add a rule for how the 30 are picked.
- Text edited after the cutoff (P1 of the report), section 4, the "Collection date" bullet (line 200). Add one sentence: the title and body of an issue or of a pull request, and the words of every comment (F1), are shown as they read when they are collected, so an edit made after the cutoff is not undone. Confirm it first in `_pull_block`, `_timeline_block` (F1) and the function that builds Block 2 in `collect.py`.
- Branch names carry no creation date (P2 of the report, plan-faults entry 2), the same bullet. Add one sentence: no saved reply holds the date a branch was made, so a branch made after the cutoff still appears in Block 5 of a reader case file, while a pull request created after the cutoff has no entry in Block 4.
- A failed file read of a merge commit (plan-faults entry 9), part 8.2, the row `files_state` (line 317). Add: a failed file read of a merge commit, which part 2.5 skips, does not make the state `unreadable`; the commit list and the number of commits GitHub reports are still tested with every commit. Confirm it in `saved_commits`.

Acceptance criteria:
- `git diff -- .dev/eval-workspaces/exp-claim-preflight/plan.md` shows the four changes in part 2.6, in the "Collection date" bullet of section 4 and in the `files_state` row of part 8.2, and each new sentence matches the named function of `collect.py`.
- The sentence added to part 2.6 names no way of picking the 30 claims.
- No line of section 6, of "Rules for line 5" or of the parts `plan_texts` copies differs from `git show HEAD:.dev/eval-workspaces/exp-claim-preflight/plan.md`.

## Task 2: Amend the record and reader file parts of section 8 (three gaps of group A)

In the plan, make these three changes.

- "Never edited" cannot be recorded (gap (i) of the report), part 8.2, the row `text_last_edited` (line 315). Replace the description with what `last_text_change` in `collect.py` returns: the time of the last change of the title or body, which is the later of the last edit of the text and the last title change; a title and body that were never changed (F2) carry the creation time; `null` when it could not be read. The sentence of part 8.6 that says a `null` value counts as edited (line 382) stays as it is.
- The date of a commit on `integration` (plan-faults entry 3), part 8.4, the "Block 6" bullet of the fixed layout (line 337). Add: the date shown for a commit and compared with the cutoff is the committer date of the main-line (first-parent) commit that brought it into `integration`, so a commit written before the cutoff and brought in after it is left out. Confirm it in `integration_commits`.
- Which timed read of the open list enters the time of a case (plan-faults entry 5), part 8.7, the line that starts "Time of a case =" (line 397). After "one timed read of the open pull request list" add in brackets: the read of round 1, held as `open_pr_list` in `read_seconds` of every case; the read of round 2 is only recorded, as `open_pr_list_round2`. Confirm it in `derive`.

Acceptance criteria:
- `git diff` of the plan shows the three changes in the `text_last_edited` row of part 8.2, the "Block 6" bullet of part 8.4 and the "Time of a case" line of part 8.7, and each matches the named function.
- The paragraph above the block list in part 8.4 (the one that starts "Built by the collector in round 1") is unchanged.

## Task 3: State that merge commits do not count when a file list is tested as lost (group B, plan-faults entry 1)

In the plan, part 2.5, the bullet that starts "A pull request's file list is lost only when" (line 114): add that merge commits, which are skipped, do not count as remaining commits. In part 8.2, the row `files_state` (line 317), change "no commit in `commits` is dated at or before that case's T (2.5)" so that it says no commit in `commits` with at most one parent is dated at or before that case's T. Confirm both in `files_for_case` of `collect.py`. The wording of "Rules for line 5" is not edited.

Acceptance criteria:
- `git diff` of the plan shows both changes, and they match `files_for_case` (merge commits and commits written after T are left out first; when nothing is left the list is lost for that case).
- The lines under "Rules for line 5" are unchanged.

## Task 4: State that the collector does not fetch `integration` (group B, plan-faults entry 4)

In the plan, part 2.7, the "Round 1" bullet under "There are two collection rounds" (line 149): add what `round1` in `collect.py` does. It never fetches and never changes the repository; it reads the local `origin/integration`, reads the tip of `integration` as GitHub reports it, saves both tips in `raw/integration-tips.json`, and stops with an error when that read fails or the two tips differ.

Acceptance criteria:
- `git diff` of the plan shows the addition in the "Round 1" bullet, and it matches `round1` and `TIPS_FILE` in `collect.py`.
- The addition describes no step of the person who runs the collector.

## Task 5: State when a failed pull request read flags a case (group B, plan-faults entry 6)

In the plan, part 2.5, add one bullet after the bullet that starts "Every list is read to its last page" (line 115): a failed read of a pull request that was created after T is not a needed fact and sets no failed-read flag (`pr_list`) for the case; a pull request whose creation time is unknown, or equal to T, still sets it. Confirm it in `derive` of `collect.py`. Part 2.4 (the decision steps) is not edited.

Acceptance criteria:
- `git diff` of the plan shows one new bullet in part 2.5 that matches `derive`.
- Steps 1 to 7 of part 2.4 are unchanged.

## Task 6: Name the comments of a related pull request in Block 4 (group B, plan-faults entry 7)

In the plan, part 8.4, the "Block 4" bullet of the fixed layout (line 335): add that under a `Comments:` line the block shows the comments of the pull request dated at or before the cutoff, that a comment without a date is named as missing and its words are not shown, and that review texts and line comments on code are not shown. Confirm it in `_pull_block` of `collect.py`.

Acceptance criteria:
- `git diff` of the plan shows the addition in the "Block 4" bullet, and it matches `_pull_block`.

## Task 7: Name the author of a related pull request in Block 4 (group B, plan-faults entry 8)

Depends on: Task 6

In the plan, the same "Block 4" bullet: add that one line `Author: <login>` stands before the title of each related pull request whose read succeeded, that a deleted account gives `Author: unknown`, and that the author is not a field of a `prs.jsonl` line. Confirm it in `_pull_block` of `collect.py`.

Acceptance criteria:
- `git diff` of the plan shows the addition in the "Block 4" bullet, and it matches `_pull_block`.
- The field table of part 8.2 gains no row.

## Phase 2: Record the change and freeze again

## Task 8: Write the change record and name the new fingerprint holder

Depends on: Task 1, Task 2, Task 3, Task 4, Task 5, Task 6, Task 7

In the plan, section "Status of this plan":

- First paragraph (line 15): the current fingerprint is the single line of `artifacts/plan.sha256` in the task package this plan file sits in (use the name of this package's folder), the package that made the latest change; keep the name of the package the plan was first written from, `TASK-WF-subIssue1855Part-20261225-155530`, and say that its `artifacts/plan.sha256` keeps the earlier fingerprint.
- Under "Plan changes" add one entry dated 2026-12-26, after the entry of 2026-12-25, in the same form (a lettered or dashed sub-list, never numbered lines in this task file, but the plan itself may number its parts as the earlier entry does). It states: the owner allowed the change in chat on 2026-12-26 at 22:03 UTC with the words "B4 - yes", in answer to the coordinator's question whether the frozen plan may be amended for the gaps found and then frozen again; the reason is that building the collector (part 02, pull request 1923) showed places where the plan was silent or disagreed with itself; the fingerprint before this change was sha256 `b535e15be2703fc62e33cd682828a5fdf3aa3d2e396f77b258d01ac1b6fb2cce`; no row was scored and no real data was collected under that fingerprint; no pass number and no pass line changed; `collect.py` did not change.
- The entry lists every gap that Tasks 1 to 7 closed (twelve when all tasks ran), each with the part or parts of the plan it changed, its reason in one sentence and its plan-faults entry number, or "no plan-faults entry (part 02 report)" for gaps (e), (i) and the text edited after the cutoff. A task that was left out is not listed.
- The entry ends with the comment list figure: the comment list that round 1 reads (every issue and pull request comment last updated since 2026-11-04, from which the claim comments are picked) (F3) held 8,503 comments on 2026-12-26 at 22:10 UTC, it grows by about 570 a day, and the collector reads at most 20,000 (`COMMENT_PAGES = 200` in `collect.py`, 100 comments a page); so round 1 of part 03 must run by 2027-01-15, or the limit must be raised first, which is a collector change and a new plan change.

Acceptance criteria:
- The new entry names the owner's words with date and time, the old sha256, the sentence that no row was scored and no real data was collected under it, and one line per change with its reason and its plan-faults entry.
- Every change `git diff` of the plan shows outside the section "Status of this plan" belongs to one listed gap, and every listed gap has such a change.
- The entry holds the figures 8,503, about 570 a day, 20,000 and the date 2027-01-15.
- `uv run python -c "import sys; sys.path.insert(0, '.dev/eval-workspaces/exp-claim-preflight'); import collect; print(len(collect.plan_texts('.dev/eval-workspaces/exp-claim-preflight/plan.md')['labels']))"` prints a number and raises no error.

## Task 9: Write the new fingerprint, prove the collector still reads the plan, and write the change list

Depends on: Task 8

After the last edit of the plan:

- Write the output of `sha256sum .dev/eval-workspaces/exp-claim-preflight/plan.md`, run from the repository root, as the single line of `./artifacts/plan.sha256`.
- Write `./artifacts/change-list.md` for the coordinator: the old and the new sha256, one line per change (part of the plan, the old wording in short, the new wording, the reason, the plan-faults entry), the comment list figure and date of Task 8, and a short list of what was left out on purpose: no rule for picking the 30 presumed-good claims was added, "Rules for line 5" was not reworded, and the fetch before round 1 stays a step of whoever runs part 03.
- Write `./artifacts/t9-checks.md`: the result of each check named in the criteria below.

Acceptance criteria:
- `sha256sum -c .dev/tasks/to-do/<this package>/artifacts/plan.sha256`, run from the repository root, answers `OK`; and it answers `FAILED` for a copy of the plan in a temporary folder with one character changed (checked with a copy of the fingerprint line that names the copy).
- `collect.plan_texts` gives the same result for the amended plan and for the text of `git show HEAD:.dev/eval-workspaces/exp-claim-preflight/plan.md` saved to a temporary file.
- `uv run pytest .dev/eval-workspaces/exp-claim-preflight/ -q` ends with 343 passed.
- `git status --short` shows `plan.md` as the only changed tracked file outside `.dev/tasks`, and `git diff --stat` names neither `collect.py` nor `test_collect.py`.
- `./artifacts/change-list.md` lists the same changes as the "Plan changes" entry of Task 8, and the record of this task in `progress.md` names `artifacts/plan.sha256`.
