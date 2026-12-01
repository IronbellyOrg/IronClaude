pick: advice-4-a.md; runner-up: advice-4-b.md; reason: tie, -a
## Task 12: Write the findings with their caveats

Acceptance criteria:
- T12.AC1: Every figure in `findings.md` states n and the file or table it was computed from, and states its thin status at the illustration floors 5, 10 and 15 (owner value O-3); no single floor is applied.
- T12.AC2: The 16-hour table shows, for features, the estimate side against the measured side at each threshold where active hours exist, and says plainly where it cannot be filled.
- T12.AC3: The comparison with the quoted figures lists each figure of the merged requirements' evidence table that was recounted, the new value, and whether it matches.
- T12.AC4: The section "How projected time varies with complexity" gives, for each class, the figures and step ratios of `table-report.md` with n, source file and thin status at the floors 5, 10 and 15, and names every class with too few records to say (R2-1).
- T12.AC5: The section "Overhead on top of working time" gives each component per class with n, its share of the working time, the identity check result on the snapshot (computed from `dataset.jsonl`: for each record, `event_span_hours` against the five other fields, active hours and the four bucket fields, at each threshold; a record with null `event_span_hours` is not checked) (Q-2) and the UNVERIFIED caveat (R2-2).

Steps:
1. In `.dev/estimation/tools/findings_figures.py`, stop copying the report's section "How time varies with complexity". Build each class table from `table.json` the same way `.dev/estimation/tools/table.py:292-309` does: use `tb.figure_rows`, `tb.fmt`, `tb.N_ONLY` and the ratio lookup by (issue type, complexity, figure, idle). Use these columns: Complexity, Figure, n, Thin status of n (floors 5, 10 and 15), p50, p75, Lower class, n of lower class, Thin status of n of lower class (floors 5, 10 and 15), n of ratio (smaller of the two n), Ratio p50 / lower p50, Thin status of n of ratio (floors 5, 10 and 15). Compute each status with `tb.flag(<that n>, floors)`. Write "-" in the lower-class and ratio columns, including their status cells, where the class has no lower class.
2. Add a cross-check to the generator. For every (class, figure) row, the p50, p75, n, lower class, n of lower class and ratio cells must equal the cells of the same row in the stored `table-report.md`. Fail generation on any difference.
3. Rewrite the source sentence of the section (it rendered at attempt-3.diff:382) and the lead-in at attempt-3.diff:441. Drop the byte-identical claim. Say that the figures and ratios equal `table-report.md` (checked by the cross-check), that the class n's status covers the p50 and p75, and that the ratio's status covers the ratio. Keep the summary tables at attempt-3.diff:388-439 as they are.
4. Change `table_problems` (attempt-3.diff:2045-2084). Pair each thin column with the n column whose header it names ("Thin status of X" pairs with the n column whose header starts with X). A table with one n column and one plain "Thin status" column pairs those two. Report every n column that has no paired status column, and drop the `len(n_cols) == len(thin_cols)` guard. Compare each paired cell with `tb.flag`, treating "-" as allowed only when both cells are "-". Also report a row where a p50, p75 or ratio cell holds a number but the status of the n it belongs to is "n only".
5. Add one sentence under the 16-hour tables saying that the other 16 features have no active hours, so their measured side cannot be filled. Give it n 19, source `dataset.jsonl` and its thin status.
6. In `.dev/estimation/tools/test_findings_figures.py`, add three lint tests and one render test:
   - A table with two n columns and one Thin column fails.
   - A row with n 16, a printed p50 and the status "n only" fails.
   - A row with n 10 and the status "thin at 10, 15" fails.
   - The rendered Feature row "complex, elapsed hours at merge" shows "not thin" for n 16 and "n only" for the ratio's n of 2.
7. Run `uv run python -I .dev/estimation/tools/findings_figures.py figures`, then `render`, then `check`, then `uv run pytest .dev/estimation/tools -q`. Fix every line the stricter lint reports in the generator or the template, not with an exemption. Confirm 0 problems and confirm that the values of the AC2, AC3 and AC5 sections are unchanged.

differs-by: Every earlier attempt printed the report's one Thin column (the ratio's status) as the status of the whole row, and its lint skipped any table with more n columns than Thin columns. This approach gives each n column its own thin-status column (class n, lower-class n, and the ratio's n), and the lint fails on any n column without a paired status and on "n only" next to a printed number.
