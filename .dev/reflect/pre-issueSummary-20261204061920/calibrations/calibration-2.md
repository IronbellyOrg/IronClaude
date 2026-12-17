calibration:
  card: reviewer-cards/reviewer-2-card.md
  dimensions: {citation_grounding: 0.92, coverage_completeness: 0.76, deviation_classification_clarity: 0.55, risk_surface_coverage: 0.72, recommendation_actionability: 0.62}
  reasons:
    - "15 citations checked, all held (_outside_reason probes.py:2004-2012; 'absent' branch 2030-2041; _contract_candidates scans task_spec_text and body_text at 1251-1266)."
    - "B1 to B6 checked against the right plan ranges; Medium and Note items covered in one summary line; the per-row matrix was missing, so part of the audit is not visible."
    - "Findings carry two scales that disagree (Blocking (Decision) beside labels HIGH or MEDIUM). F3 (one reason shared by several cases against 'every refusal gets its own reason') is a wording ambiguity: Medium at most."
    - "F2 is a real trust-boundary gap: a path appearing only in body_text passes the 'named in the brief' check. F1 finds real gaps, but Orca worktrees normally sit outside the checkout, so the 'absent' case is narrow and HIGH overstates it."
    - "Fixes are not stated: F1 does not say which activation rule; F2 does not name 'match against task_spec_text only'."
  spot_checks_held: 15
  C: 0.72
  calibrator_model_class: opus
  calibrator_note: "The card's self-confidence is 0.94; the calibrated value is lower because of mixed severity scales, the over-graded F3 and unstated fixes. The calibrator did not read _scope_guard."
orchestrator_note: "Saved from the blind calibrator's reply (agent confidence-calibrator, opus alias, run 2)."
