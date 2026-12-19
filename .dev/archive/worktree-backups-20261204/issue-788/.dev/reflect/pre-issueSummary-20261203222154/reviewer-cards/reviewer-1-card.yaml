# Reviewer card 1, saved by the orchestrator from the reviewer's reply (findings kept as returned; the "held" list is condensed)
persona: analyzer
model_class: sonnet
model: claude-gw-tier1b
verdict: PASS
reviewer_confidence: 0.88
reviewer_model_self_report: claude-gw-tier1b
summary: Every call, argument, refusal reason and end state in Task 1 and Task 2 is true against the helper source and the contract text; no Blocking or Medium finding; no step passes vacuously.
findings:
  - id: F1
    grade: Note
    claim: Task 1's second-wake ho.mark refusal is not pinned to a reason; the code refuses it as execution-key-misplaced (same-state write carrying execution keys), and a bare pytest.raises(ho.HandoffError) would also pass on an unrelated refusal such as bad-set-key.
    citations:
      - src/superclaude/cli/issue_pipeline/handoff.py:479-482
      - src/superclaude/cli/issue_pipeline/handoff.py:456-462
      - src/superclaude/cli/issue_pipeline/handoff.py:150-152
      - .dev/tasks/to-do/TASK-WF-issueSummary-20261203-221811/TASK-WF-issueSummary-20261203-221811.md:35
    suggestion: assert err.value.reason == "execution-key-misplaced"; revision 2 is the right choice (at revision 1 the helper returns conflict, handoff.py:609-610).
  - id: F2
    grade: Note
    claim: The source cheatsheet (source.md:18) says the start intent and by-dispatch pointer are "around lines 523-549"; in the file the section starts at 523, create_start_intent is 534-545 and write_dispatch_pointer is 548-578. Wrong citation on a true statement; the plan does not rely on it.
    citations:
      - src/superclaude/cli/issue_pipeline/handoff.py:523-578
      - .dev/tasks/to-do/TASK-WF-issueSummary-20261203-221811/source.md:18
  - id: F3
    grade: Note
    claim: The source says "one fault test" (source.md:11); the plan adds two test functions in one file sharing one helper (plan lines 30 and 49). Same scenario and behaviour; authorized expansion, not drift.
    citations:
      - .dev/tasks/to-do/TASK-WF-issueSummary-20261203-221811/source.md:11
      - .dev/tasks/to-do/TASK-WF-issueSummary-20261203-221811/TASK-WF-issueSummary-20261203-221811.md:30
      - .dev/tasks/to-do/TASK-WF-issueSummary-20261203-221811/TASK-WF-issueSummary-20261203-221811.md:49
held:
  - adopt_create refuses uncertain with uncertain-launch and started with already-started (approval_record.py:235-265)
  - adopt_mark allows uncertain to started; started to started is bad-move; adopt_show exists (approval_record.py:268-307)
  - an uncertain row with a null dispatch id is valid (approval_record.py:196)
  - the first start-reserved mark passes every precondition, creates the intent file and bumps the revision to 2 (handoff.py:617-641)
  - create_start_intent returns False on a second call (handoff.py:534-545)
  - the coordinator-agent-started mark at revision 2 writes by-dispatch/ctx_788 holding "<hid>\n" (handoff.py:633-643, 548-578)
  - read_all skips the pointer file and by-dispatch/ (handoff.py:277-295); by-dispatch/ is created only by write_dispatch_pointer
  - approval rows are written through a temp file and rename, so no stray adoption-*.json remains (src/superclaude/cli/swarm/atomic.py:14-39)
  - the plan's order matches duties H6, H7 and H9 (src/superclaude/core/WORKER-CONTRACT.md:431, 432, 434); the plan's cites of lines 433 and 434 are correct
  - tests/issue_pipeline/__init__.py exists; test_start_fault.py does not exist yet; test_approval_record.py and test_handoff.py exist
note: the plan's second wake calls adopt_create and a second mark, while the real coordinator skips H5 to H8 on recovery (WORKER-CONTRACT.md:429); stricter than the coordinator's own path, every refusal it asserts is real, not a defect.
