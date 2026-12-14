# Scoring pass 1 (order: Variant 1, then Variant 2)

Plan lines 24, 174, 187, 256-261 and SKILL.md lines 103 and 105 were re-read; the cards' cited facts match (Task 12 depends on Task 3, Task 13 on Task 11, the Task 14 and Task 18 criteria lack the checks V2 names).

## Quantitative

| metric | V1 | V2 | how derived |
|---|---|---|---|
| RC | 5/5 = 1.00 | 5/5 = 1.00 | R-A to R-E all present in both; R-B scored on each card's own brief |
| IC | 1 - 0/25 = 1.00 | 1 - 0/30 = 1.00 | no self-contradiction found (V2 "Ran patterns" vs footer "no commands run" is Grep, not a contradiction) |
| SR | 43/45 = 0.96 | 40/43 = 0.93 | vague: V1 "harmless", "safer"; V2 "vague", "ambiguous", "Harmless" |
| DC | 4/4 = 1.00 | 1/1 = 1.00 | V1 F1/F2 in Summary resolve to card F1/F2; the rest are plan or design refs |
| SC | 3/3 = 1.00 | 3/3 = 1.00 | Summary, Checks run, Findings block |
| quant | 0.9925 | 0.9895 | 0.30 RC + 0.25 IC + 0.15 SR + 0.15 DC + 0.15 SC |

## Qualitative (1 = MET, 0 = NOT MET)

| dim | # | V1 | V1 evidence | V2 | V2 evidence |
|---|---|---|---|---|---|
| Comp | 1 | 1 | Summary, 15 checks, findings-v2 block | 1 | Summary, Checks run, 13 findings |
| Comp | 2 | 1 | F6 bad-escape pattern; F7 nothing to remove | 1 | F5 stray comma; F9 sysop grep fails |
| Comp | 3 | 1 | F1, F2 missing Task 7 and 6-10 deps | 1 | F8 incomplete dependency lines |
| Comp | 4 | 0 | F4, F5 give no fixing condition | 0 | F4, F6, F7 give no fixing condition |
| Comp | 5 | 0 | no unchecked list | 1 | footer: Read and Grep only, no commands run |
| Corr | 1 | 1 | F1, F3 lines match plan | 1 | F2, F3 match Task 14 and 18 criteria |
| Corr | 2 | 1 | fixes are feasible | 1 | merge-base form feasible |
| Corr | 3 | 1 | Tier 1/Wave terms consistent | 1 | INF/E/T ids used consistently |
| Corr | 4 | 1 | none found | 1 | none found |
| Corr | 5 | 1 | every finding has plan or spec citation | 1 | every finding cites plan lines |
| Struct | 1 | 1 | Summary, Checks, Findings | 1 | same order |
| Struct | 2 | 1 | H2 only, numbered list | 1 | H2 only, bullets |
| Struct | 3 | 1 | checks apart from findings | 1 | checks apart from findings |
| Struct | 4 | 1 | numbered checks, F1-F7 | 1 | F1-F13 ids |
| Struct | 5 | 1 | all eight fields present | 1 | all fields; refs empty on 8 |
| Clar | 1 | 0 | "Tier 1 F1-F5" collides with card F1-F7 | 1 | claims read plainly |
| Clar | 2 | 1 | line numbers throughout | 1 | quoted strings, line numbers |
| Clar | 3 | 1 | each H2 single-purpose | 1 | each H2 single-purpose |
| Clar | 4 | 0 | Tier 1, E8, T3, Wave 0 undefined | 0 | INF-001, E20, red-first undefined |
| Clar | 5 | 1 | F3 name Task 18 as exception | 1 | F9 name the deleted line |
| Risk | 1 | 1 | 7 findings graded | 1 | 13 findings graded |
| Risk | 2 | 0 | F1, F2, F4, F5, F7 lack mitigation | 0 | F4-F8 lack mitigation |
| Risk | 3 | 1 | F3 verify-sync unmeetable | 1 | F3 skipped edit goes undetected |
| Risk | 4 | 1 | check 14 origin/integration ref | 1 | F10 branch tip and ref |
| Risk | 5 | 0 | only F6 gives detection test | 0 | no per-risk detection |
| Edge | 1 | 1 | F7 empty .claude; 16-file count | 1 | F5 last-element comma |
| Edge | 2 | 1 | check 8: Tasks 14 and 15 independent | 1 | F12 red-first across Tasks 12, 13 |
| Edge | 3 | 1 | F6 pattern passes unmatched | 1 | F2, F3, F9 checks cannot fail |
| Edge | 4 | 1 | check 13 file count 16 | 1 | F11 nine of ten patterns |
| Edge | 5 | 1 | F2 Task 13 needs Tasks 6-10 | 1 | F8 same, plus F12 |

## Subtotals and combined

| dimension | V1 | V2 |
|---|---|---|
| Completeness | 3/5 | 4/5 |
| Correctness | 5/5 | 5/5 |
| Structure | 5/5 | 5/5 |
| Clarity | 3/5 | 4/5 |
| Risk coverage | 3/5 | 3/5 |
| Invariant and edge cases | 5/5 | 5/5 |
| qual | 24/30 = 0.800 | 26/30 = 0.867 |
| edge-case floor | passes (5/5) | passes (5/5) |
| quant | 0.9925 | 0.9895 |
| combined | 0.896 | 0.928 |
