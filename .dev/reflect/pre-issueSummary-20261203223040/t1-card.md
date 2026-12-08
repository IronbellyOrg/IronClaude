# Tier 1 reflection card (UC-1, pre-execution)

Spec: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-222150/source.md (28 lines, the issue 820 summary)
Plan: .dev/tasks/to-do/TASK-WF-issueSummary-20261203-222150/TASK-WF-issueSummary-20261203-222150.md (154 lines, 6 phases, 10 tasks)
Authored by: the orchestrator inline (requirements-analyst fallback). Self-reported confidence: 0.80 (read but not an input to calibration).

## Coverage / acceptance (qa slice)

Pass 1 (labeled IDs) found 0 requirement IDs in the spec. Pass 2 inferred 7 rows, all on source.md:11 (the spec's one requirement paragraph). The deterministic containment matcher (threshold 0.6, single task item) matched 4 of 7 (artifacts/coverage-matrix.yaml: coverage_pct_union 0.5714, S_dev_density 0.4286). The 3 rows it did not match are, on a manual read, spread over several tasks, so they are matcher misses and not necessarily plan gaps:

| Row | Requirement (source.md:11) | Matcher | Manual read |
|---|---|---|---|
| INF-001 | slo_numbers has no caller; a small reader (status field or command) must be built | none (0.455) | covered by plan Task 5 (cycle.slo_report) and Task 7 (slo verb), plan lines 78-119 |
| INF-002 | reach audit.jsonl.2 to .4 | Task 2 (0.875; a false hit, the real owner is Task 3) | covered by Task 3 (plan line 52) |
| INF-003 | bigger read budget | none (0.5) | covered by Task 3 (plan line 56) |
| INF-004 | handle-identity guard (DC-1) first | Task 1 | covered by Task 1 (plan line 28) |
| INF-005 | review recorded as issue comment or ledger line; owner decides in chat | Task 10 | covered by Task 10 (plan line 145) |
| INF-006 | three owner decisions are still open | Task 9 | covered by the Constraints section (plan line 19-24) and Tasks 9 and 10 |
| INF-007 | someone must run the four numbers and review them with the owner | none (0.353) | NOT done by the plan: the Constraints section (plan line 19) excludes the review itself because the watcher is not live; the plan only delivers the reader and the runbook |

## Deviations and risks (analyzer slice)

1. Dependency order defect: Task 2 declares `Depends on: Task 1` (plan line 40) but its third acceptance bullet (plan line 47) needs "the longer name list of Task 3". Task 2 cannot meet that bullet until Task 3 exists.
2. Window mismatch: `cycle.slo_numbers` applies the 7-day window only to cycle lines (cycle.py:2362); the p95 wait and the claimed share use every launched line read. Task 5 (plan line 82) puts `window_days` in the report, which can read as if all four numbers cover 7 days.
3. The plan edits the design (Task 9) after the code (Tasks 1-8): acceptable, but Task 9 says no sentence may still call the SLO caller "future work" while the first live enable date is still open.
4. Rotation race: Task 1 says a duplicate-identity handle is skipped and "the walk continues with the next name". After a rotation mid-read the file that held the newest older lines may now sit under the next name; the plan's acceptance covers duplicates (plan line 36) but not a line lost between two renames.
5. The Constraints section (plan line 20) says no task edits the live-test record; consistent with docs/designs/issue-watcher.md:33.

## Structural (refactorer slice)

Scope: 3 source files (audit.py, cycle.py, cli.py), 4 test files, 2 design docs. S_scope 10 files (10 tasks), S_domains 3 (code, tests, docs), S_dev_density 0.4286 (union). Reuse: the plan reuses `_read_store_doc`, `_streak_for` pattern and the `status_command` shape; no new abstraction beyond `read_history` and `slo_report`.

## Recommendations (actionable)

R-1: change plan line 40 of the tasklist so Task 2 depends on Task 3 or move its third bullet to Task 4; verifier: re-read the Depends on lines against the bullets.
R-2: in Task 5 (plan line 82) name which of the four numbers the 7-day window covers and either window (a) and (c) in `slo_report` or document that they cover all lines read; verifier: a test in Task 6 with a line older than 7 days.
R-3: say in the plan Constraints that INF-007 (the review itself) is deferred until the first live enable and who owns it; verifier: the Constraints text names the owner decision.
