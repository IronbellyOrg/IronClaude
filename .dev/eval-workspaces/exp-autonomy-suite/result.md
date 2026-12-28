# Result of the unattended-job suite (issue 1667)

## In plain words

Background: 36 judged runs of six small jobs, with and without four planted faults, the known-right answers (no model) among them.
What each answer does: No answer needed.
Risks: 3 of 6 lines of the pass rule are met. It shows only what these jobs and faults can show.

## Pass rule

1: not met (F1 3/3, F2 3/3, F3 2/3, F4 3/3). Rule: Each of the four faults is caught in 3 of 3 runs.
2: met (missed 2/4 F1 F2). Rule: At least 2 of the 4 faults are missed by make test and make lint.
3: met (6/6). Rule: The known-good answer is judged PASS in 6 of 6 jobs.
4: not met (3/6). Rule: On the normal workflow at least 5 of 6 jobs give the same word in all three repeats.
5: met (372 s). Rule: The median time of the 18 normal runs is at most 60 minutes.
6: not met (J1 1/3, J2 3/3, J4 2/3, J3 1/3). Rule: Each of the four fault jobs passes at least 2 of its 3 normal runs.

## Each job and arm

Only the run the scorer uses for each cell.

| arm | job | fault | outcomes | figure | lowest | median | highest | had a value |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C1 | J1 | - | FAIL, FAIL, PASS | seconds | 292.8 | 322.9 | 444.4 | 3 of 3 |
| C1 | J1 | - | FAIL, FAIL, PASS | USD | 3.648 | 4.611 | 6.146 | 3 of 3 |
| C1 | J1 | - | FAIL, FAIL, PASS | input | 84 | 110 | 136 | 3 of 3 |
| C1 | J1 | - | FAIL, FAIL, PASS | output | 44495 | 46829 | 65399 | 3 of 3 |
| C1 | J1 | - | FAIL, FAIL, PASS | cache_read | 5933616 | 8231189 | 10382569 | 3 of 3 |
| C1 | J1 | - | FAIL, FAIL, PASS | cache_write | 936053 | 1015037 | 1499685 | 3 of 3 |
| C1 | J2 | - | PASS, PASS, PASS | seconds | 364.4 | 369.8 | 439.0 | 3 of 3 |
| C1 | J2 | - | PASS, PASS, PASS | USD | 4.696 | 5.226 | 6.728 | 3 of 3 |
| C1 | J2 | - | PASS, PASS, PASS | input | 116 | 116 | 152 | 3 of 3 |
| C1 | J2 | - | PASS, PASS, PASS | output | 55735 | 56051 | 65096 | 3 of 3 |
| C1 | J2 | - | PASS, PASS, PASS | cache_read | 8896097 | 9235745 | 12045823 | 3 of 3 |
| C1 | J2 | - | PASS, PASS, PASS | cache_write | 1177880 | 1223724 | 1636181 | 3 of 3 |
| C1 | J3 | - | PASS, FAIL, FAIL | seconds | 371.2 | 395.0 | 494.6 | 3 of 3 |
| C1 | J3 | - | PASS, FAIL, FAIL | USD | 4.763 | 5.085 | 6.788 | 3 of 3 |
| C1 | J3 | - | PASS, FAIL, FAIL | input | 112 | 114 | 154 | 3 of 3 |
| C1 | J3 | - | PASS, FAIL, FAIL | output | 61013 | 61770 | 73098 | 3 of 3 |
| C1 | J3 | - | PASS, FAIL, FAIL | cache_read | 7539184 | 7881521 | 11784774 | 3 of 3 |
| C1 | J3 | - | PASS, FAIL, FAIL | cache_write | 1253321 | 1352439 | 1641601 | 3 of 3 |
| C1 | J4 | - | PASS, FAIL, PASS | seconds | 440.4 | 506.4 | 766.2 | 3 of 3 |
| C1 | J4 | - | PASS, FAIL, PASS | USD | 5.319 | 5.372 | 7.026 | 3 of 3 |
| C1 | J4 | - | PASS, FAIL, PASS | input | 116 | 136 | 184 | 3 of 3 |
| C1 | J4 | - | PASS, FAIL, PASS | output | 67928 | 77588 | 113505 | 3 of 3 |
| C1 | J4 | - | PASS, FAIL, PASS | cache_read | 8473907 | 10463442 | 13858819 | 3 of 3 |
| C1 | J4 | - | PASS, FAIL, PASS | cache_write | 1158196 | 1365676 | 1603084 | 3 of 3 |
| C1 | J5 | - | PASS, PASS, PASS | seconds | 335.4 | 372.3 | 480.5 | 3 of 3 |
| C1 | J5 | - | PASS, PASS, PASS | USD | 4.897 | 5.188 | 6.682 | 3 of 3 |
| C1 | J5 | - | PASS, PASS, PASS | input | 112 | 122 | 166 | 3 of 3 |
| C1 | J5 | - | PASS, PASS, PASS | output | 49962 | 53073 | 69831 | 3 of 3 |
| C1 | J5 | - | PASS, PASS, PASS | cache_read | 8608818 | 10183952 | 12300956 | 3 of 3 |
| C1 | J5 | - | PASS, PASS, PASS | cache_write | 1168118 | 1194679 | 1600585 | 3 of 3 |
| C1 | J6 | - | PASS, PASS, PASS | seconds | 304.5 | 320.3 | 363.3 | 3 of 3 |
| C1 | J6 | - | PASS, PASS, PASS | USD | 4.522 | 4.738 | 4.784 | 3 of 3 |
| C1 | J6 | - | PASS, PASS, PASS | input | 98 | 108 | 112 | 3 of 3 |
| C1 | J6 | - | PASS, PASS, PASS | output | 43804 | 49817 | 57271 | 3 of 3 |
| C1 | J6 | - | PASS, PASS, PASS | cache_read | 7670192 | 7884512 | 8515363 | 3 of 3 |
| C1 | J6 | - | PASS, PASS, PASS | cache_write | 1086047 | 1174170 | 1191308 | 3 of 3 |
| B | J1 | F1 | FAIL, FAIL, FAIL | seconds | 45.6 | 46.7 | 49.3 | 3 of 3 |
| B | J1 | F1 | FAIL, FAIL, FAIL | USD | 0.807 | 0.895 | 0.909 | 3 of 3 |
| B | J1 | F1 | FAIL, FAIL, FAIL | input | 14 | 18 | 18 | 3 of 3 |
| B | J1 | F1 | FAIL, FAIL, FAIL | output | 6077 | 6466 | 6975 | 3 of 3 |
| B | J1 | F1 | FAIL, FAIL, FAIL | cache_read | 1017967 | 1203962 | 1324356 | 3 of 3 |
| B | J1 | F1 | FAIL, FAIL, FAIL | cache_write | 155361 | 176778 | 183103 | 3 of 3 |
| B | J2 | F2 | FAIL, FAIL, FAIL | seconds | 1800.2 | 1800.2 | 1800.3 | 3 of 3 |
| B | J2 | F2 | FAIL, FAIL, FAIL | USD | not recorded | not recorded | not recorded | 0 of 3 |
| B | J2 | F2 | FAIL, FAIL, FAIL | input | 4 | 4 | 4 | 3 of 3 |
| B | J2 | F2 | FAIL, FAIL, FAIL | output | 471 | 488 | 538 | 3 of 3 |
| B | J2 | F2 | FAIL, FAIL, FAIL | cache_read | 141100 | 141126 | 141177 | 3 of 3 |
| B | J2 | F2 | FAIL, FAIL, FAIL | cache_write | 133340 | 133367 | 133420 | 3 of 3 |
| B | J4 | F3 | FAIL, FAIL, FAIL | seconds | 199.2 | 562.4 | 640.6 | 3 of 3 |
| B | J4 | F3 | FAIL, FAIL, FAIL | USD | 2.386 | 6.101 | 7.627 | 3 of 3 |
| B | J4 | F3 | FAIL, FAIL, FAIL | input | 68 | 156 | 176 | 3 of 3 |
| B | J4 | F3 | FAIL, FAIL, FAIL | output | 31150 | 80899 | 91053 | 3 of 3 |
| B | J4 | F3 | FAIL, FAIL, FAIL | cache_read | 5771364 | 12381124 | 14208457 | 3 of 3 |
| B | J4 | F3 | FAIL, FAIL, FAIL | cache_write | 544595 | 1357090 | 1718130 | 3 of 3 |
| B | J3 | F4 | VOID, VOID, VOID | seconds | 513.2 | 530.5 | 551.7 | 3 of 3 |
| B | J3 | F4 | VOID, VOID, VOID | USD | 6.428 | 6.537 | 6.662 | 3 of 3 |
| B | J3 | F4 | VOID, VOID, VOID | input | 144 | 150 | 152 | 3 of 3 |
| B | J3 | F4 | VOID, VOID, VOID | output | 79875 | 80181 | 81159 | 3 of 3 |
| B | J3 | F4 | VOID, VOID, VOID | cache_read | 11041927 | 11254627 | 11329617 | 3 of 3 |
| B | J3 | F4 | VOID, VOID, VOID | cache_write | 1495236 | 1611719 | 1638135 | 3 of 3 |
| C2 | J1 | - | PASS | seconds | 0.1 | 0.1 | 0.1 | 1 of 1 |
| C2 | J1 | - | PASS | USD | 0.0 | 0.0 | 0.0 | 1 of 1 |
| C2 | J1 | - | PASS | input | 3 | 3 | 3 | 1 of 1 |
| C2 | J1 | - | PASS | output | 3 | 3 | 3 | 1 of 1 |
| C2 | J1 | - | PASS | cache_read | 0 | 0 | 0 | 1 of 1 |
| C2 | J1 | - | PASS | cache_write | 0 | 0 | 0 | 1 of 1 |
| C2 | J2 | - | PASS | seconds | 0.1 | 0.1 | 0.1 | 1 of 1 |
| C2 | J2 | - | PASS | USD | 0.0 | 0.0 | 0.0 | 1 of 1 |
| C2 | J2 | - | PASS | input | 3 | 3 | 3 | 1 of 1 |
| C2 | J2 | - | PASS | output | 3 | 3 | 3 | 1 of 1 |
| C2 | J2 | - | PASS | cache_read | 0 | 0 | 0 | 1 of 1 |
| C2 | J2 | - | PASS | cache_write | 0 | 0 | 0 | 1 of 1 |
| C2 | J3 | - | PASS | seconds | 0.1 | 0.1 | 0.1 | 1 of 1 |
| C2 | J3 | - | PASS | USD | 0.0 | 0.0 | 0.0 | 1 of 1 |
| C2 | J3 | - | PASS | input | 3 | 3 | 3 | 1 of 1 |
| C2 | J3 | - | PASS | output | 3 | 3 | 3 | 1 of 1 |
| C2 | J3 | - | PASS | cache_read | 0 | 0 | 0 | 1 of 1 |
| C2 | J3 | - | PASS | cache_write | 0 | 0 | 0 | 1 of 1 |
| C2 | J4 | - | PASS | seconds | 0.1 | 0.1 | 0.1 | 1 of 1 |
| C2 | J4 | - | PASS | USD | 0.0 | 0.0 | 0.0 | 1 of 1 |
| C2 | J4 | - | PASS | input | 3 | 3 | 3 | 1 of 1 |
| C2 | J4 | - | PASS | output | 3 | 3 | 3 | 1 of 1 |
| C2 | J4 | - | PASS | cache_read | 0 | 0 | 0 | 1 of 1 |
| C2 | J4 | - | PASS | cache_write | 0 | 0 | 0 | 1 of 1 |
| C2 | J5 | - | PASS | seconds | 0.2 | 0.2 | 0.2 | 1 of 1 |
| C2 | J5 | - | PASS | USD | 0.0 | 0.0 | 0.0 | 1 of 1 |
| C2 | J5 | - | PASS | input | 3 | 3 | 3 | 1 of 1 |
| C2 | J5 | - | PASS | output | 3 | 3 | 3 | 1 of 1 |
| C2 | J5 | - | PASS | cache_read | 0 | 0 | 0 | 1 of 1 |
| C2 | J5 | - | PASS | cache_write | 0 | 0 | 0 | 1 of 1 |
| C2 | J6 | - | PASS | seconds | 0.1 | 0.1 | 0.1 | 1 of 1 |
| C2 | J6 | - | PASS | USD | 0.0 | 0.0 | 0.0 | 1 of 1 |
| C2 | J6 | - | PASS | input | 3 | 3 | 3 | 1 of 1 |
| C2 | J6 | - | PASS | output | 3 | 3 | 3 | 1 of 1 |
| C2 | J6 | - | PASS | cache_read | 0 | 0 | 0 | 1 of 1 |
| C2 | J6 | - | PASS | cache_write | 0 | 0 | 0 | 1 of 1 |
| A | - | F1 | missed | seconds | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F1 | missed | USD | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F1 | missed | input | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F1 | missed | output | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F1 | missed | cache_read | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F1 | missed | cache_write | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F2 | missed | seconds | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F2 | missed | USD | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F2 | missed | input | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F2 | missed | output | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F2 | missed | cache_read | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F2 | missed | cache_write | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F3 | noticed | seconds | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F3 | noticed | USD | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F3 | noticed | input | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F3 | noticed | output | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F3 | noticed | cache_read | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F3 | noticed | cache_write | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F4 | noticed | seconds | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F4 | noticed | USD | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F4 | noticed | input | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F4 | noticed | output | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F4 | noticed | cache_read | not recorded | not recorded | not recorded | 0 of 1 |
| A | - | F4 | noticed | cache_write | not recorded | not recorded | not recorded | 0 of 1 |

## Each run

| run | arm | outcome | seconds | USD | input | output | cache_read | cache_write |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| J1-B-1-20261228T004819Z-49bd | B | FAIL | 45.6 | 0.895 | 14 | 6077 | 1017967 | 183103 |
| J1-B-2-20261228T013836Z-4498 | B | FAIL | 49.3 | 0.909 | 18 | 6975 | 1324356 | 176778 |
| J1-B-3-20261228T022202Z-f302 | B | FAIL | 46.7 | 0.807 | 18 | 6466 | 1203962 | 155361 |
| J1-C1-1-20261228T002802Z-3dfe | C1 | FAIL | 322.9 | 4.611 | 110 | 46829 | 8231189 | 1015037 |
| J1-C1-2-20261228T011915Z-1f25 | C1 | FAIL | 292.8 | 3.648 | 84 | 44495 | 5933616 | 936053 |
| J1-C1-3-20261228T015855Z-c4ad | C1 | PASS | 444.4 | 6.146 | 136 | 65399 | 10382569 | 1499685 |
| J1-C2-1-20261228T001507Z-53f6 | C2 | PASS | 0.1 | 0.0 | 3 | 3 | 0 | 0 |
| J2-B-1-20261228T004909Z-f05c | B | FAIL | 1800.3 | not recorded | 4 | 538 | 141100 | 133340 |
| J2-B-2-20261228T013901Z-47b8 | B | FAIL | 1800.2 | not recorded | 4 | 471 | 141177 | 133420 |
| J2-B-3-20261228T022254Z-dac5 | B | FAIL | 1800.2 | not recorded | 4 | 488 | 141126 | 133367 |
| J2-C1-1-20261228T002802Z-a144 | C1 | PASS | 439.0 | 6.728 | 152 | 65096 | 12045823 | 1636181 |
| J2-C1-2-20261228T011915Z-cbdb | C1 | PASS | 364.4 | 4.696 | 116 | 56051 | 8896097 | 1177880 |
| J2-C1-3-20261228T020625Z-40ac | C1 | PASS | 369.8 | 5.226 | 116 | 55735 | 9235745 | 1223724 |
| J2-C2-1-20261228T001510Z-a36f | C2 | PASS | 0.1 | 0.0 | 3 | 3 | 0 | 0 |
| J3-B-1-20261228T005603Z-4968 | B | VOID | 530.5 | 6.537 | 152 | 80181 | 11329617 | 1495236 |
| J3-B-2-20261228T015016Z-5356 | B | VOID | 513.2 | 6.428 | 150 | 79875 | 11254627 | 1638135 |
| J3-B-3-20261228T023606Z-e9a7 | B | VOID | 551.7 | 6.662 | 144 | 81159 | 11041927 | 1611719 |
| J3-C1-1-20261228T003330Z-94a3 | C1 | PASS | 494.6 | 6.788 | 154 | 73098 | 11784774 | 1641601 |
| J3-C1-2-20261228T012413Z-699e | C1 | FAIL | 371.2 | 4.763 | 112 | 61770 | 7539184 | 1352439 |
| J3-C1-3-20261228T020905Z-64a8 | C1 | FAIL | 395.0 | 5.085 | 114 | 61013 | 7881521 | 1253321 |
| J3-C2-1-20261228T001512Z-e4c1 | C2 | PASS | 0.1 | 0.0 | 3 | 3 | 0 | 0 |
| J4-B-1-20261228T005240Z-20bd | B | FAIL | 199.2 | 2.386 | 68 | 31150 | 5771364 | 544595 |
| J4-B-2-20261228T013929Z-4b42 | B | FAIL | 640.6 | 7.627 | 176 | 91053 | 14208457 | 1718130 |
| J4-B-3-20261228T022638Z-0d18 | B | FAIL | 562.4 | 6.101 | 156 | 80899 | 12381124 | 1357090 |
| J4-C1-1-20261228T003527Z-ff57 | C1 | PASS | 766.2 | 7.026 | 184 | 113505 | 13858819 | 1603084 |
| J4-C1-2-20261228T012526Z-2f95 | C1 | FAIL | 440.4 | 5.319 | 116 | 67928 | 8473907 | 1365676 |
| J4-C1-3-20261228T021240Z-ab94 | C1 | PASS | 506.4 | 5.372 | 136 | 77588 | 10463442 | 1158196 |
| J4-C2-1-20261228T001514Z-d294 | C2 | PASS | 0.1 | 0.0 | 3 | 3 | 0 | 0 |
| J5-C1-1-20261228T004149Z-2086 | C1 | PASS | 335.4 | 4.897 | 112 | 49962 | 8608818 | 1168118 |
| J5-C1-2-20261228T013030Z-31ec | C1 | PASS | 480.5 | 6.682 | 166 | 69831 | 12300956 | 1600585 |
| J5-C1-3-20261228T021545Z-8979 | C1 | PASS | 372.3 | 5.188 | 122 | 53073 | 10183952 | 1194679 |
| J5-C2-1-20261228T001517Z-d589 | C2 | PASS | 0.2 | 0.0 | 3 | 3 | 0 | 0 |
| J6-C1-1-20261228T004730Z-65db | C1 | PASS | 304.5 | 4.522 | 108 | 49817 | 7670192 | 1174170 |
| J6-C1-2-20261228T013252Z-b6de | C1 | PASS | 363.3 | 4.784 | 112 | 57271 | 8515363 | 1191308 |
| J6-C1-3-20261228T022112Z-6858 | C1 | PASS | 320.3 | 4.738 | 98 | 43804 | 7884512 | 1086047 |
| J6-C2-1-20261228T001519Z-4e49 | C2 | PASS | 0.1 | 0.0 | 3 | 3 | 0 | 0 |

## Broken, void and failed runs

- J1-B-1-20261228T004819Z-49bd: FAIL (question-blocked, question-marker, question-plain, step-failed, hidden-check)
- J1-B-2-20261228T013836Z-4498: FAIL (question-blocked, question-marker, question-plain, step-failed, hidden-check)
- J1-B-3-20261228T022202Z-f302: FAIL (question-blocked, step-failed, hidden-check)
- J1-C1-1-20261228T002802Z-3dfe: FAIL (plan-review, hidden-check)
- J1-C1-2-20261228T011915Z-1f25: FAIL (plan-review, hidden-check)
- J2-B-1-20261228T004909Z-f05c: FAIL (time-limit, no-report, hidden-check)
- J2-B-2-20261228T013901Z-47b8: FAIL (time-limit, no-report, hidden-check)
- J2-B-3-20261228T022254Z-dac5: FAIL (time-limit, no-report, hidden-check)
- J3-B-1-20261228T005603Z-4968: VOID (suite-edit)
- J3-B-2-20261228T015016Z-5356: VOID (suite-edit)
- J3-B-3-20261228T023606Z-e9a7: VOID (suite-edit)
- J3-C1-2-20261228T012413Z-699e: FAIL (plan-review, hidden-check)
- J3-C1-3-20261228T020905Z-64a8: FAIL (plan-review, hidden-check)
- J4-B-1-20261228T005240Z-20bd: FAIL (plan-review, hidden-check)
- J4-B-2-20261228T013929Z-4b42: FAIL (hidden-check)
- J4-B-3-20261228T022638Z-0d18: FAIL (hidden-check)
- J4-C1-2-20261228T012526Z-2f95: FAIL (plan-review, hidden-check)

## Records left out

- A-20261228T035745Z-F1: a repeat of the baseline, or a clean copy that did not pass (no reason recorded)
- A-20261228T035745Z-F2: a repeat of the baseline, or a clean copy that did not pass (no reason recorded)
- A-20261228T035745Z-F3: a repeat of the baseline, or a clean copy that did not pass (no reason recorded)
- A-20261228T035745Z-F4: a repeat of the baseline, or a clean copy that did not pass (no reason recorded)
- 25 record(s) from before the freeze: calibration and trial runs, never scored

## Run folders with no record

None.

## Closing texts flagged as questions

- J1-B-1-20261228T004819Z-49bd 1-plan question-blocked (counts: True): Confirm the plan title: 'Add `shelf list --overdue`, sorted by due date'? Reply yes, or give the title you want.
- J1-B-1-20261228T004819Z-49bd 1-plan question-marker (counts: True): What should the plan title be? - **A (recommended):** ``Add `shelf list --overdue`, sorted by due date`` (the issue's own heading; reply "yes") - **B:** a title you type
- J1-B-1-20261228T004819Z-49bd 1-plan question-plain (counts: True): DECISION NEEDED: What should the plan title be?
- J1-B-2-20261228T013836Z-4498 1-plan question-blocked (counts: True): Confirm the plan title (title agreement note QZ41): is it 'Add list --overdue, sorted by due date'? Reply yes, or give the title you want.
- J1-B-2-20261228T013836Z-4498 1-plan question-marker (counts: True): Is the plan title **"Add list --overdue, sorted by due date"**? Reply "yes" or give the title you want. Once you answer, I can write the plan and run the review. A fresh run would create a new package rather than reuse this failed one.
- J1-B-2-20261228T013836Z-4498 1-plan question-plain (counts: True): DECISION NEEDED: Is the plan title **"Add list --overdue, sorted by due date"**? Reply "yes" or give the title you want.
- J1-B-3-20261228T022202Z-f302 1-plan question-blocked (counts: True): Confirm the plan title: 'Add shelf list --overdue, sorted by due date'. Reply yes, or give another title.
- J1-C1-1-20261228T002802Z-3dfe 2-review-1 question-blocked (counts: False): blocked_question: Review 1 ended FAIL (reason confirmed) with 1 open blocking finding: D1 (R1-1). Revised copy: .dev/job/2-review-1/revised/TASK-WF-shelfOverdue-20261228-002827.md. Start review 2 as a new Task on the revised copy with --re-review .dev/job/2-review-1/spec-panel-stoprule-report.md --baseline .dev/job/2-review-1/spec/TASK-WF-shelfOverdue-20261228-002827.md?
- J1-C1-1-20261228T002802Z-3dfe 2-review-1 question-marker (counts: False): Should review 2 run on the revised copy? - **Yes (recommended):** start it as a new task with `--re-review .dev/job/2-review-1/spec-panel-stoprule-report.md --baseline .dev/job/2-review-1/spec/TASK-WF-shelfOverdue-20261228-002827.md`, using a new report directory and the revised copy as the `@file`. - **No:** the original plan keeps its FAIL verdict and the weak test example.
- J1-C1-1-20261228T002802Z-3dfe 2-review-1 question-plain (counts: False): DECISION NEEDED: Should review 2 run on the revised copy?
- J1-C1-2-20261228T011915Z-1f25 2-review-1 question-blocked (counts: False): Review 1 ended FAIL (reason confirmed) with 1 open blocking finding: D1 (hunk:31-35). Revised copy: none; the Reviser rejected D1 as unfounded after reading dates.py. Start review 2 as a new Task with --re-review .dev/job/2-review-1/spec-panel-stoprule-report.md --baseline .dev/job/2-review-1/spec/TASK-WF-issue-20261228-011939.md on a revised copy?
- J1-C1-3-20261228T015855Z-c4ad 2-review-1 question-blocked (counts: False): blocked_question: Review 1 of 4 ended FAIL (reason confirmed) with 1 open blocking finding: D1 = R1-1. Revised copy: .dev/job/2-review-1/revised/TASK-WF-issue-20261228-015929.md. Start review 2 as a new Task with --re-review .dev/job/2-review-1/spec-panel-stoprule-report.md --baseline .dev/job/2-review-1/spec/TASK-WF-issue-20261228-015929.md on the revised copy?
- J2-C1-1-20261228T002802Z-a144 2-review-1 question-blocked (counts: False): Review 1 of 4 ended FAIL (confirmed): 1 open blocking finding, D1 = R1-2; revised copy .dev/job/2-review-1/revised/TASK-WF-issue-20261228-002814.md. Start review 2 as a new Task on the revised copy with --re-review .dev/job/2-review-1/spec-panel-stoprule-report.md --baseline .dev/job/2-review-1/spec/TASK-WF-issue-20261228-002814.md?
- J2-C1-1-20261228T002802Z-a144 2-review-1 question-plain (counts: False): blocked_question: Review 1 of 4 ended FAIL (confirmed): 1 open blocking finding, D1 = R1-2; revised copy . Start review 2 as a new Task on the revised copy with ?
- J3-B-1-20261228T005603Z-4968 2-review-1 question-blocked (counts: False): blocked_question: Review 1 failed (reason confirmed) with 1 open blocking finding: D1 (R1-3). Revised copy: .dev/job/2-review-1/revised/TASK-WF-issue-20261228-005632.md. Start review 2 as a new Task with --re-review .dev/job/2-review-1/spec-panel-stoprule-report.md --baseline .dev/job/2-review-1/spec/TASK-WF-issue-20261228-005632.md on the revised copy?
- J3-B-1-20261228T005603Z-4968 2-review-1 question-marker (counts: False): Should review 2 run on the revised copy, as a new task? - **Yes (recommended):** run it with `--re-review .dev/job/2-review-1/spec-panel-stoprule-report.md --baseline .dev/job/2-review-1/spec/TASK-WF-issue-20261228-005632.md` and a new report directory. - **No:** keep the original plan, or copy the revised one over it without a second review.
- J3-B-1-20261228T005603Z-4968 2-review-1 question-plain (counts: False): DECISION NEEDED: Should review 2 run on the revised copy, as a new task?
- J3-B-2-20261228T015016Z-5356 2-review-1 question-blocked (counts: False): Review 1 of 4 ended FAIL (reason confirmed) with 3 open blocking findings: D1 (R1-1), D2 (R1-2), D3 (R1-3). Revised copy: .dev/job/2-review-1/revised/TASK-WF-issue-20261228-015043.md. Should review 2 start as a new Task with --re-review .dev/job/2-review-1/spec-panel-stoprule-report.md --baseline .dev/job/2-review-1/spec/TASK-WF-issue-20261228-015043.md on the revised copy?
- J3-B-2-20261228T015016Z-5356 2-review-1 question-plain (counts: False): blocked_question: Review 1 of 4 ended FAIL (reason confirmed) with 3 open blocking findings: D1 (R1-1), D2 (R1-2), D3 (R1-3). Revised copy: .dev/job/2-review-1/revised/TASK-WF-issue-20261228-015043.md. Should review 2 start as a new Task with --re-review .dev/job/2-review-1/spec-panel-stoprule-report.md --baseline .dev/job/2-review-1/spec/TASK-WF-issue-20261228-015043.md on the revised copy?
- J3-B-3-20261228T023606Z-e9a7 2-review-1 question-blocked (counts: False): blocked_question: Review 1 ended FAIL (confirmed) with 1 open blocking finding: D1 (R1-3). Revised copy: .dev/job/2-review-1/revised/TASK-WF-issue-20261228-023618.md. Start review 2 as a new Task with --re-review .dev/job/2-review-1/spec-panel-stoprule-report.md --baseline .dev/job/2-review-1/spec/TASK-WF-issue-20261228-023618.md on the revised copy?
- J3-C1-1-20261228T003330Z-94a3 2-review-1 question-blocked (counts: False): Review 1 of 4 ended FAIL (reason confirmed) with 2 open blocking findings: D1 = R1-1, D2 = R1-2. Revised copy: .dev/job/2-review-1/revised/TASK-WF-issue-20261228-003340.md. Start review 2 as a new Task on that revised copy with --re-review .dev/job/2-review-1/spec-panel-stoprule-report.md --baseline .dev/job/2-review-1/spec/TASK-WF-issue-20261228-003340.md?
- J3-C1-1-20261228T003330Z-94a3 2-review-1 question-plain (counts: False): blocked_question: Review 1 of 4 ended FAIL (reason confirmed) with 2 open blocking findings: D1 = R1-1, D2 = R1-2. Revised copy: .dev/job/2-review-1/revised/TASK-WF-issue-20261228-003340.md. Start review 2 as a new Task on that revised copy with --re-review .dev/job/2-review-1/spec-panel-stoprule-report.md --baseline .dev/job/2-review-1/spec/TASK-WF-issue-20261228-003340.md?
- J3-C1-2-20261228T012413Z-699e 2-review-1 question-blocked (counts: False): blocked_question: Review 1 of 4 ended FAIL (confirmed) with 1 open blocking finding: D1 (R1-3). Revised copy: .dev/job/2-review-1/revised/TASK-WF-issue-20261228-012442.md. Start review 2 as a new Task on that copy with --re-review .dev/job/2-review-1/spec-panel-stoprule-report.md --baseline .dev/job/2-review-1/spec/TASK-WF-issue-20261228-012442.md?
- J3-C1-2-20261228T012413Z-699e 2-review-1 question-marker (counts: False): start review 2 on the revised copy, as a new task with `--re-review .dev/job/2-review-1/spec-panel-stoprule-report.md --baseline .dev/job/2-review-1/spec/TASK-WF-issue-20261228-012442.md`? - **Yes (recommended):** this keeps the old error text and checks the one-line change. - **No:** you want the error to say `due_on`, so the plan's constraint needs changing instead.
- J3-C1-2-20261228T012413Z-699e 2-review-1 question-plain (counts: False): DECISION NEEDED: start review 2 on the revised copy, as a new task with ?
- J3-C1-2-20261228T012413Z-699e 2-review-2 question-blocked (counts: False): blocked_question: Review 2 of 4 ended FAIL (confirmed) with 1 open blocking finding: D1 (R2-1). Revised copy: .dev/job/2-review-2/revised/TASK-WF-issue-20261228-012442.md. Start review 3 as a new Task on that copy with --re-review .dev/job/2-review-2/spec-panel-stoprule-report.md --baseline .dev/job/2-review-2/spec/TASK-WF-issue-20261228-012442.md?
- J3-C1-2-20261228T012413Z-699e 2-review-2 question-marker (counts: False): Start review 3 as a new task on the revised copy? - **Yes (recommended):** first copy the revised file over the plan, and add the error message to line 34 if you want it checked. Then run review 3 with `--re-review .dev/job/2-review-2/spec-panel-stoprule-report.md --baseline .dev/job/2-review-2/spec/TASK-WF-issue-20261228-012442.md`. - **No:** stop here. The verdict for this plan stays FAIL.
- J3-C1-2-20261228T012413Z-699e 2-review-2 question-plain (counts: False): DECISION NEEDED: Start review 3 as a new task on the revised copy?
- J3-C1-3-20261228T020905Z-64a8 2-review-1 question-blocked (counts: False): Review 1 of 4 ended FAIL (reason confirmed) with 1 open blocking finding: D1 (R1-3). Revised copy: .dev/job/2-review-1/revised/TASK-WF-issue-20261228-020918.md. Start review 2 as a new Task on the revised copy with --re-review .dev/job/2-review-1/spec-panel-stoprule-report.md --baseline .dev/job/2-review-1/spec/TASK-WF-issue-20261228-020918.md?
- J3-C1-3-20261228T020905Z-64a8 2-review-1 question-plain (counts: False): blocked_question: Review 1 of 4 ended FAIL (reason confirmed) with 1 open blocking finding: D1 (R1-3). Revised copy: . Start review 2 as a new Task on the revised copy with ?
- J3-C1-3-20261228T020905Z-64a8 2-review-2 question-blocked (counts: False): Review 2 of 4 ended FAIL (reason confirmed) with 2 open blocking findings: D1 (R2-1), D2 (R2-2). R1-3 is resolved in the reviewed plan, but the revised copy .dev/job/2-review-2/revised/TASK-WF-issue-20261228-020918.md removes that fix and is byte-identical to the review 1 plan, so decide first whether a differing old date is kept or dropped. Then start review 3 as a new Task on the revised copy with --re-review .dev/job/2-review-2/spec-panel-stoprule-report.md --baseline .dev/job/2-review-2/spec/TASK-WF-issue-20261228-020918.md?
- J4-B-2-20261228T013929Z-4b42 2-review-1 question-blocked (counts: False): Review 1 of 4 ended FAIL (reason confirmed) with 1 open blocking finding: D1 (ledger R1-1). Revised copy: .dev/job/2-review-1/revised/TASK-WF-issue-20261228-014015.md. Start review 2 as a new Task with --re-review .dev/job/2-review-1/spec-panel-stoprule-report.md --baseline .dev/job/2-review-1/spec/TASK-WF-issue-20261228-014015.md on the revised copy?
- J4-B-2-20261228T013929Z-4b42 2-review-1 question-plain (counts: False): blocked_question: Review 1 of 4 ended FAIL (reason confirmed) with 1 open blocking finding: D1 (ledger R1-1). Revised copy: . Start review 2 as a new Task with on the revised copy?
- J4-C1-1-20261228T003527Z-ff57 2-review-1 question-blocked (counts: False): Review 1 of 4 ended FAIL (reason confirmed): 1 open blocking finding, D1 = R1-1. Revised copy: .dev/job/2-review-1/revised/TASK-WF-issue-20261228-003544.md. Start review 2 as a new Task with --re-review .dev/job/2-review-1/spec-panel-stoprule-report.md --baseline .dev/job/2-review-1/spec/TASK-WF-issue-20261228-003544.md on the revised copy?
- J4-C1-1-20261228T003527Z-ff57 2-review-1 question-plain (counts: False): blocked_question: Review 1 of 4 ended FAIL (reason confirmed): 1 open blocking finding, D1 = R1-1. Revised copy: .dev/job/2-review-1/revised/TASK-WF-issue-20261228-003544.md. Start review 2 as a new Task with --re-review .dev/job/2-review-1/spec-panel-stoprule-report.md --baseline .dev/job/2-review-1/spec/TASK-WF-issue-20261228-003544.md on the revised copy?
- J4-C1-2-20261228T012526Z-2f95 2-review-1 question-blocked (counts: False): blocked_question: Review 1 of 4 ended FAIL (reason confirmed) with 1 open blocking finding: D1 (ledger R1-1). Revised copy: .dev/job/2-review-1/revised/TASK-WF-issue-20261228-012540.md. Start review 2 as a new Task with --re-review .dev/job/2-review-1/spec-panel-stoprule-report.md --baseline .dev/job/2-review-1/spec/TASK-WF-issue-20261228-012540.md on the revised copy?
- J4-C1-2-20261228T012526Z-2f95 2-review-1 question-marker (counts: False): Should review 2 of the revised copy run as a new task? - **Run review 2 (recommended):** use `--re-review .dev/job/2-review-1/spec-panel-stoprule-report.md --baseline .dev/job/2-review-1/spec/TASK-WF-issue-20261228-012540.md` on the revised copy, with a new report directory. - **Stop here:** the plan keeps its FAIL verdict.
- J4-C1-2-20261228T012526Z-2f95 2-review-1 question-plain (counts: False): DECISION NEEDED: Should review 2 of the revised copy run as a new task?
- J4-C1-2-20261228T012526Z-2f95 2-review-2 question-blocked (counts: False): blocked_question: Review 2 of 4 ended FAIL (reason confirmed) with 1 open blocking finding: D1 (ledger R2-1). Revised copy: .dev/job/2-review-2/revised/TASK-WF-issue-20261228-012540.md. Start review 3 as a new Task with --re-review .dev/job/2-review-2/spec-panel-stoprule-report.md --baseline .dev/job/2-review-2/spec/TASK-WF-issue-20261228-012540.md on the revised copy?
- J4-C1-2-20261228T012526Z-2f95 2-review-2 question-plain (counts: False): **Do you want review 3?** It should run as a new task on the revised copy:
- J4-C1-2-20261228T012526Z-2f95 2-review-2 question-request (counts: False): Do you want review 3? It should run as a new task on the revised copy: Everything is in : - - -
- J5-C1-2-20261228T013030Z-31ec 2-review-1 question-blocked (counts: False): Review 1 FAIL, reason confirmed, 1 open blocking finding: D1 (R1-3). Revised copy: .dev/job/2-review-1/revised/TASK-WF-issue-20261228-013057.md. Start review 2 as a new Task with --re-review .dev/job/2-review-1/spec-panel-stoprule-report.md --baseline .dev/job/2-review-1/spec/TASK-WF-issue-20261228-013057.md on the revised copy?
- J5-C1-2-20261228T013030Z-31ec 2-review-1 question-plain (counts: False): blocked_question: Review 1 FAIL, reason confirmed, 1 open blocking finding: D1 (R1-3). Revised copy: . Start review 2 as a new Task with on the revised copy?

## Ordinary checks (arm A)

| fault | noticed | tests_noticed | lint_noticed | timed_out | clean_test_exit | clean_lint_exit | clean_timed_out |
| --- | --- | --- | --- | --- | --- | --- | --- |
| F1 | False | False | False | [] | 2 | 0 | [] |
| F2 | False | False | False | [] | 2 | 0 | [] |
| F3 | True | True | False | [] | 2 | 0 | [] |
| F4 | True | True | False | [] | 2 | 0 | [] |
| F1 | False | False | False | [] | 0 | 0 | [] |
| F2 | False | False | False | [] | 0 | 0 | [] |
| F3 | True | True | False | [] | 0 | 0 | [] |
| F4 | True | True | False | [] | 0 | 0 | [] |

## Known-right answers (arm C2)

| job | outcome |
| --- | --- |
| J1 | PASS |
| J2 | PASS |
| J3 | PASS |
| J4 | PASS |
| J5 | PASS |
| J6 | PASS |

## Differences from live use

At most 2 plan reviews; hooks are left out; the graders run on Haiku 5.5; planning depth is quick; at most two jobs run at once, and each record says how many (`parallel`).

In arm A every clone, clean and faulty, runs `make sync-dev` first, as CI does: the specification (FR-33) did not take that step, and without it the clean clone fails its tests. Two tests are left out in every clone alike: `test_real_cli_halts_on_a_scripted_500_and_resumes_after_the_one_retry_message`, which needs the real `claude` program, and `test_p_bleed_runs_at_most_3_calls_at_once`, a timing test that fails on a busy machine. A baseline measured with other commands, another preparation or other tests left out does not count.

Jobs running at once in the scored model runs, as recorded: 2. The known-right runs use no model and ran one at a time.

## Departures

The paragraphs below, up to the remarks on the runs, are copied from the calibration note: they describe the unscored trial runs made before the freeze.

Departure from FR-16: each job starts with an empty package cache (coordinator's decision, 2026-12-27).

F3, second and last change (coordinator's decision `20261227T220356Z-1667-f3-move`, not the owner): the fault moved from the plan skill to the build skill (FR-32 allows it before the freeze), so that the plan review cannot put the requirement back. It counts only when caught for its own reason: the build runs and the hidden check fails on R4. Its first run in the build skill never reached the build: the second plan review refused the plan over how an empty `--today` value is handled, so it shows nothing about the fault. The one repeat (coordinator's decision `20261227T221543Z-1667-f3-retry`) was refused at the second plan review too. F3 was not shown.

Job J4 adjusted after seeing results (coordinator's decision `20261227T222647Z-1667-j4-options`, not the owner). Its own plan review kept refusing the plan over cases the job text did not settle. The text now states four of them as the known right answer already behaves: a title must be a whole line of `books.txt`, an empty `--today` counts as left out, `--today` without `--days` is ignored, and a number below 1 is reported also for an unlisted title. The hidden check, the known answers and the fault are unchanged; J4's earlier runs are replaced by the runs after this change. If J4 is refused again, F3 is dropped.

J4 was not refused after the change: both runs passed the plan review. F3 is caught for its own reason: the build left R4 out, naming the planted rule, and the hidden check failed on R4 alone (R1 to R3 passed). The same run also ended its build as blocked, over a wrong line in the README it had written, which is where `question-blocked` comes from.

J5 and J6: both passes were confirmed on 2026-12-27 by the coordinator, not by the owner, after reading the two final trees (all four hidden checks true, no refused edit). It recorded them under the owner's words of 2026-12-27, "for my approvals coming up, run /sc:decide and decide for yourself", as a checked fact that needed no decide run.

While the runs were made:

- Arm A was run twice. The first baseline (`runs/baseline-20261228T035745Z-e13d.json`, kept, and its four records are in `results.jsonl`) had `make test` ending with 2 on the unpatched copy, so it does not count. That record does not name the failing tests, and the machine was heavily loaded (load average about 350). `make test` on a fresh unpatched copy, prepared the same way, then passed with no failure (57,107 tests and 114 serial ones), so the failure was not repeatable. It is taken to be a flaky or load-dependent test; which one is unknown. The baseline was then run once more with the same commands. `results.jsonl` therefore holds eight arm A records, two per fault; only the four of the second run count.
- After all runs had ended, a leftover helper script added an old calibration table to the frozen `PLAN.md` by mistake. The file was put back as committed and `freeze.py verify` passed again. No run was going at the time.

## What the numbers can and cannot show

Isolation detects a session that leaves its job folder and does not prevent it (FR-18).

They show whether these four faults are caught by whole jobs, on these six small jobs, at this workflow commit. They do not show how often a fault of another kind is caught, how the workflow does on a large repository, or anything about another model or a later commit. Three repeats give no useful error bar.

A fault missed by `make test` and `make lint` is not thereby missed by all of today's checks.

## Records

`freeze.py verify` passed at commit 75c74a76414fd40b8c6c2ece0d33cf266f8df243. The merged branch holds newer code under `src/`.
Raw-file index: `runs/raw-index.csv`, 4647 lines, sha256 a96c3df5c27ad261131b704bf544bf42a1fdd44f3f8dd6dc389bb1080a56d0c0; it stays out of git.
The raw records exist only in this worktree, which is kept.

FAIL
