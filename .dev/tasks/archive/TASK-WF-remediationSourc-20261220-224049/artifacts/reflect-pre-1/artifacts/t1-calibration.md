# Calibration Report (Tier 1 card)

**Card under calibration**: .dev/tasks/to-do/TASK-WF-remediationSourc-20261220-224049/artifacts/reflect-pre-1/reflection-card.md
**Rubric**: ~/.claude/skills/sc-reflect-protocol/refs/reflection-rubric.md (five dimensions, arithmetic mean)
**Source**: confidence-calibrator agent, persisted by the parent on receipt

## Per-dimension scores

| Dimension | Score | Justification |
|-----------|-------|---------------|
| Citation grounding | 0.93 | Every checked file:line matched the code; two weak spots in Notes |
| Coverage completeness | 0.80 | parsed 1.0, union 0.8182 (9 of 11), parsed-sparse; unmatched rows INF-008 and INF-009 named and traced to plan content (F2) |
| Deviation-classification clarity | 0.70 | one label per finding with rationale; the rubric's own taxonomy not used; "PASS with notes" beside a Medium |
| Risk surface coverage | 0.50 | no risk register; no blast-radius check of `_freeze_codes` consumers; pinned blocked + `E-RESUME-NEEDED` not discussed |
| Recommendation actionability | 0.80 | F1 names target lines and a fix; the fix is only partly sufficient (Notes) |

## Stage-2 trace

| Step | Value |
|------|-------|
| arithmetic_mean(all five) | 0.746 |
| gated_min | 0.75 |
| verdict_cap | none |
| **calibrated** | 0.75 |
| structural_flags | skipped (no assertions_path) |

## Confidence

- **Calibrated (this report)**: 0.75
- **Formula applied**: mean of the five rubric dimensions; no structural caps

## Escalation recommendation

- **Verdict**: `ESCALATE`
- **Reason**: `low_confidence` (C 0.75 below 0.85); independently `coverage_degraded: parsed-sparse` and `S_dev_density` 0.1818 above 0.05 forbid a Tier 1 stop
- **Execution restriction**: none

## Notes

- F1 is a real defect and correctly found: Task 3 depends on Task 2, so the pre-fix code is gone when Task 3 runs; Medium is defensible.
- F1's suggested remedy is incomplete: `probe_before.txt` covers 6 of the 9 None cases (four failed codes, blocked `E-PLAN-NOT-REVIEWED`, blocked `E-NO-SOURCE`); it does not cover blocked `E-SOURCE-MISSING`, blocked `E-LEGACY` or the `blocked_question` case.
- F3's support (`tests/sweep/test_classify.py:2045-2058`) shows only the `wtree` defaults; the claim about `removable` was not checked against `removable` itself.
- The card does not independently confirm that `_freeze_codes` has only the two callers named in the plan (classify.py:305 and :533); the parent's impact report (impact/return-contract.yaml of the troubleshoot run) does.
- C1-C8 skipped: no assertions_path was supplied.
