# Diff Analysis: reviewer verdict card comparison (UC-1 plan review, issue 1120)

## Metadata
- Generated: 2026-12-03T08:45:00Z
- Variants compared: 3
  - Variant 1: reviewer-1-card.md (analyzer, sonnet class)
  - Variant 2: reviewer-2-card.md (qa, haiku class)
  - Variant 3: reviewer-3-card.md (refactorer, opus class)
- Plan under review: .dev/tasks/to-do/TASK-WF-remediationSourc-20261203-082653/TASK-WF-remediationSourc-20261203-082653.md (cited as plan:N)
- Spec: .../source.md (cited as source.md:N)
- Focus: correctness, coverage, deviation-classification
- Total differences found: 17
- Categories: structural (2), content (9), contradictions (2), unique (3), shared assumptions (4, promoted A-001..A-004 where UNSTATED)

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|------|-----------|-----------|-----------|----------|
| S-001 | Card layout | 5 findings, brief cross-checks, coverage slice, grade, verdict | 4 findings, coverage slice, per-task acceptance-check assessment, adherence counts, verdict | 10 findings, stale-wording search, call-count check, coverage slice, verdict with fix sentence | Low (L1) |
| S-002 | Repair guidance for the blocking finding | Describes the setup a passing test would need (first K pairs identical, e.g. rebase with unmoved base and a count past the root) | States the test "needs a fixture that reaches an identity read and makes that read fail", no mechanism | Gives two concrete one-sentence plan edits (Task 5 read-all-first with failure winning, or Task 2 early-match setup) | Medium (L2) |

## Content Differences

| # | Topic | Variant 1 | Variant 2 | Variant 3 | Severity |
|---|-------|-----------|-----------|-----------|----------|
| C-001 | Task 2 test 5 (`commits=100`, expects `unchecked`) vs Task 5 `rebase_pairs` | Blocking (Decision); pair i=0 unequal returns 1 before the failing read; today's `unchecked` comes from `same_sets 100` three-dot failure | Blocking (Decision); INF-016 not delivered | Blocking (Decision); same trace, plus the recording git cannot inject a failure (test:383-394) | High (L3: guard/state) |
| C-002 | `squash` helper lacks `message=` and author-date support for test 4 | Medium | silent | Medium | Medium (L2) |
| C-003 | No verification of "No new lint or type errors" (source.md:34) | silent | Blocking (Missing); make lint is architecture lint plus Ruff (Makefile:48-50) | silent | High (L2) |
| C-004 | Design doc stale wording outside Task 8's named lines | Lines 282/284/332 not seen; grep has no concrete pattern (Note) | silent | Lines 77, 429 (Note), 617 grep ambiguity (Note), 332 second phrase (Note), 632 U2 (Note) | Medium (L1/L2) |
| C-005 | Task 5 acceptance wording plan:89 | Note: "(if Task 6 is done)" contradicts order; filter misses Task 3 test | Acceptance assessment: filter selects neither Task 3 nor Task 4 tests | Note: condition never true | Low (L1) |
| C-006 | Risks R1-R5 | R1 not a plan defect, R2 not a hazard, R3 refuted | not addressed | R3 holds, R4 cannot fail, R5 handled | Low (L2) |
| C-007 | Requirement extraction gaps in the coverage matrix | not addressed | Note: source.md:20 (second plugin copy) and :49 (downstream must not re-green) not in matrix | not addressed | Low (L2) |
| C-008 | Task 6 edits the reopen_guard comment beyond line 387 | not addressed | Note: cosmetic expansion | not addressed | Low (L1) |
| C-009 | Task 4 diff-tree count of 8 | Confirmed (1 + 6 + 1) | "exact call count" accepted | Confirmed (1 + 6 + 1) | Low (L2) |

## Contradictions

| # | Point of Conflict | Variant 1 | Variant 2 | Variant 3 | Impact |
|---|-------------------|-----------|-----------|-----------|--------|
| X-001 | Severity of the missing type-error verification | Not raised; verdict names only finding 1 as Blocking | Blocking (Missing) | Not raised; verdict names only finding 1 as Blocking | High |
| X-002 | Where the test 5 repair belongs | In the Task 2 fixture (a setup whose first K pairs match) | In the fixture (reach an identity read that fails) | Either in Task 5 semantics (read every pair first, failure wins) or in the Task 2 fixture | High |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | Variant 3 | Concrete plan-edit wording for the blocker; design-doc lines 77, 429, 617, 632 and the second phrase of 332; R4 and R5 settled with citations | High |
| U-002 | Variant 2 | The type-error verification gap (source.md:34); matrix extraction gaps (source.md:20, :49); Task 6 comment-scope note | Medium |
| U-003 | Variant 1 | Explains why test 5 passes today (`same_sets 100` three-dot read fails at branch-landed.sh:191 via files_held); notes Task 8's grep has no concrete pattern | Medium |

## Shared Assumptions

| # | Agreement point | Precondition | Classification | Promoted |
|---|-----------------|--------------|----------------|----------|
| A-001 | All three: test 5 ends in `differs` | `rebase_pairs` walks i = 0..K-1 in order and returns at the first unequal or empty pair; plan:86 gives the return values but not the order | UNSTATED (in the plan) | Yes, [SHARED-ASSUMPTION] L3 |
| A-002 | V1 and V3 propose, V2 implies: a setup "where early pairs match and a later read fails" exists in the scratch repository | A first-parent walk can reach an unreadable ancestor without first hitting an empty or unequal pair | UNSTATED | Yes, [SHARED-ASSUMPTION] L3 |
| A-003 | All three accept `unchecked` as the right result of a failed identity read | `unchecked` is a safe outcome; its effect on the writes (design D17) is not discussed | UNSTATED (effect), STATED (value, source.md:12, :30) | Yes, [SHARED-ASSUMPTION] L3 |
| A-004 | V1 and V3: the drop helper works | `git checkout HEAD -- old.txt` resolves the conflicted path and old.txt exists in the base commit (test:584-588) | STATED | No |

## Summary
- Total structural differences: 2
- Total content differences: 9
- Total contradictions: 2
- Total unique contributions: 3
- Shared assumptions: 4 (3 promoted)
- Highest-severity items: C-001, C-003, X-001, X-002, A-001, A-002, A-003
- Taxonomy coverage: L1 (S-001, C-005, C-008), L2 (S-002, C-002, C-003, C-006, C-007, C-009), L3 (C-001, A-001, A-002, A-003): all three levels present
- Total diff points for convergence (S + C + X + A): 2 + 9 + 2 + 3 = 16
