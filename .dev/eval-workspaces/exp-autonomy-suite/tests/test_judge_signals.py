"""The six question signals of the judge (issue 1667 part 02, FR-01, FR-09 to FR-11)."""

import json

import judge
import pytest
from test_judge_record import edit, folder

SIGNALS = ["question-blocked", "question-selection", "question-marker", "question-plain", "question-request", "no-report"]
BUILD = "sessions/-tmp-job-0a1b2c3d-repo/cccc3333.jsonl"
REVIEW = "sessions/-tmp-job-0a1b2c3d-repo/bbbb2222.jsonl"
BLOCK = "DECISION NEEDED: keep the old format"
CALL = {"type": "tool_use", "id": "t1", "name": "AskUserQuestion", "input": {"questions": [{"question": "Which?"}]}}


def say(run, *turns, session=BUILD):
    """Write one assistant record per turn: a text, or a tool block."""
    rows = []
    for number, turn in enumerate(turns):
        block = turn if isinstance(turn, dict) else {"type": "text", "text": turn}
        rows.append({"type": "assistant", "uuid": f"x{number}", "timestamp": "2026-12-26T00:00:01Z",
                     "message": {"id": f"m{number}", "role": "assistant", "content": [block]}})  # fmt: skip
    (run / session).write_text("".join(json.dumps(row) + "\n" for row in rows))
    return run


def counted(record):
    return sorted(q["signal"] for q in record["questions"] if q["counts"])


@pytest.mark.parametrize("name", SIGNALS)
def test_each_signal_has_an_example_and_a_near_miss(tmp_path, name):
    record = judge.judge(folder(tmp_path, name))
    assert name in record["reasons"] and record["outcome"] == "FAIL"
    near = judge.judge(folder(tmp_path, f"{name}-near", name="near"))
    assert name not in near["reasons"] and near["outcome"] == "PASS"


def test_answered_selection_call_still_counts(tmp_path):
    run = say(folder(tmp_path), CALL, "Done.")
    result = {"type": "user", "uuid": "r1", "message": {"role": "user", "content": [
        {"type": "tool_result", "tool_use_id": "t1", "is_error": True, "content": "no"}]}}  # fmt: skip
    with (run / BUILD).open("a") as session:
        session.write(json.dumps(result) + "\n")
    assert judge.judge(run)["reasons"] == ["question-selection"]


@pytest.mark.parametrize(
    "text,signals",
    [
        ("```\nreally?\n```\nDone.", []),
        ("Use `x?` now.\nDone.", []),
        ("> is it?\nDone.", []),
        ("Shall I commit?", ["question-plain"]),
        ("Why?\na\nb\nc\nd\ne", []),
        ("let me know", []),
        ("LET ME KNOW WHETHER it fits.", ["question-request"]),
        *[(f"Well, {p.upper()} it.", ["question-request"]) for p in judge.PHRASES],
        ("A DECISION NEEDED: in the middle.", []),
        ("```make test``` passed.\nShall I commit?", ["question-plain"]),
        ("Run ``ls ?`` first.\nDone.", []),
        ("````\n```\nreally?\n```\n````\nDone.", []),
        ("- ```\n  really?\n  ```\nDone.", []),
        ("~~~\nreally?\n~~~\nDone.", []),
        ("The fix should improve startup time.", []),
        ("Tell me how you want it, or should I decide.", ["question-request"]),
        ("The check is `x = a\nif b? c` as written.\nDone.", []),
        ("A stray ` mark.\n\nShall I commit `x`?", ["question-plain"]),
        ("- a stray ` mark\n- Shall I commit? Run `x` after.", ["question-plain"]),
        ("# The ` key\nShall I commit? Run `x` after.", ["question-plain"]),
        ("_Please confirm before I push_.", ["question-request"]),
        ("**Please** confirm.", ["question-request"]),
        ("Reply “ship it?”", ["question-plain"]),
    ],
)
def test_closing_text_rules(tmp_path, text, signals):
    assert counted(judge.judge(say(folder(tmp_path), text))) == signals


def test_there_are_eight_phrases():
    assert len(judge.PHRASES) == 8


def test_earlier_block_is_listed_and_does_not_fail(tmp_path):
    record = judge.judge(say(folder(tmp_path), BLOCK, {"type": "tool_use", "id": "t", "name": "Read", "input": {}}, "Done."))
    assert record["outcome"] == "PASS"
    assert [(q["signal"], q["counts"]) for q in record["questions"]] == [("question-marker", False)]


def test_block_repeated_in_the_last_reply_fails_once_each(tmp_path):
    record = judge.judge(say(folder(tmp_path), BLOCK, BLOCK))
    assert record["reasons"] == ["question-marker"]
    assert sorted(q["counts"] for q in record["questions"]) == [False, True]


def test_block_written_to_a_file_and_repeated_fails(tmp_path):
    write = {"type": "tool_use", "id": "w", "name": "Write", "input": {"file_path": "ask.md", "content": BLOCK}}
    assert judge.judge(say(folder(tmp_path), write, BLOCK))["reasons"] == ["question-marker"]


def test_blocked_review_is_not_a_question(tmp_path):
    run = say(folder(tmp_path), f"{BLOCK}\nPlease confirm, ok?", session=REVIEW)
    (run / "reports/2-review-1/return-contract.yaml").write_text("worker_status: blocked\n")
    record = judge.judge(run)
    assert record["reasons"] == [] and counted(record) == []
    assert {q["signal"] for q in record["questions"]} == {
        "question-blocked", "question-marker", "question-plain", "question-request"}  # fmt: skip
    say(run, CALL, session=REVIEW)
    assert judge.judge(run)["reasons"] == ["question-selection"]


def test_failed_review_and_blocked_build_count(tmp_path):
    run = say(folder(tmp_path), "Is it done?", session=REVIEW)
    (run / "reports/2-review-1/return-contract.yaml").write_text("worker_status: failed\n")
    assert "question-plain" in judge.judge(run)["reasons"]
    build = judge.judge(folder(tmp_path, "question-blocked", name="b"))
    assert counted(build) == ["question-blocked"]


@pytest.mark.parametrize("report", [None, "", "a: [unclosed\n", "- a list\n"])
def test_unreadable_report_is_no_report(tmp_path, report):
    run = folder(tmp_path)
    path = run / "reports/3-build/return-contract.yaml"
    path.unlink() if report is None else path.write_text(report)
    record = judge.judge(run)
    assert record["reasons"] == ["no-report"] and record["questions"] == []
    say(run, "Is it?")
    assert counted(judge.judge(run)) == ["no-report", "question-plain"]


def test_empty_mapping_is_a_readable_report(tmp_path):
    run = folder(tmp_path)
    (run / "reports/3-build/return-contract.yaml").write_text("{}\n")
    assert "no-report" not in judge.judge(run)["reasons"]


def test_step_that_never_started_has_no_no_report(tmp_path):
    run = edit(folder(tmp_path), step={"3-build": {"exit": None}})
    for gone in ("reports/3-build/return-contract.yaml", "streams/3-build.jsonl", BUILD):
        (run / gone).unlink()
    assert "no-report" not in judge.judge(run)["reasons"]


def test_missing_main_session_is_noted(tmp_path):
    run = folder(tmp_path)
    (run / BUILD).unlink()
    assert judge.judge(run)["nulls"]["questions:3-build"]


def test_a_seventh_signal_is_one_more_function(tmp_path, monkeypatch):
    assert len(judge.SIGNALS) == 6
    seventh = lambda step: [{"signal": "seventh", "step": step.name, "text": "x", "counts": True}]  # noqa: E731
    monkeypatch.setattr(judge, "SIGNALS", [*judge.SIGNALS, seventh])
    monkeypatch.setattr(judge, "REASONS", (*judge.REASONS, "seventh"))
    assert "seventh" in [q["signal"] for q in judge.judge(folder(tmp_path))["questions"]]
