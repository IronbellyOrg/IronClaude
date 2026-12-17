# Calibration Report (Tier 1 card, blind; returned by confidence-calibrator, persisted by the orchestrator)

**Card**: .dev/reflect/pre-remediation-source-20261203083007/t1-card.md (mtime 2026-12-03T08:31:39Z)
**Rubric**: ~/.claude/skills/sc-reflect-protocol/refs/reflection-rubric.md (5 dimensions; C is the arithmetic mean)
**Mode**: pre (UC-1) | **Timestamp**: 2026-12-03T08:33:00Z

## Per-dimension scores

| Dimension | Score | Justification |
|---|---|---|
| 1. Citation grounding | 0.85 | branch-landed.sh:150-198, settle.sh:360 and 387, test line 876 verified; INF-004 labelled verbatim but writes `or` where source.md:13 has `||`; R1 disclosed as unobserved |
| 2. Coverage completeness | 0.80 | mechanical 15/21 = 0.7143 with `parsed-sparse`; the six `none` rows each have a plausible plan home by reading (Task 7, Tasks 2/3/4, Constraint 1, Constraint 3); Tier 2 confirmation pending |
| 3. Deviation-classification clarity | 0.50 | no Aligned/Refinement/Drift/Regression labels; real plan-vs-spec differences unclassified (Task 1 helper test, test 5 via `commits=100`, Task 8 `make lint`) |
| 4. Risk surface coverage | 0.65 | R1-R5 concrete with failure direction; no regression reasoning for the new `==` tie rule (a same-second reopen before the marker now escalates falsely) and no blast-radius statement for the Task 7 mirror beyond R5 |
| 5. Recommendation actionability | 0.60 | cross-checks cite files, lines and counts; no explicit recommendation or success criterion for the reviewers |

## Stage-2 trace

arithmetic_mean = (0.85 + 0.80 + 0.50 + 0.65 + 0.60) / 5 = 0.68. Gated-minimum and verdict-cap rules belong to the six-dimension troubleshoot rubric and do not apply. structural_flags: skipped (no assertions_path).

## Confidence

- Self-reported: 0.70 (not used)
- **Calibrated (this report)**: 0.68

## Escalation recommendation

- **Verdict**: ESCALATE
- Reason: low_confidence (C < 0.85); also S_domains = 3 (rule 4) and S_dev_density 6/21 = 0.286 > 0.20 (rule 5)
- Restriction: none. Provenance: agent (confidence-calibrator)

## Notes

For the Tier 2 reviewers: confirm the six `none` rows are covered; settle the INF-004 quote fidelity; test whether `==` at settle.sh:387 can falsely escalate when the reopen precedes the marker within the same second; verify R4 (used pull request numbers) with a grep.
