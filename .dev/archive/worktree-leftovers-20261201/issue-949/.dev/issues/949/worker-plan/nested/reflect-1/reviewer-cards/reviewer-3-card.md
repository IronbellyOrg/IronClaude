# Reviewer card 3 (refactorer, opus alias class)

## Verdict summary
Most of the plan is well split into tasks, but its core state machine has three ordering problems and one contradiction. Task 3's write rules make two writes that the H3 and H5 steps require impossible: the H3 write of `approval_event_id` fails under any reading, and the H5 `cleanup.claim` write fails under a strict reading, which would stop every governed start. Tasks 7 and 2 have acceptance checks that cannot pass when the tasks run in the stated order. Smaller fixes (merge or reorder) settle the ordering problems without extra scope.

## Findings
| id | claim | evidence (file:line you read, or [INFERRED]) | grade | reason |
|---|---|---|---|---|
| R3-F1 | Upgrades T1-F6. Task 3 allows a same-state write only for `error_code`. Yet `start-reserved` "requires `cleanup.claim`" (its acceptance check says "a recorded `cleanup.claim` result"). H3 writes `approval_event_id` and H5 writes `cleanup.*` while the record is still `handed-off`. When Task 15 copies H3 and H5, the coordinator's same-state `handoff-mark` for `approval_event_id` is refused under any reading. Under H3's failure rule that becomes "record error_code, no start". If `cleanup.claim` must already be stored before the call, `start-reserved` can never succeed. | tasklist:58, :63, :205; source.md:110, :113, :145, :147 | Blocking (Decision) | Affected actions: H3/H5 writes and H7 `handoff-mark --to start-reserved`. Following the text gives no governed start, which defeats the Goal at tasklist:15. |
| R3-F2 | Confirms T1-F1. Task 7's acceptance check requires `build(9,"implement",None,nonce,"full")` to return a brief. `_sections()` only returns sections that exist in the template, and `build` indexes `sections[row]`, so `sections["launch"]` raises KeyError until Task 8 adds `[launch]`. | brief hunk 98-113, 143-145; tasklist:111, :121 | Blocking (Decision), broken plan check | Task 7's own stated check fails as written. Fix: merge Tasks 7 and 8, or move the template edit into Task 7. |
| R3-F3 | Confirms and extends T1-F3. Task 2's acceptance check sets a record to `settled` "through the Task 3 mark path". Reaching `settled` also needs Task 4 (the intent file and the dispatch pointer on the way to `coordinator-agent-started`) and runs into R3-F1. | tasklist:42, :50, :58, :71 | Blocking (Decision), broken plan check | The check cannot run when Task 2 runs. Move it to Task 4, or have the test write the file directly. |
| R3-F4 | Confirms T1-F2. Adding `level` breaks `test_the_brief_has_no_level_slot`, and the rewrite is deferred to Task 9. The test-only Tasks 6, 9 and 18 cause the same pattern. | test_brief hunk 207-218; tasklist:115 | Medium | The suite is red between Tasks 7 and 9. No stated check covers that window. |
| R3-F5 | A handoff with `outcome: failed` or `blocked` stays `handed-off` forever. No transition goes from `handed-off` to `settled`, and H2 refuses any outcome other than `ready`. Rule L then blocks every later `handoff-create` for that issue. The source has the same gap. | tasklist:44, :49, :58, :168; source.md:109-116, :144 | Medium | A re-run of a failed claim is stuck, but no named acceptance check rests on it. Add a `handed-off` to `settled` transition by a person's decision. |
| R3-F6 | Corrects T1-F8 in part. Task 15 copies H1 to H10 "with their refusals", so the H3 text refusal of `full-submit` is there. The code refusal (Task 19) only fires after `pending` and `adopt-create`, and no check tests the H3 text. | tasklist:205, :252 | Medium | Agrees with T1. The gate holds while the switch is false. |
| R3-F7 | Task 4 moves intent creation into `mark(start-reserved)`. Source H7, which Task 15 copies, says the coordinator creates the intent with `publish_no_replace`, then marks. No CLI verb creates an intent, so the copied text cannot be followed. | tasklist:71, :205; source.md:149 | Medium | The two tasks give contradictory instructions. Task 15 must say that `handoff-mark --to start-reserved` creates the intent. |
| R3-F8 | Confirms T1-F4. Task 14 edits `docs/user-guide/` and `docs/architecture/`, but Constraints allow edits only under `src/superclaude/`, `tests/` and `docs/designs/`. Task 14 is also a bulk task of about 30 line locations across 8 files. | tasklist:21, :191 | Medium | The tasks contradict the constraint. Split Task 14 and widen the constraint. |
| R3-F9 | Confirms T1-F5. The H2 hash recheck has no code and no acceptance check. Task 10 leaves `stale_prompt` with `launch` only. | tasklist:145, :205; source.md:144 | Medium | A safety check is lost from the code path. It survives only as contract text. |
| R3-F10 | No closing task runs the full suite, `make lint`, `make sync-dev` or `make verify-sync`, although Tasks 12, 13, 15, 16 and 17 edit installed primitives. | tasklist:21 | Medium | Repository gates are not part of the plan. |
| R3-F11 | Corrects T1-F9 in part. At level `full` the head lines (no commit, no outward action) agree with Task 16 (WC-9 stays off). The conflict exists only at `full-submit`, which is switched off. Separately, the head line "Report directory: worker-{STAGE}" and the launch row's `result.md` name two different report places. | brief hunk 165-168; tasklist:123, :217 | Note | Wording only for now. Whether `/sc:implement` commits at `full` is [INFERRED]. |
| R3-F12 | Task 5 maps refusals from `HandoffError`. The reused `init_dir` and `_Guard` raise `ApprovalError`, and `_run_record` catches only `ApprovalError`. | approval_record.py:89, :116; cli.py:41-46 | Note | Make `HandoffError` a subclass of `ApprovalError`, or catch both. |
| R3-F13 | Constraint line 26 says Task 14 records the open facts "in the claim documentation", but Task 14 puts them in `docs/designs/sc-issue-claim-pipeline-flag.md`. Task 19 (one boolean plus one check in `mark`) can fold into Task 4. | tasklist:26, :191, :252 | Note | Labelling, and a smaller change set. |

## Coverage assessment
- **INF-003 is wrongly marked UNMAPPED.** Tasks 3 (the three closure outcomes of INV-008), 12 (the rule for `--claim-terminal`) and 15 (the A2 closure clause) cover it.
- **INF-008 is wrongly marked UNMAPPED.** Task 10 implements `enforce`, and INF-037 already maps to it.
- **Wrongly mapped rows:**
  - INF-036 (the `[launch]` section) belongs to Tasks 7 and 8, not 15.
  - INF-053 is in code at Task 19, not at H3.
  - INF-004 belongs to Tasks 15 and 19.
  - INF-055 spans Tasks 1 to 4.
- **Really weak in the plan:**
  - The H2 input-hash recheck (source.md:144).
  - A way to settle a failed or blocked handoff.
  - The atomic rule for `sets` (R3-F1).

## Recommendations
- **Task 3:** state that `sets` apply in the same call as the transition and that preconditions are checked after they are applied. Allow, or route, the H3 `approval_event_id` and H5 `cleanup.*` values into the H7 `start-reserved` call, and make Task 15's H3/H5/H7 text say so. Verify with a Task 3 test: one `handoff-mark --to start-reserved` that sets `cleanup.claim=blocked` and `approval_event_id` succeeds from `handed-off`.
- **Tasks 7 and 8:** merge them, and put the signature-test rewrite in the merged task. Verify that `uv run pytest tests/issue_pipeline/test_brief.py` passes at the end of the merged task.
- **Task 2:** move the acceptance check about a `settled` second attempt to Task 4. Verify that Task 2's tests import only Task 1 and Task 2 functions.
- **Tasks 3 and 15:** add a `handed-off` to `settled` transition by a person's decision for outcomes other than `ready`. Verify with a test where a create after a failed handoff is settled returns `written`.
- **Task 15:** say that `handoff-mark` creates the intent, and add an acceptance check for the H2 hash recheck and the H3 `full-submit` refusal. Verify with the Task 18 text test.
- **New final task:** run `make sync-dev`, `make verify-sync`, `make lint` and `uv run pytest`.
- **Constraints line 21 and Task 14:** add `docs/user-guide/` and `docs/architecture/` to the allowed folders, or drop those edits. Split Task 14 by document.

## Self-reported confidence
0.8

## Calibration (blind, card-only)
- calibrated confidence C: 0.78
- calibration record: .dev/issues/949/worker-plan/nested/reflect-1/artifacts/calibration-reviewer-3.yaml
- calibrator_diversity: degraded (all three alias classes are used by the reviewers)
