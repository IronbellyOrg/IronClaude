# Tier 1 reflection card (UC-1, pre-execution)

Spec: .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-062844/source.md
Plan: .dev/tasks/to-do/TASK-WF-issueWatcherW11R-20261202-062844/TASK-WF-issueWatcherW11R-20261202-062844.md
Coverage map: artifacts/coverage-matrix.json (parsed 6, matched 4; inferred 18; union 24, matched 18; coverage_pct_union 0.75; S_dev_density 0.25; coverage_degraded parsed-sparse)

## Root cause / deviation section

1. The plan's task order is consistent with its dependencies: 1,2 -> 3; 4 -> 5, 8; 6 -> 7, 11; 3,5,6,7,8 -> 9; 5,6 -> 10; 9 -> 12; 10 -> 13. No cycle.
2. Parsed-unmapped IDs R-1 and T-11 (source.md): the plan implements R-1 in Tasks 2 and 3 without writing the label R-1; the matcher is exact-string, so this is a labelling gap, not a content gap. T-11 is named in the source only; the plan has no task text that carries the label.
3. Inferred rows INF-002 (D-2, one revalidation per cycle), INF-004 (D-4, launch_prompt in the entry), INF-005 (D-5, prompt equality), INF-007 (D-8, extracted helpers) sit just under the 0.6 containment limit. Tasks 4 and 9 state the behaviour in different words; no row looks absent in substance.
4. Tasks 3 and 7 both add rows to REASON_TABLE and edit the same pinned lists in tests/issue_watch/test_audit.py, and Task 7 does not depend on Task 3. Sequential execution makes this safe; each task must re-read the pinned lists before editing.
5. Task 1 requires a red run on unchanged code and saves it at ./artifacts/t1-red.log; Task 3 requires a green run at ./artifacts/t3-green.log. Both are checkable on disk.

## Coverage / acceptance section

- Every task carries Acceptance criteria with a runnable `uv run pytest` command.
- Task 9 acceptance names ten cases, four probe cases and four crash points; the source's section 6 test list was not compared line by line with these names (UNVERIFIED).
- No task changes OPERATION_ID_PATHS; AUTO_RETRY_ALLOWED stays False; no task runs Orca. Matches the source's section 9 steps 2 and 3 only.

## Structural / tech-debt section

- Task 8 changes `_Cand.issue` to optional; the only reader needing a value is `_approve`, which the new pass does not call.
- Task 4 changes the store schema 2 to 3 with a pure migration (no clock); retry_at stamped from updated_at (D-6).
- Docs Tasks 12 and 13 edit by line number from the source; line numbers can drift after code tasks (the plan says to re-read each location).

## Self-assessed confidence

0.78 (single-agent, in-context; to be re-graded blind).
