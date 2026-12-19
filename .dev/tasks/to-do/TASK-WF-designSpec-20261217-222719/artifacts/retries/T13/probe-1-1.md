12dfacbb0339fc15952382550a4e23dc658eebd1
## family: resume-failed-seat-chair

defect form: a unit that `_cell_panel` drops from run-state because it will never run (the chair of a failed-seat cell) is re-added as `pending` by `Supervisor.plan` on every later `run`, because `plan` adds every planned key it does not know; the early-return branch of `_cell_panel` (cell has `eval/complete.json`) never removes it again, so `calls.blocking_calls` lists it and `score` refuses with E-CALLS-OPEN.

search command (read-only, run from /home/coder/workspaces/worktrees/IronClaude/issue-917):

    grep -n -E -e 'chair_key|sup\.drop|def drop|def plan|\.plan\(|"chair"|keys_of|def seat_failed|def marker|blocking_calls' -- src/superclaude/cli/review/decide/eval/runner.py src/superclaude/cli/review/decide/eval/runner_supervisor.py src/superclaude/cli/review/decide/eval/calls.py tests/review/decide/eval/test_runner.py tests/review/decide/eval/test_runner_judge.py

before-output:

    runner.py:503:    def keys_of(self, arm_id: str, case_id: str, repeat: int) -> list[UnitKey]:
    runner.py:508:                "chair"
    runner.py:522:            tail = "" if name in ("v0", "chair") else f"-{name}"
    runner.py:558:    def marker(
    runner.py:593:    def seat_failed(
    runner.py:683:        sup.plan(
    runner.py:688:            for key in self.keys_of(aid, cid, rep)
    runner.py:740:    chair_key = UnitKey(aid, cid, rep, "chair")
    runner.py:743:        sup.set_state(chair_key, 1, "complete-invalid")
    runner.py:750:        sup.drop(chair_key)  # the chair never runs on fewer drafts
    runner.py:759:        sup.set_state(chair_key, 1, "complete-invalid")
    runner.py:766:        arm, cid, rep, "chair", role="chair", model=models[0], base=base,
    runner.py:853:        sup.plan(u.key for u in units)
    runner.py:892:        sup.plan(u.key for u in units)
    runner_supervisor.py:240:    def plan(self, keys: Iterable[UnitKey]) -> None:
    runner_supervisor.py:318:    def drop(self, key: UnitKey) -> None:
    calls.py:56:ROLES = ("v0", "seat", "chair", "judge", "reader")
    calls.py:308:def blocking_calls(state: dict[str, Any]) -> list[dict[str, Any]]:
    test_runner.py:412:        ("seat-1", "seat-2", "chair"), "complete-valid"
    test_runner.py:414:    assert [r["role"] for r in calls.read_calls(base / "out/models.jsonl")] == ["chair"]
    test_runner.py:428:        "chair": "complete-invalid",
    test_runner.py:458:    assert latest(env, "panel-small2", "c01")["chair"] == "complete-invalid"
    test_runner.py:552:    assert calls.blocking_calls(env.state())
    test_runner.py:565:        e for e in calls.blocking_calls(env.state()) if e["case_id"] == crashed.case
    test_runner.py:586:        sup.plan([unit.key])
    test_runner.py:647:        calls.blocking_calls(env.state()) == []
    (test_runner_judge.py: no match)

coupled sites:
- planned: runner.py:683-689 (`Run.execute` -> `sup.plan(keys_of(...))`, keys_of lists seat-N and chair for a panel arm); runner_supervisor.py:240-250 (`plan` adds `pending` for any unknown key). runner.py:853 and :892 plan judge/reader units, not panel cells.
- dropped: runner.py:750 (failed seat; chair removed by `sup.drop`, runner_supervisor.py:318).
- set complete-invalid: runner.py:743 (INVALID seat) and :759 (panel independence). The key is already known after the first run, so `plan` does not re-add or reset it (verified by reading `plan`: it only adds unknown keys).
- skipped / early return: runner.py:722-725 (cell `eval/complete.json` exists -> `sup.verified`, return); runner.py:738-739 (interrupted seat -> return, chair stays `pending` from plan, listed and blocking).
- cell-level `eval/complete.json` record shapes written by `Run.marker` (runner.py:558-591): `{"unit": "cell", "valid": false, "failed": false, ...}` for INVALID seat or independence reasons; `{"unit": "cell", "valid": ?, "failed": true, ...}` for a failed seat via `Run.seat_failed` (runner.py:593). A normal chair completion writes the chair unit's own record at the same path (`eval/complete.json`), without `"unit": "cell"`.
- helpers: `Run.marker` (runner.py:558), `Run.seat_failed` (runner.py:593).
- blocking: calls.py:308 `blocking_calls` (pending/running entries, plus effective interrupted).

fix chosen: `Run.execute` does not plan the chair key of a cell whose `eval/complete.json` is a cell-level record with `failed` true.

after:
- runner.py:503 keys_of (unchanged); runner.py:512 `Run.planned_keys` (new: keys_of minus the chair when the cell record has unit "cell" and failed true); runner.py:703 `Run.execute` plans `self.planned_keys(...)`.
- the failed-seat drop in `_cell_panel` is unchanged (first run); the resume no longer re-adds the chair, so the early-return branch has nothing to remove.
- INVALID-seat chair (complete-invalid) is a known key, so `plan` leaves it alone; test_resuming_an_invalid_seat_cell_keeps_its_invalid_chair_and_does_not_block (test_runner.py:462) pins that.
- new failed-seat resume test: test_runner.py:451; it failed with the fix reverted and passes with it.
- grep after: `planned_keys` appears only at runner.py:512 (definition) and :703 (use); keys_of is called only inside planned_keys.
