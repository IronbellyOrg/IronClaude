# Tier 1 calibration (confidence-calibrator, blind, 2026-12-15T06:12:00Z)

Card: reflection-card.yaml. Rubric: refs/reflection-rubric.md (five dimensions, C is their mean). Calibrator agent pin: claude-gw-tier1b.

| Dimension | Score | Reason (calibrator) |
|---|---|---|
| Citation grounding | 0.85 | nearly all citations match; one wrong, two loose |
| Coverage completeness | 0.80 | union coverage 0.7857 is below the 0.90 floor; the six unmapped rows are matcher misses |
| Deviation-classification clarity | 0.82 | empty register is honest for UC-1; severity attached to some findings that are not defects |
| Risk surface coverage | 0.80 | blast radius reasoned with caller counts; two risks missed |
| Recommendation actionability | 0.78 | targets and criteria present; recommendation 1 wrong as worded, recommendation 3 conflicts with the plan |

C = 0.81. Self-reported 0.86, delta -0.05. Verdict by rubric: ESCALATE (C < 0.85; S_dev_density 0.2143 > 0.20).

Citation spot-check: failed or off: R1 plan line 274 (a Task 15 bullet, the Task 16 heading is line 276); R5 range 45-52 of codegraph-grounding.md does not cover the pins in test_static_grep.py and does not say the 50 callers were shown as 40 of 50; R6 Makefile:110,176 shows the targets only (the calibrator confirmed the mirror is absent itself). Verified: plan task headings at 30, 51, 71, 201, 213, 228, 306; auggie-review.md lines 8 and 54; source.md:193-209 is 17 rows and :222-232 is 11 items; the 23 callers of gh_read.

Notes kept for the reviewers and the report:
- Recommendation 1 of the card ("Tasks 14 and 15 are the only writes to GitHub") is wrong: every pull request opened through /sc:pr-submit also writes to GitHub. The card's finding R2 is real, the fix must say "the only writes besides the pull requests".
- Recommendation 3 (remove the dead conditional in Task 9) conflicts with Task 18, which lists "whether --no-remediation-offer was available" as a choice to record.
- Plan nit: Task 13 says "five edited files" in its acceptance bullet and names six non-test files (SKILL.md, state-machine.md, loop-guard.md, pr-submit.md, commands.md, flags.md).
- The density escalation is probably a false alarm: every finding id and every recommended change has a task (literal id cross-check, findings_without_id_token_task is empty).
