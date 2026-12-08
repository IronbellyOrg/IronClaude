# Refactoring Plan: Merge into Base (Variant 3)

## Overview
- Base: Variant 3 (reviewer-3, refactorer card)
- Incorporating strengths from: Variant 1 (analyzer), Variant 2 (qa), the Round 2 debate and the Round 2.5 invariant probe
- Merged artifact: `merged-verdict.yaml`, one consolidated review of the plan, not a rewritten card. Neither the plan nor any card is edited.
- Planned changes: 10
- Risk level: Low overall. Every change adds or regrades a finding, and each grade traces to a debate point.

## Planned Changes

### Change 1: Add R1-01 at Medium, status PARTLY (from Variant 1)
- **Source**: Variant 1, R1-01; Round 2 recoverability evidence; Round 2.5 INV-001 and its follow-up
- **Target**: findings, Medium
- **Rationale**: the mechanism was confirmed by all three advocates (`cycle.py:526-528`, `:1271-1275`, `:1533-1539`), but the path is gated off (`launch.py:107`, `cycle.py:1480-1481`). Its author revised the grade.
- **Integration**: the fix carries INV-002: defer on verdict reason `roles_unreadable`, only inside `_replay`, and add a test that monkeypatches the gate on.
- **Risk**: Low

### Change 2: Keep R3-01 and merge it with R2-02 as one BLOCKING finding (from Variants 2 and 3)
- **Source**: V3 R3-01, V2 R2-02
- **Target**: findings, BLOCKING (Missing), id `R2-02=R3-01`
- **Rationale**: scoring point C-008, 95%
- **Risk**: Low

### Change 3: Add R2-03 as BLOCKING (Decision) (from Variant 2)
- **Rationale**: point C-011. The fix is not unique, and one candidate fix loosens `_pos_int` at the trust boundary.
- **Risk**: Low

### Change 4: Add R2-08 as BLOCKING (Missing) (from Variant 2), absorbing F-17
- **Rationale**: point C-007. The fix carries INV-006: show the warning only while it is newer than the newest cycle line.
- **Risk**: Low

### Change 5: Regrade F-03 from BLOCKING to Medium (base position kept)
- **Rationale**: the debate converged on Medium in Round 2. The fix carries INV-011: five entries across two kinds.
- **Risk**: Low

### Change 6: Keep R2-07 and merge it with F-10 as Medium; reject the Safety basis
- **Rationale**: point C-006. The fix adds the merged:393 sentence and the spec:389 owner-answer step to Task 16.
- **Risk**: Low

### Change 7: Add the Medium findings from Variant 2
- **Findings**: R2-01, R2-04 (absorbing F-16 and F-19), R2-05=F-05, R2-06=F-06
- **Risk**: Low

### Change 8: Add the fix-sufficiency notes to the BLOCKING findings
- **Notes**: F-01 gets INV-004 (the table wraps the finished `Read`, covers `_NO_CALL`, `scope_missing`, `incomplete` and `non_json`, and names one word for no-time). F-02 gets INV-003 (an `include_headers` path through `_rest_read`, and `--include` placed before `--jq`).
- **Risk**: Low

### Change 9: Add INV-005 as a new Medium finding (from the invariant probe)
- **Finding**: the watcher role read has no total time budget
- **Risk**: Low

### Change 10: Carry over the remaining T1, Variant 1 and Variant 3 items at the grades the debate or the cards support
- **Medium**: F-04, F-07, F-09, R1-04
- **Note**: F-08 (= INV-007), F-11 to F-15, F-18, F-20, R1-03, R3-03 to R3-07 (R3-07 = INV-010)
- **Risk**: Low

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale |
|------------|-------------------|-----------|
| R1-02 | V1: the spec contradicts itself about `roster_report.py` | Withdrawn by its author. spec:73 puts the module in DD-9's rejected-alternative column. |
| R2-09 | V2: the coverage matrix omits spans | Audits a review artifact, not the plan. Advocate 2 conceded this. |
| R2-07 Safety basis | V2: activation widens authority | With the rule on, an unreadable roster grants nothing (plan:38, merged:380), and the authority gained when the roster is readable is what owner decision 1 approved (plan:19). |
| V2 double grading | "Blocking" tag together with MEDIUM | One grade per finding, under the caller's rule |
| V3 simplification (drop the Task 6/11 scaffolding) | Restructure the plan | This is an option, not a defect. It is recorded under R2-05 as an alternative fix. |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1-10 | Low | A misgraded finding changes the counts, not the verdict: 5 BLOCKING remain even if any one regrade is wrong | Revert to the grades in the Round 1 tables of debate-transcript.md |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-03T14:20:00Z
