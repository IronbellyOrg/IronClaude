sha256 of the file the reader was given: a832545664a0be28b980b40bd0d2f69942dd9a9c0e62d5f4f136382ea10237b1
reader prompt: ./artifacts/reader-prompts/apply-read-7.md

I found 2 omissions (O), 4 wording notes (N) and no statements the code contradicts (A). The first two items below are the ones to look at.

## Disagreements

**1. O, COMPLETE-CLAIMING. The board reads (Counts and exit codes, `restricted-writes.md` bullet).**
- Text: "`apply` writes it on every approved run that gets past the refusals and the two reads of the whole board (one before the rows, one for the count rule). A board read that fails after three tries is not caught: `apply` exits 3 with `E-ITER-GH-READ`".
- Code: there are more than two whole-board reads. `Reader.refresh_item` (`apply.py:148-152`) calls `self.board(fresh=True)` whenever the story's item id is unknown.
  - `Reader.current(fresh=True)` reaches it for `board-add`, `iteration`, `pipeline` and `status` (`apply.py:167-169`).
  - It runs for a story not yet on the board in `_execute` (`apply.py:423`) and in the read-back in `_write` (`apply.py:887`).
- These in-row board reads are caught. `Applier.execute` catches `GhError` and `SnapshotError` and journals the row `failed` (`apply.py:395-402`), so such a failure does not exit 3.
- The text reads as if "a board read that fails ... is not caught" and "the two reads" were the whole set. Only the two reads in `approved_run` (`apply.py:1079`) and `count_rule` (`apply.py:998`) are uncaught.

**2. O. An `assignee-add` row that fails because the login is not in the read-back (Journal states, "After a call, a row ends `failed` when ...").**
- Text lists the failures as: the read-back still shows the plan-time value; for `assignee-add` also no assignee list in the answer, or the login in the read-back but not in the answer. It also says an `assignee-add` row "never ends `drift` this way".
- Code: `_landed` (`apply.py:835-838`) returns `failed` ("GitHub did not assign the login (it may not be assignable)") whenever the login is not among the read-back assignees. This holds even when the read-back is a third value, for example only another person.
- The text names no end state for that case. Its two stated rules, `failed` for the plan-time value and no `drift` for `assignee-add`, leave it unstated.

## Notes (N)

**N1. Order item 4, "an issue approved since planning gives `drift` for a watcher piece and for the `approved` row".**
- For an `approved` row an earlier run journaled `verified`, `_approve` takes the read-again branch first (`apply.py:477-488`). It gives `already-correct` when the field holds the configured option.
- Constraints line 10 states this, so the read is complete once both places are combined.

**N2. Journal states, the timeout word list.**
- The regex is `time[sd]? ?out|...` (`apply.py:299`). It also matches `timedout` and `timesout` with no space.
- The text's list of four spellings omits those two.

**N3. Constraints line 11, "at least one whole second has passed since the trigger label was added".**
- The guard compares truncated whole-second counters: `int(clock) - int(label_time) >= 1` (`gh.py:702`).
- A label at 10:00:00.9 and a clock at 10:00:01.0 pass. The text's "next whole second" matches this, but "one whole second has passed" reads as 1.0 s elapsed.

**N4. Order item 6, "Wave 11 counts as ended only after a clean `apply`, a clean `ready-check` whose file is newer than the journal and an unchanged plan".**
- `ends_11` also requires:
  - an approval row for the current plan hash (`ends_10`);
  - the newest `apply` receipt that records an approval id to be `ok`, and that approval's plan hash to equal the current one (`state.py:869-885`);
  - every plan row not dropped or switched off to have a journal state that is not `intent`, `failed` or `drift`.
- "Clean apply" arguably covers these. The mtime test is "journal not newer than or equal to the check file" (`state.py:911`), which matches "newer".

## What held (compared and found equal)

**Constraints**
- The eight executed kinds (`apply.py:292-294`), and the blocked-by refusal `E-ITER-KIND-NOT-APPROVED` (`apply.py:88-94`).
- `E-ITER-LIVE-STALE` and the newest-live-read-later-than-approval test (`apply.py:69-84`). The dry run makes no such check (`iterplan.py:2381-2389`).
- A repeat needs no new `live`: `apply` changes none of the files `live.stale_reason` or `qa.plan_stale` hash.
- `decide` (`apply.py:208-216`) matches the write, `already-correct` and `drift` rules. The Status `Backlog` exception matches `writeplan.py:409`. The two overwrite exceptions, the `move` ruling and the `assignee-remove` ruling, match `writeplan.py:277-300` and `483-522`.
- The earlier-run-settled rule and its detail string (`apply.py:434-448`).
- The `approved` read-again rule (`apply.py:477-488`).
- The watcher-piece exception, `approved_here`, and its "among the rows this run runs" scope (`apply.py:356-358`, `693-700`, `702-719`).
- The third-and-later `apply --approved` outcome and the `approved` row's only re-write path (`apply.py:489-499`, `ends_11`).
- The guard conditions (a) to (g), the first-refusal journaling, and the pre-guard ordering for closed, drift, required-row, restricted and the clock wait (`gh.py:661-755`, `apply.py:473-515`, `569-581`).
- The `render.untrusted_title` coverage and the whitespace folding of journal values (`apply.py:318-321`, `snapshot.py:57-59`, `journal.py:39`).

**Order**
- The order of checks in `check_approved`, then `project_of`, and the exit codes for the two errors the text gives codes for: 2 for `E-ITER-PROJECT-FIELD`, 3 for `E-ITER-GH-READ` (`intake.py:62-77`, `147-201`).
- A refusal writes nothing to the journal or apply log: `project_of` runs before the first `log` call.
- The dry run, and the exit 1 with no code when `apply-plan.tsv` is missing (`iterplan.py:2372-2378`).
- Dropped and switched-off rows, the `requires` rules and `GOOD_REQUIRES` (`apply.py:384-393`).
- The `ready-check` rules, including the words and the order of checks (`readycheck.py:146-194`):
  - the watcher's skip words are `watcher_skip_words`;
  - `blocked` is `own_skip_word` and is the last check;
  - only rows whose `approved` row last ended `verified` are judged;
  - the left-to-a-person reasons match `readycheck.py:346-357`;
  - the `_approval_left_out_approved` wording.
- `status --final` and outcome `partial` (`closeout.py:222-261`).

**Journal states**
- The states and their conditions, including `left-alone`, `restricted` via 403/404, and `skipped-closed`.
- The four `failed`-before-any-call cases (`apply.py:739-798`).
- `E-ITER-REPO-REFUSED` ending the row `failed` with the code in the detail (`apply.py:395-402`).
- The `resume` rules for an interrupted `intent` (`apply.py:647-681`), and the `assignee-add` and `assignee-remove` set rules (`apply.py:683-691`).
- The `approved` row's unreadable value being `unknown` and so `drift`.

**Counts and exit codes**
- The count rule's target and subtractions, and their listing in the log (`apply.py:972-1034`, `selection.py:80-89`).
- The exit-code logic (`apply.py:1037-1056`), including that `E-ITER-WRITE-FAILED` wins and counts the drift rows.
- Closed and restricted rows being escalations, not failures (`closeout.py:155-219`).
- `E-ITER-WATCH-NOT-READY` and its message (`iterplan.py:2431-2442`).
- `restricted-writes.md` content and its write order after the count rule (`apply.py:918-945`, `1092-1093`).

**Not built**
- Waves 8 and 12, `pull --refresh` (exit 2), and `prepare place` and `prs` with no wave (`iterplan.py:110-116`, `320-338`, `672-676`).
- `pairs --new`, and the `handoffs` and `refresh` targets of `prepare qa` and `check qa` (`qa.py:55-59`, `iterplan.py:1237-1243`).
- `NOT_BUILT_WAVE`, and the blocked-by kinds off by default in `vocabulary.json`.
- `error-codes.json` rows for `E-ITER-LIVE-STALE`, `E-ITER-KIND-NOT-APPROVED`, `E-ITER-WRITE-FAILED`, `E-ITER-WRITE-DRIFT`, `E-ITER-WATCH-NOT-READY` and `E-ITER-REVIEW-CAP` agree with the text's exit numbers.

## Not verified or not read

- I did not open `tables.py`, `keys.py`, `rulings.py` or `planrecord.py`. Nothing in the text depends on them beyond what `journal.py` and `selection.py` state.
- I read `release-pieces.json` only through a grep of the skip words, acting statuses and write order.
- I did not read `snapshot.read_board` beyond its signature, and `render.py` beyond `untrusted_title` and `fenced`.
- I did not check the claim that `apply` makes exactly one write per row against the transport. I only read the `Gh.write` path.
- I did not check whether `SnapshotError` from `read_board` can carry an exit code other than 3 in the uncaught board reads. The text's "fails after three tries" case is `GhError` exit 3 and matches.
