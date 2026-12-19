# Diff Analysis: Review Card Comparison (reflect pre-execution, plan designPlanFixes)

## Metadata
- Generated: 2026-12-18T13:20:00Z
- Variants compared: 2 (Variant 1 = reviewer-1 card, sonnet class; Variant 2 = reviewer-2 card, haiku class)
- Mode: A (--compare), depth standard, focus: correctness, coverage, deviation-classification
- Total differences found: 15 (debate denominator: structural 2 + content 8 + contradictions 2 + shared assumptions 3)
- Categories: structural (2), content (8), contradictions (2), unique (7), shared assumptions (3)
- Plan under review: `.dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-125911/TASK-WF-designPlanFixes-20261218-125911.md` (187 lines)
- Spec: `.dev/tasks/to-do/TASK-WF-designPlanFixes-20261218-125911/source.md` (section 10 = findings the plan had to fix)
- Citation correction (orchestrator, checked by Reading the plan): Variant 1 cites plan lines that are +29 above the real lines. Real lines: V1 "170" = plan line 141 (Task 8, line-44 sentence); "215" = 186 (Task 11 acceptance bullet); "93" = 64 (Task 3 header text); "199" = 170 (Task 10); "114" = 85 (Task 4 test paragraph); "81" = 52 (Task 2, NOT_OUTPUT sentence). Variant 2 plan lines are real (83-85, 85-88, 97-105, 186).
- Taxonomy (AD-5): every point carries exactly one level, L1 surface, L2 structural, L3 state-mechanics.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Grade vocabulary and layout [L1] | Prose map F1-F5 with labels Blocking (Missing), Blocking (Decision), Minor, Note (form only); five findings | Deviations list (n, category Drift, location, label HIGH/MEDIUM) plus findings-v2; labels Blocking (Missing), Blocking (Decision), Medium; four findings | Low |
| S-002 | Citation basis [L1] | Plan citations offset by +29 from the real plan (see Metadata); spec-role citations point at repo files (tests, common.sh) | Plan citations are real lines; one finding (F4) cites only spec lines and an input record (`artifacts/inferred-rows.json`) that is not part of the plan | Medium |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|-------|--------------------|--------------------|----------|
| C-001 | `tests/skills/test_worker_contract.py` write-verb audit [L3] | F1 Blocking (Missing): SKILL.md line 44 holds `gh api` and is classified by exact text at test_worker_contract.py:4827-4831; Task 8 edits that line, so the new line is unclassified and the old entry stale (:5221, :5225); Task 11 full suite cannot pass; the file is in no task and not in spec section 8 | Not mentioned | High |
| C-002 | Task 11 baseline method `git worktree add` under `mktemp -d` [L2] | F2 Blocking (Decision): project CLAUDE.md bans raw `git worktree add` for project worktrees; an executor baseline run is not one of the four allowed internal cases; change method (for example an exported tree) | Not mentioned | Medium |
| C-003 | e2e install test turns red from Task 3 to Task 10 [L2] | F3 Minor: `test_release_testing_e2e_install.py` asserts an exact list of four scripts (:817-832); no acceptance check of Tasks 3-9 runs it | Not mentioned | Medium |
| C-004 | Task 4 no-timeout PATH tool list [L2] | F4 Minor: list (bash, jq, sed, awk, tr, date, sleep) omits `dirname` (SELF_DIR line) and `cut` (`clip`, common.sh:190); cannot load common.sh | F2 Blocking (Decision): same omission; "following that tool list breaks startup or message handling" | Medium |
| C-005 | Task 4 tests vs Task 5 replacement of the interim body [L3] | Not mentioned (summary says every task depends only on lower numbers) | F1 Blocking (Missing): Task 5 removes the interim response but never updates the Task 4 tests that expect the interim line and forbid dispatch, so the required full-file run cannot pass | High |
| C-006 | Task 11 acceptance "or" clause [L3] | Not flagged as a defect (its summary treats Task 11 as requiring the full suite to pass) | F3 Blocking (Decision): the "or every full-suite failure is also present on a clean checkout" alternative can accept failing lint, sync or focused tests; limit it to full-suite failures | High |
| C-007 | Coverage records (`artifacts/inferred-rows.json`) [L2] | Not mentioned | F4 Medium: coverage extraction omits requirements (script layout, GitHub operation limits, allowed-file boundary); match percentage does not measure full coverage | Low |
| C-008 | Test-helper line ranges and Files-table wording [L1] | F5 Note (form only): NOT_OUTPUT spans lines 81-102 not 81-93; Files-table common.sh row (SKILL.md line 40) says "the three scripts", no task rewords it | Not mentioned | Low |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|--------------------|--------------------|--------|
| X-001 | Grade of the Task 4 PATH list omission (C-004) [L2] | Minor (not blocking) | Blocking (Decision) | Medium |
| X-002 | Meaning of Task 11 line 186 acceptance [L3] | Summary and F1 treat Task 11 as requiring the full suite to pass | F3 reads the same bullet as allowing the base comparison to replace "all checks pass" for lint, sync and focused tests | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | 1 | C-001 worker_contract audit finding with exact-text mechanism | High |
| U-002 | 1 | C-002 baseline method vs project worktree rule | Medium |
| U-003 | 1 | C-003 e2e install test red window | Medium |
| U-004 | 1 | C-008 form-only wording/range notes | Low |
| U-005 | 2 | C-005 interim-test replacement gap between Task 4 and Task 5 | High |
| U-006 | 2 | C-006 scope of the acceptance exception in Task 11 | High |
| U-007 | 2 | C-007 coverage-extraction omissions | Low |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 [L2] | A defect counts against the plan even when the spec itself is silent on it or is the origin of it (for example, spec section 8 allowed-files omits `test_worker_contract.py`) | Both cards flag items beyond spec section 10 | Decides whether C-001, C-003, C-008 are plan defects or spec gaps | UNSTATED, promoted |
| A-002 [L3] | An executor follows each task text literally, including parenthetical lists and acceptance bullets, and does not silently repair neighbouring tests | Both cards grade C-004 and C-005 on literal reading | Decides grade of C-004, C-005, C-006 (guard on acceptance) | UNSTATED, promoted |
| A-003 [L3] | The tests named (worker contract audit, e2e install, protocol tests) run in the real suite with no skip or xfail, so a stale entry or a four-script assertion really fails | Both cards assume the suite is live | Decides whether C-001 and C-003 fail in fact | UNSTATED, promoted |

## Summary
- Total structural differences: 2
- Total content differences: 8
- Total contradictions: 2
- Total unique contributions: 7
- Total shared assumptions surfaced: 3 (UNSTATED: 3, STATED: 0, CONTRADICTED: 0)
- Highest-severity items: C-001, C-005, C-006, X-002
- Only agreement point across cards: both flag the Task 4 PATH list (C-004); the grade differs (X-001)
- Taxonomy coverage: L1 = S-001, S-002, C-008; L2 = C-002, C-003, C-004, C-007, X-001, A-001; L3 = C-001, C-005, C-006, X-002, A-002, A-003
