# Diff Analysis: reviewer-card comparison (UC-1 pre-execution audit of TASK-WF-planTheFixForIss-20261202-174248)

## Metadata
- Generated: 2026-12-02T17:54:00Z
- Mode: A (compare existing files)
- Variants compared: 2
  - Variant 1 = `reviewer-cards/reviewer-1-card.md` (persona analyzer, model class sonnet; blind calibrator C=0.64)
  - Variant 2 = `reviewer-cards/reviewer-2-card.md` (persona qa, model class haiku; blind calibrator C=0.79)
- Audited plan: `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-174248/TASK-WF-planTheFixForIss-20261202-174248.md` (cited as plan:N)
- Spec: `.dev/tasks/to-do/TASK-WF-planTheFixForIss-20261202-174248/source.md` (cited as source.md:N)
- Depth: quick (one round, no invariant probe). Focus: correctness, coverage, deviation-classification.
- Output directory note: `--output` already names the `adversarial/` folder, so artifacts are written directly into it (no nested `adversarial/adversarial/`).
- Total differences found: 20 (counted in the convergence denominator: S 3 + C 13 + X 2 + A 2)
- Categories: structural (3), content (13), contradictions (2), unique (11), shared assumptions (2 promoted)

Each content point is one finding topic. A topic that only one card raises is a coverage difference; the debate decides whether it survives and at what grade.

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity | Level |
|---|---|---|---|---|---|
| S-001 | Deviation table columns | Six columns: separate `grade` and `evidence`; grade cell names the affected action | Five columns: one merged `grade and evidence` cell | Low | L1 |
| S-002 | Location style | Task names plus plan line numbers (e.g. "Tasks 14 and 15 dependency lines (plan:175, :187)") | Line ranges only (e.g. "plan:31-35") | Low | L1 |
| S-003 | Cleared checks | Kept as table rows with class `none` (D7, D8) | Kept as a prose "Notes" paragraph below the table | Low | L1 |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Severity | Level |
|---|---|---|---|---|---|
| C-001 | Safety net that does not depend on one session's memory (decision 4) | D2: Blocking (Missing). Task 11 adds only contract wording and a report lapse line; no task creates or tests the re-arming job; a lapse line only prints when a later sweep runs; dashboard is a non-goal (plan:24) | D4: Blocking (Missing). Task 11 is contract wording and a report warning; acceptance can pass with no running safety net | Low (same conclusion, different evidence) | L3 |
| C-002 | Dependency order and sync before the paid run | D1: Blocking (Missing). Tasks 2, 3, 4, 9, 10 are ancestors of neither Task 14 nor Task 15; `make sync-dev` only in Task 15, after the paid run; plan never says how paid workers get the edited prompt | Not raised | High (coverage gap) | L2 |
| C-003 | Later tasks hardcode one outcome of the Task 1 brainstorm | D3: Medium. Tasks 5 to 8 and 11 assume the transcript tail; no re-plan step if Task 1 picks another mechanism | Not raised | Medium | L2 |
| C-004 | Who creates the ask id on the Dispatch channel | D4: Medium. Task 9 says the `ask` "carries the ask id" but not where it is created or how the sweep reads it | Not raised | Medium | L2 |
| C-005 | Paid test coordinator brief prints `[ASK-RELAY]` | D5: Medium, marked [INFERRED]. A pass may show the brief was followed, not the contract rule | Not raised | Low | L2 |
| C-006 | No claimed-session case in the paid suite | D6: Note, class "Authorized expansion" | Not raised | Low | L2 |
| C-007 | Rule position wording in Task 6 | D7: Note. "after `fenced` and before `working`" is ambiguous; real order is `fenced`, `waiting_signal`, `working` | Not raised | Low | L1 |
| C-008 | Brainstorm option list and the issue 950 inspection | Not raised | D1: Blocking (Missing). Task 1 drops "create a Dispatch for each typed task" and the instruction to inspect the #950 worker design | Medium (coverage gap) | L2 |
| C-009 | Posting the brainstorm to the issue | Not raised | D2: Blocking (Missing). Task 1 makes posting conditional ("only when the owner asks") | Medium | L2 |
| C-010 | Any later user record settles an ask | Not raised | D3: Blocking (Decision). Tasks 5 and 6 hide an ask when any later user record exists (plan:78, :82, :89), so an unrelated follow-up can remove an unanswered ask | High (coverage gap) | L3 |
| C-011 | Paid-suite collection check | Not raised | D5: Blocking (Decision). `--collect-only` must list exactly six tests, but Task 12 adds a budget unit test in the same folder and default deselection | Medium | L2 |
| C-012 | Reviewer run and inspection of the paid suite | Not raised | D6: Blocking (Missing). Task 14 has no reviewer run or inspection step (source.md:34) | Medium | L2 |
| C-013 | Approval dependency Task 11 vs Task 1 | D8: cleared (Task 11 reaches Task 1 through 7, 6, 5) | Notes: cleared on the same path | Low (agreement) | L2 |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact | Level |
|---|---|---|---|---|---|
| X-001 | Is the paid test plan adequate as written? | Verdict: "the test plan and gates are present" | D5 (collection check contradicts the suite) and D6 (reviewer inspection step absent) | Medium | L2 |
| X-002 | Are the four owner decisions carried through? (intra-variant, Variant 1) | Verdict: "The four fixed owner decisions are carried through" vs its own D2: "decision 4 has no implementing task or test" | Variant 2 does not claim all four are carried (D4 agrees decision 4 is unimplemented) | Medium | L2 |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---|---|---|
| U-001 | 1 | D1 dependency graph and `make sync-dev` ordering before the paid run | High |
| U-002 | 1 | D3 later tasks hardcode the Task 1 outcome | Medium |
| U-003 | 1 | D4 ask id origin on the Dispatch channel | Medium |
| U-004 | 1 | D5 `[ASK-RELAY]` brief weakens the paid proof | Low |
| U-005 | 1 | D6 no claimed-session paid case | Low |
| U-006 | 1 | D7 RULES position wording | Low |
| U-007 | 2 | D1 brainstorm option and #950 inspection omitted | Medium |
| U-008 | 2 | D2 brainstorm publication made conditional | Medium |
| U-009 | 2 | D3 any later user record settles an ask | High |
| U-010 | 2 | D5 paid collection check self-contradicts | Medium |
| U-011 | 2 | D6 reviewer run and inspection absent | Medium |

## Shared Assumptions

| A-NNN | Assumption | Source Agreement | Classification | Promoted | Impact | Status |
|---|---|---|---|---|---|---|
| A-001 | A Claude Code transcript "user record" after an ask is a reply from a person or the coordinator. Neither card says whether tool results, hook-injected text or a coordinator nudge (the S3 idle row) also arrive as user-type records, which decides how wide the C-010 risk is | C-010 (raised by V2, uncontested by V1) | UNSTATED | Yes [SHARED-ASSUMPTION] | Widens or narrows C-010 | Open for debate | 
| A-002 | Making the safety net independent of one session's memory needs new scheduling work inside this plan. Neither card checks whether a scheduler already exists; the contract's coordinator rule (WORKER-CONTRACT.md line 324) says "Phase 1 adds this duty, not a scheduler." | C-001 (both cards) | UNSTATED | Yes [SHARED-ASSUMPTION] | Confirms or weakens C-001 | Open for debate |

Stated, not promoted: both cards assume execution order follows the `Depends on` lines (stated by V1 D1); both assume the delivery limit is measurable in the paid run (stated in plan:166).

## Summary
- Total structural differences: 3
- Total content differences: 13
- Total contradictions: 2
- Total unique contributions: 11
- Total shared assumptions surfaced: 2 (UNSTATED: 2, STATED: 2 not promoted, CONTRADICTED: 0)
- Highest-severity items: C-002, C-010
- Taxonomy coverage before debate: L1 (S-001 to S-003, C-007), L2 (C-002 to C-006, C-008, C-009, C-011 to C-013, X-001, X-002), L3 (C-001, C-010, A-001, A-002). All three levels have points.
- Similarity check: the cards share one finding topic out of 13; they are not substantially identical, so the debate runs.
