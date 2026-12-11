2661588bcaa3ccc03a7003d7168af73bc893dd87
## family stale-line-numbers-after-row-insert (failing review r1-1, findings F1.1 and F1.2)

Defect form: a document line number written in a new register row or in the rewritten bullet was taken from the copy of the document made before the 17 rows were inserted, so every such number is 17 too low in the live file.

Search command (read-only, literal):
grep -nE -e 'lines? (642|639|2223|1658|1009|1111|2662|1545|1801|1821|710|1808)([ ,)"]|$)' -e 'lines (639|1009|1801|710) and' .dev/releases/backlog/issue-watcher-zero-setup/gap-coverage-761.md

Before-output sites (rows S-283, S-285, S-286, S-297, S-298 at lines 312, 314, 315, 326, 327, and the mixed-context sub-bullet at line 3613) cite: line 642, lines 639 and 2223, line 1658, lines 1009 and 1111, line 2662 (twice), line 1545, lines 1801 and 1821, typed lines 710 and 1808.

Coupled sites (other lines that state or depend on the same rule): the lines that cite these numbers are only the six above; the follow-up block (lines 3563 to 3588) and the rest of the bullet cite no document line number; the dated text kept in the bullet cites SPEC.md and contract line numbers, not document lines, and is not edited. The shifted live targets are: 659, 656, 2240, 1675, 1026, 1128, 2679, 1562, 1818, 1838, 727, 1825.

Fix: add 17 to each, after reading the live line. The two quotation marks around "#921 closed after PR #1032" and "#590 closed after PR #1036" in S-297 and S-298 are not literal text of P5-1, so the quote marks are dropped and the wording is paraphrased (P5-1 says "#921 (S-233, closed 2026-12-01T21:58:53Z after PR #1032)" and "#590 (S-114, closed 2026-12-02T04:22:00Z after PR #1036)").

after: (same command, after the fix)
after-count=0
