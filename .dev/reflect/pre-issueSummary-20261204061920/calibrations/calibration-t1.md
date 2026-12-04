calibration:
  dimensions: {citation_grounding: 0.92, coverage_completeness: 0.87, deviation_classification_clarity: 0.80, risk_surface_coverage: 0.75, recommendation_actionability: 0.85}
  reasons:
    - "16 of 17 citations checked and all held (plan, source.md, probes.py, classify.py, models.py). The matcher script output could not be reproduced by the calibrator."
    - "39 rows map to source.md (12 from the summary and 27 from Revision 1). The calibrator checked all six unmatched rows against the plan and found each covered."
    - "UC-1 so no deviation ledger. F2 and F3 are both medium although F2 is an owner-gated dependency by design; F4 to F6 notes have no stated consequence."
    - "F1 (fallback needs obs.worktree_path) is a real gap. Missed by the card: whether other probes could pick up kept copies under <root>/.dev/run-contracts/, whether OrcaObservation has dispatch_started and dispatch_ended, the plan's own line references, and the no-commit-refused-exemption rule for kept copies."
    - "R1 and R2 name task, target and check; R1 leaves open which outcome is correct for worktree_path None."
  spot_checks_held: 16
  spot_checks_unverifiable: 1
  C: 0.84
  calibrator_model_class: opus
orchestrator_note: "Saved from the blind calibrator's reply (agent confidence-calibrator, opus alias, run 2). The calibrator's full YAML is in the agent reply; this file keeps its scores and reasons."
