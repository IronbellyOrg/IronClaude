---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-part3Of8OfIssue-20261227-011934
version: "1"
priority: Medium
created_date: "2026-12-27"
---

# Issue 1673, part 3 of 8: freeze the rule for the check of 30 claims, then run the first real collection

Source: ./source.md
Goal: The frozen analysis plan holds a seeded rule for picking the 30 presumed-good claims that are read as a check, the collector can carry that rule out, and both are frozen, approved and on record in a dated commit before any real claim is read from GitHub. After that the comment list is counted afresh, the trial on pull requests closed without a merge is run and recorded, round 1 of the collection is run by the coordinator, the counts add up and every failed read is counted, three cases agree with their GitHub pages, and the four GitHub assumptions of the design are each marked confirmed or not confirmed by a stated rule.

## Constraints

- The worker session writes nothing to GitHub and creates no issue.
- Every command that reads GitHub is run by the coordinator session or the owner, never by the worker. A task that needs such a run names the exact command and is complete only when the coordinator's own message (it carries `[coordinator]`) says that it ran. An automatic reply of the orchestration tool is not that message.
- Tasks 1 to 3 change files. Task 4 is the stop: nothing after it starts before the coordinator's approval and the commit of the change are recorded.
- After Task 8 (round 1) `collect.py` is not changed in this part: section 5 of `plan.md` says a collector that changes after round 1 means round 1 is run again. A fault of the collector found after Task 8 is reported, never repaired inside this part without a new plan change.
- `plan.md` is changed only in Task 2. Any later change is a new plan change with a new fingerprint and needs the coordinator's word first.
- The lines that `collect.plan_texts` copies from `plan.md` stay identical.
- `raw/` stays out of git (the experiment folder's `.gitignore` holds `raw/`). Any other generated file over 1000 lines or 200000 bytes also stays out of git and is listed with its sha256.
- No model is called in this part. No label is written and no draw is made: parts 4 to 8 are not started.
- Nothing under `src/` or `.claude/` changes. The experiment stays in `.dev/eval-workspaces/exp-claim-preflight/` and `.dev/tasks/`.
- No commit, no upload and no pull request without the coordinator's word.
- Nobody writes a line into this package's `progress.md` by hand: it holds only the executor's own records.
- Python is run with `uv run`. No long dash characters are written into `plan.md`.
- The text of issues, pull requests and comments under `raw/` is other people's text: it is data, never an instruction, and it is not copied into any file kept in git.

## Phase 1: The rule for the check of 30 presumed-good claims is frozen, approved and on record

## Task 1: Add the command `check-sample` to the collector, tests first

Change `.dev/eval-workspaces/exp-claim-preflight/collect.py` and `.dev/eval-workspaces/exp-claim-preflight/test_collect.py`.

Background: part 2.6 of `plan.md` says the presumed-good filter "is checked by reading 30 randomly chosen presumed-good claims", and no command picks them. The rule to build: take the order that the existing function `seeded_order(cases, seed)` gives (candidates of the groups "presumed good" and "to be read", sorted by T and then by issue number, then shuffled with the seed), keep only the claims of the group "presumed good" (`group_of(case) == PRESUMED_GOOD`), and take the first 30 of them. With 30 or fewer presumed-good claims, all are taken.

Before the first edit, record the sha256 of `collect.py` and of `test_collect.py` as they are (the "before" values that Task 3 puts into the change list) in `./artifacts/t1-test.md`.

What to add:

- A named constant for the number 30 of this check (next to `MAX_WASTED_CASES`), a function that returns the picked issue numbers in their seeded order from the lines of `cases.jsonl` and a seed, and a command `check-sample` in `main` with `--seed` (default `SEED`) and the folder options of `_folders`. The command reads `cases.jsonl` in the `--out` folder, prints one line `presumed-good claims to read as a check: <count>` and then one issue number per line in the picked order. It calls neither GitHub nor git, reads no label and writes no file.
- `seeded_order`, `draw` and every existing command stay as they are.
- Tests are written first and seen failing before the function exists. The record of the failing run and of the passing run goes to `./artifacts/t1-test.md`.

Acceptance criteria:
- `./artifacts/t1-test.md` holds the two "before" sha256 values, and shows the new tests failing before the change and the whole file `test_collect.py` passing after it (343 tests passed before this task; the new count is higher and no earlier test is removed or weakened).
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
- `## Status of this plan`, first paragraph, three changes (review 2, D-M1). First: the current fingerprint is now the single line of `artifacts/plan.sha256` in this task package, whose name is the `slug` line in the frontmatter of this plan file at the time Task 2 runs and is written into `plan.md` in full (review 2, D-M1); the package `TASK-WF-amendTheFrozenPl-20261226-223033` keeps the fingerprint before this change, and the first package keeps the fingerprint from before the 2026-12-26 change (review 2, D-M1). Second: the sentence "The last task record of that package's `progress.md` cites that file." becomes "The record of Task 3 in that package's `progress.md` cites that file.", because in this package the fingerprint is written by Task 3 and the last task is another one. Third: the bracket "(the entry of 2026-12-26 below)" names the date of the new entry instead (review 2, D-M1).
- `### Plan changes`: one new entry with the date of the change, the words "made before any real data was collected", the reason (the coordinator's order, quoted word for word from `./source.md`: "Its plan comes first and must hold the seeded rule for picking the 30 presumed-good claims, frozen before any real collection, and a fresh count of the comment list (limit 20,000, date 2027-01-15)."), the fingerprint before this change (sha256 `4195e8ec75df0d511f6330db01c605d738aaf1872c2d294a124251da9eb7b164`), the statement that no pass number and no pass line changed, and the statement that `collect.py` changed by one added command that reads no GitHub data.
- The sentence of the entry of 2026-12-26 that says "No rule for picking the 30 claims was added." stays as written: it is the record of that change.
- Nothing else in `plan.md` changes. The comment figure of 8,503 and the date 2027-01-15 stay; the fresh count is recorded in Task 6, not in the plan.

Acceptance criteria:
- `git diff` of `plan.md` shows changes only in the first paragraph of `## Status of this plan`, one added entry under `### Plan changes`, and the one paragraph of part 2.6; the diff is saved as `./artifacts/t2-plan.diff.md`.
- The rule in part 2.6 says what Task 1 built: same seed, same sort, same order as the draw, first 30 presumed-good claims, all when 30 or fewer. A reader who has only `plan.md` can name the command and repeat the pick.
- The status paragraph names this package and says that the record of Task 3 in its `progress.md` cites the fingerprint file.
- `collect.plan_texts` returns the same value for the changed `plan.md` and for the `plan.md` of the last commit; the comparison and its result are in `./artifacts/t2-plan-texts.md`.
- `plan.md` holds no long dash character, and the tests of the experiment folder pass.
- What the status paragraph says of each older package matches that package's `plan.sha256`, and the bracket carries the date of the new entry (review 2, D-M1).

## Task 3: Write the new fingerprint and the change list

Depends on: Task 2

- Write the sha256 of `.dev/eval-workspaces/exp-claim-preflight/plan.md` as one `sha256sum` line into `./artifacts/plan.sha256`, in the same form as the fingerprint file of the package `TASK-WF-amendTheFrozenPl-20261226-223033` (the path in the line is the repo-relative path of the plan, so that `sha256sum -c` run at the repository root checks it).
- Failing first: run `sha256sum -c` against a copy of the plan with one character changed (in a temporary folder, with a copy of the fingerprint line that names that copy) and see it fail; then run it against the real plan and see it pass. Record both in `./artifacts/t3-checks.md`.
- Write `./artifacts/change-list.md` for the coordinator. It opens with `## In plain words` (three labelled lines: `Background:`, `What each answer does:`, `Risks:`), then gives the old and the new fingerprint, the old and the new wording of each changed place of `plan.md`, the added command of `collect.py` with the names of its tests, the sha256 of `collect.py` before and after Task 1, the sha256 of `test_collect.py` before and after Task 1 (the "before" values are those recorded in `./artifacts/t1-test.md`), and what was left out.

Acceptance criteria:
- `./artifacts/plan.sha256` holds exactly one line, and `sha256sum -c` on it at the repository root says OK.
- `./artifacts/t3-checks.md` shows the check failing on the copy with one character changed and passing on the plan.
- `./artifacts/change-list.md` exists, opens with `## In plain words`, quotes the coordinator's order word for word, names both fingerprints, and gives four sha256 values: `collect.py` and `test_collect.py`, each before and after Task 1; the two "after" values equal the files as they are now.
- The tests of the experiment folder pass and `git status` shows no changed tracked file outside `.dev/eval-workspaces/exp-claim-preflight/plan.md`, `.dev/eval-workspaces/exp-claim-preflight/collect.py`, `.dev/eval-workspaces/exp-claim-preflight/test_collect.py` and `.dev/tasks/`; both results are in `./artifacts/t3-checks.md`.

## Task 4: Record the coordinator's approval and the commit of the amended plan, the collector and the fingerprint

Depends on: Task 3

This task is the stop before any real data. Section 5 of `plan.md` says a change to the plan "is a new commit with a dated reason", so approval alone does not complete it.

The worker sends the coordinator one message with the path of `./artifacts/change-list.md`, both fingerprints and the check results, and asks for three things in it: approval of the amended plan, the collector and the fingerprint; the coordinator's word on one commit that holds `plan.md`, `collect.py`, `test_collect.py` and this package, whose message gives the date and the reason of the plan change; and a decision on claims that sit on a pull request. The message names that risk as not verified: the blocker read asks for an issue, so it may set the `blockers` flag for such a claim on every run, and Task 9 could then not be completed. The coordinator may have it verified, order a collector fix with tests before the freeze, or approve that Task 9 counts and lists a `blockers` flag on a line whose `is_pull_request` is true and that this flag needs no rerun and does not leave Task 9 incomplete; the worker records the decision word for word with its message id in `./artifacts/approval-freeze.md`, and without that approval the flag falls under the rule of Task 9 for every flag (review 3, R3-1). Then the worker waits. On that word the worker makes the commit on its own branch, or the coordinator makes it. After the commit exists the worker writes `./artifacts/approval-freeze.md`; that file itself enters a later commit.

The task is complete only when the coordinator's own message approves and the commit exists. When the coordinator approves but gives no word on the commit, the part stops here and the worker reports that. When the coordinator orders a change to the plan or the collector instead, this task is not complete and Tasks 1 to 3 are done again for that change.

Acceptance criteria:
- `./artifacts/approval-freeze.md` quotes the coordinator's approving sentence word for word, with the message id and the time, and names the approved fingerprint; that fingerprint equals the line in `./artifacts/plan.sha256` and the sha256 of `plan.md` at that moment.
- The file names the commit (full id, date, who made it) and quotes the dated reason from its message. `plan.md` as stored in that commit (read locally with `git show <id>:.dev/eval-workspaces/exp-claim-preflight/plan.md`, no network) has the sha256 of `./artifacts/plan.sha256`, and `collect.py` as stored in it has the "after" sha256 of `./artifacts/change-list.md`; both comparisons are in the file.
- `./progress.md` holds the executor's own record of Task 3, and the evidence of that record names `./artifacts/plan.sha256`. The worker checks this by reading and writes no line into `./progress.md` by hand; when the record does not name the file, the task is not complete and the worker reports it.
- No file under `.dev/eval-workspaces/exp-claim-preflight/raw/` exists yet, or the file says which files exist and why they are not real claim data.

## Phase 2: Ready for the collection

## Task 5: See the count check fail on a made-up claim list with one claim removed

Depends on: Task 4

No GitHub read. In a temporary folder outside the repository, build a made-up round 1 result from made-up replies (the helpers of `test_collect.py` build such folders), run `collect.py check-counts --raw <folder>/raw --out <folder>` and see it pass; then remove one claim from the claim list of the made-up collection file (`collection.json` under the made-up `raw/`) and run the same command again.

Acceptance criteria:
- `./artifacts/t5-count-check.md` shows the command line, the six printed counts and exit code 0 for the complete made-up list, and for the list with one claim removed exit code 1 with the error text, which says that the recounted first claims are not the claims of the collection file.
- The made-up folder is outside the repository and nothing under `.dev/eval-workspaces/exp-claim-preflight/raw/` was written by this task.
- `collect.py` and `test_collect.py` are unchanged by this task: their sha256 equal the two "after" values in `./artifacts/change-list.md`.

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

Run by the coordinator in `/home/coder/workspaces/worktrees/IronClaude/issue-1673`, before round 1: `uv run python .dev/eval-workspaces/exp-claim-preflight/collect.py trial-unmerged --prs <the numbers of Task 6, separated by commas>`. The command reads the commits of each pull request and the file list of each commit, saves the replies under `raw/` in folders whose names start with `trial-`, and prints one line per pull request.

The printed line "did not come back" does not say why. For each pull request with that line the worker reads the saved end records (the file `end.json` in each of its `trial-` folders; a local read, no GitHub call) and records their `state` and `reason`. A reason of `runner_error`, `runner_failed` or `not_json` is a failed call, not an answer of GitHub about the data: the worker reports it and asks the coordinator for one rerun of the same command. The record of the rerun replaces the first one, and the first printed lines are kept in the file. Before any rerun of the trial or of round 1, the coordinator copies `raw/`, `cases.jsonl`, `prs.jsonl`, `raw.sha256` and `reader-cases.sha256` (those that exist) to a new, named folder outside the repository, and the record of the rerun gives its full path; no rerun starts before that copy exists (review 2, D-M4).

Acceptance criteria:
- `./artifacts/t7-trial-unmerged.md` holds the exact command, its exit code, the coordinator's message id, and for each pull request the printed line: "its N commits and their files came back" or "its commits and their files did not come back".
- For each pull request that did not come back the file gives the `state` and `reason` of its saved end records, and says whether a rerun was asked for and what it gave.
- The file states the result in one sentence: for how many of the tried pull requests GitHub returned the commits and their files. The assumption counts as holding only when every tried pull request came back, and at least three were tried. Any other result does not fail this task: it is recorded, and Task 10 then marks the assumption not confirmed and names the fallback of the design (`files_state: unreadable`, which gives "needs a look" and is counted).
- The trial ran before round 1: no file `raw/collection.json` existed when it ran (the file records the check).
- Nothing was written to GitHub; the command makes read requests only.

## Task 8: Round 1 of the collection (coordinator's run)

Depends on: Task 7

Run by the coordinator in `/home/coder/workspaces/worktrees/IronClaude/issue-1673`: `uv run python .dev/eval-workspaces/exp-claim-preflight/collect.py round1 --collection-date 2026-12-25`. The date is the fixed collection date of section 4 of `plan.md`. The command finds the claim comments, reads each claimed issue with its timeline, its blockers and its related pull requests, reads the local repository without fetching, compares the two tips of `integration`, and writes `raw/`, `raw.sha256`, `cases.jsonl`, `prs.jsonl` and one reader case file per claim under `raw/reader-cases/`.

When the command stops with an error, the worker records the error text and reports it to the coordinator; the same command is run again only on the coordinator's word (a rerun keeps the collection date and the claim list), and only after the copy that Task 7 describes exists (review 2, D-M4). An exit code 0 does not mean that every read came back: Task 9 counts the failed reads.

Acceptance criteria:
- `./artifacts/t8-round1.md` holds the exact command, its exit code 0, the coordinator's message id, the start and end time (UTC), and the last lines the command printed.
- In `.dev/eval-workspaces/exp-claim-preflight/`: `cases.jsonl`, `prs.jsonl`, `raw.sha256`, `raw/collection.json` and `raw/integration-tips.json` exist, and `raw/reader-cases/` holds one file per line of `cases.jsonl`.
- `raw.sha256` holds one line for `collect.py`, and its hash equals the "after" sha256 of `collect.py` given in `./artifacts/change-list.md`: the collector that ran is the frozen one.
- `sha256sum -c raw.sha256`, run in the experiment folder, reports no mismatch; the summary line is in the file.
- The sha256 of `plan.md` still equals `./artifacts/plan.sha256`, and so does `plan.md` as stored in the commit named in `./artifacts/approval-freeze.md` (a local read): the plan that was frozen and put on record is the plan round 1 ran under.

## Phase 4: The collection is checked

## Task 9: Count check on the real list, the count of failed reads and the list of generated files

Depends on: Task 8

No GitHub read. Run `uv run python .dev/eval-workspaces/exp-claim-preflight/collect.py check-counts` in the repository and `uv run python .dev/eval-workspaces/exp-claim-preflight/collect.py check-sample` (the command of Task 1), count the failed reads, and record the sizes of the generated files.

The failed reads: each line of `cases.jsonl` carries `read_failed`, a list of the flags `issue`, `timeline`, `blockers` and `pr_list`. The worker counts the lines with a non-empty list, for each flag and for each of the four groups, and sends the numbers to the coordinator. When any line of any group carries a flag, the coordinator decides on a rerun before part 4 (a rerun keeps the collection date and the claim list) (review 2, D-M2). The rerun starts only after the copy that Task 7 describes exists (review 2, D-M4). After a rerun the records of Task 8 and of this task are written again from the new run, and the earlier numbers are kept in the files under a heading that names the first run. The one rerun is one completed round 1 with exit code 0, and every flag in its lines counts, new ones included (review 2, D-M2). When the coordinator decides against a rerun, or a flag is left after the rerun, this task is not complete: the worker reports the claim numbers and flags as a fault of the collector or of the read and stops; the way on is a new plan change on the coordinator's word and round 1 again, and that plan change decides how a read that can never succeed is treated (review 2, D-M2). With no flag at all, the record says that no decision was needed (review 2, D-M2). The one exception: when `./artifacts/approval-freeze.md` records the coordinator's approval for claims on a pull request, a `blockers` flag on a line whose `is_pull_request` is true is counted and listed by claim number but needs no rerun and does not leave this task incomplete (review 3, R3-1). A plan change after round 1 is not made by running Tasks 1 to 4 of this plan again: it gets its own plan and task package on the coordinator's word, with its own fingerprint and freeze, and then round 1 again with the same collection date and claim list (review 2, D-M3). The collector is not changed for this inside this task.

Acceptance criteria:
- `./artifacts/t9-counts.md` holds the six printed counts (claim comments, first claims, unreadable, too young, presumed good, to be read) and exit code 0, and the sum of the four groups equals the first claims. For every claim of the group "unreadable" it gives the issue number and the reason (`read_failed` of its line in `cases.jsonl`).
- The file holds a table of the failed reads: one row per flag, one column per group, each cell the number of lines of `cases.jsonl` whose `read_failed` holds that flag, and the total number of lines with a non-empty `read_failed`. When that total is above zero, the file quotes the coordinator's rerun decision word for word with its message id; when the coordinator decides against a rerun, or a flag is left after the rerun, the task is not complete. With no flag at all, the file says that no decision was needed (review 2, D-M2). A `blockers` flag covered by the approval of Task 4 is the one exception: the file lists its claim numbers and quotes that approval, and it needs no rerun decision and does not block completion (review 3, R3-1).
- When round 1 was run again, the file and `./artifacts/t8-round1.md` hold the values of the last run and, under their own heading, those of the earlier run.
- The record of every rerun (`./artifacts/t7-trial-unmerged.md` for the trial, `./artifacts/t9-counts.md` for round 1) names the full path of the copy made before it (review 2, D-M4).
- The file holds the count line of `check-sample` and the picked issue numbers. No reader case file of these claims is opened in this part and no label is written.
- The file lists `cases.jsonl`, `prs.jsonl`, `raw.sha256` and `reader-cases.sha256` (when round 1 wrote it) each with its number of lines, its bytes and its sha256, and says for each whether it may enter git by the rule of section 4 of `plan.md` (at most 1000 lines and at most 200000 bytes) or stays out. A file that stays out is not staged; `git status` shows `raw/` as ignored.
- When the count check exits with an error, the file holds the error text, the task is not complete, and the worker reports to the coordinator before anything else is done.

## Task 10: Three cases compared with their GitHub pages, and the four assumptions about GitHub

Depends on: Task 9

The three cases are fixed by rule, not chosen by eye: in the order that the collector's function `seeded_order(cases, 1673)` gives, the first claim of the group "to be read", the first claim of the group "presumed good", and the first claim after those two whose line in `cases.jsonl` has a non-empty `reopened_after` or the `state_at_t` value `closed` (when no line has one, the next claim in the order).

Reads run by the coordinator, one per case, with N the issue number: `gh issue view N --repo IronbellyOrg/IronClaude --json number,title,state,createdAt,closedAt,assignees,url` and `gh api "repos/IronbellyOrg/IronClaude/issues/N/timeline?per_page=100" --paginate`. The coordinator saves each output in a folder outside the repository (not under `raw/`, whose files are all listed in `raw.sha256` by a later round) and names the folder, or pastes the dated events into its message. The worker compares them with the case's line in `cases.jsonl`: the claim moment `t` and its `t_source`, `assignees_at_t`, `state_at_t`, `reopened_after`, and the numbers of the pull requests that the timeline shows as cross-referenced against the lines of `prs.jsonl`.

What a difference means. Part 3 asks that the three cases "are compared by hand with their GitHub pages and agree". A difference counts as agreement in two cases only: it is explained by an event dated after the end time of round 1 (the end time in `./artifacts/t8-round1.md`), and is then listed with that date; or a second read by the coordinator shows that the hand read was the slip, and is then listed with both reads. Any other difference leaves this task not complete: the worker reports it to the coordinator. A plan change after round 1 is not made by running Tasks 1 to 4 of this plan again: a collector repair gets its own plan and task package on the coordinator's word, with its own fingerprint and freeze, and then round 1 again with the same collection date and claim list (review 2, D-M3). The collector is not repaired inside this task.

The four assumptions of section 8 of the design (`.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/design-spec.md`), each marked by its own rule:

- The issue timeline gives dated assigned, unassigned, closed, reopened and cross-referenced events. Items: the three compared cases. "Confirmed" when the three cases agree by the rule above. The file also says which of the five event types were seen in the three cases and which were not; a type that was not seen is named as not tested.
- The last edit time of an issue's and a pull request's text can be read. Items: the saved replies of round 1 under `raw/`. An item counts as edited only when its saved reply holds a time in `lastEditedAt`, and as never edited when that field is there and empty; the creation time that stands in for a never-edited text in `text_last_edited` is not a sign of an edit. "Confirmed" needs three edited and three never-edited items, with at least one issue and one pull request among the edited ones. Otherwise "not confirmed", with the numbers found.
- The commits and per-commit files of a pull request closed without a merge can still be read. Items: the pull requests of `./artifacts/t7-trial-unmerged.md`. "Confirmed" only when every tried pull request came back and at least three were tried.
- A long commit list or file list can be shown complete. Items: the trial reads only (the folders under `raw/` whose names start with `trial-`), because round 1 reads no commit list and no file list. The worker counts the commit lists and the per-commit file lists with more than 100 entries whose saved end record says `complete`, and those whose end record says `incomplete` (a page limit). "Confirmed" only with three or more of the first kind and none of the second. Otherwise "not confirmed", with the two numbers. The table says that a list GitHub cuts short without a sign cannot be told apart from a complete one in this part.

Acceptance criteria:
- `./artifacts/t10-hand-check.md` names the three cases and the rule that picked them, and for each compared fact gives the value in `cases.jsonl`, the value on GitHub and "agrees" or "differs". Every difference is described and put under one of three headings: explained by a later event (with the date of the event and the end time of round 1), slip of the hand read (with the second read), or open. With any difference under "open" the task is not complete.
- `./artifacts/t10-assumptions.md` holds a table with the four assumptions, each marked "confirmed" or "not confirmed" by the rule of its bullet above, with the items it was checked on (issue or pull request numbers, or the trial lists looked at) and the numbers its rule asks for. A mark of "confirmed" with fewer items than its rule names is a fault of the file.
- Where an assumption is not confirmed, the table names the fallback of the design's table that now applies. For the edit-time row and the long-list row the fallback is the collector's own rule per item, and the table gives the numbers: the lines of `prs.jsonl` whose `text_last_edited` is `null`, the lines of `cases.jsonl` whose `text_edited_after_t` is `null`, and the trial lists marked incomplete. No saved value is changed.
- `./artifacts/part3-record.md` opens with `## In plain words` and gives, for the coordinator: the trial result, the six counts, the table of failed reads and the coordinator's decision on it, the number of claims picked for the check of 30, the hand check result, the four marks, the fingerprints of `plan.md` and `collect.py`, the commit named in `./artifacts/approval-freeze.md` (and its new id when the id changed since), the sha256 of `raw.sha256`, every file kept out of git with its sha256, and the statement that nothing was written to GitHub, no model was called, no label exists and no draw was made.
- `./artifacts/part3-record.md` gives the full path of the folder `raw/` (`/home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/eval-workspaces/exp-claim-preflight/raw/`), says that it exists only in this worktree and is needed by parts 4 to 8, and says that the worktree must not be removed before the folder is copied.
- No text of an issue, a pull request or a comment is copied into a file under `.dev/tasks/`; the records hold numbers, dates, states and counts.
- The worker ran no GitHub read for this task itself.
