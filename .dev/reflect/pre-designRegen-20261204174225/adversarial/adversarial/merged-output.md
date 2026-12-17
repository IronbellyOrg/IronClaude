<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant 1 (reviewer-1-card, analyzer:opus) -->
<!-- Merge date: 2026-12-04 -->

<!-- Source: Base (Variant 1), restructured from a reviewer card into one review verdict per Change 1 -->
# Merged review: plan TASK-WF-designRegen-20261204-174057 (issue 771, terminal settlement)

This is one review verdict of the plan, graded against its spec. Short names used below:

- PLAN = `.dev/tasks/to-do/TASK-WF-designRegen-20261204-174057/TASK-WF-designRegen-20261204-174057.md` (the plan under review).
- SPEC = `.dev/tasks/to-do/TASK-WF-designRegen-20261204-174057/source.md` (the spec the plan must follow).
- CONTRACT = `src/superclaude/core/WORKER-CONTRACT.md` (the coordinator and worker rules the plan edits).
- TESTS = `tests/skills/test_worker_contract.py` (the tests that pin the contract's wording).
- FIRST = `.dev/reflect/pre-design-20261204171036/adversarial/adversarial/merged-output.md` (the first review of the earlier plan).

A citation such as PLAN:75 means line 75 of PLAN.

<!-- Source: Base (Variant 1) Verdict, with the Blocking set changed per Change 1 and Change 3 (orchestrator ruling on INV-001) -->
## Verdict

**FAIL.** There are two Blocking findings, B1 and B2.

The plan fails because two checks the spec requires are absent in substance: nothing pins the O9 order's words that name the line 446 clause (B1), and nothing pins the line 446 clause's words that name the standing order (B2). The plan passes once the two Blocking changes in section "Blocking findings and the exact change each needs" are applied; the five Medium findings do not block.

<!-- Source: Debate artifacts in this folder (debate-transcript.md, invariant-probe.md, base-selection.md), added per Change 1 -->
## Sources and method

- **Card 1** (analyzer persona, opus model class): `/home/coder/workspaces/worktrees/IronClaude/issue-771-2/.dev/reflect/pre-designRegen-20261204174225/reviewer-cards/reviewer-1-card.md`, persisted here as `variant-1-original.md`. Its findings are A1 to A10.
- **Card 2** (qa persona, haiku model class): `/home/coder/workspaces/worktrees/IronClaude/issue-771-2/.dev/reflect/pre-designRegen-20261204174225/reviewer-cards/reviewer-2-card.md`, persisted here as `variant-2-original.md`. Its findings are QA-1 to QA-4.
- **Calibrations** (an independent re-grade of each card): `/home/coder/workspaces/worktrees/IronClaude/issue-771-2/.dev/reflect/pre-designRegen-20261204174225/artifacts/calibrations.md`.
- **Debate artifacts**, all in this folder: `diff-analysis.md`, `debate-transcript.md`, `invariant-probe.md` (the Round 2.5 probe, a fresh agent that hunts for assumptions the debate left open; its findings are INV-001 to INV-009), `base-selection.md` and `refactor-plan.md`.
- **Depth:** standard. Two debate rounds and the Round 2.5 probe ran; Round 3 did not run.
- **Convergence:** 13 of 14 points = 0.929. Status BLOCKED_BY_INVARIANTS: one high-severity probe finding (INV-001) was left open by the debate and was settled by an orchestrator ruling, not by the advocates.
- The orchestrator re-read every citation in this document. No test was run.

<!-- Source: User's grading rule, quoted verbatim per Change 1 -->
## Grading rule

The user's rule, quoted verbatim:

> "a finding is Blocking only when correcting it would change a named decision, recommendation, required behaviour or acceptance check the plan rests on (Decision), a required deliverable or step is absent in substance (Missing), or following the text would lose data, break a safety boundary or act outside scope (Safety). A real defect nothing named rests on is Medium. Wording, formatting, or a wrong label or citation on a true statement is a Note. The label a reviewer used is information, not the grade."

<!-- Source: Merged per Changes 2 to 8 (Base Variant 1 findings A1 to A4; Variant 2 QA-1, QA-2; invariant-probe.md INV-003, INV-009) -->
## Unified finding list

| ID | From | Grade | Finding | Citations (verified) | Disagreement and resolution |
|---|---|---|---|---|---|
| B1 | Card 1 A1 | Blocking (Missing) | Revision 1 F1 requires the ninth `STANDING_ORDERS` row's limits to include "the words that name the line 446 clause". Task 4 only says "(<limit clauses from the O9 bullet>,)", and no acceptance criterion of Task 3 or Task 4 requires that limit. The O9 bullet sits outside `_duties()`, so no phrase test pins its link to line 446. SPEC:440 says each Revision 1 Blocking finding "becomes an acceptance criterion of the task that owns it", and this one is absent. | SPEC:440; SPEC:442; SPEC:19 ("A dated order O9 must name the line 446 clause"); PLAN:64; PLAN:68; PLAN:75; PLAN:78; CONTRACT:305; CONTRACT:414; TESTS:4422-4425; TESTS:4612-4618 | Card 2's coverage note "F1 covered in substance" is overturned. Card 2's advocate conceded in Round 1. The calibrators confirm Blocking, and INV-002 confirms it is not covered in substance. |
| B2 | Card 2 QA-1; Card 1 A5 merged in (same root) | Blocking (Missing) | Section 0 requires "a test that the line 446 clause names the standing order". The planned `test_line_446_clause_names_the_standing_order` asserts only "except the terminal release of the Terminal settlement sub-bullet". That half names the sub-bullet, not the standing order. Task 3's acceptance checks "standing order of 2026-12-04" only in the sub-bullet. The `_PM_PHRASES` deletion test removes every copy of a phrase at once. So deleting "under the owner's standing order of 2026-12-04" from line 446 alone fails no check. The required check is absent in substance. | SPEC:11; SPEC:19; SPEC:26; PLAN:64; PLAN:67; PLAN:100; PLAN:120; CONTRACT:446; TESTS:5225-5236; TESTS:5346-5349 | Card 2 graded it Blocking (Decision) under a "MEDIUM" severity label; Card 1 graded A5 a Note. Calibrators: Medium, because SPEC:442-445 lists only F1-F4. Both advocates rejected that reason, since section 0 binds. In Round 2 both advocates agreed on Medium ("present but weak; nothing behavioural rests on it"). The Round 2.5 probe (INV-001, HIGH) showed the same reasoning would also demote B1. The orchestrator ruled Blocking (Missing) for parity with B1; the source of B2 (section 0) ranks at least as high as F1. Confidence 70%, because the ruling overturns the agreed Round 2 grade. The fix of Card 1 note A7 (anchor on ": every step below") is folded into B2's change. |
| M1 | Card 1 A2; probe INV-003 merged in | Medium | The new Never entry "release a worker terminal except under the standing order of the Terminal settlement sub-bullet" does not admit the release on the person's own order. F10 and Task 1 make that order "itself the authority to release", without the three conditions. The entry also has no scope, so read literally it forbids the existing release after `worker_done` and WC-10's release. Following the text fails safe: the terminal is kept. | PLAN:39; PLAN:64; PLAN:69; PLAN:120; SPEC:15; SPEC:17; SPEC:19; SPEC:454; CONTRACT:48; CONTRACT:116; CONTRACT:457; FIRST:78 | Card 1 graded Blocking (Decision); Card 2 said F10 covered. Calibrators: Medium. Both advocates moved to Medium in Round 2. The fix can append words after the pinned string, so Task 3's "ends with the new entry" and Task 8's containment assertion still hold. No decision changes and the failure is safe. FIRST:78 graded the same root Medium. Card 1 note A9 (WC-10 wording) is related and is covered by this row's scoping fix. |
| M2 | Card 1 A3 | Medium | Task 1 dropped the rule that a row Orca shows `retained` gets `terminal-retained` with `not-releasable`. Such a row stays `terminal-pending` `waiting` for ever, the whole Run is re-read at every wake, and the owner is never told. Nothing is released or lost. | PLAN:36-37; PLAN:51; SPEC:88; SPEC:145; SPEC:195 | Card 2 missed it. Calibrators confirm Medium, as does INV-005. |
| M3 | Card 2 QA-2; Card 1 A8 merged in | Medium | F8 requires the revised fixture rows and their totals in the pull request description. Task 9 puts the rows in `./artifacts/paper-run.md` and copies only the totals. | SPEC:447; SPEC:452; PLAN:132; PLAN:135-136 | Card 2 graded Blocking (Missing); Card 1 graded a Note. Calibrators: Medium or Low. Both advocates agreed Medium: a real deviation from a required step, but the rows ship in the staged artifact, so nothing is absent in substance. |
| M4 | Card 1 A4 | Medium | Task 9's row B (`person-kept`) names "the owner's-order case". The only owner's-order case in Task 7 reopens a `release-failed` mark. No walkthrough case covers `person-kept` set by the person's own message. | PLAN:110; PLAN:132; PLAN:135; PLAN:35 | Calibrators: "slightly high (Low or Note)". Both advocates: Medium, borderline. Kept at Medium, because a paper-run row cites a case that does not pin its rule. |
| M5 | Probe INV-009 (gap part; new, from neither card) | Medium | Task 2's sentence that "a 'no' to cleanup never stops a release" (section 0, "What stays") is in the sub-bullet body but is not among the five pinned accounting phrases. No mutation targets it either. Deleting it fails no test, against the plan's goal of "tests that fail when the wording is removed". | PLAN:15; PLAN:51; PLAN:55; PLAN:100; PLAN:110; SPEC:17 | The probe graded it Note. The orchestrator grades it Medium: it is a real gap in a stated required behaviour, nothing named rests on it, and it is the same kind of gap as M2. |

<!-- Source: refactor-plan.md, "Exact plan changes for the Blocking findings", carried verbatim per Change 2 and Change 3 -->
## Blocking findings and the exact change each needs

**B1: edit Task 4 and Task 3 of PLAN.**
- **PLAN:75.** Replace `(<limit clauses from the O9 bullet>,)` with `(<limit clauses from the O9 bullet, one of which is the O9 bullet's own words that name the line 446 consent clause of the Post-merge finish duty>,)`. Add: "That limit is a paraphrase, because the clause's own text also occurs on line 446. It occurs only in the O9 bullet and is not a substring of the O9 key phrase."
- **Task 4 acceptance (after PLAN:79).** Add: "The O9 row's limits include the words of the O9 bullet that name the line 446 clause. `test_deleting_one_limit_fails_only_its_order` has an O9 case for that limit, and it passes."
- **Task 3 acceptance (PLAN:68).** Add: "...and one of those limit clauses is the O9 bullet's naming of the line 446 clause."

**B2: edit Task 8 and Task 3 of PLAN.**
- **PLAN:120.** Change the description of `test_line_446_clause_names_the_standing_order` to: "the Post-merge finish first line contains 'except the terminal release of the Terminal settlement sub-bullet, under the owner's standing order of 2026-12-04', and that text ends before ': every step below' (anchor on that string, not on the first colon, because the line has other colons)".
- **Task 8 acceptance (PLAN:123).** Add: "`test_line_446_clause_names_the_standing_order` fails on a copy of the contract where 'under the owner's standing order of 2026-12-04' is removed from line 446 only, with the sub-bullet's copy left in place."
- **Task 3 acceptance (PLAN:67).** Replace "and the colon clause is covered" with "and 'under the owner's standing order of 2026-12-04' immediately follows it, before ': every step below'".

<!-- Source: refactor-plan.md, "Medium changes", per Changes 4 to 8 -->
## Medium findings (short list)

- **M1, Task 3 (PLAN:64) and Task 8 (PLAN:120).** Append to the Never entry, after the pinned string, ", or on the person's own order that the sub-bullet names; this entry covers only the terminals of issues under the Post-merge finish duty". Extend Task 8's Never test to pin the appended words.
- **M2, Task 1.** Add "a row Orca shows `retained` gets `terminal-retained` with `not-releasable`" to the readback bullet (PLAN:37-38). Pin it in Task 6 `settlement_marks` and add a deletion mutation in Task 7.
- **M3, Task 9 acceptance (PLAN:136).** Change it to "The seven rows and the totals are copied into the pull request description by the executor."
- **M4, Task 7 (PLAN:110).** Add the walkthrough case "the person's own message orders the terminal kept: `terminal-retained` with `person-kept`, never released", and make Task 9 row B name it (PLAN:132, :135).
- **M5, Task 2 acceptance (PLAN:55).** Add the phrase "a \"no\" to cleanup never stops a release" to the required phrases and to `settlement_accounting` (PLAN:100).

<!-- Source: Base (Variant 1) findings A6, A7, A9, A10; Variant 2 QA-3, QA-4; invariant-probe.md INV-004, INV-006, INV-008, INV-009; per Change 9 -->
## Notes and dismissed items

The grading rule above defines a Note. A dismissed item is not a plan defect. One line each.

**Notes**
- **A6:** an O9 limit must not be a substring of the O9 key phrase. Otherwise the key-phrase assert fires first and the limit-deletion test fails (TESTS:4589, :4591, :4612-4618; PLAN:64). Task 4's pytest acceptance catches it.
- **A7:** "the colon clause is covered" is not testable as written. Anchor the line 446 test on ": every step below" (PLAN:67; PLAN:120; CONTRACT:446). The fix is folded into B2.
- **A9:** WC-10's release wording (CONTRACT:48) is not reconciled with the O9 release. CONTRACT:116 already allows releases after `worker_done`, and M1's scoping fix covers it.
- **A10:** the zip with `strict=True` is at TESTS:4585-4587, not 4583-4588. The slip was copied from SPEC:442 into PLAN:75; the statement is true.
- **QA-4:** the coverage matrix jumps from source line 40 to 442. This is a remark about the review's evidence, not the plan (`artifacts/coverage-matrix.json`:121-138).
- **INV-006 (calibrator's missed note):** the "no answer words (`yes`, `no`, `keep` as replies)" rule (PLAN:43) can be met alongside "keeps the terminal" (PLAN:36) because of "as replies".
- **INV-008:** the O9 bullet falls inside `_ownership()` (TESTS:4428-4431). Its sentence scan (TESTS:4473-4477) fails if an O9 sentence contains both "Pipeline" and "push", and the plan does not warn about it.
- **INV-009 (order part):** Task 4 (a test edit) runs before Task 5 (the design document), against SPEC:461. This is a necessary deviation, because the count assert at TESTS:4584 fails once O9 exists.
- **INV-004:** SPEC:101 lets a later closeout replace `not-releasable`, but section 0 (SPEC:15) does not, and section 0 wins. The plan (PLAN:32, :39) follows section 0. This is a spec tension, not a plan defect.

**Dismissed (not a plan defect)**
- **QA-3:** SPEC:24 gives the confirmation with issue 1209's owner to the coordinator, and PLAN:142-145 carries the conditional task with both landing orders. Card 2's advocate conceded, and the calibrators agree.
- **A-004 (evidence gap, both cards):** neither review verified that the Orca worker-list fields `terminalState`, `projection.nextAction.kind`, `releaseError`, `retainedReason`, `runId` and `dispatchId` exist in the installed Orca. PLAN:24 lists only the release syntax as unverified. This is recorded as open, not graded.

<!-- Source: refactor-plan.md, "Coverage table", per Change 1 (replaces Base (Variant 1) "Coverage assessment") -->
## Coverage of section 0 and Revision 1

Section 0 is the spec's top section, which wins over every later section. Revision 1 is the list of corrections F1 to F12 from the first review.

| Requirement | Plan location | Status |
|---|---|---|
| Section 0: three conditions, release not close, one-line report, failure once, reopen | PLAN:32-39, :100, :110 | Covered (M1 on the reopen) |
| Section 0: what stays (marks, Run scope, guards, notice line, release before cleanup) | PLAN:34-38, :51 | Covered (M2, M5) |
| Section 0: three contract places (line 446, Never entry, sub-bullets); O9 names line 446 | PLAN:64 | Covered in text; pins missing (B1, B2); Never conflict (M1) |
| Section 0: split with issue 1209, conditional hand-over | PLAN:21, :88, :142-146 | Covered (QA-3 dismissed) |
| Section 0: tests (phrases, condition mutations, `unclear` mutation, line 446 test, Never test) | PLAN:100, :110, :120 | Covered except the line 446 test (B2) |
| F1 | PLAN:64, :75 | Partly covered (B1) |
| F2, F3, F7 | PLAN:120 | Covered |
| F4 | PLAN:146 (15 paths, baseline 1190 passed and 2 xfailed) | Covered |
| F5 | PLAN:35, :43 | Covered |
| F6 | PLAN:64, :67 | Covered in text; test anchor (A7, folded into B2) |
| F8 | PLAN:132-136 | Partly covered (M3) |
| F9 | PLAN:32 | Covered |
| F10 | PLAN:39 | Covered, contradicted by the Never entry (M1) |
| F11 | PLAN:34 | Covered |
| F12 | PLAN:37 | Covered |
| Revision 1 task order | Phases 1-5 | Covered; Task 4 before Task 5 is a necessary deviation (INV-009 note) |

<!-- Source: invariant-probe.md (INV-001 ruling) and debate-transcript.md (Scoring Matrix C-002, A-004), per Change 1 and Change 3 -->
## Open points

- **INV-001 ruling (B2's grade).** The debate's Round 2 agreed that QA-1 (with A5) is Medium. The Round 2.5 probe (INV-001, HIGH) showed that A1 and QA-1 have the same shape: in both, the task body requires the words but no acceptance check or test pins them. The orchestrator ruled QA-1 Blocking (Missing), which overturns the debate's Round 2 Medium. Confidence is 70%, because the ruling was made by the orchestrator, not agreed by the advocates. The full reasoning is in `invariant-probe.md` and in the Scoring Matrix of `debate-transcript.md` (point C-002).
- **A-004 (Orca field names unverified).** Neither review checked that the installed Orca's worker list has the fields `terminalState`, `projection.nextAction.kind`, `releaseError`, `retainedReason`, `runId` and `dispatchId`. PLAN:24 lists only the release syntax as unverified. This is an open evidence gap, not a graded finding.
