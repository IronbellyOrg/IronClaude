b7379387a0856ef93845a420fe1acd9ac8e46578
family log-line-content: defect form: a generated change-log line of the end section that gives no change text (a placeholder), names only "register" without the row S-nn, or credits two pull requests with one verb, or says built without the pull request number, the merge SHA, the merge date and a path:line
command: read-only scans over the end-section log lines: grep -c -E 'edit of the text named|full text at feed line'; entries column register without S-nn; a script counting lines whose what-field names two or more distinct PR #n; grep -c -w built
before: 39 placeholder lines, 27 register lines without S-nn, 9 lines with two pull requests in one clause, 16 lines with built (counts of the fixer's report on the reviewed tree r1-1)
coupled sites: the generator in the fixer's scratch folder (removed), the feed records of the end edits, the one-to-one count (690 records, 690 lines)
--- before-output (run at 2026-12-02T02:34:00Z from the fixer's report) ---
39 27 9 16
after: 0 0 0 0; 92 log lines changed, each applied with Edit and checked equal to the generator output

family not-re-read-and-register-times: defect form: a statement in the not-fully-re-read list or the paragraph that a register row contradicts (SPEC.md and WORKER-CONTRACT.md lines said to have no register row), a read time written for a source that its register row does not hold, and negative statements without fields (cited nowhere, cited once, no gap row names them)
command: whole-word grep over the register section for each source number and file name named in the list (grep -c -E '(^|[^0-9])#<n>([^0-9]|$)'); a scan of every full timestamp written in the end section against the read-time columns of the rows it names
before: SPEC.md lines 327, 585, 633, 651 and WORKER-CONTRACT.md lines 312 to 331 listed as having no register row although S-47 and S-04 record them (Task 27); three time ranges of 2026-12-02 written as reads of S-203, S-208, S-225 and S-226; three negative statements without fields
coupled sites: queue record unowned: register for Task 10 (feed line 1246)
--- before-output: as in the report ---
after: the items are removed or reworded from the rows; the times appear only as feed lines (809, 810, 828, 863, 1193, 1194, 1213, 531) and the text says S-203, S-208, S-225 and S-226 hold only the Task 2 reads; the scans for the 14 numbers return 0 each (286 lines) and #1031 returns 2 lines
