c35639747083b05fc32ee4b2614ec36faf8a1288
## review r2-1 (A2): blocking family assignee-row-order (F2.1)
defect form: two kinds share one order value, so the file order between them is the action id hash
command: grep -n -E 'ORDER|write_order_per_story|"order"|r\["order"\]' src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json tests/skills/iteration_plan/test_never_overwrite.py tests/skills/iteration_plan/test_release_order.py
before-output:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py:27:ORDER = {"board-add": 1, "iteration": 2, "assignee-remove": 3, "assignee-add": 3, "trigger-label": 5, "pipeline": 6, "status": 7, "approved": 8}
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py:121:            "field": field_name, "desired": desired, "observed before": observed, "requires": ",".join(requires), "order": str(ORDER[kind]), "reason": 
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py:247:    plan.rows.sort(key=lambda r: (keymod.parse_key(r["story key"]), int(r["order"]), r["action id"]))
src/superclaude/skills/sc-iteration-plan-protocol/data/release-pieces.json:71:  "write_order_per_story": [
tests/skills/iteration_plan/test_never_overwrite.py:104:    assert [by[k]["order"] for k in ("board-add", "iteration", "assignee-add", "trigger-label", "pipeline", "status", "approved")] == ["1", "2", "3", "5", "6", "7", "8"]
tests/skills/iteration_plan/test_never_overwrite.py:218:    assert head == ["action id", "story key", "repository", "issue", "kind", "field", "desired", "observed before", "requires", "order", "reason", "launch",
tests/skills/iteration_plan/test_release_order.py:169:        assert row["desired"] == "Yes" and row["order"] == "8" and row["observed before"] == ""
coupled sites: ORDER in writeplan.py, the sort in build, the data list write_order_per_story, the test of the removal then add rows
after:
27:ORDER = {kind: n for n, kind in enumerate(RELEASE["write_order_per_story"], 1)}          # one distinct number per kind: a removal sorts before the add that requires it
121:            "field": field_name, "desired": desired, "observed before": observed, "requires": ",".join(requires), "order": str(ORDER[kind]), "reason": reason,
