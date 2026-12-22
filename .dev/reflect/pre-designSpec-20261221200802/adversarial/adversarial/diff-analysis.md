# Diff Analysis: reviewer-card Comparison (reflect Wave 4, UC-1 pre)

## Metadata
- Generated: 2026-12-21T20:30:00Z
- Variants compared: 2 (variant-1 = reviewer 1, analyzer lens, haiku class, FAIL 0.96, calibrated C 0.74; variant-2 = reviewer 2, qa lens, opus class, FAIL 0.80, calibrated C 0.89)
- Focus: correctness, coverage, deviation-classification
- Subject under review: plan `.dev/tasks/to-do/TASK-WF-designSpec-20261221-200046/TASK-WF-designSpec-20261221-200046.md` against `source.md` (same folder)
- Total differences found: 23 (structural 2, content 12, contradictions 3, shared assumptions 6) plus unique contributions U-001..U-011
- Taxonomy: L1 surface S-001, S-002; L2 structural C-002..C-012 minus L3 tags; L3 state mechanics C-001, C-003, X-001, A-004, A-005

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Level |
|---|------|-----------|-----------|----------|-------|
| S-001 | Card form | Table converted by the orchestrator into the card schema; 2 findings, `adherence_summary` field | Native YAML card; 12 findings plus `inferred` list | Low | L1 |
| S-002 | Grade vocabulary | Blocking (Decision) and Medium only | Blocking (Decision), Blocking (Missing), Medium, Note | Low | L1 |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Severity | Level |
|---|-------|-----------|-----------|----------|-------|
| C-001 | Task 5 grace hold vs existing single-wake tests (A1 / Q1) | Blocking (Decision): Task 5 says new working rows stay silent, but `tests/engine/test_quiet_tick.py:303-313` and `:342-348` must "pass unchanged" | Blocking (Decision): same conflict, adds `:199-241`, `tests/coord_watch/test_changes.py:84-124`, constants pin `:650-652`; fix = move fixtures to a wake-now class | High | L3 |
| C-002 | gh pull-request paging (A2) | Medium: Task 10 allows one fixed `gh pr list ... --limit 100` and rejects every extra flag, Task 11 needs paging; no permitted page selector | Not raised as paging. Q6 (check named for the gh call) and Q12 (gh pages inside the 100 s sweep timeout) touch the same two tasks | Medium | L2 |
| C-003 | Where a held row is recorded (Q2) | Not raised | Blocking (Decision): record goes to baseline only, so an accepted wake drops it and I6 breaks | High | L3 |
| C-004 | Task 11 repository-name read (Q3) | Not raised | Blocking (Decision): `git remote get-url origin` is not in the sweep `ALLOWED_GIT` (`probes.py:99-111`, pinned at 4) | High | L2 |
| C-005 | Start state bullets (Q4) | Not raised | Blocking (Missing): Tasks 2 and 8 lack the bullet the plan gate requires | High | L2 |
| C-006 | Fail-before records (Q5) | Not raised | Medium: only Task 1 records red and green runs | Medium | L2 |
| C-007 | Check named for the gh call and rejected-argv test (Q6) | Not raised | Medium | Medium | L2 |
| C-008 | Task 9 isolated orca runner (Q7) | Not raised | Medium, unverified safety point | Medium | L2 |
| C-009 | Coverage matrix completeness (Q8) | Not raised | Medium: spans of source.md missing; REQ-1347003/4 cited at wrong lines | Medium | L2 |
| C-010 | Undelivered spec items (Q9) and same-PR tie (Q10) | Not raised | Medium x2 | Medium | L2 |
| C-011 | Wording and regression guards (Q11, Q12) | Not raised | Note x2 | Low | L2 |
| C-012 | Breadth of reading | 7 `checked` entries (engine tests, allowlist, worker env) | About 22 `checked` entries across engine, coord_watch, sweep, tests, docs | Medium | L2 |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Does an accepted wake drop a held record (Q2)? | (silent) | `_accept` (`pending.py:163-175`) sets baseline to the slot snapshot, so held records are dropped and the row can be postponed forever. Counter-text in the code: `detect` starts the snapshot as a copy of the baseline (`changes.py:246-247`), so a record stored at an earlier tick survives | High |
| X-002 | Is the paging gap a defect the executor causes or a defect inherited from the spec (A2)? | Inherited from the spec (`source.md:119-121`), plan repeats it | Silent; treats Task 11 as implementable once the origin read is fixed | Medium |
| X-003 | Is a missing Start state bullet blocking for Task 2 (Q4)? | (silent) | Blocking (Missing) for Tasks 2 and 8. The gate text (`quality-gates.md:32`) names "changes a CLI command"; Task 2 changes an environment rule, not a flag | Medium |

## Unique Contributions

| # | Variant | Contribution | Value |
|---|---------|--------------|-------|
| U-001 | 1 | A2 paging contradiction between Tasks 10 and 11 | High |
| U-002 | 2 | Q2 held-record placement | Medium (mechanism disputed) |
| U-003 | 2 | Q3 allowlist hole in Task 11 | High |
| U-004 | 2 | Q4 Start state gate failure | High |
| U-005 | 2 | Q5 red and green evidence | Medium |
| U-006 | 2 | Q6 named check for gh | Medium |
| U-007 | 2 | Q7 isolated runner for status | Medium |
| U-008 | 2 | Q8 coverage matrix spans | Medium |
| U-009 | 2 | Q9 undelivered spec items | Medium |
| U-010 | 2 | Q10 one pull request tie | Medium |
| U-011 | 2 | Q11 and Q12 notes | Low |

## Shared Assumptions

| # | Assumption | Source Agreement | Classification | Promoted | Impact |
|---|------------|------------------|----------------|----------|--------|
| A-001 | An executor follows the plan text literally, so a plan sentence that contradicts a test is a defect rather than a hint | C-001 | UNSTATED | Yes | High |
| A-002 | The source lines cited in the plan and cards still match the working tree (no edits since the plan was written) | C-001, C-004 | STATED (calibrators re-read them) | No | Low |
| A-003 | "pass unchanged" means no edit to the test file or its fixtures | C-001 | UNSTATED | Yes | High |
| A-004 | The run is static: neither reviewer executed the code, so runtime claims (record survival, paging behaviour) rest on reading | C-001, C-002, C-003 | UNSTATED | Yes | High |
| A-005 | Blocking is graded by what changes if the text is corrected (decision, missing, safety), not by the label | C-001, C-003, C-004, C-005 | STATED (output style) | No | Medium |
| A-006 | The plan reviewed is the plan the executor will receive (no later rewrite before `/sc:implement`) | C-001..C-011 | UNSTATED | Yes | Medium |

## Summary
- Total structural differences: 2
- Total content differences: 12
- Total contradictions: 3
- Total unique contributions: 11
- Total shared assumptions surfaced: 6 (UNSTATED: 4, STATED: 2, CONTRADICTED: 0); promoted: A-001, A-003, A-004, A-006
- Highest-severity items: C-001, C-003, C-004, C-005, X-001
