---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261211-025241
version: "1"
priority: Medium
created_date: "2026-12-11"
---

# Close the review items that pull request 1079 left open on the gap coverage document of issue 761

Source: ./source.md
Goal: The stale scripts of the archived revision package are marked as not rerunnable; the re-read of gaps 13, 14, 16 and 17 and of three script-only corrections is prepared as evidence for the owner, with non-frozen wording fixes applied and every frozen-line change held for the owner; the unregistered issue and pull request numbers and the 40 post-pin paths are each read and registered or left listed with a reason.

## Constraints

- The document is `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md`, taken as it stands in this checkout. It already holds Clay's answers to all 18 slots (decision log P4, pull request 1106), so the issue text that calls the slots open is out of date.
- Frozen lines stay as they are: the verdict, state, owner and slot lines of every gap entry (the `**owner decision**: slot: S<n>` lines among them), the header status line, the P2 approval block, the P4 decision log rows and the P5 lines. A wording fix is never made in the same edit as a change to one of them. A change that would alter a frozen line goes into `./artifacts/owner-hold.md` and not into the document.
- The confirmation by a person is the owner's. This plan prepares the evidence and applies wording fixes; no file written by it may say that a person has confirmed anything, and the owner-confirmation field of `./artifacts/owner-hold.md` stays empty.
- Reads of GitHub use only the read-only commands `gh issue view`, `gh pr view` and `gh pr diff` (the session's launch guard blocks the raw `gh` endpoint form), on the IronbellyOrg repositories IronClaude, Coder, IronOrca and IronFlow, with `--repo IronbellyOrg/<repo>` on every call. Nothing is posted to an issue, a label, a Project field or a pull request, and no owner slot is answered.
- The scripts of the archived package are edited only by adding comment lines; they are never run, because they read a draft that was never committed.
- No product code under `src/` or `tests/` changes. The pins are the commits named in the document header: `44e877319` (baseline), `02076ed80ce47ac078d15bfacec47827b6722953` (pin 1), `6cc2e8291258e25d6fce531a72137ee8a7b0002e` (pin 2) and `0a1a8f8dece935a2d071914b24cad916824b8c7f` (the tip the post-pin counts are made at). All four exist in this checkout.
- Reading is bounded by what each task names. An item that is not read is left listed with the reason, and that is an allowed outcome.

## Phase 1: Archive the stale scripts

## Task 1: Mark the four scripts of the revision package archived and not rerunnable

Covers: REQ-1081001

In `.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/` add a comment block after the first line (the shebang, or the first line when there is none) of each of these four files: `readtime-cover.sh` (package path on its line 7, draft path on line 9), `credit-lint.sh` (lines 9 and 10), `census-tools/final-gate.sh` (draft path on line 13) and `census-tools/mk_review.py` (package path on line 27, draft path on line 28). The block, in the comment syntax of the file, says in three or four lines: this is a one-off check of the revision package; it is archived and not rerunnable; its package path names the old to-do location of a package that now sits under the done folder; and it reads the draft `.dev/issues/761/gap-coverage-761.draft.md`, which was never committed. Change no executable line.

Before editing, search the document, the package and `.dev/issues/` for citations of a line number of these four files (for example `readtime-cover.sh:7`). The files `change-feed.md`, `make-feed.py`, `impl-notes-common.md` and `credit-lint.py` of the package mention the script names; read each hit. A hit that cites a line number of one of the four files is reported in the executor's closing message (the added comment lines shift those numbers; that is the only side effect); the citing files are not rewritten.

Acceptance criteria:
- The four files each start with the archive comment block and `git diff` of each shows only added comment lines.
- `bash -n` exits 0 on `readtime-cover.sh`, `credit-lint.sh` and `census-tools/final-gate.sh`, and `uv run python -I -c "import ast,sys; ast.parse(open(sys.argv[1]).read())" <path>` exits 0 on `census-tools/mk_review.py`.
- None of the four scripts was run, and the search for line-number citations is reported with its hit count (zero is a valid result).
- The finding of the Augment review on `readtime-cover.sh` is answered by the archive mark, in the words of the criterion: archived and not rerunnable, including its dependency on the uncommitted draft.

## Phase 2: Prepare the re-read evidence for the owner

## Task 2: Re-read gaps 13, 14, 16 and 17 against their sources and write the findings

Covers: REQ-1081002

Write `./artifacts/reread-gaps.md` (stub first, then one section per gap). The four entries in the document are `### Gap 13: Throughput is low.`, `### Gap 14: Only IronbellyOrg repos are watched by default.`, `### Gap 16: A dead coordinator may not be restarted.` and `### Gap 17: The shared login can approve its own work.` (found by heading, they sit between roughly lines 1509 and 1970). Task 10 of the archived revision package edited these entries outside the scope of its task; the record of the edits is `.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/open-findings-t10.md` (finding F3.1) together with the `unowned` queue records at lines 773, 776, 1231, 1232 and 1233 of `artifacts/change-feed.md` and the Task 10 lines of the change-log block of the document.

For each gap: list the edits Task 10 made (from those records), read the source each edit rests on at the pin the entry names (`git show <pin>:<path>`, or a `gh issue view --comments` read of the issue it cites), and write one finding per edit as one of three outcomes: `confirmed`, `wording fix` (exact text before and after, no frozen line involved) or `held for owner` (the edit or a needed change touches a verdict, state, owner or slot). Also copy, unchanged, the verdict, state, owner and slot lines of the four entries into a section `Frozen lines at the start`, so a later task can compare them. Record that this re-read is by an agent and is not the confirmation of a person.

Acceptance criteria:
- `./artifacts/reread-gaps.md` has one section for each of gaps 13, 14, 16 and 17 and each section lists every Task 10 edit with its source, the command that read it, and one of the three outcomes.
- The section `Frozen lines at the start` holds the verdict, state, owner and slot lines of the four entries, and it equals those lines in the document at the moment the task ends (checked by `git diff` of the document: no change at all in this task).
- No edit is made to the document or to any frozen line by this task.

## Task 3: Re-read the three script-only corrections and write the findings

Covers: REQ-1081002

Write `./artifacts/reread-corrections.md` (stub first). The three corrections were checked by script only: F2.1 of Task 6 (`open-findings-t6.md`: the sentence in the gap 8 cover-items row of #816, S-125, that ends the last hunk of the zero-context diff of `src/superclaude/cli/issue_watch/cycle.py` "at line 1361 of pin 1"); F2.1 of Task 7 (`open-findings-t7.md`: the read-time cell of register row S-125 and the S-27 remark of the same file); and F4.1 and F4.2 of Task 11 (`open-findings-t11.md`: the 15 rebuilt lines of the change-log block whose quoted words must be in their feed records, and the line L433 with the scan sentence). All three files are in `.dev/tasks/done/TASK-WF-revisionRequest2-20261201-080804/artifacts/`.

For the Task 6 correction, re-run `git diff -U0 44e877319 02076ed80ce47ac078d15bfacec47827b6722953 -- src/superclaude/cli/issue_watch/cycle.py`, count the `@@` headers and read the last one. For the Task 7 correction, read the cells of rows S-125 and S-27 in the `register` section against line 122 of `.dev/iterations/iteration-3/epics/E1-ryan.md` and the re-check times the notes of the two rows state. For the Task 11 correction, take each of the 15 rebuilt change-log lines and check that every phrase it quotes appears in the record of `artifacts/change-feed.md` it names, and read line L433 and the scan sentence against the feed. Write each result as `confirmed`, `wording fix` (exact before and after) or `held for owner`, with the command that produced it.

Acceptance criteria:
- `./artifacts/reread-corrections.md` has one section for each of the three corrections, each ending in one of the three outcomes with the command or read that supports it, and the Task 11 section lists all 15 lines with a result each.
- The document is not changed by this task, and the file states that the check is by an agent and is not the confirmation of a person.

## Phase 3: Record the re-read result in the document

## Task 4: Apply the non-frozen wording fixes and write the owner hold file

Covers: REQ-1081002

Depends on: Task 2, Task 3

Apply to `.dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md` every item marked `wording fix` in `./artifacts/reread-gaps.md` and `./artifacts/reread-corrections.md`, one edit per fix, each with its exact before text. Add, directly before the heading `### Not fully re-read` of the end section, a new block `#### Follow-up of issue 1081 (2026-12-11)` with the sentence that all edits below are wording or evidence edits and that no verdict, state, owner or slot was changed, then one line per edit made here, naming the entry or row it changed. Write `./artifacts/owner-hold.md` with: every item marked `held for owner` (the line, the proposed change, the evidence), the list of items that were confirmed, and a last field `Owner confirmation:` left empty. When there is no fix and nothing held, the new block still states that, and the file says so.

Acceptance criteria:
- Every `wording fix` of the two finding files is applied or is carried into `./artifacts/owner-hold.md` with a reason; the count applied plus the count held equals the count of fixes in the two files.
- `git diff -U0` of the document shows no changed line in the P2 block, the P4 rows, the P5 lines, the header status line, or any verdict, state, owner or slot line of a gap entry (compared with the `Frozen lines at the start` section of `./artifacts/reread-gaps.md`).
- The new block exists once, before `### Not fully re-read`, and no text in the document or in the artifacts says that a person has confirmed the re-read; `Owner confirmation:` in `./artifacts/owner-hold.md` is empty.

## Phase 4: Triage and register the unregistered numbers

## Task 5: List and classify the issue and pull request numbers that have no register row

Covers: REQ-1081003

Write `./artifacts/unregistered-numbers.tsv` and `./artifacts/unregistered-numbers.md`. Rebuild the list that the bullet "Sources named in the draft that have no register row" of the `### Not fully re-read` section describes: the tokens `#<n>` (not preceded by a letter, a digit or a slash) in the document outside its `register` and `end` sections (the sections are bounded by the `<!-- section:NAME -->` markers), compared with the number column of the register rows (lines that start `| S-` in the `register` section). The bullet reports 146 numbers of 306 distinct and says the count is a lower bound; report the count this run finds. For each number record: the sections that cite it, its kind (an issue or a pull request of IronClaude, Coder, IronOrca or IronFlow found by `gh issue view <n> --repo IronbellyOrg/<repo> --json state,stateReason,updatedAt,closedAt,title,body,comments` (`gh pr view` for a pull request); or not a GitHub number: a line number, a story label, or another repository), its state and `updatedAt` when it is a GitHub item, and a decision: `read` when the item is the owner issue of a claim or is cited as the evidence of a verdict or a state, or `listed: <reason>` for the rest (for example a number cited only as a neighbour, a closed item cited in passing, a number that is not an issue, or a number that belongs to a repository outside the four). For every `read` number, read its body and comments, and note what it says that bears on the entries that cite it.

Acceptance criteria:
- `./artifacts/unregistered-numbers.tsv` has one row for each number the rebuilt list finds, with kind, citing sections, state and decision, and the summary file gives the counts per kind and per decision; the count of rows equals the count the run reports.
- Every row is either `read` with its notes or `listed:` with a stated reason, and no row is left without a decision.
- Every `gh` call names its repository with `--repo`, only the read-only commands of the Constraints are used, and the pin and read times used are recorded in the summary file.

## Task 6: Register the numbers that were read and update the list of those that were not

Covers: REQ-1081003

Depends on: Task 4, Task 5

In the `register` section of the document, add one row for each number marked `read` in `./artifacts/unregistered-numbers.tsv`, after the last row. Find the highest row id first (the rows S-270 to S-281 were the last ones added; the last row of the section is the one to follow) and number the new rows after it; copy the column layout of the rows S-270 to S-274 (issue) and S-275 to S-280 (pull request). Rewrite the bullet "Sources named in the draft that have no register row, and how this list stands after Task 11" of the `### Not fully re-read` section so that it states the count the rebuilt list found, the numbers that now have a row, and, for the numbers that still have none, each number with its kind and its reason (copied from the `listed:` field). Append one line per added row to the block `#### Follow-up of issue 1081 (2026-12-11)` from Task 4. Leave the dated scan records elsewhere (they state their own date) and every verdict roll-up as they are; update only a statement of the current total of register rows if the header or the summary table states one.

Acceptance criteria:
- Every number marked `read` has a register row with its state, `updatedAt` and read time, and the number column of the register contains it exactly once; the rows are in the table format of the neighbours (checked by the same whole-word search that the bullet describes, count 1 for each).
- The rewritten bullet names every number that has no row with its reason, so that the count of numbers with a row plus the count of numbers listed equals the count of the rebuilt list.
- `git diff -U0` shows changes only in the `register` section, the `### Not fully re-read` section and the new change-log block, none in a frozen line, and the new change-log lines name each added row.

## Phase 5: Check the post-pin paths, the unread pull requests and the closures

## Task 7: Read the 40 post-pin cited paths, the unread pull requests and the closures

Covers: REQ-1081003

Write `./artifacts/post-pin-paths.tsv` and `./artifacts/post-pin-paths.md`. The 40 paths are the ones the bullet "Cited paths changed after pin 2, UNVERIFIED (Task 11; not re-read)" of the `### Not fully re-read` section lists, with their commit counts, for the range pin 2 to `0a1a8f8dece935a2d071914b24cad916824b8c7f`. For each path, read `git log -p <pin 2>..<tip> -- <path>`, find the places where the document cites that path (the backtick citations with `:line`), and decide: `cited text unchanged`, `changed: <effect on the entry that cites it>`, or `not read: <reason>` (for example a diff too large to read in bounds). For the pull requests #1012, #1015, #1016, #1017, #1027, #1029 and #1031 (registered as rows S-275 to S-280 and S-268 with their code not read), run `gh pr view <n> --repo IronbellyOrg/IronClaude --json files,state,mergedAt,title,body`, relate their files to the 40 paths and read the hunks that touch a cited path. For the issues named in the P5-1 line (#816, #949, #790, #590, #857, #921, #468 and Coder#544), read their state and closing time with `gh issue view --repo IronbellyOrg/<repo>` and check whether any entry uses one of them as the owner issue of a claim. Where an effect reaches a verdict, state, owner or slot, record it as a held item in `./artifacts/owner-hold.md` (append a section, do not alter the earlier ones) and not in the document.

Acceptance criteria:
- `./artifacts/post-pin-paths.tsv` has one row for each of the 40 paths and each row has one of the three decisions with the command used; the summary file counts each decision and lists the seven pull requests and the eight issues with their result.
- Every `changed:` row names the entry or row of the document that cites the path and says whether the cited text still holds; every `not read:` row has a reason.
- Any effect on a frozen line appears in `./artifacts/owner-hold.md` and nowhere in the document, and no `gh` command other than the read-only ones of the Constraints is run.

## Task 8: Write the post-pin results into the document and check the whole diff

Covers: REQ-1081003

Depends on: Task 6, Task 7

In the bullet "Cited paths changed after pin 2, UNVERIFIED (Task 11; not re-read)" of the document, mark each of the 40 paths with its result from `./artifacts/post-pin-paths.tsv` (read and unchanged, read and changed with the effect, or left UNVERIFIED with the reason), and rewrite the sentence that says none was read at the newer tip so that it says what was read now and what was not. Update the notes of the register rows S-275 to S-280 and S-268 to say what part of each pull request was read (a note edit, not a verdict or state edit). Where the P5-1 line names a closure the register row still shows as OPEN, add a dated sentence to the row's note (as the document already does for #816 and #949), and edit no state of an entry. Append one line per edit to the block `#### Follow-up of issue 1081 (2026-12-11)`, and end that block with the statement that no verdict, state, owner or slot was changed and that the confirmation of the re-read by a person is open and belongs to the owner.

Acceptance criteria:
- Each of the 40 paths in the bullet carries a result or a reason, the seven pull request rows and the closure rows carry their dated note, and every edit has a line in the follow-up block.
- Over the whole work, `git diff -U0` of the document has hunks only in: the gap wording lines listed in the follow-up block, the `register` section, the `### Not fully re-read` section and the follow-up block; the P2 block, the P4 rows, the P5 lines, the header status line and every verdict, state, owner and slot line of the gap entries are byte-equal to the checkout's HEAD (checked with `git diff -U0 HEAD -- <document>` filtered to those lines, count 0).
- Every follow-up item of the issue is covered: the script answer (Task 1), the four gap re-reads and three corrections with the owner confirmation left open (Tasks 2 to 4), the unregistered numbers (Tasks 5 and 6) and the post-pin paths, pull requests and closures (Tasks 7 and 8), and the `Owner confirmation:` field of `./artifacts/owner-hold.md` is still empty.
