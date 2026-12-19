card:
  reviewer: 1
  persona: analyzer
  model_requested: sonnet
  reviewer_model_self_report: claude-gw-tier1b
  summary: |
    D1 and D3 of the T1 card hold. D1 hides a larger gap: no task creates the `asks repair` Click command.
    D2 is the same defect as D1 and is folded in. D4 (Task 8 allowed list starts empty) is an authorized expansion with no defect.
    Two missing dependency lines graded Medium. Four findings: three Blocking, one Medium.
  deviations:
    - id: F1
      task: "Task 19 (with Tasks 17, 20, 21; folds T1 D1 and D2)"
      classification: Necessary deviation
      grade: "Blocking (Decision)"
      claim: >
        Task 19 depends only on Task 18 but registers the commands of Tasks 17, 20 and 21, which do not exist when it
        runs (20 and 21 depend on 19). Its acceptance check also pins an "updated command-list test" that cannot be
        written correctly at that point.
      citation: ".dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:265"
      evidence: >
        Task 19 "Depends on: Task 18" and says "register it, plus the commands of Tasks 17, 20 and 21, on the existing
        `asks_group`". Task 20 "Depends on: Task 19, Task 6, Task 7" and Task 21 "Depends on: Task 19" (lines 276, 289).
        Task 19 says the test at `tests/asks/test_asks.py:747` "must be updated to the new list".
      fix: >
        Task 19 creates and registers only `outstanding` and updates the pinned test to relay, retire, status and
        outstanding. Tasks 17, 20 and 21 each register their own command and extend that test. Alternative: one last
        step that registers all four after Tasks 17, 19, 20 and 21.
    - id: F2
      task: "Task 17 / Task 19"
      classification: Drift
      grade: "Blocking (Missing)"
      claim: >
        No task creates the Click `asks repair` command. Task 17 builds only the `repair()` function and defers the
        wrapper to Task 19; Task 19 defines only `outstanding` and "registers" Task 17's command. Design section 3 names
        `repair` as one of four subcommands in `decision_commands.py`.
      citation: ".dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:96"
      evidence: >
        source.md:96 "Click subcommands `outstanding`, `answer`, `decided`, `repair`"; source.md:145 "`superclaude asks
        repair`: ... takes the source path and a directory for the evidence copy"; plan:237 "The command wrapper `asks
        repair` is registered in Task 19"; plan:265 defines only `outstanding [--if-changed] [--json] [--all]
        [--with-decide]`. Task 17's checks test `repair()`, none runs the CLI command.
      fix: >
        Task 17 adds the `repair` Click command (source path plus evidence-copy directory, decision D-1) to
        `decision_commands.py` and depends on the task that creates that file. Add a check that
        `superclaude asks repair <source> <dir>` runs and exits 0, 2 or 3.
    - id: F3
      task: "Task 15 (with Task 12)"
      classification: Drift
      grade: "Blocking (Missing)"
      claim: >
        Task 15 calls `copy_mirror` from `AsksRelayModule.output` with no remaining-time check and never names
        `mirror_pending`. Design section 12 requires the mirror copy to stop with `mirror_pending` instead of exceeding
        the 45-second module budget. Task 12's time check covers only the forward reader.
      citation: ".dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/source.md:215"
      evidence: >
        source.md:215 "The forward reader and the mirror copy check the remaining time before each transcript and each
        source and stop with `cursor_behind` or a `mirror_pending` reason rather than exceed it". Plan Task 12 mentions
        the time check only for the forward reader; Task 15 acceptance lists no budget check. `mirror_pending` appears
        only in source.md.
      fix: >
        Add to Task 15 a remaining-time check before each source and the `mirror_pending` reason token; name it among the
        Task 12 reason tokens; add an acceptance check that an exhausted budget copies nothing further.
    - id: F4
      task: "Task 10, Task 20 (and Task 17)"
      classification: Drift
      grade: Medium
      claim: >
        Tasks 10 and 20 add sites to the static allowed list of Task 8 and extend its property test, but neither lists
        Task 8 in "Depends on". Task 17's acceptance relies on "the mirror rules of Task 15" while depending only on
        Task 3. The ordering holds only by number, not by declared dependency.
      citation: ".dev/tasks/to-do/TASK-WF-designSpec-20261217-204916/TASK-WF-designSpec-20261217-204916.md:144"
      evidence: >
        Task 10 "Depends on: Task 9"; Task 20 "Depends on: Task 19, Task 6, Task 7"; Task 17 "Depends on: Task 3" with
        acceptance "handled by the mirror rules of Task 15".
      fix: "Add Task 8 to the Depends-on of Tasks 10 and 20, and Task 15 to Task 17 (or drop the Task 15 reference)."
  checked: >
    Reviewer brief and T1 card; plan Tasks 7 to 24; plan-wide Grep for mirror_pending, asks repair and repair; source.md
    lines 96, 145, 215, 224 and 302. Not read: plan Tasks 1 to 6 and 24 to 26, the requirements document, real source files.
  confidence: 0.78
