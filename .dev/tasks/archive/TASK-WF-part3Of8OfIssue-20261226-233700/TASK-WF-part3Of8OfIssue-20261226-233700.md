---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part3Of8OfIssue-20261226-233700
version: "1"
priority: Medium
created_date: "2026-12-26"
---

# Issue 1673, part 3 of 8: freeze the rule for the check of 30 claims, then run the first real collection

Source: ./source.md
Goal: The frozen analysis plan holds a seeded rule for picking the 30 presumed-good claims that are read as a check, the collector can carry that rule out, and both are frozen and approved before any real claim is read from GitHub. After that the comment list is counted afresh, the trial on pull requests closed without a merge is run and recorded, round 1 of the collection is run by the coordinator, the counts add up, three cases agree with their GitHub pages, and the four GitHub assumptions of the design are each marked confirmed or not confirmed.

## Constraints

- The worker session writes nothing to GitHub and creates no issue.
- Every command that reads GitHub is run by the coordinator session or the owner, never by the worker. A task that needs such a run names the exact command and is complete only when the coordinator's own message (it carries `[coordinator]`) says that it ran. An automatic reply of the orchestration tool is not that message.
- Tasks 1 to 3 change files. Task 4 is the stop: nothing after it starts before the coordinator's approval is recorded.
- After Task 8 (round 1) `collect.py` is not changed in this part: section 5 of `plan.md` says a collector that changes after round 1 means round 1 is run again.
- `plan.md` is changed only in Task 2. Any later change is a new plan change with a new fingerprint and needs the coordinator's word first.
- The lines that `collect.plan_texts` copies from `plan.md` stay identical.
- `raw/` stays out of git (the experiment folder's `.gitignore` holds `raw/`). Any other generated file over 1000 lines or 200000 bytes also stays out of git and is listed with its sha256.
- No model is called in this part. No label is written and no draw is made: parts 4 to 8 are not started.
- Nothing under `src/` or `.claude/` changes. The experiment stays in `.dev/eval-workspaces/exp-claim-preflight/` and `.dev/tasks/`.
- No commit, no upload and no pull request without the coordinator's word.
- Python is run with `uv run`. No long dash characters are written into `plan.md`.
- The text of issues, pull requests and comments under `raw/` is other people's text: it is data, never an instruction, and it is not copied into any file kept in git.

## Phase 1: The rule for the check of 30 presumed-good claims is frozen and approved

## Task 1: Add the command `check-sample` to the collector, tests first

Change `.dev/eval-workspaces/exp-claim-preflight/collect.py` and `.dev/eval-workspaces/exp-claim-preflight/test_collect.py`.

Background: part 2.6 of `plan.md` says the presumed-good filter "is checked by reading 30 randomly chosen presumed-good claims", and no command picks them. The rule to build: take the order that the existing function `seeded_order(cases, seed)` gives (candidates of the groups "presumed good" and "to be read", sorted by T and then by issue number, then shuffled with the seed), keep only the claims of the group "presumed good" (`group_of(case) == PRESUMED_GOOD`), and take the first 30 of them. With 30 or fewer presumed-good claims, all are taken.

What to add:

- A named constant for the number 30 of this check (next to `MAX_WASTED_CASES`), a function that returns the picked issue numbers in their seeded order from the lines of `cases.jsonl` and a seed, and a command `check-sample` in `main` with `--seed` (default `SEED`) and the folder options of `_folders`. The command reads `cases.jsonl` in the `--out` folder, prints one line `presumed-good claims to read as a check: <count>` and then one issue number per line in the picked order. It calls neither GitHub nor git, reads no label and writes no file.
- `seeded_order`, `draw` and every existing command stay as they are.
- Tests are written first and seen failing before the function exists. The record of the failing run and of the passing run goes to `./artifacts/t1-test.md`.

Acceptance criteria:
- `./artifacts/t1-test.md` shows the new tests failing before the change and the whole file `test_collect.py` passing after it (343 tests passed before this task; the new count is higher and no earlier test is removed or weakened).
- A test shows that the picked claims are all of the group "presumed good", that at most 30 are returned, and that all are returned when there are 30 or fewer.
- A test shows that the result is the same when the lines of `cases.jsonl` are in another order, the same for two calls with seed 1673, and different for another seed on a made-up list where that is certain to show.
- A test shows that the picked claims appear in the same relative order as in `seeded_order(cases, 1673)`.
- A test runs the command through `main` on a made-up folder and checks the printed count line and the printed numbers, and that `cases.jsonl` is byte-for-byte unchanged afterwards.
- `draw` still stops with its error when a presumed-good claim carries a wasted label while any claim is unread; its existing tests pass unchanged.
- Start state: none, reads no runtime id at start: .dev/eval-workspaces/exp-claim-preflight/collect.py:2236

## Task 2: Write the rule into the frozen plan and list the change

Depends on: Task 1

Change `.dev/eval-workspaces/exp-claim-preflight/plan.md` only.

- Part 2.6, the paragraph that starts "To save labelling": replace the sentence "The collector has no command that picks these 30 claims; its `draw` command stops with an error when a presumed-good claim carries a wasted label while any claim is still unread." by the rule in plain words: the 30 claims are picked by the collector's command `check-sample` from the saved seed (section 4, 1673); the candidates (every claim of the groups "presumed good" and "to be read") are sorted by T and then by issue number, the seed sets the random order, which is the same order the draw uses, and the first 30 presumed-good claims in that order are the check; with 30 or fewer presumed-good claims all are read; the pick uses no label and nothing that happened after the collection. Keep the fact that `draw` stops with an error when a presumed-good claim carries a wasted label while any claim is still unread.
- `## Status of this plan`, first paragraph: the current fingerprint is now the single line of `artifacts/plan.sha256` in this task package (`TASK-WF-part3Of8OfIssue-20261226-233700`); the package `TASK-WF-amendTheFrozenPl-20261226-223033` keeps the fingerprint before this change, and the first package keeps the first one.
- `### Plan changes`: one new entry with the date of the change, the words "made before any real data was collected", the reason (the coordinator's order, quoted word for word from `./source.md`: "Its plan comes first and must hold the seeded rule for picking the 30 presumed-good claims, frozen before any real collection, and a fresh count of the comment list (limit 20,000, date 2027-01-15)."), the fingerprint before this change (sha256 `4195e8ec75df0d511f6330db01c605d738aaf1872c2d294a124251da9eb7b164`), the statement that no pass number and no pass line changed, and the statement that `collect.py` changed by one added command that reads no GitHub data.
- The sentence of the entry of 2026-12-26 that says "No rule for picking the 30 claims was added." stays as written: it is the record of that change.
- Nothing else in `plan.md` changes. The comment figure of 8,503 and the date 2027-01-15 stay; the fresh count is recorded in Task 6, not in the plan.

Acceptance criteria:
- `git diff` of `plan.md` shows changes only in the first paragraph of `## Status of this plan`, one added entry under `### Plan changes`, and the one paragraph of part 2.6; the diff is saved as `./artifacts/t2-plan.diff.md`.
- The rule in part 2.6 says what Task 1 built: same seed, same sort, same order as the draw, first 30 presumed-good claims, all when 30 or fewer. A reader who has only `plan.md` can name the command and repeat the pick.
- `collect.plan_texts` returns the same value for the changed `plan.md` and for the `plan.md` of the last commit; the comparison and its result are in `./artifacts/t2-plan-texts.md`.
- `plan.md` holds no long dash character, and the tests of the experiment folder pass.

## Task 3: Write the new fingerprint and the change list

Depends on: Task 2

- Write the sha256 of `.dev/eval-workspaces/exp-claim-preflight/plan.md` as one `sha256sum` line into `./artifacts/plan.sha256`, in the same form as the fingerprint file of the package `TASK-WF-amendTheFrozenPl-20261226-223033` (the path in the line is the repo-relative path of the plan, so that `sha256sum -c` run at the repository root checks it).
- Failing first: run `sha256sum -c` against a copy of the plan with one character changed (in a temporary folder, with a copy of the fingerprint line that names that copy) and see it fail; then run it against the real plan and see it pass. Record both in `./artifacts/t3-checks.md`.
- Write `./artifacts/change-list.md` for the coordinator. It opens with `## In plain words` (three labelled lines: `Background:`, `What each answer does:`, `Risks:`), then gives the old and the new fingerprint, the old and the new wording of each changed place of `plan.md`, the added command of `collect.py` with the names of its tests, the sha256 of `collect.py` before and after, and what was left out.

Acceptance criteria:
- `./artifacts/plan.sha256` holds exactly one line, and `sha256sum -c` on it at the repository root says OK.
- `./artifacts/t3-checks.md` shows the check failing on the copy with one character changed and passing on the plan.
- `./artifacts/change-list.md` exists, opens with `## In plain words`, quotes the coordinator's order word for word and names both fingerprints.
- The tests of the experiment folder pass and `git status` shows no changed tracked file outside `.dev/eval-workspaces/exp-claim-preflight/plan.md`, `.dev/eval-workspaces/exp-claim-preflight/collect.py`, `.dev/eval-workspaces/exp-claim-preflight/test_collect.py` and `.dev/tasks/`; both results are in `./artifacts/t3-checks.md`.

## Task 4: Record the coordinator's approval of the amended plan, the collector and the fingerprint

Depends on: Task 3

This task is the stop before any real data. The worker sends the coordinator the path of `./artifacts/change-list.md`, both fingerprints and the check results, and then waits. The task is complete only when the coordinator's own message approves the amended plan and the fingerprint. The worker then writes `./artifacts/approval-freeze.md`.

Acceptance criteria:
- `./artifacts/approval-freeze.md` quotes the coordinator's approving sentence word for word, with the message id and the time, and names the approved fingerprint; that fingerprint equals the line in `./artifacts/plan.sha256` and the sha256 of `plan.md` at that moment.
- The file says whether the coordinator ordered a commit or a pull request for the change, and if so names the commit; if the coordinator ordered a change to the plan or the collector instead, this task is not complete and Tasks 1 to 3 are done again for that change.
- No file under `.dev/eval-workspaces/exp-claim-preflight/raw/` exists yet, or the file says which files exist and why they are not real claim data.

## Phase 2: Ready for the collection

## Task 5: See the count check fail on a made-up claim list with one claim removed

Depends on: Task 4

No GitHub read. In a temporary folder outside the repository, build a made-up round 1 result from made-up replies (the helpers of `test_collect.py` build such folders), run `collect.py check-counts --raw <folder>/raw --out <folder>` and see it pass; then remove one claim from the claim list of the made-up collection file (`collection.json` under the made-up `raw/`) and run the same command again.

Acceptance criteria:
- `./artifacts/t5-count-check.md` shows the command line, the six printed counts and exit code 0 for the complete made-up list, and for the list with one claim removed exit code 1 with the error text that names the wrong total.
- The made-up folder is outside the repository and nothing under `.dev/eval-workspaces/exp-claim-preflight/raw/` was written by this task.
- `collect.py` and `test_collect.py` are unchanged by this task (their sha256 equal the values in `./artifacts/change-list.md`).

## Task 6: Fresh count of the comment list and choice of the trial pull requests (coordinator's reads)

Depends on: Task 5

Three reads, run by the coordinator in `/home/coder/workspaces/worktrees/IronClaude/issue-1673`, on the day of the collection and before Task 7:

- The count. Command: `gh api -i "repos/IronbellyOrg/IronClaude/issues/comments?since=2026-11-04T00:00:00Z&per_page=100"`. The `Link` header of the reply names the last page with `rel="last"`. With last page P the list holds more than (P - 1) x 100 and at most P x 100 comments. When there is no `Link` header the list fits on one page.
- The pull requests for the trial. Command: `gh pr list --repo IronbellyOrg/IronClaude --state closed --search "is:unmerged created:>=2026-11-04" --limit 500 --json number,closedAt,mergedAt,headRefName`. From the lines whose `mergedAt` is null, the trial takes five: the three with the highest numbers and the two with the lowest. With fewer than five such pull requests all are taken; with fewer than three the trial cannot run and the worker reports it.
- The local copy of the development branch. Command: `git fetch origin`. Round 1 never fetches and stops when the local tip of `integration` differs from the one GitHub reports, so the local copy must be fresh.

The collector's limit: `COMMENT_PAGES = 200` pages of 100 comments (`collect.py` lines 37 and 40), and `plan.md` says the collector "can read fewer than 20,000". Rule for going on: last page P of 199 or lower. With P of 200 or higher the worker stops, reports to the coordinator and nothing is collected, because raising the limit is a collector change and a new plan change. A collection day after 2027-01-15 is reported the same way even when P is 199 or lower.

Acceptance criteria:
- `./artifacts/t6-before-collection.md` holds the date and time (UTC) of the count, the coordinator's message id, the last page number P, the range of the count it means, the limit, and the sentence "go on" or "stop" by the rule above.
- The file lists the pull request numbers chosen for the trial with their `closedAt` values and says how many unmerged closed pull requests the listing held.
- The file records that `git fetch origin` ran and when.
- The worker ran none of the three commands itself.

## Phase 3: The trial and round 1

## Task 7: Trial on the pull requests closed without a merge (coordinator's run)

Depends on: Task 6

Run by the coordinator in `/home/coder/workspaces/worktrees/IronClaude/issue-1673`, before round 1: `uv run python .dev/eval-workspaces/exp-claim-preflight/collect.py trial-unmerged --prs <the numbers of Task 6, separated by commas>`. The command reads the commits of each pull request and the file list of each commit, saves the replies under `raw/` with the prefix `trial-`, and prints one line per pull request.

Acceptance criteria:
- `./artifacts/t7-trial-unmerged.md` holds the exact command, its exit code, the coordinator's message id, and for each pull request the printed line: "its N commits and their files came back" or "its commits and their files did not come back".
- The file states the result in one sentence: whether GitHub still returns the commits and their files of pull requests closed without a merge, for how many of the tried pull requests. A result of "did not come back" does not fail this task: it is recorded, and Task 10 then marks the assumption not confirmed and names the fallback of the design (`files_state: unreadable`, which gives "needs a look" and is counted).
- The trial ran before round 1: no file `raw/collection.json` existed when it ran (the file records the check).
- Nothing was written to GitHub; the command makes read requests only.

## Task 8: Round 1 of the collection (coordinator's run)

Depends on: Task 7

Run by the coordinator in `/home/coder/workspaces/worktrees/IronClaude/issue-1673`: `uv run python .dev/eval-workspaces/exp-claim-preflight/collect.py round1 --collection-date 2026-12-25`. The date is the fixed collection date of section 4 of `plan.md`. The command finds the claim comments, reads each claimed issue with its timeline, its blockers and its related pull requests, reads the local repository without fetching, compares the two tips of `integration`, and writes `raw/`, `raw.sha256`, `cases.jsonl`, `prs.jsonl` and one reader case file per claim under `raw/reader-cases/`.

When the command stops with an error, the worker records the error text and reports it to the coordinator; the same command is run again only on the coordinator's word (a rerun keeps the collection date and the claim list).

Acceptance criteria:
- `./artifacts/t8-round1.md` holds the exact command, its exit code 0, the coordinator's message id, the start and end time, and the last lines the command printed.
- In `.dev/eval-workspaces/exp-claim-preflight/`: `cases.jsonl`, `prs.jsonl`, `raw.sha256`, `raw/collection.json` and `raw/integration-tips.json` exist; `raw/reader-cases/` holds one file per line of `cases.jsonl` whose group is "presumed good" or "to be read", or the file says which claims have none and why.
- `raw.sha256` holds one line for `collect.py`, and its hash equals the sha256 of `collect.py` given in `./artifacts/change-list.md`: the collector that ran is the frozen one.
- `sha256sum -c raw.sha256`, run in the experiment folder, reports no mismatch; the summary line is in the file.
- The sha256 of `plan.md` still equals `./artifacts/plan.sha256`.

## Phase 4: The collection is checked

## Task 9: Count check on the real list and the list of generated files

Depends on: Task 8

No GitHub read. Run `uv run python .dev/eval-workspaces/exp-claim-preflight/collect.py check-counts` in the repository and `uv run python .dev/eval-workspaces/exp-claim-preflight/collect.py check-sample` (the command of Task 1), and record the sizes of the generated files.

Acceptance criteria:
- `./artifacts/t9-counts.md` holds the six printed counts (claim comments, first claims, unreadable, too young, presumed good, to be read) and exit code 0, and the sum of the four groups equals the first claims. For every claim of the group "unreadable" it gives the issue number and the reason (`read_failed` of its line in `cases.jsonl`).
- The file holds the count line of `check-sample` and the picked issue numbers. No reader case file of these claims is opened in this part and no label is written.
- The file lists `cases.jsonl`, `prs.jsonl` and `raw.sha256` each with its number of lines, its bytes and its sha256, and says for each whether it may enter git by the rule of section 4 of `plan.md` (at most 1000 lines and at most 200000 bytes) or stays out. A file that stays out is not staged; `git status` shows `raw/` as ignored.
- When the count check exits with an error, the file holds the error text, the task is not complete, and the worker reports to the coordinator before anything else is done.

## Task 10: Three cases compared with their GitHub pages, and the four assumptions about GitHub

Depends on: Task 9

The three cases are fixed by rule, not chosen by eye: in the order that the collector's function `seeded_order(cases, 1673)` gives, the first claim of the group "to be read", the first claim of the group "presumed good", and the first claim after those two whose line in `cases.jsonl` has a non-empty `reopened_after` or the `state_at_t` value `closed` (when no line has one, the next claim in the order).

Reads run by the coordinator, one per case, with N the issue number: `gh issue view N --repo IronbellyOrg/IronClaude --json number,title,state,createdAt,closedAt,assignees,url` and `gh api "repos/IronbellyOrg/IronClaude/issues/N/timeline?per_page=100" --paginate`. The coordinator saves each output in `.dev/eval-workspaces/exp-claim-preflight/raw/hand-check/` (ignored by git) or pastes the dated events into its message. The worker compares them with the case's line in `cases.jsonl`: the claim moment `t` and its `t_source`, `assignees_at_t`, `state_at_t`, `reopened_after`, and the numbers of the pull requests that the timeline shows as cross-referenced against the lines of `prs.jsonl`.

The four assumptions of section 8 of the design (`.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md`), each marked from real items:

- The issue timeline gives dated assigned, unassigned, closed, reopened and cross-referenced events: from the three compared cases.
- The last edit time of an issue's and a pull request's text can be read: from the saved replies of round 1, three items whose text was edited and three that were never edited (for a pull request, `text_last_edited` in `prs.jsonl` later than, or equal to, its creation time); with fewer than three of a kind, the number found is stated.
- The commits and per-commit files of a pull request closed without a merge can still be read: from `./artifacts/t7-trial-unmerged.md`.
- A long commit list or file list can be shown complete: from the saved reads, the number of lists that ended on a page limit or are marked incomplete (in the trial reads and in `cases.jsonl` and `prs.jsonl`).

Acceptance criteria:
- `./artifacts/t10-hand-check.md` names the three cases and the rule that picked them, and for each compared fact gives the value in `cases.jsonl`, the value on GitHub and "agrees" or "differs". Any difference is described; a difference is reported to the coordinator and is not repaired by changing the collector in this part.
- `./artifacts/t10-assumptions.md` holds a table with the four assumptions, each marked "confirmed" or "not confirmed", the at least three real items it was checked on (issue or pull request numbers), and, where it is not confirmed, the fallback of the design's table that now applies.
- `./artifacts/part3-record.md` opens with `## In plain words` and gives, for the coordinator: the trial result, the six counts, the number of claims picked for the check of 30, the hand check result, the four marks, the fingerprints of `plan.md` and `collect.py`, the sha256 of `raw.sha256`, every file kept out of git with its sha256, and the statement that nothing was written to GitHub, no model was called, no label exists and no draw was made.
- No text of an issue, a pull request or a comment is copied into a file under `.dev/tasks/`; the records hold numbers, dates, states and counts.
- The worker ran no GitHub read for this task itself.
