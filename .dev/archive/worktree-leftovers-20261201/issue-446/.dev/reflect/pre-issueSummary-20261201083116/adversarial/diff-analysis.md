# Diff Analysis: Review Card Comparison (pre-execution audit of TASK-WF-issueSummary-20261201-082915)

## Metadata
- Generated: 2026-12-01T08:40:00Z
- Variants compared: 3
  - Variant 1 = reviewer-1-card.md (sonnet, analyzer), verdict PASS (with notes), 23 lines
  - Variant 2 = reviewer-2-card.md (haiku, qa), verdict FAIL, 24 lines
  - Variant 3 = reviewer-3-card.md (opus, refactorer), verdict FAIL, 33 lines
- Plan under review: .dev/tasks/to-do/TASK-WF-issueSummary-20261201-082915/TASK-WF-issueSummary-20261201-082915.md (5 tasks)
- Spec: same folder, source.md
- Focus areas: correctness, coverage, deviation-classification
- Total differences found: 20
- Categories: structural (2), content (9), contradictions (2), unique (7), shared assumptions (2 promoted)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|------|-----------|-----------|-----------|----------|
| S-001 | Section layout | `Findings` (3 numbered Notes) + `Checked and found no defect` (7 items) | `Deviations` (1 item with taxonomy label Drift + reviewer grade) + separate `Coverage-matrix note` + `Checked` (4 items) + runtime caveat | `Findings` (8 numbered, each graded Blocking/Medium/Note) + `Checked` (10 items) + runtime caveat | Low |
| S-002 | Verdict line | `PASS (with notes)`, no counts | `FAIL`, no counts | `FAIL (2 blocking, 1 medium, 5 notes)` with counts | Low |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|-------|-----------|-----------|-----------|----------|
| C-001 | Overall verdict | PASS with notes | FAIL | FAIL | High |
| C-002 | Missing test coverage for re-check after each wait, continue-when-gone, no-raise-for-long-hooks, no Orca env change (source.md:11; plan:30,32 vs plan:37,47,50) | Not raised; lists "Task 2 needs no new test code" as no-defect | Deviation 1: Drift, reviewer label MEDIUM, graded Blocking (Missing); notes the checker only searches listed phrases (test :896-902) | Finding 2: Blocking (Missing); fix = add continue-when-gone and re-check phrases (ideally no-raise) to Task 1 acceptance and RULE_PHRASES | High |
| C-003 | Age phrase wording mismatch (plan:31 "its age taken from the file's modification time" vs plan:37 `age from its modification time`) | Note 1 | Not raised | Medium (finding 3) | Medium |
| C-004 | Task 2's claim that removing any one phrase makes `_check_rule` raise (plan:52) vs existing all-phrases mutation test (test :1276-1283) | Note 2: "No required behaviour changes" | Not raised | Note 4; adds that a per-phrase pattern exists at test :1227-1256 | Low |
| C-005 | Task 1 insertion position breaks the "last bullet of this rule" pointer at WORKER-CONTRACT.md:43 | Not raised; checked "Task 1 anchor sentence occurs once" | Not raised | Blocking (Decision), finding 1; fix = insert before the private-index sub-bullet or allow :43 to name it | High |
| C-006 | Task 5 citation accuracy (plan:84) | Note 3: WC-5 is at :61 cited as `:59`; lock sentence at :46 cited as `:45`; executor must re-read | Not raised; checked "citation check named" | Notes 6-7: `:46` on tech-ref line 712 cites WC-10 (unrelated); other stale numbers (:292, :325, :712, :713) left by narrow scope | Medium |
| C-007 | Task 3 design (plan:58) | Checked: section delimiter works (WC-10 at :47) | Not raised | Note 5: partly repeats Task 2; "inside WC-9" tested for one phrase only; companion does not say where to put old sentence back | Low |
| C-008 | Task dependency order | "task dependency order is sound" | Not raised | Note 8: Task 3 need not depend on Task 2; harmless | Low |
| C-009 | Reflect coverage-matrix completeness (the inferred-requirement rows, not the plan) | Not raised | Note: rows omit source.md:19, :23, :26, :27-32; INF-008 cites :19, reviewer says :20 | "All 8 inferred requirements map to a task" | Low |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Variant 3 Position | Impact |
|---|-------------------|--------------------|--------------------|--------------------|--------|
| X-001 | Is the plan's test coverage sufficient for source.md:11 ("Add a contract test for those requirements")? | Yes by implication: verdict PASS, "Task 2 needs no new test code" listed under no defect | No: four required behaviours are unpinned (Blocking Missing) | No: same gap (Blocking Missing) | High |
| X-002 | Is Task 1's insertion point ("directly after" the private-index sub-bullet, plan:28) safe? | Yes by implication: Task 1 checks listed with no defect | Silent | No: it re-targets the "last bullet of this rule" pointer at WORKER-CONTRACT.md:43 | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | Variant 3 | "Last bullet of this rule" pointer (WORKER-CONTRACT.md:43) broken by Task 1's insertion point | High |
| U-002 | Variant 1 | Task 5 citations already stale before the edit (`:59` vs :61, `:45` vs :46); executor must re-read, not shift by +1 | Medium |
| U-003 | Variant 3 | Per-phrase mutation pattern exists at test :1227-1256 (`test_api_error_check_fails_when_individual_clause_removed`) | Medium |
| U-004 | Variant 3 | Tech-ref line 712 `:46` cites WC-10, which Task 5 lists among WC-9 citations | Medium |
| U-005 | Variant 3 | Task 3's WC-9-section scoping is tested for one phrase only, since `_check_rule` searches the whole file (test :897) | Medium |
| U-006 | Variant 2 | Coverage-matrix rows omit four requirement-bearing spans; INF-008 off-by-one | Low |
| U-007 | Variant 3 | Task 3 need not depend on Task 2 | Low |

## Shared Assumptions

Agreement points: all three cards agree Task 2 needs no new test code for its five phrases (V1 checked; V2 checked heading-first rule; V3 checked :1047-1049, :1276-1283); all three agree the WC-5 mapping and git-write restrictions are preserved; all three agree the phrase checker is a plain substring search.

| # | Agreement Source | Assumption | Classification | Promoted |
|---|------------------|------------|----------------|----------|
| A-001 | All cards treat `RULE_PHRASES` substring pins as the form of "contract test" source.md:11 asks for | A phrase-pin test is an adequate contract test for a normative behavioural rule (it proves wording exists, not that wording carries the behaviour) | UNSTATED | Yes |
| A-002 | V1 accepts prose-only requirements; V2/V3 demand pins | Requirements stated only in a task's prose (plan:30-32) but absent from its acceptance criteria bind the executor and the per-task QA | UNSTATED | Yes |
| A-003 | V3 checked none of the five phrases appears elsewhere in the contract | Whole-file substring search cannot be satisfied by text outside WC-9 | STATED (V3 Checked list) | No |
| A-004 | All cite WORKER-CONTRACT.md line numbers | Line numbers in this worktree match integration 6cc2e8291 that source.md:15 names | STATED (source.md:15) | No |

### Promoted Shared Assumptions

| # | Assumption | Impact | Status |
|---|------------|--------|--------|
| A-001 | Phrase-pin test = adequate contract test | Decides whether adding phrases (V3's fix) fully closes C-002 | Open for debate (L3) |
| A-002 | Prose-only requirements bind the executor | Decides whether C-002 is Blocking or a Note (V1 vs V2/V3) | Open for debate (L3) |

## Taxonomy tags (for convergence)

| Point | Level |
|-------|-------|
| S-001, S-002 | L1 |
| C-004, C-006, C-007, C-008, C-009 | L2 |
| C-001, C-002, C-003, C-005, X-001, X-002, A-001, A-002 | L3 (guard / validation rule / invariant signals) |

## Summary
- Total structural differences: 2
- Total content differences: 9
- Total contradictions: 2
- Total unique contributions: 7
- Total shared assumptions surfaced: 4 (UNSTATED: 2, STATED: 2, CONTRADICTED: 0)
- Diff points in convergence denominator (S + C + X + A): 2 + 9 + 2 + 2 = 15
- Highest-severity items: C-001, C-002, C-005, X-001, X-002, U-001
