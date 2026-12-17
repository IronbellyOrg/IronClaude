calibration:
  card: reviewer-cards/reviewer-1-card.md
  dimensions: {citation_grounding: 0.92, coverage_completeness: 0.80, deviation_classification_clarity: 0.78, risk_surface_coverage: 0.80, recommendation_actionability: 0.60}
  reasons:
    - "17 of 18 citations held; B5's phrase list is at PLAN:157, not PLAN:155; the card's 'none of the five phrases is in the file today' was not shown."
    - "B1 to B6 tied to plan lines; M4 to M14 and N2 to N6 not walked one by one; test_readonly.py fixtures not read in depth."
    - "F1 (Task 6 label vs Task 5 acceptance) is real but Task 6's own acceptance already requires the same test file to pass, so an executor would update the Task 5 tests; calibrator reads it as closer to Medium than Blocking."
    - "Real risks found: F1, F2 (relative or folder path vs absolute-only --from), F3 (worktree_path dropped after removal), F4 (no stated order between the guard-refused exception and the conflict force). Missed: Task 6 blocking on the owner stalls Tasks 8 and 10; the stricter no-exemption rule for kept copies."
    - "Findings name the conflicting lines but say little about the fix."
  spot_checks_held: 17
  spot_checks_partial: 1
  C: 0.79
  calibrator_model_class: opus
orchestrator_note: "Saved from the blind calibrator's reply (agent confidence-calibrator, opus alias, run 2)."
