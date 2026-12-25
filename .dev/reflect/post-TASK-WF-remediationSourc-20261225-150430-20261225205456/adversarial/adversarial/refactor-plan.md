# Refactoring Plan: Merge into Base (Variant 3)

## Overview
- Base: Variant 3 (reviewer 3, refactorer, model class opus)
- Incorporating strengths from: Variant 1 (reviewer 1, analyzer), Variant 2 (reviewer 2, qa), and the debate record (`debate-transcript.md`, `invariant-probe.md`)
- Planned changes: 10
- Risk level: Low overall (additive, except the three replaced task verdicts in Changes 2 to 4)

The merged output is an audit verdict. Every task verdict, deviation, finding and number is requirement-bearing, so each carries its own provenance tag.

## Planned Changes

### Change 1: Add an explicit overall verdict (from Variant 2's layout and the debate)
- **Source**: Variant 2, top-level `verdict` line (layout only); value from `debate-transcript.md`, point C-002
- **Target**: Base, new top-level line before `per_task_verdicts` (insert)
- **Rationale**: S-001 (60%): a card should state a verdict. C-002 (80%): no blocking finding; Variant 2's advocate withdrew FAIL in Round 1 and Round 2.
- **Integration point**: `verdict: PASS (with notes)`, `blocking_findings: 0`
- **Risk**: Low
- **Concrete anchors preserved**: none dropped; Variant 2's `verdict: FAIL` is listed under "Changes NOT Being Made".

### Change 2: Replace the T1 verdict with Variant 2's audit, regraded by the debate
- **Source**: Variant 2, `per_task_verdicts.T1`, `deviations[0]`, `findings.F1`
- **Target**: Base, `per_task_verdicts.T1` (replace) and `findings` (append as a Medium finding) and `deviations` (append)
- **Rationale**: X-001, C-001, U-001. Facts true (all three advocates). Status success (all three, Round 2: no acceptance criterion at plan lines 71-74 names launch levels). Grade Medium (all three). Deviation class Drift (Variant 2 advocate 55%, Variant 3 advocate 60%); Variant 1 advocate says none. Record the class as Drift with `class_agreement: 2 of 3` and both readings. Variant 3 conceded that its T1 evidence line 5118 missed the one-level run.
- **Integration point**: T1 `status: success`, `deviation_class: drift`, `audited_by: variant-2`
- **Risk**: Medium (modifies the base's T1 verdict)
- **Concrete anchors preserved**: `tests/hooks/test_launch_level_guard.py:5120`, `:3372`, `:3391`, `:5081` (comment "One launch level only."), `tests/hooks/test_launch_level_guard_worker.py:787`; plan line 44 quote "A swapped row is asserted refused wherever its `orca` row is refused."; plan line 46 "each for a bound worker"; `artifacts/retries/T1/notes.md:2` (the implementation-stage review logged the same point as a note); invariant-probe INV-011 (the missing runs cannot differ today) and INV-007.

### Change 3: Replace the T2 and T3 verdicts with Variant 2's audit
- **Source**: Variant 2, `per_task_verdicts.T2`, `.T3`, `verification_review`
- **Target**: Base, `per_task_verdicts.T2`, `.T3` (replace); new `verification_review` block (insert)
- **Rationale**: S-002 / X-003 (70%): verdicts come from the card that audited the task; Variant 3 conceded its T1 to T6 verdicts were spot checks.
- **Integration point**: both `status: success`, `deviation_class: none`, `audited_by: variant-2`
- **Risk**: Low (same status as the base, stronger evidence)
- **Concrete anchors preserved**: `tests/hooks/test_require_orca_worktree_agent.py:221, 250, 270`; `tests/skills/test_issue_orca_worktree.py:2340`; `artifacts/t3-fail-first.log:52`; fail-first counts 217, 52, 11 (`t1-fail-first.log:946`, `t2-fail-first.log:271`, `t3-fail-first.log:57`); 5271 passing tests; `verify-logs/invocations.yaml:8, 16, 24`.

### Change 4: Replace the T4, T5, T6 verdicts with Variant 1's audit
- **Source**: Variant 1, `per_task_verdicts.T4`, `.T5`, `.T6`, `deviations[1]`, `deviations[2]`, `checked.acceptance`
- **Target**: Base, `per_task_verdicts.T4`, `.T5`, `.T6` (replace); `deviations` (append the two T5 process deviations)
- **Rationale**: C-003, X-002 (70%): T5 class necessary; Variant 3 conceded its "none" (pr-notes.md:52 records the departure). S-002.
- **Integration point**: T4 success/none, T5 success/necessary, T6 success/none, `audited_by: variant-1`
- **Risk**: Medium (T5 class changes from none to necessary)
- **Concrete anchors preserved**: `launch-level-guard.sh:10, 584, 600, 628, 645`; `require-orca-worktree-agent.sh:145`; `orca_worktree.py:1022, 1170`; `artifacts/t5-compare.log:383`; `artifacts/t5-tests-coordinator.log:2, 102-103` (5066 passed, exit 0); `artifacts/t6-four-files.log:83, 105`; `artifacts/t4-tests.log:78` (5081 passed); hashes 3cd8bd113..cd9c0be3e and 5e559fa13..fe93c34f9; compared=2040, refused-today-now-allowed=0; `artifacts/retries/T5/notes.md:2`; `artifacts/t5-tests-folder-form-discarded.log:287, 290, 360, 393`.

### Change 5: Mark who audited each task
- **Source**: debate, S-002 / X-003, Round 2 (all three advocates: "not-audited")
- **Target**: Base, each `per_task_verdicts` entry (insert `audited_by`); new block `not_audited_by` listing, per card, the tasks it did not audit
- **Rationale**: an unaudited task must not read as success (Variants 1 and 3) or as partial (Variant 2).
- **Integration point**: T7 keeps the base's own verdict, `audited_by: variant-3`
- **Risk**: Low

### Change 6: Regrade and extend the findings list
- **Source**: Variant 3 `findings` F1 to F9; Variant 1 `findings` F1 to F4; debate Round 2
- **Target**: Base, `findings` (restructure: keep F1 to F4 Medium, F5 becomes Note, F6 to F8 stay Notes, F9 moves to `withdrawn`; append Variant 1 F1 to F4 as Notes; append Variant 2 F1 as Medium per Change 2)
- **Rationale**: U-002 to U-005 Medium (82% to 89%); U-006 Note (all three, Round 2); X-004: plan line 73 requires the pair test, Variant 3 withdrew F9; U-008 Notes. Variant 1 partly conceded that the pair test is not the only safeguard (worker rows 750 and 775), so that sentence of its F2 is qualified.
- **Integration point**: merged finding IDs M-1.. in the order: Medium first, then Notes; each keeps `source: variant-N Fk`, location, what is wrong, what changes if corrected, and the calibrated per-finding confidence from the card's `calibration` block
- **Risk**: Low
- **Concrete anchors preserved**: every location of the source findings, word for word; 3.792 s against 3.5 s; `t7-test.log:32-36`, `:37-43`; `t5-compare.log:137-138`; technical reference lines 363, 1010, 1512, 1979, 2030, 2045 (also 297, 348, 709), 230, 225, 223, 2021; `pr-notes.md:12, 30, 32-34`; per-finding calibrations (Variant 1: F1 0.85, F2 0.70, F3 0.77, F4 0.75; Variant 2: F1 0.65; Variant 3: F1 0.85, F2 0.72, F3 0.83, F4 0.77, F5 0.65, F6 0.88, F7 0.65, F8 0.75, F9 0.72).

### Change 7: Add Variant 1's hard-limit and time-limit reasoning, with the debate's qualifications
- **Source**: Variant 1, `checked.launch_guard_hard_limit`, `.launch_guard_time_limit`, `.worktree_guard_hard_limit`; `invariant-probe.md` INV-003, INV-004, INV-006, INV-010
- **Target**: Base, beside `checks_with_no_defect` (insert new block `hard_limit`)
- **Rationale**: C-005 (88%); A-002 QUALIFY (3 of 3).
- **Integration point**: conclusion "holds for the decision logic at all four launch levels"; qualifications: the compare run covered one launch level for a bound worker plus a session with no record; 1360 of the 2040 runs can test the limit; the time condition is open.
- **Risk**: Low
- **Concrete anchors preserved**: 65,536 bytes; about 7,200 words (Variant 1) and about 7,279 (fault-finder); 12,000 tested at `test_launch_level_guard_worker.py:95` with a 3 second limit; 3,000 repeats timed; live limits 5 s and 3 s; compare limit 10 s.

### Change 8: Add the invariant-probe warnings
- **Source**: `invariant-probe.md` INV-003, INV-004, INV-009 (MEDIUM UNADDRESSED), INV-006, INV-007 (LOW UNADDRESSED)
- **Target**: Base, new block `invariant_warnings` (insert)
- **Rationale**: Round 2.5 gate: no HIGH item; MEDIUM items are warnings carried forward.
- **Risk**: Low

### Change 9: Union of deviations, grounding gaps and inferred claims
- **Source**: Variant 1 and Variant 2 `grounding_gaps`, `inferred_claims`; Variant 1 `deviations[0]` (agrees with the base's DEV-1)
- **Target**: Base, `grounding_gaps`, `inferred_claims` (append), DEV-1 (add `agreed_by: variant-1, variant-3`)
- **Rationale**: C-006 (81%); A-001, A-003 QUALIFY.
- **Risk**: Low

### Change 10: Record the debate result and calibrations
- **Source**: `debate-transcript.md` Convergence Assessment; the three `calibration` blocks
- **Target**: Base, new blocks `debate` and `calibration` at the end (insert)
- **Integration point**: convergence 0.96 (23 of 24), status CONVERGED, unresolved X-001 (class only); calibrated confidences 0.80, 0.76, 0.83
- **Risk**: Low

## Threshold preservation

| Source | Value | Disposition |
|---|---|---|
| Variant 3 F1 | 3.792 s against a 3.5 s limit | preserved-exact |
| Variants 1, 3 | 680 commands, 2040 runs, 378 changed, 0 newly allowed | preserved-exact; qualified by INV-006 (1360 runs can test the limit) |
| Variant 2 | 217, 52, 11 fail-first failures; 5271 passing | preserved-exact |
| Variant 1 | 5081 passed (T4), 5066 passed (T5 coordinator run) | preserved-exact |
| Variant 1 | 65,536 bytes; about 7,200 words; 12,000 tested; 3 second limit; 3,000 tested | preserved-exact; the fault-finder's figure 7,279 is added beside 7,200 |
| Calibration blocks | 0.80 / 0.76 / 0.83 and the per-finding values | preserved-exact |
| Cards | self_confidence 0.9, 0.91, 0.87 | preserved-exact |

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base or Debate Result |
|------------|-------------------|---------------------------|
| C-002 | Variant 2 `verdict: FAIL` | Withdrawn by Variant 2's own advocate in Round 1 and Round 2; no blocking finding stands |
| U-001 | Variant 2 F1 grade "Blocking (Missing)" | Regraded Medium by all three advocates: every row exists in both name forms, no acceptance check names launch levels, the missing runs cannot differ today (INV-011). The finding itself is kept (Change 2) |
| C-001 | Variant 2 T1 `status: partial` | All three advocates in Round 2: success with a Medium gap |
| X-003 | Variant 2 `status: partial` for T4 to T7 | A slice convention, not a defect claim; replaced by `audited_by` (Change 5) |
| S-002 | Variant 1 `status: success` for T1, T2, T3, T7 | Conceded by Variant 1's advocate: "Those grades carry no weight" |
| X-002 | Variant 3 T5 `deviation_class: none` | Conceded by Variant 3's advocate (pr-notes.md:52) |
| X-004 | Variant 3 F9 (pair test repeats rows 750 and 775) | Withdrawn: plan line 73 requires the test. Kept in a `withdrawn` list with this reason |
| U-006 | Variant 3 F5 grade Medium | Regraded Note by all three advocates in Round 2 |

Anchor-level check: no requirement-level anchor of a non-base variant is dropped. Variant 2's `adherence_summary` counts (3 audited, 2 fully adherent, 1 drift) are kept inside the T1 to T3 provenance note.

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 2 | Medium | T1 verdict misstates the debate result | Restore the base T1 entry and list Variant 2 F1 separately |
| 4 | Medium | T5 class wrong | Restore the base T5 entry |
| others | Low | Additive | Remove the inserted block |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-25T22:05:00Z
