# Base Selection Report

Candidates (original input order, saved before evaluation in `candidate-inputs.json`): `variant-1-original` (reviewer-1 card, sonnet class, analyzer) and `variant-2-original` (reviewer-2 card, haiku class, qa).

## Quantitative Scoring (50% weight)

Computed from the card text by grep counts (command and raw counts recorded below); no model judgement except the topic matching for requirement coverage, which is listed requirement by requirement.

| Metric | Weight | variant-1-original | variant-2-original |
|--------|--------|-------------------|-------------------|
| requirement_coverage | 0.30 | 0.80 (REQ-1443003 and REQ-1443004 by ID; REQ-1443001 and REQ-1443002 by topic, "A settled row whose contract d3 reason is worktree not readable stays unread. gone_only needs the exact removed text"; REQ-1443005 ask/relay: no match) | 0.80 (REQ-1443003 by ID; REQ-1443001 by topic, INF-005/INF-009 "not merely seeding", "watcher completeness rules"; REQ-1443004 by topic, INF-003 "read failures, missing evidence"; REQ-1443005 by topic, INF-003/INF-009 "ask behavior", "ask handling"; REQ-1443002 removed worktree: no match) |
| internal_consistency | 0.25 | 1.00 (0 internal contradictions; verdict count matches findings and block) | 1.00 (0 internal contradictions; header count matches findings and block) |
| specificity_ratio | 0.15 | 0.875 (42 concrete of 48 substantive lines; 0 vague-indicator lines) | 0.6833 (41 concrete of 60 substantive lines; 0 vague-indicator lines) |
| dependency_completeness | 0.15 | 1.00 (F1-F4 references all resolve) | 1.00 (F1-F5, INF-001 to INF-010 and "See F2/F3/F4" all resolve) |
| section_coverage | 0.15 | 0.5714 (4 H2 of max 7) | 1.00 (7 H2) |
| **quant_score** | | **0.8569642857142857** | **0.8925** |

Specificity note: the formula `concrete / (concrete + vague)` gives 1.0 for both cards because neither has a vague-indicator line, so the A.1 table definition `concrete / total substantive statements` was used to keep the metric discriminating. Counts came from `grep -Ev '^(#|```|\s*$|\|---)'` (substantive lines) and a further `grep -Ec '[0-9]|`'` (concrete lines) over each variant file.

## Position-Bias Mitigation

Pass 1 evaluated variant-1-original then variant-2-original; pass 2 evaluated them in reverse order. Both passes were run by the orchestrator (judge) and are recorded in full in `scoring-record.json`. Disagreements were re-evaluated with both passes' evidence side by side; the re-evaluation verdict is final.

| Criterion | Variant | Pass 1 | Pass 2 | Agreement | Final |
|-----------|---------|--------|--------|-----------|-------|
| RISK-5 | variant-1-original | MET | NOT MET | DISAGREE | MET (the NEXT re-review plus F2's named detection check count as a validation mechanism for a review card) |
| COMP-1 | variant-2-original | MET | NOT MET | DISAGREE | NOT MET (REQ-1443002 is never judged) |
| CORR-3 | variant-2-original | MET | NOT MET | DISAGREE | MET (MAJOR with blocking false is the findings-v2 encoding of Medium) |
| INV-4 | variant-2-original | MET | NOT MET | DISAGREE | MET (the exact triple count versus the old multiple-of-three rule is a count-divergence check) |

Disagreements re-evaluated: 4
Final verdicts changed from pass 1: 1 (COMP-1, variant-2-original)

## Scoring record validation

Render command: `uv run --no-project --no-sync python -I ~/.claude/skills/sc-adversarial-protocol/scripts/validate_scoring.py <artifacts>/scoring-record.json --candidates <artifacts>/candidate-inputs.json --render-report`, exit 0. The block below is its stdout, unedited. Final gate: the same script with `--report <artifacts>/base-selection.md`; its stdout is saved as `validated-scoring.json` (result recorded in `return-contract.yaml`).

