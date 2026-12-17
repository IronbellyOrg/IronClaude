# Base Selection (depth quick; scoring in summary form, not the full 30-criterion CEV rubric)

Limitation stated up front: the three variants are reviewer cards, not generated documents, and depth quick runs one debate round. The quantitative layer is computed over what a card can show (task rows with citations, deviations with citations); the qualitative layer is scored from the blind calibration (opus-class calibrator, which collides with reviewer 3's class: calibrator_diversity degraded) plus the debate outcome. The invariant probe (Round 2.5) and the position-bias second pass were skipped at this depth.

## Quantitative Scoring (50% weight)
| Metric | Weight | V1 | V2 | V3 |
|---|---|---|---|---|
| Requirement coverage (28 tasks + R36 rows with a verdict) | 0.30 | 1.00 | 1.00 | 1.00 |
| Internal consistency (claims later contradicted by live files, from the debate) | 0.25 | 0.93 (T23 and T26 "met" were wrong) | 0.96 (D3 and D4 severities overstated) | 0.97 (one gap: missed U-001) |
| Specificity (path:line on rows) | 0.15 | 0.80 (11 rows ledger-only) | 0.95 | 0.90 |
| Dependency completeness | 0.15 | 0.85 | 0.90 | 0.90 |
| Section coverage | 0.15 | 1.00 | 0.90 | 1.00 |
| quant_score | | 0.93 | 0.95 | 0.96 |

## Qualitative Scoring (50% weight)
Calibrated confidence: V1 0.70, V2 0.80, V3 0.90. Debate points won (15 debated points, ties split): V1 3.5, V2 4.0, V3 7.5. qual_score = 0.5 x calibrated + 0.5 x (points won / 15): V1 = 0.5x0.70+0.5x0.23 = 0.47; V2 = 0.5x0.80+0.5x0.27 = 0.53; V3 = 0.5x0.90+0.5x0.50 = 0.70.

## Combined
variant_score = 0.5 x quant + 0.5 x qual: V1 0.70, V2 0.74, V3 0.83. Margin V3 over V2: 9 points, above the 5 percent tiebreak band, so no tiebreaker.

Edge-case floor: all three cards address boundary conditions (V2 fractional-second boundary and signal exit, V3 empty-name and path cases, V1 idle/excluded-account case); none is below 1/5.

## Selected Base: Variant 3 (reviewer 3, refactorer, opus-slot)
- Why: highest calibration, most debate points won, the only card that found the runbook contradiction and the host-config risk, with a complete safety scan.
- Preserve: the safety scan, the runbook finding, the reuse and advisory list.
- Incorporate from V2: U-001 (signal-killed child bypasses the store check), U-002 (fractional-second brake, Low to Medium), the test-adequacy lens (X-004 as a Note).
- Incorporate from V1: X-003 (warning suppressed for an excluded account, Note), X-005 (R11 row and ledger path stale, Note), X-006 (exit 1, Note), the open-risk wording on the closed gate.
- Evidence from the debate that changes V3: U-003 was confirmed by RUNNING `superclaude issue-watch check-config` on the host: exit 2, `labels.approval is the Approved issue field now (R35); remove the key`.
