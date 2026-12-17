calibration:
  dimensions: {citation_grounding: 0.92, coverage_completeness: 0.85, deviation_classification_clarity: 0.84, risk_surface_coverage: 0.88, recommendation_actionability: 0.80}
  reasons:
    - "Every finding carries file:line anchors and all nine spot checks held; F13 cites only the plan, and the [INFERRED] statement about the other show fixtures is marked as such."
    - "All ten tasks get at least one finding or an explicit sound-check, and the card names its own gaps (report.py lines 915-917, other fixtures, the rest of test_worker_contract.py); Tasks 2 and 3 get less attention than Tasks 5-9."
    - "Uses its declared scale (Blocking (Decision/Missing), Medium, Note) consistently; F4 is arguably over-graded, because Task 5 acceptance at plan:95 says 'one source row', which a careful implementer could already read as excluding the gone row; F1 Blocking rests partly on an inferred fixture claim."
    - "Surfaces a real regression (F5 losing a row's own contract), a test break the plan's own check would hit (F3), a silent spec miss (F4), a dependency-graph hole (F1, F2), type drift on read-back (F7), and an untested rule phrase (F8), with blast-radius reasoning; a separate correctness-gap table covers partial outcomes."
    - "F1 and F4 give exact text fixes; F5 and F6 are clear directions; F3, F8 and F9 name the conflict but leave the choice of fix open; Notes F10-F13 are advisory."
  spot_checks:
    - "F1: plan:102 Task 6 depends on Task 5, plan:116 Task 7 depends on Task 5, plan:128 Task 8 depends on Task 7, plan:132 the Task 8 report test needs the skipped-window text, fixture line 27 holds completedAt and there is no worker_done/admit field -> held"
    - "F2: Task 10 depends on 6/7/9 (plan:158); following the chain 9->3->2->1, 6/7->5->1 never reaches Task 4 or Task 8 -> held"
    - "F3: test_worker_contract.py:494 pins 'the coordinator merges the child branch into the feature branch, then removes the child', and WORKER-CONTRACT.md:292 has it -> held"
    - "F4: probes.py:2047-2052 appends an unscanned row per candidate inside the loop; WORKTREE_GONE_REASON at :2001; classify.py:930-934 turns any unscanned contract row into a note -> held (Blocking grade is debatable given plan:95)"
    - "F5: classify.py:676-690 fallback 'under' takes every contract under the worktree path and returns None when there is more than one -> held"
    - "F7: probes.py:490 parse_time returns None for a non-string -> held"
    - "F8: 'bound to' appears at WORKER-CONTRACT.md:93 and :367 -> held"
    - "F11: .gitignore:83-85 are a comment plus two '!.dev/tasks' lines -> held"
    - "Sound-check: _read_contracts at probes.py:2015, row name 'contract {obs.dispatch}' at :2027 -> held"
  C: 0.86
  calibrator_model_class: opus
calibrator_diversity: degraded
