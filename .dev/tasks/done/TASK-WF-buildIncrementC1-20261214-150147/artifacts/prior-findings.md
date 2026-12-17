review: 2 of 3
# Re-review card (round 2). Reviewer: reflect-reviewer, sonnet class, read-only. Saved by the orchestrator from the reviewer's messages (two parts).
# Candidate: .dev/tasks/to-do/TASK-WF-buildIncrementC1-20261214-144748/TASK-WF-buildIncrementC1-20261214-144748.md  Baseline: the archived first plan.
reviewer_model_self_report: claude-gw-tier1b

## Prior blockers
B1: resolved
B2: resolved
B3: resolved
B4: resolved
B5: resolved
B6: resolved
B7: resolved
B8: open - Task 7 only conditionally builds `build_real_i1_run`, and Task 23 lets `test_real_planning_run.py` pass on "the exact refusal". I-1's replay stops at `rp.drive("brief", code=5)` (`tests/skills/iteration_plan/test_replay_fixture.py:253`), so it records no plan approval row. Intake condition 2 would then refuse the real folder, and `read` through `finish` never run on I-1 output, which is the B8 defect.
B9: resolved
B10: resolved
B11: resolved in substance (its third bullet is the new defect N1)
Fix for B8 given by the reviewer: have `build_real_i1_run` record the plan approval through I-1's own `ruling approve` verb (`src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:2229-2345`), so the real folder reaches `intake` and the verbs `read` through `finish` run on it.

## New findings

### N1 [Blocking (Decision)]: Task 20 asks `test_drift.py` to check a `status` behaviour that Task 21 builds later and never specifies
Where: plan line 275 (Task 20 acceptance) and the run command at line 278; Task 21 at lines 280-289.
Evidence: line 275: "an assignee added after the preview by another tool is reported as live drift in `status` output data and never planned for removal". Task 21 never mentions drift. Task 20 depends on Tasks 11, 13, 18 and 19, so no `status` verb exists yet.
Consequence: Task 20's acceptance command includes `TD/test_drift.py` and cannot pass at Task 20; the drift case in the design (`design-spec.md:1268`) is unmet or specified in the wrong task.
Fix: move that bullet to Task 21 and add to `status` that it lists each mapped task whose live assignee ids hold an id the preview did not plan. Keep only the `missing` and `inaccessible` cases in Task 20.

### N2 [Medium]: Task 1's loader re-imports this skill's modules on every call, so test copies and driver copies are different objects. Fix: cache one coherent set of this skill's `lib` modules per process and swap that set in and out of `sys.modules`.
### N3 [Medium]: the plan says I-1 writes no `schema` key in `plan/map.json`, but it does (`workmap.py:22` `SCHEMA = "iteration-plan-map/1"`, written at line 563); what is missing is the iteration id and dates. Fix: say so; let the builder read the writer.
### N4 [Medium]: "each pending read is printed by the preview" has no acceptance and points forward to Task 24's test constant. Fix: let the preview read the UNVERIFIED rows used by built verbs from `api-surface.json`, do the `verbs` edit in Task 20 or earlier, add one acceptance bullet naming the five pairs in part 4.
### N5 [Medium]: the worker-interface UNVERIFIED mark has no shipped carrier. Fix: one sentence in `refs/texts.md` and in the changelog entry, and a deviations line in Task 12.
### N6 [Note]: Task 1 says 273 C-0 tests; C0-RESULT says 272 passed, 1 skipped.
### N7 [Note]: the intake test now leaves out the end date, a departure from `design-spec.md:505` that needs a deviations line; Task 24 calls the `get_members` row (the note at `api-surface.json:36`) the "work-report row".

## Counts
blocking: 2, medium: 4, note: 2 (open prior blockers: B8 only)

## Findings block
```findings-v1
{"id": "N1", "severity": "MAJOR", "blocking": true, "category": "unpassable-check", "anchor": "an assignee added after the preview by another tool is reported as live drift in `status` output data and never planned for removal", "refs": ["design-spec.md:1268"], "claim": "Task 20's acceptance command includes test_drift.py but the status verb that the bullet tests is built later in Task 21 and never specified there."}
{"prior": "B8", "status": "open"}
```
