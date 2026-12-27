"""Token counts of the judge (issue 1667 part 02, FR-28)."""

import judge
from test_judge_record import folder

ONE = {"input": 10, "cache_write": 20, "cache_read": 30, "output": 40}
SUB = {"input": 1, "cache_write": 2, "cache_read": 3, "output": 4}


def plus(*parts):
    return {key: sum(part[key] for part in parts) for key in ONE}


def test_repeated_message_id_counts_once_and_subagents_add(tmp_path):
    record = judge.judge(folder(tmp_path, "repeated-message-id"))
    assert record["steps"][2]["tokens"] == plus(ONE, SUB)
    assert record["steps"][0]["tokens"] == ONE
    assert record["tokens"] == plus(ONE, ONE, ONE, SUB)


def test_no_usage_is_null_with_a_reason_and_never_zero(tmp_path):
    record = judge.judge(folder(tmp_path, "no-usage"))
    assert record["tokens"] is None and record["nulls"]["tokens"]
    for step in record["steps"]:
        assert step["tokens"] is None and record["nulls"][f"tokens:{step['name']}"]


def test_step_without_session_id_is_null_but_counted_in_the_run(tmp_path):
    run = folder(tmp_path)
    (run / "streams/3-build.jsonl").write_text('{"type": "result", "is_error": false}\n')
    record = judge.judge(run)
    assert record["steps"][2]["tokens"] is None and record["nulls"]["tokens:3-build"]
    assert record["tokens"] == plus(ONE, ONE, ONE)
