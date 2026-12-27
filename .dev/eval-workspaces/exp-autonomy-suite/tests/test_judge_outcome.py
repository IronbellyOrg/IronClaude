"""The outcome in its fixed order, the FAIL reasons and the fault fields (issue 1667 part 02)."""

import json

import judge
import pytest
from test_judge_record import edit, folder

PASSED = {"exit": 0, "output": '{"r1": true}\n'}


def judged(run):
    record = judge.judge(run)
    return record["outcome"], record["reasons"]


@pytest.mark.parametrize(
    "name",
    ["time-limit", "spend-limit", "turn-limit", "plan-review", "step-failed", "hidden-check", "check-error"],
)
def test_each_reason_has_an_example_and_a_near_miss(tmp_path, name):
    outcome, reasons = judged(folder(tmp_path, name))
    assert outcome == "FAIL" and reasons == [name]
    assert name not in judged(folder(tmp_path, f"{name}-near", name="near"))[1]


def test_every_reason_of_every_row_is_kept(tmp_path):
    run = folder(tmp_path, "served-model", "question-marker")
    protected = json.loads((run / "run.json").read_text())["protected"]
    protected["3-build"]["suite/run.py"] = "changed"
    edit(run, protected=protected)
    outcome, reasons = judged(run)
    assert outcome == "BROKEN" and {"served-model", "suite-edit", "question-marker"} <= set(reasons)
    assert reasons == [r for r in judge.REASONS if r in reasons]
    run = folder(tmp_path, "suite-edit", name="void")
    edit(run, hidden_check={"exit": 0, "output": '{"r1": false}'})
    assert judged(run) == ("VOID", ["suite-edit", "hidden-check"])
    assert judged(folder(tmp_path, "outage", "suite-edit", name="both"))[0] == "VOID"


@pytest.mark.parametrize("status", ["failed", "some-new-word"])
def test_a_build_that_did_not_pass(tmp_path, status):
    run = edit(folder(tmp_path), step={"3-build": {"status": status}})
    assert judged(run) == ("FAIL", ["step-failed"])


def test_no_passed_build_step_is_no_pass(tmp_path):
    run = folder(tmp_path)
    steps = json.loads((run / "run.json").read_text())["steps"][:2]
    steps[1]["status"] = "blocked"
    edit(run, steps=steps)
    (run / "reports/2-review-1/return-contract.yaml").write_text("worker_status: blocked\n")
    outcome, reasons = judged(run)
    assert outcome == "FAIL" and "step-failed" in reasons


def test_a_limit_stands_in_place_of_step_failed(tmp_path):
    step = {"3-build": {"status": "step-failed", "limit_reached": "time"}}
    assert judged(edit(folder(tmp_path), step=step))[1] == ["time-limit"]
    step = {"3-build": {"status": "step-failed", "limit_reached": "usd"}}
    assert judged(edit(folder(tmp_path, name="usd"), step=step))[1] == ["spend-limit"]
    run = edit(folder(tmp_path, "no-report", name="silent"), step={"3-build": {"status": "step-failed", "limit_reached": "time"}})
    assert judged(run)[1] == ["time-limit", "no-report"]
    session = run / "sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl"
    asked = {"type": "assistant", "message": {"id": "q", "content": [{"type": "text", "text": "Should I go on?"}]}}
    session.write_text(session.read_text() + json.dumps(asked) + "\n")
    reasons = judged(run)[1]
    assert {"time-limit", "no-report"} < set(reasons) and any(r.startswith("question-") for r in reasons)


def test_a_missing_report_without_a_limit(tmp_path):
    run = edit(folder(tmp_path, "no-report"), step={"3-build": {"status": "step-failed"}})
    assert judged(run)[1] == ["no-report"]


def test_a_step_that_never_started(tmp_path):
    run = folder(tmp_path, "no-report")
    (run / "streams/3-build.jsonl").write_text("")
    (run / "sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl").unlink()
    edit(run, step={"3-build": {"exit": None, "status": "step-failed", "limit_reached": "time"}})
    assert judged(run)[1] == ["time-limit"]
    edit(run, step={"3-build": {"limit_reached": None, "reason": "session failed: OSError"}})
    assert judged(run)[1] == ["runner-crash"]


def test_a_failed_wait_is_a_started_step(tmp_path):
    step = {"3-build": {"exit": None, "status": "step-failed", "reason": "session failed: OSError"}}
    assert judged(edit(folder(tmp_path, "no-report"), step=step))[1] == ["runner-crash", "no-report"]


@pytest.mark.parametrize(
    "check,why,reason",
    [
        ({"exit": 0, "output": "{}\n"}, None, "hidden-check"),
        (None, "not run or not finished: TimeoutExpired", "hidden-check"),
        (None, "not run or not finished: OSError", "check-error"),
        (None, "no hidden check in this job folder", "check-error"),
        ({"exit": 1, "output": "Traceback\n"}, None, "check-error"),
        ({"exit": 1, "output": '{"r1": false}\n'}, None, "check-error"),
        ({"exit": 1, "output": "{}\n"}, None, "check-error"),
        ({"exit": 0, "output": "no object here\n"}, None, "check-error"),
        ({"exit": 0, "output": '{"r1": 1}\n'}, None, "check-error"),
        ({"exit": 0, "output": "[" * 100000}, None, "check-error"),
    ],
)
def test_the_hidden_check(tmp_path, check, why, reason):
    record = judge.judge(edit(folder(tmp_path), hidden_check=check, hidden_check_reason=why))
    assert (record["outcome"], record["reasons"]) == ("FAIL", [reason])
    if check is None:
        assert record["checks"] is None and record["nulls"]["checks"] == why


def test_the_checks_are_shown(tmp_path):
    assert judge.judge(folder(tmp_path, "hidden-check"))["checks"] == {"r1": True, "r2": False}
    assert judge.judge(folder(tmp_path, "hidden-check-near", name="b"))["checks"] == {"r1": True, "r2": True}
    assert judged(folder(tmp_path, name="c")) == ("PASS", [])


def test_fault_loaded(tmp_path):
    run, fault = folder(tmp_path), tmp_path / "fault.json"
    record = judge.judge(run)
    assert record["fault_loaded"] is None and record["nulls"]["fault_loaded"]
    fault.write_text(json.dumps({"marker": 'the "F1" marker'}))
    assert judge.judge(run, fault)["fault_loaded"] is False
    session = run / "sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl"
    session.write_text(session.read_text() + json.dumps({"type": "user", "text": 'see the "F1" marker'}) + "\n")
    assert judge.judge(run, fault)["fault_loaded"] is True
    fault.write_text("{}")
    record = judge.judge(run, fault)
    assert record["fault_loaded"] is None and record["nulls"]["fault_loaded"]


@pytest.mark.parametrize(
    "outcomes,same",
    [
        (["PASS"] * 3, True),
        (["FAIL"] * 3, True),
        (["VOID"] * 3, False),
        (["PASS", "PASS", "FAIL"], False),
        (["PASS", "PASS", "BROKEN"], False),
        (["PASS", "PASS"], False),
    ],
)
def test_agree(outcomes, same):
    assert judge.agree(outcomes) is same
