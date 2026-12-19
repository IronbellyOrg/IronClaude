# Tier 1 card calibration (Wave 1D, blind)

- calibrator class: opus alias (claude-gw-tier1a); input: `t1-card.md` only
- calibrator_diversity: not yet applicable (reviewer classes were not fixed when the Tier 1 card was calibrated)

| Dimension | Score | Note |
|---|---|---|
| Citation grounding | 0.85 | 16 cited locations resolve; `Makefile:109-115` is wrong for the hook writes (real lines 137-147) |
| Coverage completeness | 0.75 | some task citations were not opened (`test_issue_protocol.py` 295-309, 317-328; `WORKER-CONTRACT.md` 341-350; `test_brief.py` 252-276) |
| Deviation-classification clarity | 0.85 | findings sit in one category each; no severity ranking among F1 to F3 |
| Risk surface coverage | 0.70 | misses: template line numbers shift after Task 2; Task 5 could run earlier and cure F2; the loader range differs between Task 1 and the spec (317-328 vs 317-334); `./artifacts` paths are relative |
| Recommendation actionability | 0.70 | no exact replacement wording; Task 10 fallback unspecified |

C = 0.77 (arithmetic mean). Verdict: ESCALATE, matching the tier decision in `tier_decision.yaml`.

Verified by the calibrator: F1 (T3 and T7 already pass before any change), F2 (T17 still fails after Task 3 in task order), F3 (Task 1 demands zero baseline failures; Task 10 allows failures in the baseline).
