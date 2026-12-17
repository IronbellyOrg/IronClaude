calibration:
  dimensions: {citation_grounding: 0.90, coverage_completeness: 0.80, deviation_classification_clarity: 0.72, risk_surface_coverage: 0.85, recommendation_actionability: 0.75}
  reasons:
    - "Nearly every finding and every 'sound' check carries a file:line citation, and all nine I opened matched. F3's PyYAML datetime claim is marked [INFERRED] and was not run. The F1 claim that the slack upper bound is a plan invention rests on the issue body, which the reviewer says it could not read."
    - "The card checks Tasks 1, 2, 4, 5, 6, 7 and 9 plus the C1-C4 claims, and lists what it skipped (test_issue_pipeline_registered.py, the test_readonly snapshot helper, the issue body). Tasks 3, 8 and 10 get little or no direct check, so coverage is partial but the gaps are stated."
    - "The card uses three grades (Blocking (Decision), Medium, Note) but never declares that set. The F1 and F2 grade cells also hold the location text, so grade and location are mixed. F4 is graded Medium even though the card admits the plan's own acceptance line (Plan:124) already names the exception, which reads more like a Note. The other grades are consistent."
    - "F2 reasons through how far the bug reaches: the root-worktree fallback picks up another dispatch's copy, and len(under) breaks the existing single-contract attach. F1 shows the plan's blocked branch can never be reached. F3 shows every real copy could be silently refused. F7 finds a wait-age error. The card names the tests the plan lacks. It misses little."
    - "F2, F3, F5 and F6 each name a concrete correction and where it goes. F1 explains why the branch is unreachable but gives no explicit fix (for example, tell the plan to stop as blocked and ask the owner). F4 and F7 recommend nothing."
  spot_checks:
    - "captured-task-list.json:38,40 worker-report completedAt 19:39:59.732Z and task completed_at 19:39:59.733Z -> held"
    - "captured-worker-show-3.json:8,27 task_a6a2a3f9e170 with dispatch.completedAt 19:39:59.733Z -> held"
    - "probes.py:576-577 dispatch_ended is parsed from dispatch.completedAt -> held"
    - "classify.py:663-690 the last fallback 'under' takes any contract under worktree_path when the row is alone in its worktree -> held"
    - "classify.py:361-365 the guard-refused branch returns finished without looking at the contract -> held"
    - "Plan:104 slack is set from fixtures if they hold a worker_done or admit time, else stop as blocked; Plan:118 the kept_dispatch match comes first and the old logic stays -> held"
    - "Plan:124 acceptance names the guard-refused exception (supports F4's own caveat) -> held"
    - ".gitignore:83-85 one comment line and two '!' negation lines containing .dev/tasks -> held"
    - "report.py:177-187 _wait_age_s uses contract.mtime for a blocked contract -> held"
    - "probes.py:590-592 worktree_path falls back to the worker's worktreeId when the terminal path is empty -> held"
  C: 0.81
  calibrator_model_class: opus
calibrator_diversity: degraded   # reviewers used sonnet, haiku and opus; no disjoint class was available (only Anthropic aliases), so the highest-capability class was used
