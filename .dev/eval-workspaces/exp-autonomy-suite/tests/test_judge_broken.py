"""Broken runs and the served-model fields (issue 1667 part 02, FR-15, FR-31)."""

import json
import re
from pathlib import Path

import judge
import pytest
from test_judge_record import edit, folder

LOG = "2026-12-26T00:00:00 RESPONSE backend served model="
REPORT = "reports/2-review-1/spec-panel-report.md"


@pytest.mark.parametrize("name", ["served-model", "runner-crash", "outage", "no-result"])
def test_each_reason_has_an_example_and_a_near_miss(tmp_path, name):
    record = judge.judge(folder(tmp_path, name))
    assert record["outcome"] == "BROKEN" and name in record["reasons"]
    assert name not in judge.judge(folder(tmp_path, f"{name}-near", name="near"))["reasons"]


def test_served_models(tmp_path):
    run = folder(tmp_path, "served-model-near")
    record = judge.judge(run)
    assert record["served"] == ["claude-haiku-5-5", "claude-sonnet-5-6"]
    assert record["grader_model"] == "claude-haiku-5-5" and record["outcome"] == "PASS"
    assert judge.judge(folder(tmp_path, name="b"))["nulls"]["grader_model"]
    (run / "proxy.log").write_text("")
    record = judge.judge(run)
    assert record["reasons"] == ["served-model"]
    assert record["nulls"]["served"] == "proxy.log holds no served model id"
    assert record["nulls"]["grader_model"] == "no served id in proxy.log is claude-haiku-5-5"
    record = judge.judge(edit(run, live=False))
    assert record["reasons"] == [] and record["served"] is None and record["nulls"]["served"] == "no model was contacted"


def test_reference_calibration_counts_in_arm_c2_only(tmp_path):
    run = folder(tmp_path)
    (run / "proxy.log").write_text("2026-12-26T00:00:00 reference-calibration\n")
    record = judge.judge(edit(run, arm="C2"))
    assert record["served"] == ["reference-calibration"] and record["reasons"] == []
    assert judge.judge(edit(run, arm="B"))["reasons"] == ["served-model"]


def test_no_run_json_takes_the_run_id(tmp_path):
    record = judge.judge(folder(tmp_path, "runner-crash-no-run"))
    assert record["outcome"] == "BROKEN" and record["reasons"] == ["runner-crash"]
    assert (record["job"], record["arm"], record["repeat"]) == ("J1", "B", 1)
    assert record["run_id"] == "J1-B-1-20261226T000000Z-0a1b" and record["steps"] == []
    unknown = ("attempt", "fault", "checks", "seconds", "tokens", "served", "freeze", "fault_loaded",
               "grader_model", "invalid_grader_replies", "review_failed")  # fmt: skip
    assert {k: (record[k], record["nulls"].get(k)) for k in unknown} == dict.fromkeys(
        unknown, (None, "there is no readable run.json")
    )


def test_missing_links_is_a_runner_crash(tmp_path):
    assert judge.judge(folder(tmp_path, "runner-crash"))["reasons"] == ["runner-crash"]
    assert judge.judge(folder(tmp_path, name="b"))["reasons"] == []


@pytest.mark.parametrize("reason,crash", [("session failed: OSError", True), ("plan status not passed", False)])
def test_a_step_the_runner_could_not_finish(tmp_path, reason, crash):
    record = judge.judge(edit(folder(tmp_path), step={"3-build": {"status": "step-failed", "reason": reason}}))
    assert ("runner-crash" in record["reasons"]) is crash


def test_review_failed(tmp_path):
    run = folder(tmp_path)
    assert judge.judge(run)["review_failed"] is False
    path = run / "reports/2-review-1/return-contract.yaml"
    path.write_text(path.read_text().replace("succeeded", "failed"))
    assert judge.judge(run)["review_failed"] is True


@pytest.mark.parametrize(
    "rows,count",
    [
        ([{"k": "grade-reject"}, {"k": "grade-reject"}], 2),
        ([{"k": "audit-raw", "valid": False, "text": "garbled"}], 1),
        ([{"k": "audit-raw", "valid": False, "text": "  "}, {"k": "audit-raw", "valid": True, "text": "x"}], 0),
        ([], 0),
    ],
)
def test_invalid_grader_replies(tmp_path, rows, count):
    run = folder(tmp_path)
    (run / REPORT).write_text("# Review\n" + "".join(json.dumps(row) + "\n" for row in rows))
    (run / "reports/2-review-1/reply-1.txt").write_text('{"k": "grade-reject"}\n')
    assert judge.judge(run)["invalid_grader_replies"] == count


def test_a_missing_review_report_gives_no_count(tmp_path):
    run = folder(tmp_path)
    second = edit(folder(tmp_path, name="two"))
    record = json.loads((second / "run.json").read_text())
    record["steps"].insert(2, {**record["steps"][1], "name": "2-review-2", "stream_path": "streams/2-review-2.jsonl"})
    edit(second, steps=record["steps"])
    (run / REPORT).unlink()
    for folder_ in (run, second):
        judged = judge.judge(folder_)
        assert judged["invalid_grader_replies"] is None and judged["nulls"]["invalid_grader_replies"]
    edit(run, steps=[s for s in record["steps"] if "review" not in s["name"]])
    assert judge.judge(run)["invalid_grader_replies"] is None


def test_an_unreadable_review_report_gives_no_count(tmp_path, monkeypatch):
    run = folder(tmp_path)

    def refuse(path, real=Path.read_bytes):
        if path.name == "spec-panel-report.md":
            raise PermissionError(path)
        return real(path)

    monkeypatch.setattr(Path, "read_bytes", refuse)
    judged = judge.judge(run)
    assert judged["invalid_grader_replies"] is None and judged["nulls"]["invalid_grader_replies"]


@pytest.mark.parametrize("name", [r"a\0b", r"a\ud800"])
def test_a_report_name_no_file_can_have_gives_no_count(tmp_path, name):
    run = folder(tmp_path)
    path = run / "reports/2-review-1/return-contract.yaml"
    path.write_text(re.sub(r"(?m)^report_path:.*$", lambda _: f'report_path: "{name}"', path.read_text()))
    judged = judge.judge(run)
    assert judged["invalid_grader_replies"] is None and judged["nulls"]["invalid_grader_replies"]
