# Tier 1 calibration (confidence-calibrator, blind, 2026-12-15T07:12:00Z)

Card: reflection-card.yaml. Rubric: refs/reflection-rubric.md (five dimensions, C is their mean). Calibrator agent pin: claude-gw-tier1b (sonnet class; opus, sonnet and haiku are all reviewer classes, so calibrator_diversity is degraded).

| Dimension | Score | Reason (calibrator) |
|---|---|---|
| Citation grounding | 0.75 | R2, R4 and R6 verify; R3's stated reason is wrong, R5 and R7 are loose, R1 cites headings |
| Coverage completeness | 0.80 | numbers exact (28 rows, 24 matched, 0.8571); the card's R1 covers only B1 to B4, so M5 to M9 and the Constraints wording get no finding |
| Deviation-classification clarity | 0.50 | empty register is honest for UC-1; the plan does deviate from the spec in places (the optional loader merge of CR-09 is dropped) and none is classed; R1, R4 and R7 are confirmations labelled medium |
| Risk surface coverage | 0.70 | blast radius reasoned with caller counts; most of the register restates risks the plan already handles |
| Recommendation actionability | 0.65 | recommendation 1 is concrete; recommendation 2 is a keep-this note and its success criterion is partly false |

C = 0.68. Self-reported 0.85, delta -0.17. Verdict by rubric: ESCALATE (C < 0.85; S_scope 18 > 10).

Citation spot-check, failed or loose:
- R3: Task 4 edits only scripts/staging_parity.py and tests/identity/test_staging_parity.py, not the runbook; Task 5 depends on Task 4 for the script and its test file, and on Task 3 for the runbook. The line cites (108, 276) are right.
- R1: the cited lines (174, 195, 212) are task headings; the evidence is at lines 187, 203-208 and 220; line 26 holds the defect and preservation split.
- R5: codegraph-grounding.md:46-50 does not support the Wave 4 and Wave 6b pins (line 40 does), and the file is the plan's own grounding note.
- R7: line 329 is the Task 18 heading; the text relied on is at line 335. An issue body is not "on a branch".
- R6: the Wave 8a text and quality-gates.md carry no path and line.
- coverage-matrix.yaml: the script matched INF-013 (CR-13) to Task 2 and gave INF-002 (CR-02) best task 2; the right tasks are 10 and 11 to 13. The literal-ID cross-check holds.

Verified clean: R2 (staging_parity.py:576-581, 611, 636; runbook line 136 prints a check-runs command; plan line 120 updates only the P2 sentence), R4 (plan line 23), R6 for ci-poll.md:34 and ci.py:79-87, the subject line (18 tasks, 6 phases, four blocking and three medium defects at source.md:278-297).

Notes kept for the reviewers and the report (calibrator found, card missed):
- Task 18 depends only on Task 17; Tasks 7 and 14 are not ancestors of Task 18 in the dependency graph, yet the ledger names them as FIXED evidence.
- Task 6 asks for a temporary weakening of `installed_hooks` as a mutation proof; the only guard is "the script itself is left unchanged".
- Tasks 14 and 15 need `git show origin/clayphi/...` branches that are not in this checkout.
- Task 13 edits six files, several shared with concurrent workers (Constraints line 22).
