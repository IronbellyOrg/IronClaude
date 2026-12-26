# Calibration of reviewer 2's card (blind, calibrator on the opus class)

Saved by the orchestrator from the calibrator's reply (timestamp supplied 2026-12-25T15:20:00Z).

```yaml
calibration:
  card: reviewer-2
  calibrated: 0.73
  dimensions:
    citation_grounding: 0.88
    coverage_completeness: 0.80
    deviation_classification_clarity: 0.65
    risk_surface_coverage: 0.60
    recommendation_actionability: 0.72
  per_finding:
    F1: 0.85
    F2: 0.40
    F3: 0.70
```

Notes of the calibrator:

- Citations that do not support their claim: none.
- F1 holds. Sub-issue line 23 asks for the layouts of "design sections 4 and 5.2"; design section 4 includes 4.6 (lines 123-125), and Task 6 copies only 4.1 to 4.5. Partly overstated: Task 4 copies the "The result reports" list, so the result's content is fixed, but not its file layout, opening or last line.
- F2 is factually right but weak as a blocker. The repeat is a recorded answer with the same value that points to section 9, and plan line 22 reads "once" as "only in section 6". A clearer repeat is requirements line 233 ("If they exceed one quarter"), which Task 4 also copies.
- F3 holds. It is a gap in the review record, not in the plan.
- Model lines disagree: `model` says claude-haiku-5-5, `model_observed` says gpt-6.1-sol, and the self-report says claude-fable-5-2. Not scored.
