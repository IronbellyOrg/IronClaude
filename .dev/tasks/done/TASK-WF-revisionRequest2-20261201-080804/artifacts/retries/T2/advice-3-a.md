model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | Not missed: met (review-2.md:5). | Copy evidence back from artifacts-2; keep only blocks that pass the step 2 check. |
| T2.AC2 | Read-time columns were hand-written and never checked against the evidence (approach-2.md:6, extras-2.log:1); S-125 stops at 08:48:24Z (attempt-2.diff:40) though 09:01:25Z was read (review-2.md:9). | Rebuild the register from the attempt-2.diff `+` lines, then fill and gate it with the read-log cover script (steps 3-5). |
| T2.AC3 | Not missed: met (review-2.md:7). | Regenerate the queue and no-change records by script and re-check them. |
| T2.AC4 | Not missed: met (review-2.md:8). | Compare hashes with D1 before writing D2. |

differs-by: one complete read log drives the register read-time columns, and a cover script must report zero failures before the D2 line is written; earlier attempts wrote the columns by hand and relied on review.

steps:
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
