pick: advice-3-a.md; runner-up: none; reason: only passing answer
## Task 2: Read the moved paths and the new sources at pin 2 and write the evidence for the gap tasks
Acceptance criteria:
T2.AC1: `./artifacts/evidence-moved.md` has a hunk list and a `git blame` map for every row of `moved-cited-paths.md`, a record for each source named above, #774's four answers quoted, and the gap-by-sub-claim table covering every line of the draft that cites a moved path, by its full path, by its bare file name or by its register ID (MC-03, N1).
T2.AC2: The register has a row for every new source (from `S-255`), none has two rows, every edited row's read-time column covers the read times the evidence states.
T2.AC3: Every section the gap-by-sub-claim table names for a changed row is either in the Writes of a task from 3 to 8, or is named in a `queue` record `unowned: <section>` for Task 10 (MC-01).
T2.AC4: Every section other than `register` is byte-equal to its `D1` hash.
Steps:
1. Check the draft hashes equal the D1 line. With Edit, delete feed lines 723 to the end and the D2 hash line. Check that `head -n 717` of the feed is cmp-equal to the old plan's feed, the feed has 722 lines, and the last hash line starts with `D1 `.
2. `cp` artifacts-2/evidence-moved.md back. A script re-runs `git diff -U0 <pin1> <pin2>` per path and `git blame -L` at pin 2 per blame range, and compares the hunk headers and SHAs; regenerate only blocks that differ. Keep Parts B and C.
3. Fix F2.2 (review-2.md:10) by appending the D1-basis sentence to an existing line, not a new line, because register notes cite evidence line numbers.
4. Script: list every (evidence line, time) pair on 2026-12-01 at or after 08:20:39Z (attempt-2.diff:68). Expand "A to HH:MM:SSZ" into a range. Write `./artifacts/read-log.tsv`: line, time or range, source key (S-nn, #n, S-265 for pin 2 git reads), `read` or `event` (updated_at, comment, merge or event time).
5. With Edit, re-insert the `+` register rows of attempt-2.diff (hunks at lines 5, 26, 35, 44). Script: those rows are byte-equal to the `+` lines, and every other section equals its D1 hash.
6. Cover script, part 1: fail on any pair from step 4 that has no read-log row. Fail on any `read` row whose time is not covered by its source row's 8th cell. A time is covered by an equal time, a minute entry for the same minute, or a range that contains it.
7. Cover script, part 2: check added and extended rows, plus any row the gap table tells a later task to cite. Check that each changed source has an extended row, each new cited source has an S-255+ row, and no number or path has two rows.
8. Fix each failure by adding the time to the column and naming the read in the row's Task 2 note, keeping the old note text. S-125 needs 09:01:25Z; S-62 is also at risk (attempt-2.diff:22). Re-run until `failures=0` and save the output to `./artifacts/readtime-cover.txt`.
9. Defect check (f): each edited row has the header's cell count, with pipes inside cells escaped as `\|`.
10. Feed: write `change` records from a diff of a start copy kept in a guarded mktemp folder (plan line 23); write queue and no-change records from the table; re-check AC3 against the plan's Writes lists.
11. Final: remove the scratch folder, re-run the cover script and the section hashes (all sections except register equal D1), then append the D2 line once.
differs-by: one complete read log drives the register read-time columns, and a cover script must report zero failures before the D2 line is written; earlier attempts wrote the columns by hand and relied on review.
