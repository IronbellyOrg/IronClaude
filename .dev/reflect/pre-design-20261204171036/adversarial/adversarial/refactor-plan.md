# Refactoring Plan: Merge into Base (Variant 1)

## Overview
- Base: Variant 1 (reviewer 1 card, analyzer, opus class): variant-1-original.md
- Incorporating strengths from: Variant 2 (reviewer 2 card, qa): variant-2-original.md; the Round 2.5 invariant probe (invariant-probe.md); and the two calibrator notes in artifacts/reviewer-calibrations.md
- Planned changes: 11
- Risk level: Low overall (additive and regrading; base findings are kept)

**Output form (required by the caller).** The merged artifact is not a reviewer card. It is one unified review verdict of the plan, written to `merged-output.md` in this folder, with these sections in this order:
1. Provenance header
2. Title
3. Verdict (PASS or FAIL, binary)
4. Grading rule
5. Merged findings list (deduplicated)
6. Disagreement resolutions
7. Blocking findings and the exact change each needs
8. Coverage
9. What was checked and not checked

Every finding row carries: merged ID, source IDs (B1 / QA-n / INV-n / calibrator), grade, citation file:line (orchestrator-verified), and resolution.

Path abbreviations to define in the output:
- PLAN = `.dev/tasks/to-do/TASK-WF-design-20261204-170620/TASK-WF-design-20261204-170620.md`
- SPEC = `.dev/tasks/to-do/TASK-WF-design-20261204-170620/source.md`
- CONTRACT = `src/superclaude/core/WORKER-CONTRACT.md`
- TESTS = `tests/skills/test_worker_contract.py`
- DESIGN = `docs/designs/issue-closeout-coordinator-route.md`

All of these sit under the repository root `/home/coder/workspaces/worktrees/IronClaude/issue-771-2/`.

## Planned Changes

### Change 1: Restructure into the unified verdict form (base modified)
- **Source**: Base, all sections
- **Target**: merged-output.md, sections 1-9 (restructure)
- **Rationale**: Caller's required output form; debate converged at 100%
- **Integration point**: Base findings become merged rows F1..Fn; the base's Verdict sentence is rewritten to name four blockers
- **Risk**: Low

### Change 2: Add QA-3 as a Blocking (Missing) finding (from Variant 2)
- **Source**: Variant 2, Findings QA-3
- **Target**: Merged findings, after B3; and the Blocking section
- **Rationale**: C-004 won by Variant 2 at 90%. Both advocates in Round 2 graded it Blocking (Missing), low end. SPEC:366 says "Run the 15-file group ... before committing" and SPEC:352 lists the group. The plan's widest run is 4 files (PLAN:68; also PLAN:100, :112, :124). The 15-file result was taken on a draft with no O9 (SPEC:350), and SPEC:323 differs from PLAN:96, so the recorded result does not cover the final wording.
- **Risk**: Low

### Change 3: Add QA-1 as Medium (from Variant 2, regraded)
- **Source**: Variant 2, QA-1 (card graded it Blocking)
- **Target**: Merged findings, Medium group
- **Rationale**: C-003 won by Variant 2 on substance; the grade was conceded to Medium in Round 2. SPEC:17 keeps the paper run, SPEC:330-342 defines it, and no task schedules it. PLAN:86's walkthrough cases cover rows A, C, D, E and F and the `none` worker. Missing are row B (`person-kept`, SPEC:335) and the revised totals. Row D (SPEC:337) uses the dropped `asked` state, so the run cannot be reused as written. SPEC:342 says it "proves nothing" about Orca, so nothing named rests on it.
- **Risk**: Low

### Change 4: Fold QA-4 into B2 (same defect)
- **Source**: Variant 2, QA-4
- **Target**: Merged finding for B2
- **Rationale**: C-001 tie at 95%; A-001 QUALIFY. Add three facts:
  - The defect is inherited from SPEC:325.
  - SPEC:195 also carries `waiting-on-person`, yet SPEC:353 reports the check passing, so the designer used an unwritten narrower token rule.
  - `waiting-on-person` is the only extra hyphenated backticked token (INV-010).
- **Risk**: Low

### Change 5: Fold QA-2 into B3 (same defect)
- **Source**: Variant 2, QA-2
- **Target**: Merged finding for B3
- **Rationale**: C-002 tie at 90%; A-002 QUALIFY. Add three facts:
  - Task 7's hand check (PLAN:111) is not a lasting pin.
  - The F12 test (TESTS:4666-4679) checks only line 3 and the F12 row.
  - SPEC:13 supersedes only the consent tests.
- **Risk**: Low

### Change 6: Correct the base coverage overstatement (X-001)
- **Source**: Variant 2, Coverage assessment
- **Target**: Merged Coverage section
- **Rationale**: X-001 won by Variant 2 at 90%, conceded in part. Section 0 is covered except the paper run (QA-1) and the regression step (QA-3).
- **Risk**: Low

### Change 7: Add QA-5 as a Note (from Variant 2, regraded)
- **Source**: Variant 2, QA-5 (card graded it Medium)
- **Target**: Merged findings, Notes
- **Rationale**: C-009 tie. It concerns the reflect pipeline's coverage matrix (artifacts/coverage-matrix.json), not the plan. Mark it "out of plan scope".
- **Risk**: Low

### Change 8: Extend B1's required change with INV-001 and INV-002 (from the invariant probe)
- **Source**: invariant-probe.md INV-001, INV-002
- **Target**: B1 row and the Blocking section
- **Rationale**: Sufficiency challenge. An O9 row alone is not enough. The O9 key phrase and limits must occur in no O1-O8 bullet ("without asking" is in O1: CONTRACT:309, TESTS:4489). The bullet must start `- 2026-12-04 (O9):` (TESTS:4588) and sit after CONTRACT:316, before the closing sentence at CONTRACT:318 (TESTS:4592-4594). The assert message at TESTS:4584 must change.
- **Risk**: Low

### Change 9: Add INV-005, INV-006, INV-007 and INV-008 as Medium findings (found by the invariant probe, not by either card)
- **Source**: invariant-probe.md
- **Target**: Merged findings, Medium group, in a sub-group headed "Found by the Round 2.5 invariant probe (not in either card)"
- **Rationale**: The probe found them; the orchestrator re-read CONTRACT:139, :328, :431, :434 and :449. None changes a named decision or acceptance check under the rule. INV-008 is noted as becoming Blocking (Safety) only if Orca can show `reclaimable` while an S14 ask is open, which is unverified.
- **Risk**: Low

### Change 10: Add the calibrator-found Notes and the low probe items
- **Source**: artifacts/reviewer-calibrations.md; invariant-probe.md INV-003, INV-012
- **Target**: Merged findings, Notes
- **Rationale**:
  - PLAN:96 calls the closeout pin "the design's sixth test", but SPEC:327 lists it fifth: a wrong label on a true statement, so a Note.
  - Task 5 (PLAN:86) gives no `old` text for two mutations ("makes `unclear` or `partial` release" and "makes the release ask a question"). PLAN:89's acceptance still forces a valid choice, so a Note.
  - INV-003: Task 2 lacks Task 1's "no `_PM_ORDER` phrase" criterion (PLAN:44 vs PLAN:52-55); the order test would catch it. Note.
  - INV-012: the Cleanup question text (CONTRACT:451) is not edited while the notice line sits in the accounting sub-bullet (PLAN:50). Note.
- **Risk**: Low

### Change 11: Add the "Blocking findings and the exact change each needs" section
- **Source**: debate consensus (both advocates' "If corrected" lines plus Change 8)
- **Target**: New section 7 of the merged output
- **Rationale**: Required by the caller
- **Exact changes** (to be written verbatim in substance):
  - **B1**:
    - In Task 3 (PLAN:63), add a step to edit TESTS. Append to `STANDING_ORDERS` (TESTS:4485-4568) a ninth row `("O9", "2026-12-04", "<key phrase copied from the O9 bullet>", ("<limit clauses, including the words that name the line 446 clause>",))`. Choose the key phrase and limits so they occur in no O1-O8 bullet (not "without asking", which O1 has at CONTRACT:309).
    - Change the assert message "eight order bullets" at TESTS:4584 to "nine order bullets".
    - Require the O9 bullet to start `- 2026-12-04 (O9):`, after the O8 line (CONTRACT:316) and before the closing sentence "No order changes WC-3 ..." (CONTRACT:318).
    - Add `tests/skills/test_worker_contract.py` to Task 3's edit list.
    - Add to Task 3's acceptance criteria (PLAN:66-68) that `test_the_standing_orders_list_pins_each_order_with_its_date_and_key_phrase` and the parametrized `test_deleting_one_key_phrase_fails_only_its_order[O9...]` and `test_deleting_one_limit_fails_only_its_order[O9...]` pass.
  - **B2**:
    - In Task 6 (PLAN:96), redefine `test_settlement_vocabulary_is_closed`: the backticked hyphenated tokens of the two sub-bullets must be exactly the three marks, the eight codes, `by-dispatch` and the state `waiting-on-person`.
    - Alternatively, state the exact token pattern the test uses, for example whole two-part tokens matching `` `[a-z]+-[a-z]+` ``, with the state token excluded by that pattern.
    - Keep `no-closeout` and `terminal-asked` forbidden.
  - **B3**:
    - In Task 6 (PLAN:96), add a sixth test `test_closeout_design_records_terminal_settlement`: DESIGN has a "Terminal settlement" section numbered 9, and the F12 test still passes.
    - Change "Add five standalone tests" and the acceptance "The five tests exist" (PLAN:99) to six.
    - Make Task 6 depend on Task 7.
    - Or, if the plan drops the test on purpose, state the reason in Task 6, as it does for the closeout.md pin.
  - **QA-3**:
    - Add a final acceptance step, either to Task 7 or as a new last task before commit: run the 15 contract-consumer test files named at SPEC:352 (worktrees command, coordinator protocol and startup, issue pipeline brief and start fault, issue protocol, handoff agreement, launch prompt handoff, run-use procedure, API error detection, implement commit rules, how-we-work routing, sweep asks and report, paid harness), listed by path, with `uv run pytest <paths> -q`.
    - Require them to pass, against the baseline of SPEC:352 (1190 passed, 2 xfailed).
    - Record the result in the pull request description.

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| S-001 | Flat QA-n IDs with the grade in text | Debate: Variant 1 at 80%; tiered IDs carry the grade. The merged list uses its own F-IDs and keeps every source ID |
| C-003 | QA-1 graded Blocking | Conceded to Medium by Variant 2's advocate in Round 2: walkthrough cases carry most rows; SPEC:342 |
| C-009 | QA-5 graded Medium | Both advocates: a Note about a pipeline artifact |
| X-002 | Table MEDIUM vs text Blocking | Grade labels are information, not the grade (caller's rule); the debate regraded every finding |
| M2 | "Borderline Decision" (Variant 2 Round 1) | Both advocates in Round 2: Medium. The non-contradiction wording at PLAN:63 is a reason; the check at PLAN:66 passes either way |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | Output not in the required form | Re-run merge from this plan |
| 2-7 | Low | A Variant 2 finding missing or misgraded | Re-add from variant-2-original.md |
| 8-10 | Low | A probe or calibrator item missing | Re-add from invariant-probe.md and reviewer-calibrations.md |
| 11 | Low | Blocking changes not actionable | Re-derive from the debate transcript |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-04T17:40:00Z
