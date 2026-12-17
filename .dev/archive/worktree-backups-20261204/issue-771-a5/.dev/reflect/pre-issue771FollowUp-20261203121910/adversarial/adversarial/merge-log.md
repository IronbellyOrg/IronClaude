# Merge Execution Log

## Metadata
- Base: Variant 1 (opus:analyzer, reviewer 1 card)
- Executor: merge-executor agent
- Changes applied: 17 of 17 planned
- Status: success
- Timestamp: 2026-12-03T12:45:00Z

## Changes Applied

### Change 1: Replace the verdict line
- **Status**: Applied
- **Source**: debate-transcript.md Scoring Matrix and Convergence Assessment; V2 verdict line
- **Target**: Base verdict line (replace)
- **Before**: "Verdict: FAIL (four Blocking findings: N1, N2, N3, N4)"
- **After**: FAIL with seven Blocking (M1-M7), nine Medium (M8-M16), two Notes (M17-M18), two residual limits R1-R2
- **Provenance tag**: `<!-- Source: Base (original, modified) — verdict line replaced per Change #1 -->`
- **Validation**: Structural integrity OK | References OK | Contradictions OK (counts 7/9/2 match the list)

### Change 2: Renumber and reorder findings
- **Status**: Applied
- **Source**: base N1-N10, V2 QA-1..QA-6, invariant-probe.md
- **Target**: Base "## Findings" (restructure)
- **Before**: N1..N10 in one list
- **After**: M1..M18 under Blocking, Medium, Notes subheadings; each carries a provenance bracket
- **Provenance tag**: per-finding `<!-- Source: ... -->`
- **Validation**: OK (no stale N-ids outside provenance brackets)

### Change 3: Widen N2 into M2
- **Status**: Applied
- **Source**: V2 QA-1 first half; A-003 REJECT
- **Target**: Base N2 (append)
- **Before**: N2 without the scope-rule sentence
- **After**: Fix ends with the plan line 23 mirror-copy sentence; all four test citations kept
- **Provenance tag**: `<!-- Source: Base N2 (original, modified) plus Variant 2 QA-1 first half — merged per Change #3 -->`
- **Validation**: OK

### Change 4: Regrade N3 to Blocking (Safety) as M3
- **Status**: Applied
- **Source**: V2 QA-4
- **Target**: Base N3 (replace grade, append evidence)
- **Before**: Blocking (Decision)
- **After**: Blocking (Safety); scratch-run sentence and "neither reviewer ran git" kept
- **Provenance tag**: `<!-- Source: Base N3 (original, modified) ... per Change #4 -->`
- **Validation**: OK

### Change 5: Regrade N4 to Blocking (Safety) as M4
- **Status**: Applied
- **Source**: debate round 2; U-001
- **Target**: Base N4 (replace grade)
- **Before**: Blocking (Decision)
- **After**: Blocking (Safety); evidence and fix unchanged, INV-003 provenance added
- **Provenance tag**: `<!-- Source: Base N4 (original, modified) ... per Change #5 -->`
- **Validation**: OK

### Change 6: Insert M5 (worker test migration)
- **Status**: Applied
- **Source**: V2 QA-1 second half; U-008
- **Target**: new finding after M4
- **Before**: Did not exist
- **After**: M5 with test_launch_level_guard_worker.py:369-395 (:385, :395) and plan lines 30, 55(d), 62
- **Provenance tag**: `<!-- Source: Variant 2 QA-1 second half; U-008 — inserted per Change #6 -->`
- **Validation**: OK

### Change 7: Insert M6 (V2 QA-2 plus N5 placement)
- **Status**: Applied
- **Source**: V2 QA-2; base N5 placement sentence
- **Target**: new finding after M5
- **Before**: Placement text sat in N5 (Medium)
- **After**: M6 Blocking (Decision) with the precedence rule, class-loop placement and the three explicit acceptance cases; MEDIUM evidence label dropped
- **Provenance tag**: `<!-- Source: Variant 2 QA-2 merged with Base N5 class-loop placement — per Change #7 -->`
- **Validation**: OK (precedence rule and all three cases present)

### Change 8: Reduce N5 to M8
- **Status**: Applied
- **Source**: base N5 first part
- **Target**: Base N5 (replace)
- **Before**: N5 with placement text and grid-oracle text
- **After**: M8 Medium, grid-oracle fixture only; placement text lives in M6
- **Provenance tag**: `<!-- Source: Base N5 first part (original, modified) ... per Change #8 -->`
- **Validation**: OK

### Change 9: Split N9 into M7 and M17
- **Status**: Applied
- **Source**: V2 QA-3; Convergence Assessment ruling; base N9
- **Target**: Base N9 (restructure)
- **Before**: N9 Note
- **After**: M7 Blocking (Decision) by ruling at 55% with V1's dissent inline; M17 Note with handoff.py:170 and the 200-character cap
- **Provenance tag**: M7 and M17 tags per Change #9
- **Validation**: OK (dissent visible in M7 and in "Unresolved conflicts")

### Change 10: Insert M9, add pointer in M10
- **Status**: Applied
- **Source**: V2 QA-5; INV-009; base N7
- **Target**: new finding before N7 (now M10)
- **Before**: No compatibility-test finding
- **After**: M9 covers both older hooks; M10's Fix ends "M9's identity-hook case pins the chosen outcome"
- **Provenance tag**: per-finding tags
- **Validation**: OK

### Change 11: Extend N6 into M11
- **Status**: Applied
- **Source**: INV-010, INV-005; A-002
- **Target**: Base N6 (replace Fix, append evidence)
- **Before**: owner chooses (a) or (b)
- **After**: Task 4 records limits (a) script push, (b) no L2 backstop, (c) destination name only incl. tag source; pre-push freeze lift noted as an owner option
- **Provenance tag**: `<!-- Source: Base N6 (original, modified) ... per Change #11 -->`
- **Validation**: OK

### Change 12: Replace N10 with M14 and M15
- **Status**: Applied
- **Source**: INV-006, INV-007; base N10
- **Target**: Base N10 (replace)
- **Before**: one Note
- **After**: M14 (12+7+200+1=220, read 221) and M15 (one exact format, shared fixture set)
- **Provenance tag**: per-finding tags per Change #12
- **Validation**: OK

### Change 13: Promote F3 to M13, update status section
- **Status**: Applied
- **Source**: base status F3; INV-008
- **Target**: new M13; status section edit
- **Before**: F-references pointed to N-ids
- **After**: F1->M2, F2->M3, F3->M13, F4->M12, F5->M4, F6 unchanged
- **Provenance tag**: `<!-- Source: Base (original, modified) — N-references updated to M-ids per Change #13 -->`
- **Validation**: OK (no dangling N-ids)

### Change 14: Insert M16
- **Status**: Applied
- **Source**: INV-004, INV-012
- **Target**: new finding after M15
- **Before**: Did not exist
- **After**: M16 `refs/` / `heads/` prefix gap
- **Provenance tag**: `<!-- Source: invariant-probe INV-004, INV-012 — inserted per Change #14 -->`
- **Validation**: OK

### Change 15: Insert M18
- **Status**: Applied
- **Source**: V2 QA-6
- **Target**: last finding
- **Before**: Did not exist
- **After**: M18 Note (not Medium), source.md:7 and :14
- **Provenance tag**: `<!-- Source: Variant 2 QA-6 — inserted per Change #15 -->`
- **Validation**: OK

### Change 16: Append "Accepted residual limits" (R1, R2)
- **Status**: Applied
- **Source**: INV-001, INV-002; Convergence Assessment
- **Target**: new H2 section after the findings
- **Before**: Did not exist
- **After**: R1, R2 worded as accepted residual limit and unaddressed HIGH invariant, never "resolved"; named limits from N6, INV-005, INV-010 listed. Also added the task-requested sections "Unresolved conflicts" and "Invariants unaddressed" (executor instruction, content copied from transcript and probe)
- **Provenance tag**: `<!-- Source: invariant-probe.md INV-001, INV-002, Gate disposition; ... per Change #16 -->`
- **Validation**: OK

### Change 17: Merge coverage statements into "Not checked"
- **Status**: Applied
- **Source**: V2 "Coverage audit"
- **Target**: closing "Not checked" line
- **Before**: one line (git and tests not run; one design doc unread)
- **After**: section "Not checked" with: no git or tests run, M3 relies on scratch run, 12 spec units audited and two spans missing, check-ref-format not run, design-doc rows unread
- **Provenance tag**: `<!-- Source: Base "Not checked" line (original, modified) with Variant 2 Coverage audit — per Change #17 -->`
- **Validation**: OK

## Post-Merge Validation

### Structural Integrity
- Heading hierarchy: OK (one H1; H2 sections Findings, Status, Accepted residual limits, Unresolved conflicts, Invariants unaddressed, Not checked; H3 Blocking, Medium, Notes)
- Section ordering: OK (Blocking, Medium, Note; M1..M18 contiguous)
- Document flow: OK

### Internal References
- Total references: 18 finding ids plus R1, R2, F1-F6, INV ids
- Resolved: all
- Broken: 0 (no stale N-ids outside provenance brackets; M9<->M10 pointer resolves; M11, M13, M14, M15 references in "Invariants unaddressed" resolve)

### Contradiction Re-Scan
- New contradictions introduced: 0
- Details: verdict counts (7 Blocking, 9 Medium, 2 Note) match the grep of finding grades; M7 grade (Blocking by ruling) matches the plan and the dissent is recorded, not applied as a grade. No citation added beyond the four permitted source files.

## Summary
- Total changes planned: 17
- Successfully applied: 17
- Failed: 0
- Skipped: 0
- Post-merge validation: PASS
