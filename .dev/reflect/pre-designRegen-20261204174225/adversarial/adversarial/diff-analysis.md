# Diff Analysis: review-card (findings list) Comparison

## Metadata
- Generated: 2026-12-04T17:52:12Z
- Variants compared: 2
  - Variant 1: reviewer-1-card.md (analyzer persona, opus class), 10 findings A1 to A10
  - Variant 2: reviewer-2-card.md (qa persona, haiku class; self-report says "OpenAI assistant", unverifiable), 4 findings QA-1 to QA-4
- Nature of the variants: two independent reviews of the same plan (PLAN = `.dev/tasks/to-do/TASK-WF-designRegen-20261204-174057/TASK-WF-designRegen-20261204-174057.md`, SPEC = `source.md` in the same folder). Each variant is a findings list, not a competing design. The "merge" is one deduplicated finding list with one grade per finding and one binary verdict.
- Focus areas: correctness, coverage, deviation-classification
- Total differences found: 22
- Categories: structural (2), content (5), contradictions (4), unique (8), shared assumptions (4 surfaced; 3 promoted)
- Orchestrator verification: every citation below was re-read by the orchestrator (see "Verified evidence" at the end).

## Structural Differences

| # | Area | Variant 1 | Variant 2 | Severity |
|---|------|-----------|-----------|----------|
| S-001 | Finding granularity and grade spread | 10 findings: 2 Blocking, 2 Medium, 6 Notes; every finding has an "If corrected" line or a correction clause | 4 findings: 3 Blocking (each also labelled "severity MEDIUM"), 1 Medium; "If corrected" on QA-1 to QA-3 only | Low |
| S-002 | Evidence base | Cites PLAN, SPEC, CONTRACT, TESTS and FIRST (first review's merged output); "What I checked" lists confirmed line numbers | Cites SPEC, PLAN and the coverage matrix only; "What I checked" claims CONTRACT and TESTS were read but cites neither | Low |

## Content Differences

| # | Topic | Variant 1 Approach | Variant 2 Approach | Severity |
|---|-------|-------------------|-------------------|----------|
| C-001 | Blocking set behind the shared FAIL verdict | A1 (O9 limit naming the line 446 clause missing from Task 4) and A2 (Never entry forbids the person-ordered release of F10) | QA-1 (line 446 test does not pin the standing order), QA-2 (paper-run rows not in the PR description), QA-3 (no confirmation with issue 1209's owner) | High |
| C-002 | Is the standing-order wording of line 446 pinned by a test? | A5, Note: Task 6 pins "standing order of 2026-12-04" in `_post_merge_block()`, which also contains line 446, so removing the words from the sub-bullet only would still pass (PLAN:64, :67, :100; TESTS:5225-5236) | QA-1, Blocking (Decision): Task 8's `test_line_446_clause_names_the_standing_order` checks only "except the terminal release of the Terminal settlement sub-bullet"; removing the standing-order reference from line 446 could leave every planned check passing (SPEC:19-26; PLAN:67; PLAN:120) | High |
| C-003 | Paper-run rows in the pull request description (Revision 1 F8) | A8, Note: F8 asks for rows and totals in the PR description; Task 9 puts rows in `./artifacts/paper-run.md` and copies only totals (SPEC:452; PLAN:136) | QA-2, Blocking (Missing): same fact (SPEC:452; PLAN:132-136) | High |
| C-004 | Hand-over with issue 1209 (SPEC:24 "the coordinator confirms the order with the owner of 1209") | Silent; coverage note says no task edits closeout files and Task 10 only reads closeout.md:76 | QA-3, Blocking (Missing): Task 10 never requires the confirmation with 1209's owner (SPEC:24; PLAN:142-145) | High |
| C-005 | Revision 1 F1 (ninth STANDING_ORDERS row) | A1, Blocking (Missing): F1 (SPEC:442) requires the limits to include "the words that name the line 446 clause"; Task 4 (PLAN:75) only says "(<limit clauses from the O9 bullet>,)" and no acceptance checks it; must be a paraphrase because limits must be unique (PLAN:64) | "F1 covered in substance (Tasks 3 and 4)" | High |

## Contradictions

| # | Point of Conflict | Variant 1 Position | Variant 2 Position | Impact |
|---|-------------------|-------------------|-------------------|--------|
| X-001 | Coverage status of Revision 1 F1 | "F1 partly covered (the 446-naming limit is missing, A1)" | "F1 covered in substance (Tasks 3 and 4)" | High |
| X-002 | Coverage status of Revision 1 F10 (person's order is itself the authority to release) | "F10 covered in Task 1 but contradicted by the Never entry (A2)"; Never entry text "release a worker terminal except under the standing order of the Terminal settlement sub-bullet" (PLAN:64, :120) does not admit a release on the person's order (PLAN:39) | "F10 covered" | High |
| X-003 | Status and grade of Revision 1 F8 | "F8 covered with A8" (Note) | "F8 partial (QA-2)", Blocking | Medium |
| X-004 | Section 0 coverage gaps | "Section 0 covered except the retained-row rule (A3) and the Never-entry conflict (A2)" | "Section 0 mostly covered, not complete: gaps QA-1 and QA-3" | Medium |

## Unique Contributions

| # | Variant | Contribution | Value Assessment |
|---|---------|-------------|-----------------|
| U-001 | Variant 1 | A3: Task 1 dropped the section 6 rule that a row Orca shows `retained` gets `not-releasable` (SPEC:88, :145, :195; PLAN:36-37) | High |
| U-002 | Variant 1 | A4: Task 9 row B (`person-kept`) cites an "owner's-order case" but no Task 7 walkthrough case covers `person-kept` (PLAN:110, :132, :135) | Medium |
| U-003 | Variant 1 | A6: an O9 limit that is a substring of the O9 key phrase breaks the limit-deletion test (`text.replace(limit, "")` removes the key phrase too) (TESTS:4612-4618; PLAN:64) | Medium |
| U-004 | Variant 1 | A7: "the colon clause is covered" is not testable; Task 8's test should anchor on ": every step below" because line 446 has other colons (PLAN:67, :120; CONTRACT:446) | Medium |
| U-005 | Variant 1 | A9: WC-10 (CONTRACT:48) wording about releases vs the O9 release; probably fine (CONTRACT:116) | Low |
| U-006 | Variant 1 | A10: zip with `strict=True` is at TESTS:4585-4587, not 4583-4588 (PLAN:75, copied from SPEC:442) | Low |
| U-007 | Variant 2 | QA-3: confirmation with issue 1209's owner (see C-004) | Low |
| U-008 | Variant 2 | QA-4: coverage matrix jumps from source line 40 to 442; review-evidence remark, not a plan defect (artifacts/coverage-matrix.json:121-138) | Low |

## Shared Assumptions

| # | Agreement Source | Assumption | Classification | Promoted |
|---|-----------------|------------|----------------|----------|
| A-001 | Both mark F4 and Task 10 covered | Task 10's detection test for whether issue 1209 has landed ("closeout.md no longer carries 'Release, stop, abandon or message a worker or its Dispatch.' unchanged" plus a result block naming the terminal) is a sound guard for the conditional edit | UNSTATED | Yes |
| A-002 | Both treat `_PM_PHRASES` entries as pins | `test_post_merge_phrase_deletion_is_detected` deletes every occurrence of a phrase in the block (`block.replace(phrase, "")`, TESTS:5346-5349), so a phrase present at two places in the block is not pinned at either place alone | STATED (Variant 1 A5) | No |
| A-003 | Both escalate items that Revision 1 filed as Medium (A2 from F10's root; QA-2 from F8) to Blocking | The Medium label that the first review and Revision 1 gave a point does not cap the grade of a new finding on the same root; the grade follows the user's three-way rule (Decision / Missing / Safety) | UNSTATED | Yes |
| A-004 | Both accept Task 1's releasable-row test as covering section 0 and F12 | The Orca worker-list fields the plan writes into the contract (`terminalState` `reclaimable`/`released`/`retained`, `projection.nextAction.kind` `release`, `releaseError`, `retainedReason`, `runId`, `dispatchId`) exist in the installed Orca, although PLAN:24 says only the release syntax is unverified | UNSTATED | Yes |

### Promoted [SHARED-ASSUMPTION] points

| A-NNN | Assumption | Source Agreement | Impact | Status |
|-------|------------|------------------|--------|--------|
| A-001 | Task 10's 1209-landed detection guard is sound | F4/Task 10 covered (both) | Medium | [SHARED-ASSUMPTION] open for debate |
| A-003 | Revision 1's Medium label does not cap a same-root finding's grade | A2 and QA-2 escalations | High | [SHARED-ASSUMPTION] open for debate |
| A-004 | Orca worker-list field names in Task 1 exist in the installed Orca | Task 1 / F12 covered (both) | Medium | [SHARED-ASSUMPTION] open for debate |

## Debate taxonomy tags (AD-5)

| Point | Level | Signal |
|-------|-------|--------|
| S-001, S-002 | L1 surface | presentation, formatting of the card |
| C-001, C-003, C-004, C-005, X-001, X-003, X-004, A-003 | L2 structural | deliverable/organization/dependency |
| C-002, X-002, A-001, A-004 | L3 state mechanics | guard (test pin, Never-list boundary, landed-check guard, Orca state fields) |

## Summary
- Total structural differences: 2
- Total content differences: 5
- Total contradictions: 4
- Total unique contributions: 8
- Total shared assumptions surfaced: 4 (UNSTATED: 3, STATED: 1, CONTRADICTED: 0)
- Diff points in the convergence denominator (S + C + X + A promoted): 2 + 5 + 4 + 3 = 14
- Highest-severity items: C-001, C-002, C-003, C-004, C-005, X-001, X-002, U-001
- Similarity check: differences are well above 10%; the debate runs.

## Verified evidence (orchestrator re-read, 2026-12-04)
- PLAN:39 person's order is "itself the authority to release ... the three conditions are not required"; PLAN:64 Never entry "; release a worker terminal except under the standing order of the Terminal settlement sub-bullet" and O9 "the order names the line 446 clause"; PLAN:67 Task 3 acceptance; PLAN:75 Task 4 "(<limit clauses from the O9 bullet>,)"; PLAN:100 `settlement_standing_order`; PLAN:120 Task 8 tests; PLAN:132-136 Task 9; PLAN:142-146 Task 10.
- SPEC:19 Never-entry and line 446 wording and "A dated order O9 must name the line 446 clause"; SPEC:24 "the plan carries it as a conditional task and the coordinator confirms the order with the owner of 1209"; SPEC:26 "a test that the line 446 clause names the standing order"; SPEC:442 F1 "including the words that name the line 446 clause"; SPEC:447 heading "Medium findings the new plan must not repeat"; SPEC:452 F8 "record the revised fixture rows ... and their totals in the pull request description"; SPEC:454 F10; SPEC:88, :145, :195 the Orca-`retained` row gets `not-releasable`.
- CONTRACT:446 two consent clauses; CONTRACT:457 Never bullet; CONTRACT:316 O8; CONTRACT:318 closing sentence; CONTRACT:139 S14; CONTRACT:48 WC-10; CONTRACT:116 release after `worker_done`.
- TESTS:4584 count assert "eight order bullets"; TESTS:4585-4587 zip `strict=True`; TESTS:4601-4618 deletion tests using `text.replace(...)`; TESTS:5225-5236 `_post_merge_block()`; TESTS:5346-5349 phrase deletion via `block.replace(phrase, "")`.
- FIRST (`.dev/reflect/pre-design-20261204171036/adversarial/adversarial/merged-output.md`):78 = merged F10 (INV-006), graded Medium, "The Never entry and the release paths do not line up".
