# Base Selection

## Quantitative Scoring (50% weight)

| Metric | Weight | Variant 1 | Variant 2 |
|---|---|---|---|
| Requirement coverage (fields of the flags template filled with a reason) | 0.30 | 1.00 | 1.00 |
| Internal consistency | 0.25 | 1.00 | 1.00 |
| Specificity ratio (reasons citing a concrete source) | 0.15 | 0.50 | 1.00 |
| Dependency completeness | 0.15 | 1.00 | 1.00 |
| Section coverage | 0.15 | 0.50 | 1.00 |
| quant_score | | 0.85 | 1.00 |

## Qualitative Scoring (50% weight)

Rubric applied to two four-row flag tables; most criteria (risk coverage, navigation, edge cases) do not apply to this artifact type and were scored NOT MET for both. Variant 1 MET: 10 of 30 (completeness 3, correctness 4, structure 3). Variant 2 MET: 13 of 30 (completeness 4, correctness 4, structure 3, clarity 2). Edge case floor: both 0 of 5; floor suspended with warning (no variant meets minimum coverage).

| | Variant 1 | Variant 2 |
|---|---|---|
| qual_score | 0.33 | 0.43 |

## Position-Bias Mitigation
Pass 1 (input order) and pass 2 (reverse order) by the orchestrator agreed on every criterion for these short artifacts; no re-evaluation needed.

## Combined Scoring

| | Variant 1 | Variant 2 |
|---|---|---|
| Combined | 0.59 | 0.72 |

Margin 13%, no tiebreaker.

## Selected Base: Variant 1 (user flags), override of the score

The score favours Variant 2, but `~/.claude/skills/sc-issue-protocol/refs/create.md` line 38 binds the outcome: "The issue is filed with the user's flags when the user gave them (the pushback comment explains any disagreement; the issue is not silently reclassified)." The merge therefore keeps Variant 1's four values and incorporates Variant 2's evidence and the reasons both advocates conceded, so the pushback comment can state the disagreement.

- Strengths to preserve (Variant 1): mode bug, area core, issue type Bug, complexity Complex.
- Strengths to incorporate (Variant 2): the analysis note (S-001); the area reason restated as outcome-neutral (conceded by advocate 1); the complexity reason noting the sizing check agrees (A-001).
