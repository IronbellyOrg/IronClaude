model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: GPT spawn path none verified
outcome: ready
| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | Met (review-2.md:5); the line-basis note is minor (review-2.md:10). | Copy back artifacts-2/evidence-moved.md only after the step 2 check passes; add the D1-basis sentence. |
| T2.AC2 | Rows were timed by hand with no evidence-to-row check: S-125 stops at 08:48:24Z (attempt-2.diff:40) though the evidence states 09:01:25Z (review-2.md:9). | Re-apply the attempt-2 rows, then run a read-time-cover script and fix every miss it reports. |
| T2.AC3 | Met (review-2.md:7). | Reuse the saved queue/no-change records only after the step 7 check. |
| T2.AC4 | Met (review-2.md:8); only the register changes. | Remove the old D2 line, then append a new one once. |
differs-by: the register is re-applied from attempt-2.diff, not re-authored, and a script checks every changed row's read-time column against the evidence (both ways); the script finds the changed rows itself from a diff.
steps:
1. Hash the draft and compare it with the D1 line. Cut draft-hashes.txt to lines 1-16 (`awk 'NR<=16'` into a mktemp folder, then `cp` back); the last line must be D1. Save change-feed.md lines 723 to the end in that folder; cut the feed to 1-722; `cmp` lines 1-717 with the old plan's feed.
2. `cp` artifacts-2/evidence-moved.md back. Check: each moved path has hunk and blame blocks; each source named at plan:53 has a record; #774's 4 answers appear as at attempt-2.diff:16. Also check that every D1 draft line matching a moved path, a bare file name or a whole-token S-nn is in the table. Regenerate only a failing part; add the D1-basis sentence.
3. Keep a start copy of the draft in the scratch folder. Use awk to replace or insert the `+` rows of attempt-2.diff (lines 10, 16, 19, 22, 31, 40, 50, 51, 58-68) by S-ID. The -/+ lines of `diff` start-copy-vs-draft must equal attempt-2.diff's; stop if not.
4. Write `./artifacts/readtime-cover.sh` (awk). Rows to check: the S-IDs that differ between start copy and draft. Keys per row: its S-ID and `#n` as whole tokens, or its path (S-265: lines that state reads at pin 2). For each evidence line holding a key, collect every 2026-12-01THH:MM time, including range ends, from Task 2's start on. Expand "X to Y" ranges in column 8 minute by minute. Print MISS (an evidence time not in the column) and EXTRA (a Task 2 time in the column that no evidence line holds). Exceptions only via `./artifacts/readtime-exclusions.tsv` (id, time, line, reason). Exit non-zero on any left over.
5. Self-test: run it now; it must report `MISS S-125 09:01`. If not, fix the script first.
6. For each MISS, add the time to the column and name the read in the row's Task 2 note. Re-run until it exits 0. Check that every source whose evidence says `updated_at` changed is in the row list.
7. Run defect check (f): every row's cell count equals the header's, pipes are escaped, no S-ID appears twice, and S-255 onward has no gaps. Feed: one `change` record per changed block, labelled S-nn. Reuse saved queue/no-change/unowned records only if awk matches each to the table; else regenerate them.
8. Final checks: every non-register section equals D1 (plan:59); cover script exits 0; remove the scratch folder by its checked variable; append D2 once.
