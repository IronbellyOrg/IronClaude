model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: GPT spawn path none verified
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T4.AC1 | Attempt 1 overstated "no Full Submit chain runs at pin 2" and labelled pin 1 lines as baseline (review-1.md:7, :8). Attempt 2 failed only on F2.1 (review-2.md:2, :9). | Write the narrowed Full Submit wording and the pin 1 labels in the first pass. |
| T4.AC2 | Attempt 1 met it (review-1.md:3). Attempt 2 failed only on F2.1 (review-2.md:3). | Change no state without a read at pin 2. Run the agreement check after the last edit. |
| T4.AC3 | Attempt 1 met it (review-1.md:4). Attempt 2 failed only on F2.1 (review-2.md:4). | Recompute the roll-ups and slots from the final claim rows. |
| T4.AC4 | Attempt 1 met it (review-1.md:5). Attempt 2 failed only on F2.1 (review-2.md:5). | Touch rows 3a to 3c only if gap 3's simplification field changes. Compare the rows of gaps 1, 2 and 7 byte for byte with the start copy. |
| T4.AC5 | The fix pass put the unescaped pattern `'A5\|not-authorized\|amendment'` into the S-265 row: 16 pipes against the header's 10, with no recheck (review-2.md:9, attempt-2.diff:84, approach-2.md:6). | A cell-count and pull-request gate runs after every edit, fix passes included, before the feed records and D4. |

differs-by: The cell-count check and the one-pull-request-per-clause check become a final gate that re-runs after every edit, including fix-pass edits. No table cell holds a pipe alternation: write separate options instead (`git grep -n -i -e A5 -e not-authorized -e amendment`).

steps:
1. Check the hashes against D3. Copy the draft into a `mktemp -d /tmp/t4start.XXXXXXXX` folder (plan lines 23, 26).
2. Redo the corrections of plan lines 81-83 from `evidence-moved.md`. For Full Submit, write only this: the claim and the Handoff duty start no Full Submit chain (`WORKER-CONTRACT.md:337`, `handoff.py:622-623`), but a by-hand `orca_worktree.py launch --level full --submit` still publishes a full-submit record (`orca_worktree.py:1951`, `:2103`), barred only by `refs/claim.md:163` (review-1.md:7). Check each of these lines with `git show` at pin 2 first.
3. A line read at `02076ed80…` is labelled pin 1 (S-253), never baseline. Confirm every "baseline `:N`" with `git show 44e877319:<path>` (review-1.md:8).
4. Build the `git blame` map at the pin before writing any clause that credits a pull request (plan line 21). After the last edit, list every added `#<n>`. Each clause names one pull request, and the blame map holds it.
5. Inside a table cell, write a grep alternation as separate `-e` options, or escape each pipe as `\|`.
6. Gate. Diff the start copy against the draft. For every changed table row in the `register` section and in the gap claim tables, strip the `\|` pairs and count the `|` left. The count must equal the header row's (register: 10, review-2.md:9). Check only changed rows, because S-253 belongs to Task 7 (plan line 25). Fix any mismatch and re-run.
7. Run defect checks (a) to (e) on the added lines (plan line 27). Re-run every "none" or "not found" claim at pin 2 over its whole stated scope.
8. Recompute the roll-ups of gaps 2, 3, 9 and 10 and slots S3, S9 and S10. Check that the states of #891, #442, #825, #957 and #772 agree across the claim tables, the cover items and `state`. Call no part of #891 `built` beyond what `evidence-891.md` marks.
9. Write the feed records from the start-copy diff. Remove the scratch folder with the guarded `rm -r --`. Check that only the six sections in Writes differ from D3. Append D4 once. After any later edit, rewrite D4 and re-run step 6.

Not checked: the full 256 KiB diff. The header count of 10 comes from review-2.md:9.
