pick: advice-3-a.md; runner-up: advice-3-b.md; reason: tie, -a
## Task 18: Add the write cases to `test_release_order.py` and `test_never_overwrite.py`

Acceptance criteria:
- `<nolive> uv run pytest <tests>/test_release_order.py <tests>/test_never_overwrite.py -q` passes and each new negative asserts both the journal state and that `FakeGh.write_calls()` holds no call for the refused piece.
- The existing planning cases of both files are unchanged and pass.

Steps:
1. Rebuild the shared setup exactly as attempt 2 had it (attempt-2.diff:1-79 and 365-381). In `tests/skills/iteration_plan/test_apply.py` that is `apply_world`, `build_world` with the `labelled` option and the `"blocked" in opts` test, `apply_box`, `apply_planned` and `make_planned`. In `tests/skills/iteration_plan/test_ongoing_live.py` that is `build_live_box`.
2. Rebuild the never-overwrite additions (attempt-2.diff:84-120 and 129-364) and keep every case. In `tests/skills/iteration_plan/test_never_overwrite.py`, add `journal_kinds(run, key)`, which returns `{r["kind"] for r in rows_of(run) if r["story key"] == key}`. Then replace attempt-2.diff:304 with `assert "approved" not in journal_kinds(apply_planned, "WEB-12")`.
3. Rebuild the release-order additions (attempt-2.diff:385-876) and add `journal_kinds` to the import from `.test_never_overwrite` (attempt-2.diff:423-431). Keep `order_of`, `why_of`, `no_approved_call` and `plan_kinds`. Use `plan_kinds` only for the checks made before `go`.
4. In each negative, swap the plan-built checks for journal checks:
   - Approved or unreadable issue (diff:555-557): `assert journal_kinds(run, "WEB-12") == plan_kinds(run, "WEB-12")` and `assert journal_kinds(run, "WEB-12").isdisjoint({"trigger-label", "pipeline", "status", "approved"})`.
   - Approver rule no or unknown (diff:640-644): `"approved" not in journal_kinds(run, key)`, plus `final_of(run, key, k) == "verified"` for the label, Pipeline and Status.
   - Writer-owned story (diff:661), open blocker at planning (diff:684), failed read at planning (diff:697), assignee set at planning (diff:764): `"approved" not in journal_kinds(...)` for the refused story, and `final_of(..., "WEB-1x", "approved") == "verified"` for the other story.
   - 81st story (diff:805-809): `journal_kinds(run, "WEB-13") == {"board-add", "iteration", "assignee-add"}`.
   - Keep every existing check on the write calls (`no_approved_call`, `shapes == without(...)`, `LABELS13 not in ...`).
5. Add `test_an_open_hard_prerequisite_at_planning_gives_no_approved_row_and_the_run_exits_0`. It runs `write_cards(apply_planned, "WEB-123")`, then `replan(apply_planned, capsys)`, then checks `"approved" not in plan_kinds(apply_planned, "WEB-13")`. It then runs `go(capsys, apply_planned)` (exit 0) and checks: `"approved" not in journal_kinds(apply_planned, "WEB-13")`, `no_approved_call(apply_planned, 13)`, `final_of(apply_planned, "WEB-12", "approved") == "verified"`, and `shapes(apply_planned.world) == without(APPROVED13)`. Keep the two after-planning cases (diff:728-749) as they are.
6. Run `uv run pytest tests/skills/iteration_plan/test_release_order.py tests/skills/iteration_plan/test_never_overwrite.py tests/skills/iteration_plan/test_apply.py tests/skills/iteration_plan/test_ongoing_live.py -q` with the no-live setting, then lint. Then remove the `final_of` or `states_of` line from one negative and confirm the `journal_kinds` line still guards that case on its own.

I could not run anything. I did not check that `write_cards` placed before `replan` gives the live read an open hard prerequisite. The case in step 5 depends on that, so if it fails, check what that helper writes first. The exact set in step 4 for the 81st story copies the set attempt 2 claimed (attempt-2.diff:805-809), and nobody has checked it against the journal yet.

differs-by: every negative checks the refused piece against the journal rows themselves, read with `rows_of` through one new helper, `journal_kinds(run, key)`, and never against `states_of`, `plan_kinds` or anything else built from `apply-plan.tsv`. Where earlier attempts compared two plan-built sets, this compares a set read from the journal with the plan, so the check can actually fail.
