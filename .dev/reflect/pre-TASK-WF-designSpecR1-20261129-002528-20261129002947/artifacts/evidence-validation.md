# Evidence Validation Report (second review)

Report under validation: `.dev/reflect/pre-TASK-WF-designSpecR1-20261129-002528-20261129002947/REPORT.md` (scope: Summary to Notes; the Inferred requirements table was skipped because `artifacts/tools/coverage_match.py` re-checked each quote).
Validator: `evidence-validator` agent (read-only tools). It could not write this file, so the orchestrator transcribed its reply here without changing a verdict. Method: every distinct citation (60, counting a use separately only where that use fails) was re-Read from scratch; none skipped. Suggested status: partial.

## Verdicts

S = SUPPORTED, D = DROPPED. Rows 1 to 60 in the validator's order; only the dropped rows carry a reason.

| ids | citations | verdict |
|---|---|---|
| 1 to 12, 14 to 37, 39 to 53, 55 to 60 | P:6, 19, 21, 22, 23, 26, 35, 37, 40, 48, 51, 52; P:60, 64, 65, 71, 71-120, 75, 76, 84, 95, 99, 101, 109, 112, 114, 125, 131, 143, 155, 158, 159, 160, 161, 181, 192, 196, 198; S:65, 252, 254, 260, 268, 281; R:76, 107, 625, 634, 637, 643; story:22; retry.md:214; .gitignore:48, 56, 169; CLAUDE.md "--name issue-<N>-<words>"; artifacts/coverage-matrix.json (no row for S:268) | S |
| 13 | P:52 as "Task 4 acceptance at lines 75 and 52" (R-01 File bullet) | D |
| 38 | P:192 as "names the later one" (Finding 9, C-010 evidence cell) | D |
| 54 | retry.md:211 (INV-007) | D |

## Dropped citations

- **#13**, Recommendation R-01 "Task 3 acceptance near line 65; Task 4 acceptance at lines 75 and 52". P:52 is the acceptance of Task 2 (the visibility gate), not Task 4. Supported restatement: Task 2 acceptance at line 52, Task 4 acceptance at line 75.
- **#38**, Finding 9 (C-010) evidence cell "P:131 names the earlier snapshot and P:192 names the later one". P:192 says only that the proposal names "the snapshot identifier it was built from". Supported restatement: P:131 names the snapshot finalized in Task 8; P:192 names the snapshot the proposal was built from (which P:168, not cited, makes the Task 11 snapshot).
- **#54**, INV-007 "the executor's revert never deletes ignored `local/` (retry.md:211, retry.md:214)". Line 211 is exclusion rule 6 (`.dev/` paths not named in `files=`) and says nothing about ignored files. Supported restatement: retry.md:214 says an ignored path absent from both `$start` and `now` is never deleted; retry.md:243 (not cited) builds the snapshot with `git add -A`, which leaves ignored files out.

## Notes, none counted as drops (each was restated in the report by `artifacts/tools/fix_dropped.py`)

- Coverage verdict said "INF-065: matched"; the matrix row says unmapped (best Task 5, 0.5714). The counts 46, 38, 47, 0.5802 and 0.8261 re-derive correctly (8 unmapped P0 rows: INF-009, 035, 053, 054, 055, 065, 066, 070).
- Finding 1 (C-002): S:268 holds the item INV-008 of the earlier report; M-16 is at S:278, not S:268. The quote was verified.
- Finding 8 (C-007) said an issue "is silently rejected", but P:84 makes the guard fail the run with a named error.
- Finding 4 (C-006): "those sessions become `ambiguous`" is an inference; P:109 also attributes by branch, and `ambiguous` is defined only for a repository name that maps to 0 or 2 repositories.
- R-02 and R-05 called lines 37 and 155 "acceptance"; they are body text (label error only).
- INV-005 listed n of 2, 3, 6, 7 and 10; the orchestrator re-computed: at p75 the two rules also differ at n of 11, 14, 15 and on, and never differ at p25 or p50.
- Host counts in Finding 4 (53 folders, 35 plain, 18 worded, 11 for issue 655) are not file:line citations; the validator could not list directories. The orchestrator counted them with `ls` (merge-log.md, change A row 5) and re-checked the premises at the start of this stage. `issue-834-clean` exists under `worktrees/IronClaude/`.
- Review-mechanics values (rule 4, C 0.72, S_dev_density 0.4198) match `artifacts/tier_decision.yaml`. No structural assertions were supplied.

citations_total: 60
citations_revalidated: 60
citations_dropped: 3
citations_dropped_extrapolated: 3
