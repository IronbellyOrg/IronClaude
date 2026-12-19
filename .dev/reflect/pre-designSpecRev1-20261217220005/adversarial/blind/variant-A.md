card:
  reviewer: 1
  persona: analyzer
  model_requested: sonnet
  reviewer_model_self_report: claude-gw-tier1b
  summary: |
    All eight blocking fixes (M-1 to M-8) are in the new plan, in the right task and in executable order; no forward dependency found.
    One new blocking defect: Task 20's acceptance says "no git call" but its own M-8 check needs git (coordinator_checkout() runs `git worktree list`). T1 card D1 confirmed: no task creates `retire_copy`.
    The rest is Medium or Note: retire-copy and annotate semantics, three acceptance checks looser than the spec, one constant not stated.
  deviations:
    - id: R1-1
      task: "Task 20"
      classification: Drift
      grade: "Blocking (Decision)"
      claim: "Acceptance says the answer command makes 'no git call', but the same task requires `coordinator_checkout()` (git worktree list) and the registered-source fold, so the check cannot pass as written."
      citation: ".dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:294"
      evidence: "Line 294: 'The command writes only the one line and the ledger answer path never sends or edits anything else (no Orca call, no git call).' Line 287: 'the command runs in the checkout `coordinator_checkout()` returns (Task 3)'. Task 3 (plan:57): sources and the Coordinator checkout come from `git worktree list`, via a new `-C <root> worktree list --porcelain` template. The same sentence is in the superseded plan (archive plan:285). Neither source.md nor merged-requirements.md contains it."
      fix: "Replace the parenthesis with '(no Orca call; the only git use is the read-only `worktree list` lookup of Task 3, and the command never stages, commits or pushes)'. Assert that with a fake runner that records argv."
    - id: R1-2
      task: "Task 17 (with Task 15)"
      classification: Drift
      grade: Medium
      claim: "Task 17 says the command 'calls `retire_copy` from `decision_store.py`', but no task adds `retire_copy` (confirms T1 card D1)."
      citation: ".dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:244"
      evidence: "Line 244: '`retire-copy <worktree> [--annotate]` (calls `retire_copy` from `decision_store.py`, which Task 15's `copy_mirror` supports: exit 0 when source and mirror are equal, 2 when they differ, 3 on failure'. Grep for `retire_copy` in the plan finds only that line. Task 15 (line 217) adds only `copy_mirror`. source.md:121 lists `retire_copy(source, coordinator) -> CopyResult`. `copy_mirror` skips a source with `mirror_pending` when time is short, which would make retire-copy exit 2 for ever."
      fix: "Edit Task 17: 'add `retire_copy(source, coordinator)` to `decision_store.py`: it calls the copy of Task 15 with a budget large enough never to skip, compares source and mirror, and returns equal, different or failed'. Add `decision_store.py` to the files Task 17 edits."
    - id: R1-3
      task: "Task 17"
      classification: Necessary deviation
      grade: Medium
      claim: "`--annotate` must run only after the removal, but retire-copy is given the worktree path and reads its source there; after removal the source is gone. The plan does not say how annotate finds the still-open asks."
      citation: ".dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:244"
      evidence: "Line 244: '`--annotate` runs only after a confirmed removal' and annotate 'for each still-open ask of that source'. Task 3 (plan:63): 'a source whose mirror exists but whose file is gone is reported as missing evidence'. merged-requirements.md:416 treats a gone source with a mirror as missing evidence (`outstanding` exits 3 `missing_source`). plan:249 'source_retired is written once per still-open ask and only after the removal' rests on this."
      fix: "State in Task 17 that after removal `retire-copy --annotate` reads the source name and open asks from the mirror (by worktree name), does not need the worktree path to exist, and is not reported as `missing_source`. Add a test."
    - id: R1-4
      task: "Task 17 (M-2)"
      classification: Drift
      grade: Medium
      claim: "The M-2 acceptance check says 'exits 0, 2 or 3' where the spec says it 'checks exit 0, 2 and 3'; an implementation that always exits 0 passes."
      citation: ".dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:251"
      evidence: "Line 251: '`superclaude asks repair <source> <dir>` runs and exits 0, 2 or 3'. source.md:143 (M-2): 'its acceptance check runs `superclaude asks repair <source> <dir>` and checks exit 0, 2 and 3'. The task text gives no meaning for 2 and 3 of `repair`."
      fix: "Rewrite as three cases: a damaged source gives exit 0, a source that is not damaged gives exit 2 and changes nothing, an unwritable evidence directory or a held lock gives exit 3."
    - id: R1-5
      task: "Task 15 (M-3)"
      classification: Drift
      grade: Medium
      claim: "No check shows that `mirror_pending` and the other mirror tokens reach the module's single `reason` slot and `ledger_reasons`. Task 12 cannot test them (Task 15 produces them) and Task 15 extends only the roll-up test file."
      citation: ".dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:217"
      evidence: "Line 217 ends 'Extend `tests/asks/test_decision_rollup.py`', criteria lines 222-225 are store-level. Line 176 (Task 12) lists `mirror_pending (produced by Task 15)`; its criteria (line 184) test only a relay reason and `ledger_unwritten`. Task 15 edits `AsksRelayModule.output` but does not run `tests/asks/test_module_relay.py` or `tests/engine`."
      fix: "Add to Task 15: extend `tests/asks/test_module_relay.py`: a tick whose mirror copy is skipped for time gives `ledger_reasons` containing `mirror_pending`, and `reason` is `mirror_pending` when the relay is healthy; with a relay reason present, the relay reason stays in `reason`. Add `tests/asks tests/engine -q` to the Task 15 acceptance run."
    - id: R1-6
      task: "Task 20 (M-8)"
      classification: Drift
      grade: Medium
      claim: "M-8 requires the token `not_coordinator_transcript` to be listed in `docs/reference/decision-ledger.md` and in the command help; the task orders it, but no acceptance criterion checks either."
      citation: ".dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:287"
      evidence: "Line 287: 'list it in `docs/reference/decision-ledger.md` in a short section on the exit tokens of the commands, and in the command help'. Criteria at lines 292-296 hold only the transcript pair and the damage cases. source.md:149 (M-8): 'The new token is listed in `docs/reference/decision-ledger.md` and in the command help'."
      fix: "Add the criterion: `asks answer --help` names `not_coordinator_transcript`; `docs/reference/decision-ledger.md` has the exit-token section naming it (a test greps both); `make lint` accepts the document."
    - id: R1-7
      task: "Task 15"
      classification: Necessary deviation
      grade: Note
      claim: "The task says the reserve is 'a constant stated in the task' but states no value, only a floor of 5 seconds."
      citation: ".dev/tasks/to-do/TASK-WF-designSpecRev1-20261217-215617/TASK-WF-designSpecRev1-20261217-215617.md:217"
      evidence: "'starts a source only when at least a named reserve is left (a constant stated in the task, no less than 5 seconds, the NFR-006 figure; M-3)'. source.md:144 allows this ('the NFR-006 figure of 5 seconds is the floor')."
      fix: "State a value, for example `MIRROR_RESERVE_S = 5.0`, or reword to 'a named constant of at least 5 seconds'."
  fixes_checked:
    - "M-1 present (plan:244, 274, 287, 302; test_asks.py in each acceptance command: plan:249, 279, 292, 307); anchors re-read at tests/asks/test_asks.py:747-760 and docs/user-guide/cli-groups.md:133-137."
    - "M-2 present in form (plan:244, 231); acceptance wording weak (R1-4)."
    - "M-3 present in the tasks (plan:176, 217, 225); module-level propagation untested (R1-5); module.py:60-65, 128-146, 225 re-read."
    - "M-4 present (plan:20, 24 and every package gate, Tasks 22 and 24); Makefile:48 confirms lint depends on lint-architecture."
    - "M-5 present in form (plan:244, 249-250); script anchors 427, 4843, 4962, 5094 re-read; gaps R1-2, R1-3."
    - "M-6 present (plan:287, 296). M-7 present (plan:23, 176, 184)."
    - "M-8 present (plan:287, 295) but contradicted by the 'no git call' acceptance (R1-1); doc and help listing unchecked (R1-6)."
  checked: "Brief; whole plan (26 tasks); source.md sections 3, 4, 5.5, 11, 14; the earlier review; script lines 420-460 and 4840-4870; module.py 55-148, 225; test_asks.py 740-760; cli-groups.md 128-140; Makefile lint, sync-dev, verify-sync; requirements line 416. Not checked: the requirements beyond lines grepped; nothing run."
  confidence: 0.8
