# Step 3 quantitative layer (reflect pre-design, issue 790 plan cards)

Metric definitions: `/home/coder/workspaces/worktrees/IronClaude/issue-790/.dev/brainstorms/20261201-c9-handoff-prompt-template/adversarial/step3-rubric.md`, with R1-R9 from `step3-rubric.md` in this folder (RC denominator is 9, not 10). Weights: RC 0.30, IC 0.25, SR 0.15, DC 0.15, SC 0.15.

## Summary

| metric | V1 (reviewer 1, analyzer) | V2 (reviewer 2, qa) |
|---|---|---|
| RC | 8.5 / 9 = 0.944 | 9 / 9 = 1.000 |
| IC | 1 - 4/16 = 0.750 | 1 - 4/20 = 0.800 |
| SR | 10 / 16 = 0.625 | 19 / 20 = 0.950 |
| DC | 30 / 30 = 1.000 | 74 / 74 = 1.000 |
| SC | 5 / 5 = 1.000 | 4 / 5 = 0.800 |
| **quant_score** | **0.865** (0.2833 + 0.1875 + 0.0938 + 0.15 + 0.15 = 0.8646) | **0.9125** (0.30 + 0.20 + 0.1425 + 0.15 + 0.12) |

## V1 working

### RC (R1-R9)
| req | result | how |
|---|---|---|
| R1 verdict | 1 | "Verdict: FAIL" header |
| R2 F1-F3 | 1 | F1 and F2 CONFIRMED rows, F3 REFUTED section, each with evidence |
| R3 AC task by task | 1 | F1, F2, F4, F5 each test an acceptance check against repo state at that task (Tasks 1, 3, 6/8); no full per-task walk, noted |
| R4 coverage | 1 | "Deliverable coverage" bullet |
| R5 pinned tests | 1 | "Existing test protections" bullet |
| R6 file:line + consequence | 1 | all 4 rows carry both columns |
| R7 one grade each | 0.5 | each row carries two labels ("Blocking (decision)" and MEDIUM); calibrator flagged the mix |
| R8 checked/no defect | 1 | 6-bullet section |
| R9 invents nothing, states limits | 1 | closing paragraph states what was not run; no false finding (C-001..C-008 verified TRUE) |
Sum 8.5, RC = 0.944.

### IC
Contradictions: diff-analysis rows X-001, X-002, X-003, X-004 all name V1 (all four are two-sided rows that name both cards) = 4. No further internal contradiction found. Claims counted (16): verdict line 1; table rows 4; F3 refutation 1; "checked, no defect" bullets 6; adherence-summary bullets 3; closing limits paragraph 1. IC = 1 - 4/16 = 0.750.

### SR (10 concrete / 6 vague)
Concrete (5 examples): F1 row (TASK.md:39, source.md:178 and :182, launch-prompt.md:69-74); F2 row (SKILL.md:92, TASK.md:81-86); F4 row (launch-prompt.md:39, orca_worktree.py:889); F5 row (TASK.md:95, :119); "13-block list gives 14" bullet. Others concrete: F3 section, 3 adherence numbers (11, 8, 3), limits paragraph.
Vague (5 examples of 6): "Edit locations: I opened the cited template insertion points..."; "Existing test protections: ... avoid the forbidden command tokens"; "Deliverable coverage ... No missing design deliverable"; "Round-file preservation ... fits that mechanism"; "Deferred work: the plan does not require...". Sixth: the verdict line ("acceptance checks that cannot pass as written", names none).

### DC (30 / 30)
Line refs 20: F1 TASK.md:39, source.md:178, :182, launch-prompt.md:69-74, orca_worktree.py:883 (line 883 is the submit selection, read); F2 TASK.md:34, :67, :81-86, SKILL.md:92; F4 TASK.md:32, :65, launch-prompt.md:39, orca_worktree.py:889; F5 TASK.md:95, :61, launch-prompt.md:42, TASK.md:119; F3 TASK.md:40, :145, source.md:207. Task refs 6 (Tasks 1, 3, 5, 6, 8, 10 exist among 11). Test ids 4 (T1, T3, T7, T17 exist, source.md:174-193). All resolve. Cosmetic: ids F1, F2, F4, F5 skip F3 inside the table.

### SC
H2: Deviations; T1 finding F3: REFUTED; What I checked and found no defect in; Adherence summary; Calibration (blind, Wave 3C) = 5. Max over the two cards = 5. SC = 1.000.

## V2 working

### RC (R1-R9)
| req | result | how |
|---|---|---|
| R1 | 1 | "Verdict: FAIL." |
| R2 | 1 | F1 CONFIRMED, F2 CONFIRMED, F3 REFUTED rows with evidence |
| R3 | 1 | explicit order walk after Tasks 1, 2, 3, 4, 7, 8, 9, plus F1, F2, N1, N2 |
| R4 | 1 | coverage paragraph (D, E, T, B, C-labelled items) plus N5 |
| R5 | 1 | "Pinned tests (part c)" paragraph |
| R6 | 1 | every row has file:line and consequence |
| R7 | 1 | Blocking (decision) with the named acceptance check, Medium, Note; one grade per row |
| R8 | 1 | "What I checked and found no defect in" |
| R9 | 1 | "Not checked, because I run nothing"; N1 conclusion overstated (C-010) but its mechanism is TRUE (C-009), so not invented |
RC = 1.000.

### IC
Contradictions: X-001 to X-004 all name V2 = 4 (same two-sided rows). Internal contradiction of its own: none found (opening line "Coverage itself is complete" is qualified by N5, which concerns the matrix figure). Claims counted (20): verdict line 1; coverage opener 1; table rows 10 (F1, F2, F3, N1-N7); checked paragraphs 3; "make it PASS" numbered fixes 4; limits statement 1. IC = 1 - 4/20 = 0.800.

### SR (19 concrete / 1 vague)
Concrete (5 examples): F1 row (TASK.md:39, source.md:178, :182, :208); N1 row (orca_worktree.py:2007-2016, :2034-2036); order-walk paragraph (names `test_r23_*`, `test_st12`, `test_pr425`, 13 to 14 blocks); fix (4) "write it as `Run \`/sc:pr-submit` with no closing backtick"; N6 row (Makefile:109-157, `git status --short -- src tests`).
Vague (1): the opener "Coverage itself is complete: every spec item lands in a task" (no cite in that sentence; the support sits in the checked paragraph).

### DC (74 / 74)
Line refs 41: F1 6, F2 3, F3 4, N1 5, N2 5, N3 4, N4 4, N5 4, N6 3, N7 3 (TASK.md:98, :130, :144, :105, :107-110 etc. read and resolve; spec:152, :211, :245, :300 resolve in merged-requirements.md). Task refs 11 (Tasks 1-11 subset). Test ids 11 (T1, T2, T3, T4, T5, T6, T7, T10, T14, T17, T18). Finding ids 6 (F1, F2, N1, N2, N3, N4 in the PASS section). Spec section refs 5 (3.2, 4.1, 4.2, 4.3, 9): 3.2 / 4.1 / 4.2 / 4.3 exist as headings in source.md (lines 69, 101, 111, 130), not in `spec` (merged-requirements.md) as the card's legend says; section 9 exists in merged-requirements.md:289. Counted as resolved, with the legend mislabel noted. All resolve.

### SC
H2: Findings; What I checked and found no defect in; What would make it PASS; Calibration (blind, Wave 3C) = 4. SC = 4 / 5 = 0.800.

## Notes for the hybrid step
- IC is the same 4 contradictions for both cards because every X row names both; the difference comes only from the claim totals (16 vs 20).
- V1 misses N1-N7 topics (matrix rows, docstring, header comment) but alone finds F4 (diff-analysis C-007, U-001).
- Quant scores are a proxy for completeness and cite density; they do not weigh which card's findings matter more.
