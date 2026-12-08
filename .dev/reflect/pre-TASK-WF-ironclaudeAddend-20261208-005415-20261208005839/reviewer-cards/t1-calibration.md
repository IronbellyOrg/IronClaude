# Blind calibration of the Tier 1 card (agent confidence-calibrator, saved verbatim by the main session)

Calibrator class: sonnet default of the session (same class as the executor; recorded as `calibrator-executor-class-collision`). Input given: the card file only plus the rubric path.

| Dimension | Score | Justification |
|---|---|---|
| Citation grounding | 0.85 | The spot-checks held. "one of these two channels" appears at lines 60 and 65 (H2). Line 61 is the WC-3 Scope bullet (H1). Line 328 is the S14 sentence (H1). The allow-list at test lines 326-337 exists and takes (file, prefix, class) tuples (H3). Weaknesses: the "20-character prefix" is not uniform, since lines 329 and 334 use much longer prefixes. H4 to H6 and the plan claims rest on plan and source files not opened. |
| Coverage completeness | 0.80 | coverage_pct_union is 0.85, under the 0.90 floor. parsed_count is 0, so the card flags coverage_degraded: parsed-sparse. It names 3 unmapped items (INF-010, INF-019, INF-020) and says all three are semantically covered, asserted not shown. |
| Deviation-classification clarity | 0.50 | The card uses none of the Aligned, Refinement, Drift, Regression categories. H1 is "possible contradiction" at 0.55, a hedge. H5 is effectively a Refinement but not labelled. H2, H3, H4 and H6 are rated "fine" with no category. |
| Risk surface coverage | 0.70 | The primary risks are covered: the H1 self-contradiction in the contract, the H3 hidden test allow-list, the H4 window where tests are red. Blast radius is thin: the card does not say whether the src to .claude sync, the plugin mirror or the HOW-WE-WORK byte-copy requirement is reached by Tasks 1 to 6 and 9. |
| Recommendation actionability | 0.40 | No recommendations section. H1, the one real concern, has no named fix (edit the S14 line, add a carve-out to the Scope bullet, or re-check in Task 9). |

Calibrated confidence: 0.65 (mean of 0.85, 0.80, 0.50, 0.70, 0.40). The card's own 0.70 is slightly optimistic.
Escalation recommendation: ESCALATE to Tier 2 (below the 0.85 floor; coverage_degraded parsed-sparse; open H1 needs an independent ruling).
Note from the calibrator: the card is framed as hypotheses, not deviations with categories, so the classification dimension fits it poorly.
