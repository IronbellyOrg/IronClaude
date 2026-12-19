# Coverage matrix (UC-1, step 1B.0 two-pass extraction)

Spec: `./source.md` (51 lines). Tasklist: `./TASK-WF-remediationSourc-20261217-232437.md` (125 lines). Run date 2026-12-17.

Method note (honest limits): Pass 1 (regex `ID_REGEX`) and the exact-match pass were run with the Grep tool over both files. Pass 2 rows and their containment matches were enumerated and judged by the orchestrator by reading; the 0.6 word-overlap ratio was not computed by a script, so the `containment` column is "orchestrator-estimated".

## Pass 1: parsed IDs (source.md lines 24 to 27)

| id | spec line | exact match in tasklist | method | matched tasks |
|---|---|---|---|---|
| REQ-1443001 | 24 | no token | none | [] |
| REQ-1443002 | 24 | no token | none | [] |
| REQ-1443003 | 25 | no token | none | [] |
| REQ-1443004 | 26 | no token | none | [] |
| REQ-1443005 | 27 | no token | none | [] |

parsed_total 5, matched 0, `coverage_pct` = 0.0000. Cause: the plan never writes a `REQ-` token (Grep for `ID_REGEX` over the tasklist found zero hits). The content of every one of these five is covered by a task (see the content-level column below), so the 0.0 is a traceability defect, not a missing deliverable.

Content-level match for the parsed rows (not part of the deterministic number): REQ-1443001/002 -> Tasks 1, 4; REQ-1443003 (seeding part) -> Tasks 1, 2 and the Constraints deferral line; REQ-1443004 -> Task 1 (unread cases); REQ-1443005 -> Task 1 (keep-incomplete cases) and Task 6 (tests/asks, sweep suites).

## Pass 2: inferred rows (each quote-pinned to a source.md line)

| id | spec line | quote (verbatim, shortened to the clause) | matched tasks | method | note |
|---|---|---|---|---|---|
| INF-001 | 28 | "A seeded `finished` row that is later cleaned up ... produces no `class_changed` or `result_changed`, adds no `unread_ticks` and never causes `stuck_partial`" | 5, 6 | containment (estimated) | `unread_ticks` is not asserted by name in Task 5 (only `out.reason` and `world.calls`) |
| INF-002 | 29 | "Replaying a reduced copy of the live payload through the production `observe()` and `pending.tick()` prints `complete = True` and `tick outcome = None`" | 4, 7 | containment (estimated) | |
| INF-003 | 30 | "A real producer pin: a settled Orca row run through the sweep's `to_json` carries `lifecycle == \"settled\"`, and the local constant equals `probes.WORKTREE_GONE_REASON`" | 1, 3 | containment (partial) | Task 3 hedges the `to_json` half |
| INF-004 | 31 | "The existing suites listed in the report's Test to verify section pass, and `make lint` passes" | 6 | containment (estimated) | |
| INF-005 | 32 | "The change is limited to the files listed under Files" | Constraints, 1 to 6 | containment (estimated) | Constraints section, not a task |
| INF-006 | 33 | "No new lint or type errors introduced" | 4, 6 | containment (partial) | only ruff is named; no type checker |
| INF-007 | 15 | "`observation.py` for Part A, Part B and a docstring line" | 4, 6 | containment | |
| INF-008 | 16 | "`test_observation.py` for the `row()` helper change and the full test matrix" | 1, 5 | containment | |
| INF-009 | 17 | "`test_module.py` for the tick level cases (the `scan()` helper gains lifecycle and sources)" | 2, 5 | containment | |
| INF-010 | 18 | "`test_watch_contract.py` for a local pin ... `settled`, `running` or `unknown`" | 3 | containment | |
| INF-011 | 19 | "`test_classify.py` for an optional pin of the lifecycle values" | 3 | containment | |
| INF-012 | 20 | "`test_probes_allowlist.py` only if the constant equality pin lives there (choose one home)" | 1 | containment | plan chose `test_observation.py` as the one home |

inferred_count 12, parsed_count 5. Pass 2 rows overlapping a parsed span (lines 24 to 27, and the line 7 paragraph) were dropped before this table.

## Summary fields

- `coverage_pct` (parsed only) = 0.0000, `unmapped_requirements` = [REQ-1443001, REQ-1443002, REQ-1443003, REQ-1443004, REQ-1443005] (all five by ID token; all five covered in content)
- `coverage_pct_union` = 12 / 17 = 0.7059 by the deterministic reading (inferred rows all matched; parsed rows 0 of 5); `unmapped_requirements_union` = the same five parsed IDs
- `S_dev_density` (union denominator) = 5 / 17 = 0.2941 (above the 0.20 escalation line, rule 5)
- `coverage_degraded: parsed-sparse` (12 inferred > 5 parsed, Step 1B.2b)
- `S_scope` = 7 tasks; `S_domains` = 2 (source code, tests)
