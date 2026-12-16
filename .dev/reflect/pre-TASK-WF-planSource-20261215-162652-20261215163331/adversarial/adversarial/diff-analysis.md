# Diff Analysis: Reviewer-card (UC-1 pre-execution audit) Comparison

## Metadata
- Generated: 2026-12-15T16:50:00Z
- Variants compared: 2 (variant-1 = reviewer 1, analyzer persona, sonnet class, 8 findings, 80 lines; variant-2 = reviewer 2, qa persona, haiku class, 3 findings, 46 lines)
- Subject of both cards: plan `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/TASK-WF-planSource-20261215-162652.md` against `.dev/tasks/to-do/TASK-WF-planSource-20261215-162652/source.md`
- Total differences found: 32 (plus 3 promoted shared assumptions)
- Categories: structural (3), content (12), contradictions (6), unique (11), shared assumptions (3 promoted of 3 UNSTATED)
- Taxonomy tag (AD-5): L1 surface, L2 structural, L3 state-mechanics; auto-tagged by signal terms, highest level wins. Counts: L1 = 3, L2 = 13, L3 = 8 (24 debate points: S + C + X + A). Levels of the X points, which the Contradictions table has no column for: X-001 L3 (state and guard), X-002 L2, X-003 L1 (wording), X-004 L1 (formatting), X-005 L2, X-006 L2.
- Blind calibrator facts available to the analysis (from `t1-calibration.md` and the two reviewer-card calibrations, saved by the orchestrator): variant-1 C = 0.71; variant-2 C = 0.70; per-finding confidence V1 F1 0.65, F2 0.75, F3 0.45, F4 0.80, F5 0.70, F6 0.75, F7 0.85, F8 0.55; V2 F1 0.80, F2 0.60, F3 0.55.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Level |
|---|------|-----------|-----------|----------|-------|
| S-001 | Overall form | Prose findings F1 to F8, each with evidence and consequence, then a Recommendations list, then the findings block (presentation) | A deviations table with a Drift category and a Severity column, then Finding details, then the findings block (presentation) | Low | L1 |
| S-002 | Recommendations section | Present: one concrete recommendation per finding naming a target | Absent: recommendations appear only inside the finding details, and F3 gives no next action | Medium | L2 |
| S-003 | Scope disclosure | "What I checked" lists files and line ranges, "What held up" lists confirmed facts, "Not checked" lists gaps (organization of evidence) | "Adherence summary" counts 14 task units, 12 adherent, and a Notes section; no per-task evidence | Medium | L2 |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity | Level |
|---|-------|--------------------|--------------------|----------|-------|
| C-001 | Task 12: `--migrate` must keep a disabled job disabled, but `create_args` hard-codes `--enabled` | F1, blocking, unpassable check; cites net.py:52 and test pins | Not raised | High | L3 |
| C-002 | Task 12: what a missing `reuseSession` key means; existing tests compare the whole `exists` dict | F2, blocking, contradiction | Not raised | High | L3 |
| C-003 | Task 12: migration argv in `ASK_CONTROL` versus the harness inventory test | F3, blocking, inferred from tests/engine/test_callsite_inventory.py:496-502 | Not raised | Medium | L2 |
| C-004 | Task 5 "pure function, writes nothing" versus Task 4 record write and Task 6 state writes | F4, MAJOR, not blocking | F2, MAJOR, blocking | High | L3 |
| C-005 | Task 11: negative assertion on `--fresh-session` versus acceptance search that must find nothing in tests | Not raised | F1, blocking, unpassable check | High | L2 |
| C-006 | Task 8: `record` and `clear` lack state-dir, projects-dir and lock-path options | F5, MAJOR | Not raised | Medium | L2 |
| C-007 | Task 4: no order between "more than one terminal gives ambiguous" and "unmatched terminal gives unknown" | F6, MAJOR | Not raised | Medium | L3 |
| C-008 | Task 9 defers the `owned --help` check to Task 10; Task 10 never re-checks | F7, MINOR defect | Considered and not treated as a failure | Low | L2 |
| C-009 | Task 14 omits the case-sensitive title test follow-up of source.md:196 | F8, MINOR | Not raised | Low | L2 |
| C-010 | Accuracy of the Step 1B.0 coverage matrix | Not audited; confirms all five parsed REQ ids are covered | F3, MAJOR: matrix omits spans of source.md (133-160, 175-199, 323-328) | Medium | L2 |
| C-011 | Review scope actually covered | Reads plan lines 60-224 only; Tasks 1 and 2 not read; says so | States 14 task units checked and 12 adherent without per-task evidence | Medium | L2 |
| C-012 | Gate rules (no checkbox or numbered lines, `Covers:` placement, dependency order) | Verified, no defect | Verified, no defect | Low | L2 |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Is the Task 5 write-free promise a blocking defect? | Not blocking (MAJOR, blocking false) | Blocking (Decision) | High |
| X-002 | Is the Task 9 to Task 10 `--help` deferral a defect? | Defect (MINOR): Task 10 acceptance has no check, no ordering | Not a failure: the plan limits the Task 9 check to four commands "until then" | Low |
| X-003 | Do the T1 card's plan line numbers match the file? (intra-variant) | Says they do not, then cites the same numbers itself (plan:149, plan:186) | Cites the same numbers without comment | Low |
| X-004 | Severity of V2's own findings (intra-variant) | n/a | Table grades F1, F2, F3 MEDIUM; findings block grades them MAJOR with blocking true for F1 and F2 | Medium |
| X-005 | Are three tests pins of `--enabled`? | Says test_asks.py:573, test_sentinel_pins.py:155 and test_allowlist_asks.py:120 pin it | Not raised; the calibrator re-read found the third is not a pin (workspace value test) | Medium |
| X-006 | Does the plan owe upstream launch safeguards (source.md:193-199)? | Implicitly no: plan Constraints bar Coder repo edits (source.md:3) | F3 lists "upstream launch safeguards" among omitted requirement-bearing spans | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | Variant 1 | F1: disabled-job migration conflicts with the hard-coded `--enabled` argv | High |
| U-002 | Variant 1 | F2: missing `reuseSession` key and the exact-dict equality of existing tests | High |
| U-003 | Variant 1 | F3: migration argv versus the harness argv inventory test | Medium |
| U-004 | Variant 1 | F5: Task 8 option gap (dirs, lock path, Coordinator folder lookup) | Medium |
| U-005 | Variant 1 | F6: ordering between two overlapping answers (ties to source.md M-c) | Medium |
| U-006 | Variant 1 | F8: follow-up missing from Task 14 | Low |
| U-007 | Variant 1 | A Recommendations section naming a target per finding | High |
| U-008 | Variant 1 | Explicit "checked / held up / not checked" disclosure | Medium |
| U-009 | Variant 2 | F1: the required negative test breaks the plan's own repo-wide search check | High |
| U-010 | Variant 2 | F3: audit of the coverage matrix itself (accounting defect, not a plan defect) | Medium |
| U-011 | Variant 2 | Per-task adherence counts (14 units, 12 adherent) | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|-----------|------------------|--------|--------|
| A-001 | The plan, spec and repository are unchanged since the Wave 0 snapshot (no drift), so line citations stay valid (UNSTATED; state assumption) | Both cite plan, spec and repo lines | High | Promoted [SHARED-ASSUMPTION], L3 |
| A-002 | Tasks run in plan order and each task's acceptance is judged at its own task, so a forward reference inside an acceptance bullet is a defect (UNSTATED; transition and ordering assumption) | C-008, C-004 | Medium | Promoted [SHARED-ASSUMPTION], L3 |
| A-003 | Existing repository tests are binding constraints: an acceptance criterion that would force an existing assertion to fail is a plan defect (UNSTATED; invariant assumption) | C-001, C-002, C-005 | High | Promoted [SHARED-ASSUMPTION], L3 |

STATED assumptions not promoted: both reviewers say they ran nothing and judged by reading only; both apply the consequence-based grading rule (blocking only when a decision, an acceptance check or safety changes).

## Summary
- Total structural differences: 3
- Total content differences: 12
- Total contradictions: 6
- Total unique contributions: 11
- Total shared assumptions surfaced: 3 (UNSTATED: 3, STATED: 2 not promoted, CONTRADICTED: 0)
- Highest-severity items: C-001, C-002, C-004, C-005, X-001
- Debate point count for convergence: S 3 + C 12 + X 6 + A 3 = 24 (U points feed the scoring and the refactor plan, not the convergence count)
