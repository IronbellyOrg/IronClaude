# Refactoring Plan: Merge into Base (Variant 1)

## Overview
- Base: Variant 1 (reviewer 1, analyzer persona, sonnet class; `variant-1-original.md`)
- Incorporating strengths from: Variant 2 (`variant-2-original.md`), the Round 1 and Round 2 debate settlements, and the Round 2.5 invariant probe (`invariant-probe.md`)
- Planned changes: 9
- Risk level: Medium overall (the merge rewrites finding text and the machine-readable findings block; no new facts are introduced beyond what the debate or the fault-finder verified)
- Blocking rule used by the merged verdict (resolves INV-011): a finding is blocking when following the plan's text as written breaks a stated acceptance check or an existing test and the plan names no passing path; a finding is MAJOR when the plan names a passing path (an option it offers) or the conflict depends on an unverified fact. Under this rule the merged verdict has 3 blocking, 5 MAJOR and 2 MINOR findings.

## Planned Changes

### Change 1: Add the Task 11 negative-assertion conflict as a blocking finding (from Variant 2)
- **Source**: Variant 2, F1 (Deviations table row F1 and Finding details F1)
- **Target**: Base, Findings section, new finding after the base's F2 (insert); findings block gains a matching line
- **Rationale**: Unique contribution U-009; point C-005 won by Variant 2 with 95% confidence; Variant 1's advocate conceded it is valid and blocking (round2-rebuttal-1.md section 1); fault-finder INV-013 re-read plan:173 and plan:180
- **Integration point**: Insert as the third blocking finding; state both fix options (limit the search to production use, or assert the complete expected argument list); add INV-004 (the search must also cover the text Tasks 12 and 13 write; keep the literal hyphenated string; unrelated hits such as tests/asks/test_run_discovery.py:380 and tests/lifecycle/test_launch_paths.py:281 use another spelling)
- **Risk**: Low, additive

### Change 2: Merge Variant 2's F2 into the base's F4 and settle one remedy (modify)
- **Source**: Variant 2, F2; base F4; INV-012
- **Target**: Base, F4 (replace text); grade MAJOR, blocking false
- **Rationale**: Point C-004 both-valid, X-001 won by Variant 1 at 90% (both advocates agree after Round 2: Task 6 names `waiting.py`, plan:101); INV-012 shows the two cards recommend conflicting remedies (move both writes out vs keep the first-seen record write inside)
- **Integration point**: Keep the contradiction (plan:72, :87, :95, :101) and state one remedy: the answer function stays write-free except the first-seen record write that Task 4 requires, and the waiting state is written by a separate step; list the checks it changes (plan:77, :81, :165)
- **Risk**: Medium, changes a graded finding

### Change 3: Add the coverage-matrix accounting finding as a non-blocking note (from Variant 2)
- **Source**: Variant 2, F3
- **Target**: Base, Findings section, after F8 (append)
- **Rationale**: Unique contribution U-010; C-010 won by Variant 2 at 90%; X-006 both-valid (accounting defect, not evidence of missing plan behaviour; no breach of source.md:3)
- **Integration point**: Grade MAJOR, blocking false; strip the "upstream launch safeguards" overreach; cite artifacts/coverage-matrix.json and the unmapped spans of source.md (133-160, 175-199, 323-328)
- **Risk**: Low, additive

### Change 4: Correct the base's F1 and add the interaction effects (modify)
- **Source**: Base F1; X-005; INV-001, INV-002, INV-003
- **Target**: Base, F1 (replace text)
- **Rationale**: X-005 won by Variant 2 at 95% (test_allowlist_asks.py:119-121 is not a pin; two pins remain: tests/asks/test_asks.py:573 and tests/asks/test_sentinel_pins.py:155); the fault-finder showed the "update the pins" remedy is not sufficient
- **Integration point**: Say two pins, not three; add that `ASK_CONTROL` allows exactly one create template (test_allowlist_asks.py:106-108), that a disable step after the recreate leaves a window in which the job is enabled and can fire (net.py:18) and breaks source.md:209 if it fails, and that the paid harness builds its job from `create_args` (tests/paid/harness.py:571) so the default must stay enabled
- **Risk**: Medium, changes the base finding

### Change 5: Complete the base's F2 (modify)
- **Source**: Base F2; INV-005, INV-006
- **Target**: Base, F2 (replace text)
- **Rationale**: INV-005 shows the missing-key fix can pass every test while the requirement is unmet if the real list reply has no `reuseSession` field; INV-006 shows a missing `enabled` value has no stated meaning
- **Integration point**: Add "confirm the field name in one real `automations list` reply" and "refuse to migrate when `enabled` or `reuseSession` is missing or not a boolean"
- **Risk**: Medium

### Change 6: Re-grade the base's F3 and add its conditions (modify)
- **Source**: Base F3; Round 2 rebuttals; INV-007, INV-008
- **Target**: Base, F3 (replace text); blocking true becomes false (MAJOR)
- **Rationale**: Both advocates grade it MAJOR non-blocking (the plan names a fallback and the conflict depends on Orca's real verb shape, source.md:208); the fault-finder lists the conditions under which it becomes blocking
- **Integration point**: Name tests/engine/test_allowlist_asks.py:123 and tests/engine/test_callsite_inventory.py:498-502; state that the recreate is a non-atomic remove then create (a failed create deletes the safety-net job) and that the `[^-].*` pattern (policy.py:31) admits the harness token `<arg>` through `re.fullmatch` (tests/engine/callsites.py:197); it becomes blocking if Orca's remove takes `--id` or ids have no fixed format
- **Risk**: Medium

### Change 7: Remove the false line-number statement (delete)
- **Source**: X-003
- **Target**: Base, preamble ("The T1 card's line numbers for the plan ... do not match the file")
- **Rationale**: X-003 won by Variant 2 at 95%; conceded by Variant 1; the T1 card's citations match the plan on disk
- **Integration point**: Delete the sentence
- **Risk**: Low

### Change 8: Rewrite the findings-v2 block and counts (modify)
- **Source**: Base findings block; Variant 2's block; INV-009, INV-010
- **Target**: Base, "Findings block" section (replace)
- **Rationale**: The two original blocks carry `blocking:true` five times; the debate outcome is three; the merged block must agree with the text
- **Integration point**: Ten merged findings F1..F10: 3 blocking (merged F1, F2, F3), 5 MAJOR non-blocking (F4 to F8), 2 MINOR (F9, F10); `finding_counts` {blocking 3, label_high 0, medium 5, note 2}; keep `reviewer_model_self_report` lines of both sources and add a `merge_sources` line
- **Risk**: Medium

### Change 9: Add the verdict and sufficiency paragraph (insert)
- **Source**: Fault-finder sufficiency challenge (invariant-probe.md)
- **Target**: Base, new section "Merged verdict" before "Findings block"
- **Rationale**: The claim "fix the three blocking findings and the plan is passable" is falsified by INV-001, INV-005 and INV-008
- **Integration point**: State the verdict FAIL for the plan as written, list the three blocking findings, and list the additional conditions the plan's author must resolve for a passable plan
- **Risk**: Low

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base |
|------------|-------------------|---------------------------|
| S-001 | Deviations table with a Drift category and a Severity column | Both forms are valid (both-valid, 85%); the base's prose with recommendations carries more consequence detail, and the table's category label "Drift" does not fit plan defects |
| S-003 | Adherence summary "14 task units, 12 adherent" | No per-task evidence; the scoring re-evaluation marked it CORR-1 and CORR-5 NOT MET; it counts Task 12 as adherent, which the debate refutes |
| X-001 / C-004 | Variant 2's grade of the Task 5 conflict as blocking | Settled by Variant 2's own Round 2 concession: the plan names `waiting.py` (plan:101) as a passing path |
| X-004 | MEDIUM severity labels in the table | Internal inconsistency with the findings block; the merged card uses one grade per finding |
| X-006 | "Upstream launch safeguards" as omitted requirements | Overreach; the plan must not edit the Coder repository (source.md:3) and Task 14 carries them (plan:215) |
| C-011 | Claim of having checked 14 task units | Unevidenced; the base's disclosure of unread Tasks 1 and 2 is kept and stated in the merged card |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Low | A real blocking finding is missing from the merged verdict | Re-insert Variant 2 F1 |
| 2 | Medium | Task 5 conflict graded blocking again or left without a remedy | Restore the base F4 text |
| 3 | Low | Matrix accounting note lost | Remove the appended finding |
| 4 | Medium | F1 loses the interaction facts or keeps the third pin | Restore the base F1 text |
| 5 | Medium | F2 fix passes tests but misses the real field | Restore the base F2 text |
| 6 | Medium | F3 grade or conditions wrong | Restore the base F3 text |
| 7 | Low | A false statement stays | Re-insert the sentence |
| 8 | Medium | Findings block disagrees with the text | Rebuild from the findings table |
| 9 | Low | Sufficiency caveats lost | Remove the section |

## Review Status
- Approved by: auto (non-interactive)
- Approval timestamp: 2026-12-15T16:58:00Z
