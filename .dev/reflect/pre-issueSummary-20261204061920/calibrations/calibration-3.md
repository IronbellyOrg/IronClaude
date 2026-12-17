calibration:
  card: reviewer-cards/reviewer-3-card.md
  dimensions: {citation_grounding: 0.92, coverage_completeness: 0.85, deviation_classification_clarity: 0.78, risk_surface_coverage: 0.82, recommendation_actionability: 0.65}
  reasons:
    - "18 citations checked, all held; R3-3 is tagged INFERRED; R3-7's reference to WORKER-CONTRACT.md:291 is loose (the line names an absolute report directory; the relative-path half rests on models.py:75-91)."
    - "B1 to B6 checked one by one; M and N items confirmed as having plan text; new cross-task problems found (Task 6 vs 5, Task 9 vs 2, Task 6 vs 10)."
    - "R3-2 is a real conflict with WORKER-CONTRACT.md:95-99; R3-1 is a real gap but a mechanical test edit, so Blocking (Decision) overstates it (calibrator view)."
    - "Not checked by the reviewer: that OrcaObservation has dispatch_started and dispatch_ended, and whether Task 8 fixtures carry dispatch times (R3-5 stays conditional)."
    - "Most findings imply their fix; few name it. R3-2, R3-4, R3-5 give no concrete change."
  spot_checks_held: 18
  C: 0.82
  calibrator_model_class: opus
orchestrator_note: "Saved from the blind calibrator's reply (agent confidence-calibrator, opus alias, run 2)."
