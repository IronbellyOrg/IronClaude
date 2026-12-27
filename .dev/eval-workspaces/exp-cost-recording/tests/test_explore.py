"""The comparison of a session's reply sums with its running total (issue 1666, part 02)."""

import json

import builders as b
from expcost import explore

KINDS = ("tokens_in", "tokens_cache_read", "tokens_cache_write", "tokens_out")


def four(a, c, d, e):
    return dict(zip(KINDS, (a, c, d, e)))


def test_sums_equal_to_the_total_give_no_difference(tmp_path):
    path = b.write_session(
        tmp_path,
        "s",
        [
            b.reply("r1", tokens=(1, 2, 3, 4)),
            b.reply("r2", tokens=(10, 20, 30, 40), at=1),
            b.total({"model-a": (11, 22, 33, 44)}),
        ],
    )
    got = explore.compare(path)
    assert got["session"] == "s" and got["running_totals"] == 1
    assert got["last_total_line"] == 3
    model = got["models"]["model-a"]
    assert model["total"] == model["main"] == model["main_plus_helpers"] == four(11, 22, 33, 44)
    assert model["main_diff"] == model["with_helpers_diff"] == four(0, 0, 0, 0)
    facts = got["facts"]
    assert facts["replies_after_total"] == {"count": 0, "by_model": {}}
    assert facts["helper_files"] == {"count": 0, "by_model": {}}
    assert facts["ids_in_several_files"] == {"count": 0, "by_model": {}}
    assert facts["synthetic_lines"] == 0 and facts["total_falls"] == 0
    assert facts["only_in_total"] == [] and facts["only_in_replies"] == []


def test_a_reply_after_the_last_total_is_counted(tmp_path):
    path = b.write_session(
        tmp_path,
        "s",
        [
            b.reply("r1", tokens=(1, 1, 1, 1)),
            b.total({"model-a": (1, 1, 1, 1)}),
            b.reply("r2", tokens=(5, 6, 7, 8), at=1),
        ],
    )
    got = explore.compare(path)
    assert got["facts"]["replies_after_total"] == {"count": 1, "by_model": {"model-a": four(5, 6, 7, 8)}}
    assert got["models"]["model-a"]["main_diff"] == four(5, 6, 7, 8)


def test_helper_files_are_summed_apart(tmp_path):
    path = b.write_session(tmp_path, "s", [b.reply("r1", tokens=(1, 1, 1, 1)), b.total({"model-a": (3, 4, 5, 6)})])
    b.write_helper(tmp_path, "s", "h1", [b.reply("r2", tokens=(2, 3, 4, 5))])
    got = explore.compare(path)
    assert got["facts"]["helper_files"] == {"count": 1, "by_model": {"model-a": four(2, 3, 4, 5)}}
    model = got["models"]["model-a"]
    assert model["main_diff"] == four(-2, -3, -4, -5) and model["with_helpers_diff"] == four(0, 0, 0, 0)


def test_a_reply_id_in_two_files_is_counted_once_and_reported(tmp_path):
    path = b.write_session(tmp_path, "s", [b.reply("r1", tokens=(2, 2, 2, 2)), b.total({"model-a": (2, 2, 2, 2)})])
    b.write_helper(tmp_path, "s", "h1", [b.reply("r1", tokens=(2, 2, 2, 2))])
    got = explore.compare(path)
    assert got["facts"]["ids_in_several_files"] == {"count": 1, "by_model": {"model-a": four(2, 2, 2, 2)}}
    assert got["models"]["model-a"]["with_helpers_diff"] == four(0, 0, 0, 0)


def test_synthetic_lines_are_counted(tmp_path):
    path = b.write_session(tmp_path, "s", [b.synthetic(), b.reply("r1"), b.total({"model-a": (1, 1, 1, 1)})])
    b.write_helper(tmp_path, "s", "h1", [b.synthetic(at=2)])
    assert explore.compare(path)["facts"]["synthetic_lines"] == 2


def test_a_model_only_in_the_total_or_only_in_the_replies_is_named(tmp_path):
    path = b.write_session(tmp_path, "s", [b.reply("r1", tokens=(1, 1, 1, 1)), b.total({"model-b": (7, 0, 0, 0)})])
    got = explore.compare(path)
    assert got["facts"]["only_in_total"] == ["model-b"]
    assert got["facts"]["only_in_replies"] == ["model-a"]
    assert got["models"]["model-b"]["main_diff"] == four(-7, 0, 0, 0)


def test_a_falling_total_is_counted(tmp_path):
    path = b.write_session(
        tmp_path,
        "s",
        [b.total({"model-a": (5, 5, 5, 5)}), b.total({"model-a": (5, 4, 5, 5)}), b.total({"model-a": (9, 9, 9, 9)})],
    )
    got = explore.compare(path)
    assert got["running_totals"] == 3 and got["facts"]["total_falls"] == 1


def test_a_model_that_leaves_the_total_counts_as_a_fall(tmp_path):
    path = b.write_session(tmp_path, "s", [b.total({"model-a": (5, 5, 5, 5)}), b.total({"model-b": (1, 1, 1, 1)})])
    assert explore.compare(path)["facts"]["total_falls"] == 1


def test_a_session_without_a_total_has_no_differences(tmp_path):
    path = b.write_session(tmp_path, "s", [b.reply("r1")])
    assert explore.compare(path) == {"session": "s", "running_totals": 0}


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
    b.write_helper(tmp_path, "one", "h1", [b.reply("r2"), b.synthetic()])
    second = b.write_session(tmp_path, "two", [b.reply("r3")])
    assert explore.main([str(first), str(second)]) == 0
    out, err = capsys.readouterr()
    lines = [json.loads(line) for line in out.splitlines()]
    assert [x["session"] for x in lines] == ["one", "two"]
    assert b.MARKER not in out + err
