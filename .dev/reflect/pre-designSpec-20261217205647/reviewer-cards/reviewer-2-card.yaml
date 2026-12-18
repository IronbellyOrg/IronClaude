card:
  reviewer: 2
  persona: qa
  model_requested: haiku
  reviewer_model_self_report: "OpenAI model (exact model identifier unavailable)"
  summary: |
    Of the 38 unmatched inferred rows, 33 are delivered by a named task and 5 need plan edits (INF-065, INF-091,
    INF-098, INF-099, INF-115). Two more plan contradictions block named acceptance checks (Task 22, Task 25).
    Eight spans are missing or were dropped from the extraction; all eight are delivered by the plan.
  gaps:
    - id: INF-065
      status: gap
      task: 15
      grade: "Blocking (Missing)"
      claim: "Task 15 has no remaining-time check and no `mirror_pending` token."
      citation: ".dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:215"
      evidence: "'before each transcript and each source'; 'cursor_behind or a mirror_pending reason'. Task 11 covers reader exhaustion; Task 15 has neither."
      fix: "Add a remaining-budget check before each mirror source, report mirror_pending when stopped, and test that an exhausted budget starts no further copy."
    - id: INF-091
      status: gap
      task: 20
      grade: "Blocking (Missing)"
      claim: "Task 20 does not say when unrelated ledger damage must still allow an owner answer."
      citation: ".dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:256"
      evidence: "'asks answer exits 3 only when the damage hides the ask's asked line'. Task 20 says only '3 failure' and has no damage-case test."
      fix: "Add: answering succeeds despite unrelated damage; exit 3 with no append when the required asked line or open set cannot be read."
    - id: INF-098
      status: gap
      task: none
      grade: "Blocking (Decision)"
      claim: "The design runs the three regression checks after every package; the plan states them only for the whole change."
      citation: ".dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:268"
      evidence: "'Regression gate for every package and the last one'; plan line 20 says 'for the whole change' and requires only task-specific tests and make lint per task."
      fix: "Map tasks to the design's package boundaries and require make test, make lint and make verify-sync after each completed package and at the end."
    - id: INF-099
      status: gap
      task: none
      grade: "Blocking (Missing)"
      claim: "The test-isolation rule is absent from the plan."
      citation: ".dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:268"
      evidence: "'Tests use temporary worktrees and private state directories and never real owner approvals.' No plan constraint or acceptance line carries it."
      fix: "Add a shared constraint: temporary worktree roots, temporary private state directories, synthetic approval records; fixtures assert that every writable root is temporary."
    - id: INF-115
      status: gap
      task: [20, 21]
      grade: "Blocking (Missing)"
      claim: "No serialization rule for work that edits asks/module.py or asks/commands.py."
      citation: ".dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:281"
      evidence: "'must not run in parallel'. Tasks 20 and 21 both depend on Task 19 and both edit decision_commands.py."
      fix: "Add a shared-file serialization constraint; at minimum make Task 21 depend on Task 20."
  acceptance_issues:
    - id: ACCEPTANCE-01
      status: gap
      task: 22
      grade: "Blocking (Missing)"
      claim: "Task 22 edits the source output style and runs only `make verify-sync`, which compares it with the .claude copy; plan line 23 forbids editing .claude."
      citation: ".dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:306"
      evidence: "source.md:242 names 'make sync-dev, then make verify-sync'; Makefile:322-330 compares source with generated copies."
      fix: "Task 22 runs make sync-dev before make verify-sync; plan line 23 forbids hand edits and staging of .claude, not regeneration."
    - id: ACCEPTANCE-02
      status: gap
      task: 25
      grade: "Blocking (Decision)"
      claim: "Plan line 23 allows edits only under src/superclaude, tests, docs and scripts, but Task 25 writes ./artifacts/worker-contract-patch.md in the package."
      citation: ".dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:346"
      evidence: "plan:23 'Edit only src/superclaude/, tests/, docs/ and scripts/'; plan:341-346 requires the artifact in the package."
      fix: "Add a narrow exception for the package artifact; the worker contract itself stays unchanged."
  extraction_note:
    grade: Note
    claim: >
      Five real constraints were dropped from the inferred rows because their cited lines were one line early
      (source.md:37 to 41, actually quoted at 36 to 40). Three more spans have no inferred row: source precedence
      (source.md:33), the Problem fields (source.md:105) and the missing-time reason values (source.md:125). All are
      delivered by the plan; this is an extraction defect, not eight implementation gaps.
  checked: >
    Reviewer brief with the whole design spec; plan and spec re-read from disk; coverage matrix and the validated
    inferred rows including the five rejected; every task's acceptance section; Makefile synchronization behaviour. Nothing run.
  confidence: 0.92
