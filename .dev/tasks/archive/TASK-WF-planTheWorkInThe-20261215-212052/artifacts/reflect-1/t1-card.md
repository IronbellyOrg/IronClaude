# Tier 1 reflection card (UC-1, pre-execution)

Spec: ./source.md (snapshot of the brief). Tasklist: ./TASK-WF-planTheWorkInThe-20261215-212052.md (14 tasks, 6 phases).
Parsed requirement IDs (R-, REQ-, SPEC-, T-): 0. Inferred rows (Pass 2): 15. inferred_count > parsed_count, so coverage_degraded: parsed-sparse (table-wide pre-filter: no Tier 1 stop).

## Coverage matrix (all rows inferred, quote-pinned, containment by reading the matching task)

| Id | Quote (source.md) | Line | Task | Match |
|----|-------------------|------|------|-------|
| INF-001 | "Add one row per William story (the 24 of epic E4, closed ones included so counts stay whole) to `plan/person-overrides.tsv`" | 17 | Task 2 | covered |
| INF-002 | "Change `plan/theme-owner.tsv` rows 6 and 9 from William to Clay." | 17 | Task 2 | covered |
| INF-003 | "Make `scripts/split4.sh` stop giving William a share" | 18 | Task 6 | covered |
| INF-004 | "update the William checks in `scripts/check-workmap.py` (15 mentions)" | 18 | Task 8 | covered |
| INF-005 | "plus the single William mentions in `scripts/epic-files4.py`, `scripts/by-owner-table.py` and `scripts/work-map.sh`" | 18 | Task 9 | covered |
| INF-006 | "Re-run in the 6 Dec order" | 19 | Task 10 | covered |
| INF-007 | "then `check-workmap.py` until it prints ALL PASS" | 19 | Task 11 | covered in text, blocked in practice (finding F1) |
| INF-008 | "Delete the six William rows of `plan/assignee-exceptions.tsv`" | 19 | Task 11 | covered |
| INF-009 | "Append a dated entry to `PROCESS.md` and `apply-log.md`; never rewrite history files." | 19 | Task 13 | covered |
| INF-010 | "State the real counts you get" | 19 | Tasks 11, 13 | covered |
| INF-011 | "An independent review of the rebuilt files: a fresh reviewer who has not seen your notes" | 20 | Task 12 | covered |
| INF-012 | "open the pull request with `/sc:pr-submit --monitor 3 --head <branch> --base integration`" | 21 | Task 14 | covered |
| INF-013 | "Decide from how the scripts model iteration membership whether they leave the Iteration 4 handoff" | 13 | Tasks 4, 6, 7 | covered |
| INF-014 | "You write no GitHub issue, assignee, label or board field, and nothing in ClickUp." | 25 | Constraints | covered |
| INF-015 | "Result file (stub first)" | 26 | Tasks 1, 13, 14 | covered |

coverage_pct (parsed): null. coverage_pct_union: 1.0 by containment (15 of 15 have a task). Unmapped: none.

## Grounded findings from reading the files the tasks name

F1 (blocking, missing): the plan cannot reach ALL PASS. `scripts/check-workmap.py:60-83` (check 2) fails every story whose GitHub state is not OPEN (`it["state"] != "OPEN"`). `william-removal/evidence/plan-stories-live.tsv` lists 27 stories as CLOSED today, among them the closed William stories #825 and #1163 that the brief keeps "so counts stay whole". No task changes check 2, and Task 8 lists the edits to that script without it. Task 11 requires ALL PASS. Either check 2 must accept stories closed after the plan was published, or the closed stories must leave the set, which contradicts the brief.

F2 (blocking, decision): Task 2 acceptance says `william-removal/reassign-rows.tsv` lists "22 open issues". The file has 23 rows (18 Clay, 5 Ryan). Rows 376 and 1261 are not among the 24 William plan stories (#376 is already Clay's in `plan/SPLIT-ALL.tsv`, #1261 is not a plan story), and #313 and #825 are in the 24 but not in the file. The check as written cannot be satisfied.

F3 (blocking, decision): Task 10 acceptance names "the 17 Clay keys of Task 2". Task 2 has 18 Clay keys; after the five Iteration 5 moves 13 remain in Iteration 4.

F4 (medium): Task 3 says the raw file shows swill-ib on "seven issues" and clayphi on the two Coder stories. `jq` on `open-issues-raw.json` gives swill-ib on 5 issues (973, 961, 956, 927, 672; 7 was a line count) and Coder 10505 clayphi, 10569 no assignee. The acceptance (zero swill-ib) is unaffected.

F5 (note): Task 5 reads "ten xlink files"; ten are listed (04, 05, 08, 15, 16, 19 to 23). Correct.

## Verdict

Plan is complete in scope, with three blocking defects in its acceptance logic (F1 to F3). confidence_self_report: 0.78.
