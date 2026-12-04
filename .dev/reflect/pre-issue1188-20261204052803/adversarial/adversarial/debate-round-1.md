# Round 1: Advocate statements (verbatim sections, trimmed only of file lists)

## Variant 1 advocate (haiku class)

### Position summary
Variant 1 is stronger on the decisive question: whether a confirmed defect requires changing a named task or acceptance check. Its FAIL verdict is supported by the Task 3 check that cannot work at that point and the conflicting Task 11 count instructions; Variant 2 adds valuable findings, but its PASS verdict does not consistently apply the supplied grading rule.

### Steelman of Variant 2
Broader coverage; two concrete problems Variant 1 missed: C-003/U-002 (Task 14 deletes whole command-mapping rows although two rows keep surviving primary agents, docs/user-guide/agents.md:846-850) and C-005/U-004 (copy loop only copies; verification loop rejects local copies with no source, Makefile:126-130, 218-225). Its Note grading of C-006/C-007 is reasonable.

### Strengths claimed
1. C-001/X-002: Task 3 requires the audit command to "still read rf-qa and pass for it" before Task 6; `WRAPPER_SOURCES` puts the deleted agent first and one shared fixture reads the whole tuple (tests/audit/test_dnsp_all_agents_fail_bypass.py:60-63, 258-260, 282-284; plan line 58). Correcting it changes an acceptance check or its order, so Blocking.
2. C-002/U-001: Task 11 says preserve "each gate's total agent count and floor (5 intermediate, 6 output or final)" while the standard intermediate gate totals three agents (plan line 128; 01_mdtm_template_generic_task.md:789-791, 812-814). Limiting the floors to full intensity changes the named instruction: Blocking.
3. C-009: Task 8 keeps the template and permits the covering-agent comment to say no agent follows it (plan lines 102-108): refutes the orphan-template finding.

### Weaknesses identified in Variant 2
1. C-001/X-001/X-002: confirms the Task 3 failure but does not grade it, so PASS is unsupported; "full pass after Task 6" does not give the promised Task 3 check.
2. C-003/U-002: finds the documentation loss but undergrades it; fixing it changes the Task 14 instruction (plan lines 21, 154-160), so Blocking.
3. C-005/U-004: calling the stale-copy failure latent does not settle its grade; it should state the trigger (conditional blocker versus observed failure).

### Concessions
Variant 1 missed C-003 and C-005. C-004/X-004: missing Depends-on lines are real, but numbered phases and Task 17's reference to earlier edits weaken the claim that they break execution; Task 3's check fails even in numeric order. C-008: reassignment is not automatically unauthorized, replacement capability claims not verified. Coverage claims of both cards were not re-audited.

### Per-point positions
S-001 V2 88; C-001 V1 95; C-002 V1 93; C-003 V2 (discovery only) 95, fix warrants Blocking; C-004 V2 qualified 78; C-005 V2 (discovery only) 93, severity conditional; C-008 V1 qualified 82; C-009 V1 95; C-010 V1 87; C-011 V2 presentation only 80; X-001 V1 95; X-002 V1 95; X-004 V2 breadth only 84.

### Shared assumptions
A-001 QUALIFY: strict numeric order does not rescue Task 3 (the fixture still reads the deleted source until Task 6). A-002 QUALIFY: downstream adoption of the template was not traced; Variant 1's Blocking grade does not need universal adoption. A-003 QUALIFY: tag availability was not checked by this advocate; neither variant is superior.

## Variant 2 advocate (opus class)

### Position summary
Variant 2 is the better audit for coverage and evidence: five defects Variant 1 missed, line references of Tasks 1 to 15 re-verified, all 40 files matched to a task. It loses on grading: it confirmed C1 and then left it out of its findings, and its PASS verdict cannot stand next to a check it admits cannot pass.

### Steelman of Variant 1
Applied the grading rule as written; both findings change a named task's instruction or acceptance check. F1: plan line 58 vs fixture at test lines 258-260; Task 6 comes after Task 3. F2: a real conflict (Task 11 names template lines 790 and 813, which total 3 agents for standard, while the task orders a "5 intermediate" floor; an executor cannot obey both). Judged its brief items with care (refuted C3 and C4 with citations).

### Strengths claimed
1. C2 is three rows (agents.md:846, 849, 850), not one; plan line 156 deletes whole rows against the plan's own rule at line 21; `socratic-mentor.md` exists as a stand-in; Task 14's grep check (line 159) passes after the wrong deletion, so nothing catches the loss.
2. Missing Depends-on lines: plan line 183 lists only Task 16; the Task 11 block (lines 126-132) has none yet its check runs `tests/audit` (line 132).
3. Stale dev copies (Makefile:129 plain cp; 218-224 verify-sync; plan line 25 forbids touching dev copies).
4. Re-verified the line references of Tasks 2, 4, 7, 13, 15, the 52 to 46 count, 42 + 3 = 45; mapped all 40 files.
5. Small wording issues graded Note correctly (U-005, U-006).

### Weaknesses identified in Variant 1
1. Narrow coverage: two findings; missed the dependency gaps (C-004) and stale-copy risk (C-005).
2. Its fix for X-004 is local to Task 3; Task 11 has the same dependency gap.
3. Its "checked with no defect" list carries no file and line.
4. Metadata disagree (header `model: claude-gw-tier2`, footer "GPT-5.5"); self-confidence 0.92 is high for a narrow pass.
5. Never reached C2 (not in its brief).

### Concessions
The PASS verdict is wrong: C1 "confirmed" but not graded (X-002) is the most serious defect. Variant 2 graded its own F1 too low (fixing it rewrites the Task 14 instruction, so Blocking). F3 is weaker than written: `.claude/agents` does not exist in this worktree and Task 17 runs `sync-dev` after Task 1, so it is conditional, Medium at most, arguably a Note. F2 could be graded higher if "order" is read literally. Variant 2 has no position on C-002; Variant 1's Task 11 conflict is real and Blocking.

### Per-point positions
S-001 V2 75; S-002 V1 70; C-001 V1 90; C-002 V1 85; C-003 V2 85; C-004 V2 70; C-005 V2 55; C-006 V2 70; C-007 V2 70; C-008 V1 75; C-009 V1 70; C-010 V2 70; C-011 V2 70; X-001 V1 85; X-002 V1 90; X-003 V1 85; X-004 V2 65; U-001 V1 85; U-002 V2 85; U-003 V2 70; U-004 V2 55; U-005 V2 65; U-006 V2 65.

### Shared assumptions
A-001 QUALIFY: executor works in order and runs checks as it goes; C-001 is a defect under any order; C-004 only when scheduling by dependencies, so Medium. A-002 ACCEPT with qualification: template counts change behaviour later; C-002 already breaks Task 11's own check (plan line 131). A-003 ACCEPT: `git tag -l` shows v5.0.0, v6.0.0, v6.1.0 locally.

The verdict should be FAIL. Blocking: V1 F1 (C1), V1 F2, V2 F1 raised to Blocking. V2 F2 and F3 go into the merged card as Medium.
