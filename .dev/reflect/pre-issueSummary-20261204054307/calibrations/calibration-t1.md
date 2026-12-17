calibration:
  dimensions: {citation_grounding: 0.80, coverage_completeness: 0.85, deviation_classification_clarity: 0.88, risk_surface_coverage: 0.75, recommendation_actionability: 0.85}
  reasons:
    - "Most findings name a tasklist line or a source file and line, and the 9 I checked hold, but two supporting claims have no source: F1 says the copy is kept 'after the worker's worker_done', which source.md:11 does not say, and F3's '45 of 195 briefs name a relative path' cites nothing."
    - "Combined coverage is 0.9167, above the 0.90 floor, but no requirement ids could be parsed (parsed-only coverage is null). The one unmatched row, INF-008, is explained by reading three tasks, and the INF-010 matcher mix-up is disclosed with the correct task (Task 4)."
    - "The card correctly says that before execution there is no deviation ledger and no Regression candidate. Every finding has one type and one severity (risk, dependency gap, feasibility, note), with no hedging between categories."
    - "It names the main risks: the slack value set before it is measured, an incomplete dependency list, the fallback not firing when Orca drops the worktree path, and live steps that need a person. It does not discuss the 4-domain escalation signal, the read-only rule that bans write verbs even as strings in probes.py, or how far the ContractRecord change spreads. F1 also understates guards already in the plan: Task 6 must stop blocked rather than guess, and Task 10 stops for the owner if the measured gap contradicts the value."
    - "R1 to R3 each name a task, a target and a check, though R1 offers two options rather than one decision. F4 (the live Orca steps) gets no recommendation."
  spot_checks:
    - "Task 6 at tasklist line 100 defines KEPT_AT_SLACK and the rule dispatch_started <= kept_at <= dispatch_ended + slack (rule text at line 104) -> held"
    - "Task 8 at tasklist line 126 asserts the skipped-window text from Task 6 but declares only 'Depends on: Task 7', and Task 7 depends on Task 5 -> held (lines 128, 132, 116)"
    - "src/superclaude/cli/sweep/probes.py:1251 is _contract_candidates(obs) -> held"
    - "src/superclaude/cli/sweep/models.py:75-91 gives relative candidates only when the worktree path is absolute -> held"
    - "probes.py:2004-2012: _outside_reason returns WORKTREE_GONE_REASON only when obs.worktree_path is set -> held"
    - "src/superclaude/cli/sweep/commands.py:91 is _check_root -> held"
    - "Task 2 at tasklist line 40 adds --task and marks it as an assumption -> held (line 44)"
    - "Task 10 at line 156 needs live Orca operations and stops blocked if they are unavailable -> held (line 160)"
    - "source.md:11 says the coordinator keeps the copy at admit, after the worker's worker_done -> partly failed: the line says the copy is kept 'at admit' but does not mention worker_done"
    - "source.md:20 is INF-008's verbatim quote and Task 4 (line 67) carries the .gitignore rule -> held"
    - "'45 of 195 briefs name a relative path' (F3) -> failed: this figure is not in source.md, and the card cites nothing for it"
  C: 0.83
  calibrator_model_class: opus
orchestrator_note: "Saved verbatim from the blind calibrator's reply (agent confidence-calibrator, model opus alias). The two failed spot checks are corrections to the T1 card's sourcing (the worker_done timing and the 45 of 195 figure come from the GitHub issue body, not source.md); the Wave 3 briefs state this."
