"""The recorder pass rule Decide picked (issue 1666, part 02)."""

import json

import builders as b
import pytest
from expcost import record, recorderrule


def session(folder, replies, totals, name="s"):
    records = [b.reply(f"r{i}", requested=m, tokens=t, at=i) for i, (m, t) in enumerate(replies)]
    return b.write_session(folder, name, records + [b.total(totals)])


def judged(tmp_path, replies, totals):
    return recorderrule.judge(session(tmp_path, replies, totals))


def test_equal_sums_pass(tmp_path):
    got = judged(tmp_path, [("model-a", (100, 100, 100, 100))], {"model-a": (100, 100, 100, 100)})
    assert got["result"] == "pass" and got["reasons"] == []
    one = got["models"]["model-a"]
    assert one["F"] == one["R"] == one["T"]


def test_a_shortfall_of_exactly_three_percent_passes_and_one_token_more_fails(tmp_path):
    at = judged(tmp_path / "at", [("model-a", (97, 970, 0, 0))], {"model-a": (100, 1000, 0, 0)})
    over = judged(tmp_path / "over", [("model-a", (97, 969, 0, 0))], {"model-a": (100, 1000, 0, 0)})
    assert at["result"] == "pass"
    assert over["result"] == "fail" and over["reasons"] == ["model-a tokens_cache_read: short of the total by over 3%"]


def test_one_short_token_kind_fails_while_all_kinds_together_do_not(tmp_path):
    got = judged(tmp_path, [("model-a", (90, 100000, 0, 0))], {"model-a": (100, 100000, 0, 0)})
    assert got["result"] == "fail" and got["reasons"] == ["model-a tokens_in: short of the total by over 3%"]


def test_one_short_model_fails_while_all_models_together_do_not(tmp_path):
    got = judged(
        tmp_path,
        [("model-a", (90, 0, 0, 0)), ("model-b", (100000, 0, 0, 0))],
        {"model-a": (100, 0, 0, 0), "model-b": (100000, 0, 0, 0)},
    )
    assert got["result"] == "fail" and got["reasons"] == ["model-a tokens_in: short of the total by over 3%"]


def test_a_recorder_sum_above_the_total_fails(tmp_path):
    got = judged(tmp_path, [("model-a", (101, 0, 0, 0))], {"model-a": (100, 0, 0, 0)})
    assert got["reasons"] == ["model-a tokens_in: recorder sum above the total"]


def test_a_recorder_sum_that_differs_from_the_saved_sum_fails(tmp_path, monkeypatch):
    real = record._totals_check

    def short_by_one(*args):
        row = real(*args)
        row["by_model"]["model-a"]["main_plus_helpers"] = dict(row["by_model"]["model-a"]["main_plus_helpers"], tokens_in=99)
        return row

    monkeypatch.setattr(record, "_totals_check", short_by_one)
    got = judged(tmp_path, [("model-a", (100, 0, 0, 0))], {"model-a": (100, 0, 0, 0)})
    assert got["reasons"] == ["model-a tokens_in: recorder sum differs from the saved sum"]


def test_a_total_of_zero_with_a_sum_of_zero_passes(tmp_path):
    assert judged(tmp_path, [("model-a", (0, 0, 0, 0))], {"model-a": (0, 0, 0, 0)})["result"] == "pass"


def test_a_model_only_in_the_total_fails_unless_all_its_counts_are_zero(tmp_path):
    used = judged(tmp_path / "used", [("model-a", (1, 1, 1, 1))], {"model-a": (1, 1, 1, 1), "model-b": (5, 0, 0, 0)})
    zero = judged(tmp_path / "zero", [("model-a", (1, 1, 1, 1))], {"model-a": (1, 1, 1, 1), "model-b": (0, 0, 0, 0)})
    assert used["result"] == "fail" and used["reasons"] == ["model-b tokens_in: short of the total by over 3%"]
    assert zero["result"] == "pass"


def test_a_session_without_a_total_is_not_checked(tmp_path):
    path = b.write_session(tmp_path, "s", [b.reply("r1")])
    assert recorderrule.judge(path) == {"session": "s", "result": "not-checked"}


def test_a_file_either_sum_refuses_fails_with_file_and_line(tmp_path, monkeypatch):
    path = session(tmp_path, [("model-a", (1, 1, 1, 1))], {"model-a": (1, 1, 1, 1)})
    b.write_helper(tmp_path, "s", "h1", [{"type": "no-such-type"}])
    got = recorderrule.judge(path)
    assert got["result"] == "fail" and "agent-h1.jsonl:1" in got["refused"]

    def refuse(_):
        raise recorderrule.savedsum.SavedSumError("s.jsonl:1: refused")

    b.write_helper(tmp_path, "s", "h1", [b.reply("h")])
    monkeypatch.setattr(recorderrule.savedsum, "saved_sum", refuse)
    assert recorderrule.judge(path) == {"session": "s", "result": "fail", "refused": "s.jsonl:1: refused"}


@pytest.mark.parametrize("bad", [float("nan"), float("inf"), 1.5, True, None, "1", -1])
def test_a_total_that_is_not_a_whole_number_fails_and_later_sessions_are_still_judged(tmp_path, capsys, bad):
    first = session(tmp_path, [("model-a", (1, 1, 1, 1))], {"model-a": (bad, 1, 1, 1)}, name="one")
    second = session(tmp_path, [("model-a", (1, 1, 1, 1))], {"model-a": (1, 1, 1, 1)}, name="two")
    assert recorderrule.main([str(first), str(second)]) == 0
    lines = [json.loads(line) for line in capsys.readouterr().out.splitlines()]
    assert [x["result"] for x in lines] == ["fail", "pass"]
    assert lines[0]["refused"] == "one.jsonl:2: running total has a count that is not a whole number of 0 or more"


def removal(tmp_path, small):
    """A session whose replies add up to its total of 1000, judged with the reply worth `small` taken out."""
    replies = [("model-a", (100, 0, 0, 0))] * 9 + [("model-a", (100 - small, 0, 0, 0)), ("model-a", (small, 0, 0, 0))]
    total = {"model-a": (1000, 0, 0, 0)}
    assert judged(tmp_path / "whole", replies, total)["result"] == "pass"
    return judged(tmp_path / "cut", replies[:-1], total)


def test_removing_a_reply_worth_more_than_three_percent_fails(tmp_path):
    assert removal(tmp_path, 40)["result"] == "fail"


def test_removing_a_reply_worth_less_than_three_percent_still_passes(tmp_path):
    assert removal(tmp_path, 20)["result"] == "pass"


def test_the_command_prints_one_object_per_session_and_no_text(tmp_path, capsys):
    first = b.write_session(
        tmp_path,
        "one",
        [
            b.reply("r1", tool_calls=[b.call("t1", "Bash", {"command": b.MARKER})]),
            b.result("t1"),
            b.total({"model-a": (1, 1, 1, 1)}),
        ],
    )
    second = b.write_session(tmp_path, "two", [b.reply("r2")])
    third = b.write_session(tmp_path, "three", [b.reply("r3"), b.other("no-such-type")])
    assert recorderrule.main([str(first), str(second), str(third)]) == 0
    out, err = capsys.readouterr()
    lines = [json.loads(line) for line in out.splitlines()]
    assert [(x["session"], x["result"]) for x in lines] == [("one", "pass"), ("two", "not-checked"), ("three", "fail")]
    assert b.MARKER not in out + err
