# Refactoring Plan: Merge into Base (Variant A, reviewer-1 card)

## Overview
- Base: Variant A (opus:analyzer), `variant-1-original.md`
- Incorporating strengths from: Variant B (QA-1, C-005, C-007) and the Round 2.5 fault-finder (INV-001 to INV-004)
- Planned changes: 5
- Risk level: Low (all additive except the verdict wording, which is Low)

## Planned Changes

### Change 1: Add QA-1 as a Medium finding (from Variant B)
- **Source**: Variant B, `## Findings` row QA-1; re-graded by both advocates in round 2 (`round2-rebuttal-A.md`, `round2-rebuttal-B.md`)
- **Target**: Base, `## Findings` table (append a row)
- **Rationale**: C-002, both advocates, 85%. The conflict is real: plan line 20 "Edit only ... `src/superclaude/` and `docs/designs/`" against Task 2 (plan line 43) editing `tests/skills/test_worker_contract.py`. Grade is Medium: correcting it changes no decision or acceptance check (plan lines 15, 19, 43, 48, 50 already put the test file in scope).
- **Integration point**: new row `QA-1 | Medium | ...` with the plan line numbers 20, 43 and 50 and a verbatim quote of line 20
- **Risk**: Low, additive

### Change 2: Add INV-002 as a Medium finding merged with F1 (from the fault-finder)
- **Source**: `invariant-probe.md` INV-002; C-003 (F1)
- **Target**: Base, F1 row (extend its claim; do not add a second row)
- **Rationale**: both concern the same mechanism, the new stop on a closed issue that is the normal post-merge state. F1 stays Medium; its stated reason is corrected as in A's rebuttal (the hand-back runs only when the issue was left open, so "often" is dropped).
- **Integration point**: F1 claim cell; cite `claim_status.py:195` and `WORKER-CONTRACT.md:447-449, 451`
- **Risk**: Low

### Change 3: Add INV-001, INV-003 and INV-004 as Notes (from the fault-finder)
- **Source**: `invariant-probe.md` INV-001, INV-003, INV-004 (all LOW, UNADDRESSED or partly)
- **Target**: Base, `## Findings` table (three Note rows, F3 to F5)
- **Rationale**: each is a real but low-consequence weakness that no acceptance check rests on: "once" has no named run-note mark; exit 1 is shared by a refused read and `not ok`; `assignee: other` also covers unassigned issues. Wording or definition gaps only, so Note.
- **Integration point**: three rows with the file:line evidence from the probe
- **Risk**: Low

### Change 4: Add the coverage-matrix audit and the "nothing executed" limit (from Variant B)
- **Source**: Variant B `## Checked` (C-005, C-007)
- **Target**: Base, `## Checked` (append two bullets)
- **Rationale**: both advocates rate B better on these. They state what was checked and the honest limit that no tests or commands ran.
- **Integration point**: end of `## Checked`
- **Risk**: Low

### Change 5: Correct the truncation note and the verdict line
- **Source**: debate outcome, `debate-transcript.md` convergence assessment
- **Target**: Base, header note and `## Verdict`
- **Rationale**: base verdict PASS (with notes) stands: no finding is Blocking after both rounds. The header note about the truncated reply stays, and the missing "Self-reported confidence" line stays recorded as not received.
- **Integration point**: `## Verdict` sentence now lists the Medium findings (QA-1, F1) and the Notes
- **Risk**: Low

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| C-001 / X-001 | Variant B verdict FAIL with QA-1 as `Blocking (decision)` | B's advocate withdrew the Blocking grade in round 2: correcting line 20 changes no decision, acceptance check or the stop sentence; lines 15, 19, 43, 48, 50 already require and list the test file. |
| S-001 | B's header and column wording | Cosmetic; unresolved at 50%. Base wording kept. |
| A-001 | Wider claim that no copy of the Wake order text exists anywhere | B qualified it: tracked historical task artifacts under `.dev/` also match the text. Merged card says "no active copy outside the three files", not "none". |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | A real plan defect goes unreported | Remove the QA-1 row |
| 2 | Low | F1 reads as broader than the evidence | Restore A's original F1 cell |
| 3 | Low | Extra Notes only | Remove the three rows |
| 4 | Low | None | Remove the two bullets |
| 5 | Low | Verdict wording only | Restore the original line |

## Review Status
- Auto-approved (default, no `--interactive`)
- Approved by: auto
