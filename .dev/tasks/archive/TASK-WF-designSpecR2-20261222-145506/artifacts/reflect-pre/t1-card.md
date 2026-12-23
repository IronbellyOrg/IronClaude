# Tier 1 reflection card (UC-1, pre-execution)

Run: reflect-pre-designSpecR2-20261222T150925Z. Spec: `source.md` (the revised design, 178 lines). Plan: `TASK-WF-designSpecR2-20261222-145506.md` (21 tasks, 8 phases, 311 lines).

## Coverage (deterministic matcher; `artifacts/coverage-matrix.json`)

- Parsed requirements (Pass 1, regex): 11 ids: REQ-1301001 to REQ-1301005 (source.md:172-176 block) and the owner-reading labels R-1 to R-6 (source.md:142-147; the regex treats `R-<n>` as a requirement id). All 5 REQ ids match a `Covers:` line (plan lines 36, 50, 63, 79, 94, 108, 122, 138, 151, 164, 177, 192, 205 and 305). R-1 and R-6 match task text (Task 21 notes); R-2 to R-5 appear only in Constraints (plan line 19), which the matcher does not scan. `coverage_pct` = 0.6364 (7 of 11).
- Inferred requirements (Pass 2): 50 rows INF-001 to INF-050, each a verbatim quote of one source line with a citation (all 50 quotes re-checked as substrings of their cited line by the matcher; 0 dropped).
- Union coverage: 51 of 61 rows matched, `coverage_pct_union` = 0.8361. 10 rows are unmapped by the string rule: R-2, R-3, R-4, R-5, INF-008, INF-011, INF-035, INF-047, INF-048, INF-049.
- `inferred_count` (50) is above `parsed_count` (11), so the parse-density guard fires: `coverage_degraded: parsed-sparse`. `S_dev_density` = 10/61 = 0.1639.

## Reading of the 10 unmapped rows (each re-read against the plan)

- Carried by the plan Constraints (line 19), not by a task body: R-2, R-3, R-4, R-5 (R-1 and R-6 are named there too and also in Task 21).
- Covered in substance, lexical match too low: INF-008 (level bullets unchanged: Tasks 8 to 11 body and acceptance), INF-011 (checker message texts: Task 1 body), INF-035 (never a STOP and never removes anything: Task 16 acceptance, Constraints line 21), INF-047 (size gate: Constraints, Task 3 and Task 21), INF-049 (create mode never assigns or labels: Task 18 helper call with `--no-assign --no-label`, Constraints), INF-048 (reader unchanged: Task 4 acceptance, Constraints byte-identical list).
- No requirement found that the plan drops.

## Findings

- F1 (Note): the plan edits the quoted-text of `refs/create.md` line 86 only and keeps line 88 byte-identical (Task 7), consistent with source.md:104 and with the pin `PLAN_SECTIONS_SENTENCE` (tests/skills/test_issue_protocol.py:2887). No contradiction found.
- F2 (Medium, unverified claim): Task 3 and source.md:80 predict exactly 9 failed and 19 passed. The 19 passes assume the eight T-leak items and the two T-base items pass on today's files and that T-real fails for all eight; nothing was run. The task turns the prediction into a stop rule, so the risk is a stop, not a wrong edit.
- F3 (Medium, size): the scope is far above the issue's 300-line limit; Constraints and Task 3 stop at the size gate and offer a two-part split (Tasks 1 to 15, Tasks 16 to 21). The split cut is stated in both places.
- F4 (Note): Task 7 holds many edits in two test files and two protocol files; it is one reviewable change only because all edits follow one rule (Priority first), and its acceptance runs the three test files.
- F5 (Note): the Project `Priority` field and its options were never read live (source.md:112); Task 16 and Task 17 treat it as optional and test `field not found` and `option not found`.
- F6 (Note): `Start state:` bullets appear only as `none` opt-outs on Tasks 16, 18 and 19; each names a file and line that exists (issue_prepare.py:350 is `parse_args`).

## Risks

- Priority moves to the first heading of all eight templates; the create templates and many pinned tests change (source.md:104, plan Tasks 5 to 7).
- Scope exceeds the issue's allowed-file list by the four extra files (answered yes) and by the Priority write-path files (reading R-4).
- The helper change reaches a live GitHub Project through GraphQL that no test can exercise live; tests use the scripted fake (Task 17).

## Recommendations

- Keep the size gate in Task 3 and the split cut named in Constraints and Task 21.
- Before Task 16, read the helper's call budget again after the change (Task 16 records the worst case in `./artifacts/t16-calls.txt`).

reviewer_model_self_report: not applicable (orchestrator inline card)
