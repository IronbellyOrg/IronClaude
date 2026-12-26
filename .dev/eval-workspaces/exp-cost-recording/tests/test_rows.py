"""Rows per task, round, review and outside work, with tokens and time (Task 8)."""

import json

import builders as b
import packages as p
import pytest
from expcost import record, sessions

NAMES = sessions.TOKEN_NAMES


def counts(values):
    return dict(zip(NAMES, values))


def row(kind, task_id, round_no, review, models, replies, wall_s, work_s):
    """An expected row; `models` maps an answering model to (in, cache read, cache write, out)."""
    totals = [sum(values[i] for values in models.values()) for i in range(4)]
    return {
        "kind": kind, "task_id": task_id, "round": round_no, "review": review,
        "by_model": {model: counts(values) for model, values in models.items()},
        **counts(totals), "replies": replies, "wall_s": wall_s, "work_s": work_s, "incomplete": False,
    }


def of_kind(rows, kind):
    return [found for found in rows if found["kind"] == kind]


def big_package(tmp_path):
    """Two tasks; task 1 has two rounds, a helper and two reviews; a final review; work before, between and after.

    Every reply has n input and n output tokens, except v0, which has 1 of each kind.
    """
    main = [
        *p.turn("m0", 0, 1, b.agent("a-v0", subagent_type="reflect-reviewer"), helpers={"a-v0": "hv0"}),
        *p.turn("m1", 10, 2, p.bash("c1", p.start(1))),
        *p.turn("m2", 20, 3, b.agent("a-h1"), b.agent("a-r1", subagent_type="reflect-reviewer"),
                b.agent("a-r2", name="Review the diff"), helpers={"a-h1": "h1", "a-r1": "hr1", "a-r2": "hr2"}),
        *p.turn("m3", 30, 4, p.bash("c2", p.blocked(1))),
        *p.turn("m4", 40, 5, p.bash("c3", p.done(1))),
        *p.turn("m5", 50, 6),
        *p.turn("m6", 60, 7, p.bash("c4", p.start(2))),
        *p.turn("m7", 70, 8, b.agent("a-h2"), helpers={"a-h2": "h2"}),
        *p.turn("m8", 80, 9, p.bash("c5", p.done(2))),
        *p.turn("m9", 90, 11, b.agent("a-r3", subagent_type="reflect-reviewer"), helpers={"a-r3": "hr3"}),
        *p.turn("m10", 100, 12, p.bash("c6", p.FINAL)),
        *p.turn("m11", 110, 13),
        b.total({"model-a": (81, 0, 0, 81)}),
    ]
    helpers = {
        "hv0": p.turn("v0", 2, (1, 1, 1, 1), served="model-b"),
        "h1": p.turn("x1", 22, 10, served="model-b"),
        "hr1": p.turn("y1", 24, 20),
        "hr2": p.turn("y2", 26, 30),
        "h2": p.turn("x2", 72, 40),
        "hr3": p.turn("y3", 92, 50),
    }
    lines = ["# progress", p.start(1), p.blocked(1), p.done(1), p.start(2), p.done(2), p.FINAL]
    return p.build(tmp_path, main, helpers, lines)


def test_every_row_of_the_big_package_equals_the_hand_count(tmp_path):
    rows = record.rows(*big_package(tmp_path))
    a, both = "model-a", "model-b"
    assert of_kind(rows, "task") == [
        # m2 3, m3 4, m4 5, hr1 20, hr2 30 answered by model-a; h1 10 by model-b
        row("task", "1", "", "", {a: (62, 0, 0, 62), both: (10, 0, 0, 10)}, 6, 30.0, 20.0),
        # m7 8, h2 40, m8 9
        row("task", "2", "", "", {a: (57, 0, 0, 57)}, 3, 20.0, 10.0),
    ]
    assert of_kind(rows, "round") == [
        row("round", "1", 1, "", {a: (57, 0, 0, 57), both: (10, 0, 0, 10)}, 5, 20.0, 10.0),
        row("round", "1", 2, "", {a: (5, 0, 0, 5)}, 1, 10.0, 0.0),
        row("round", "2", 1, "", {a: (57, 0, 0, 57)}, 3, 20.0, 10.0),
    ]
    assert of_kind(rows, "review") == [
        row("review", "1", 1, 1, {a: (20, 0, 0, 20)}, 1, 0.0, 0.0),
        row("review", "1", 1, 2, {a: (30, 0, 0, 30)}, 1, 0.0, 0.0),
        row("review", "", "", 3, {a: (50, 0, 0, 50)}, 1, 0.0, 0.0),
    ]
    # m5 6, m6 7 (writes the start line of task 2), m9 11, hr3 50, m10 12
    assert of_kind(rows, "outside") == [row("outside", "", "", "", {a: (86, 0, 0, 86)}, 5, 50.0, 50.0)]
    # m0 1, m1 2 (writes the first start line), m11 13 by model-a; the early review helper v0 by model-b
    assert of_kind(rows, "other") == [row("other", "", "", "", {a: (16, 0, 0, 16), both: (1, 1, 1, 1)}, 4, 110.0, 110.0)]
    assert of_kind(rows, "totals_check") == [{
        "kind": "totals_check", "file": "s.jsonl", "match": "main",
        "by_model": {a: {
            "total": counts((81, 0, 0, 81)), "main": counts((81, 0, 0, 81)), "main_plus_helpers": counts((232, 1, 1, 232)),
        }},
        "incomplete": False,
    }]
    assert len(rows) == 2 + 3 + 3 + 1 + 1 + 1


def test_task_rows_plus_outside_are_the_package_and_other_completes_the_sum(tmp_path):
    rows = record.rows(*big_package(tmp_path))
    package = of_kind(rows, "task") + of_kind(rows, "outside")
    # inside the window: 3+10+20+30+4+5 + 6+7 + 8+40+9 + 11+50+12 = 215 in and out, no cache tokens, 14 replies
    assert [sum(found[name] for found in package) for name in NAMES] == [215, 0, 0, 215]
    assert sum(found["replies"] for found in package) == 14
    # all replies the builders wrote: 215 + 1+1+2+13 = 232, one cache token of each kind, 18 replies
    everything = package + of_kind(rows, "other")
    assert [sum(found[name] for found in everything) for name in NAMES] == [232, 1, 1, 232]
    assert sum(found["replies"] for found in everything) == 18


def test_reviews_get_their_task_and_the_early_review_gets_no_row(tmp_path):
    reviews = of_kind(record.rows(*big_package(tmp_path)), "review")
    assert [(found["task_id"], found["review"]) for found in reviews] == [("1", 1), ("1", 2), ("", 3)]
    assert 1 not in [found["tokens_cache_read"] for found in reviews]


def test_reply_before_the_first_start_line_is_in_other(tmp_path):
    rows = record.rows(*p.build(tmp_path, [
        *p.turn("m0", 0, 100),
        *p.turn("m1", 10, 1, p.bash("c1", p.start(1))),
        *p.turn("m2", 20, 1, p.bash("c2", p.done(1))),
    ], {}, [p.start(1), p.done(1)]))
    assert of_kind(rows, "other")[0]["tokens_in"] == 101
    assert of_kind(rows, "outside")[0]["tokens_in"] == 0


def test_two_helpers_in_the_same_minute_give_one_minute_of_work(tmp_path):
    def minute(reply_id):
        return [b.reply(reply_id, tokens=(1, 0, 0, 1), at=10), b.reply(reply_id, tokens=(2, 0, 0, 2), at=70)]

    rows = record.rows(*p.build(tmp_path, [
        *p.turn("m1", 0, 1, p.bash("c1", p.start(1))),
        *p.turn("m2", 10, 1, b.agent("a1"), b.agent("a2"), helpers={"a1": "ha", "a2": "hb"}),
        *p.turn("m3", 70, 1, p.bash("c2", p.done(1))),
    ], {"ha": minute("p1"), "hb": minute("q1")}, [p.start(1), p.done(1)]))
    task = of_kind(rows, "task")[0]
    assert task["work_s"] == 60
    assert task["wall_s"] == 70
    assert task["replies"] == 4


def test_two_events_301_seconds_apart_give_300_working_seconds(tmp_path):
    rows = record.rows(*p.build(tmp_path, [
        *p.turn("m1", 0, 1, p.bash("c1", p.start(1))),
        *p.turn("m2", 10, 1, b.agent("a1", subagent_type="reflect-reviewer"), helpers={"a1": "hr"}),
        *p.turn("m3", 400, 1, p.bash("c2", p.done(1))),
    ], {"hr": [b.reply("y1", tokens=(1, 0, 0, 1), at=20), b.reply("y1", tokens=(2, 0, 0, 2), at=321)]}, [p.start(1), p.done(1)]))
    review = of_kind(rows, "review")[0]
    assert review["work_s"] == 300 == record.IDLE_CAP_S
    assert review["wall_s"] == 301


def test_task_with_only_its_completion_reply_has_wall_60(tmp_path):
    rows = record.rows(*p.build(tmp_path, [
        *p.turn("m1", 0, 1, p.bash("c1", p.start(1))),
        *p.turn("m2", 60, 1, p.bash("c2", p.done(1))),
    ], {}, [p.start(1), p.done(1)]))
    task = of_kind(rows, "task")[0]
    assert (task["wall_s"], task["replies"]) == (60, 1)


def test_start_and_complete_written_by_one_reply_give_an_empty_task_row(tmp_path):
    rows = record.rows(*p.build(tmp_path, [
        *p.turn("m1", 5, 9, p.bash("c1", p.start(1), p.done(1))),
        *p.turn("m2", 9, 1, p.bash("c2", p.FINAL)),
    ], {}, [p.start(1), p.done(1), p.FINAL]))
    assert of_kind(rows, "task") == [row("task", "1", "", "", {}, 0, 0.0, 0.0)]


def test_helper_that_writes_the_record_is_placed_reply_by_reply(tmp_path):
    rows = record.rows(*p.build(tmp_path, [
        *p.turn("m0", 0, 1, b.agent("a1"), helpers={"a1": "hw"}),
    ], {"hw": [
        *p.turn("w1", 10, 2, p.bash("c1", p.start(1))),
        *p.turn("w2", 20, 4),
        *p.turn("w3", 30, 8, p.bash("c2", p.done(1))),
    ]}, [p.start(1), p.done(1)]))
    task = of_kind(rows, "task")[0]
    assert (task["tokens_in"], task["replies"]) == (12, 2)
    assert of_kind(rows, "other")[0]["tokens_in"] == 3


def test_helper_started_between_tasks_lands_in_outside(tmp_path):
    rows = record.rows(*p.build(tmp_path, [
        *p.turn("m1", 0, 1, p.bash("c1", p.start(1))),
        *p.turn("m2", 10, 1, p.bash("c2", p.done(1))),
        *p.turn("m3", 20, 1, b.agent("a1"), helpers={"a1": "h"}),
        *p.turn("m4", 30, 1, p.bash("c3", p.start(2))),
        *p.turn("m5", 40, 1, p.bash("c4", p.done(2))),
    ], {"h": p.turn("x", 25, 100)}, [p.start(1), p.done(1), p.start(2), p.done(2)]))
    assert of_kind(rows, "outside")[0]["tokens_in"] == 102
    assert [task["tokens_in"] for task in of_kind(rows, "task")] == [1, 1]


def test_nested_helper_follows_the_helper_that_started_it(tmp_path):
    rows = record.rows(*p.build(tmp_path, [
        *p.turn("m1", 0, 1, p.bash("c1", p.start(1))),
        *p.turn("m2", 10, 1, b.agent("a1"), helpers={"a1": "h"}),
        *p.turn("m3", 20, 1, p.bash("c2", p.done(1))),
    ], {
        "h": p.turn("x", 500, 10, b.agent("a2"), helpers={"a2": "n"}),
        "n": p.turn("z", 600, 100),
    }, [p.start(1), p.done(1)]))
    assert of_kind(rows, "task")[0]["tokens_in"] == 112


def test_start_call_with_no_helper_file_raises_missing_helper(tmp_path):
    package = p.build(tmp_path, [
        *p.turn("m1", 0, 1, p.bash("c1", p.start(1))),
        *p.turn("m2", 10, 1, b.agent("a1"), helpers={"a1": "gone"}),
        *p.turn("m3", 20, 1, p.bash("c2", p.done(1))),
    ], {}, [p.start(1), p.done(1)])
    with pytest.raises(sessions.MissingHelper):
        record.rows(*package)


def test_naming_a_written_script_before_running_it_does_not_reject_the_package(tmp_path):
    """Review of pull request 1942: chmod and ls on a script that writes the start line are not runs of it."""
    def shell(call_id, command):
        return b.call(call_id, "Bash", {"command": command})

    package = p.build(tmp_path, [
        *p.turn("m1", 0, 1, b.call("w1", "Write", {"file_path": "/tmp/w.sh", "content": f'echo "{p.start(1)}" >> {p.REC}\n'})),
        *p.turn("m2", 5, 1, shell("c1", "chmod +x /tmp/w.sh")),
        *p.turn("m3", 6, 1, shell("c2", "ls -l /tmp/w.sh")),
        *p.turn("m4", 10, 1, shell("c3", "bash /tmp/w.sh")),
        *p.turn("m5", 20, 1, p.bash("c4", p.done(1))),
    ], {}, [p.start(1), p.done(1)])
    assert [call["record_lines"] for call in sessions.tool_calls(package[1][0])[1:4]] == [[], [], [("1", "start")]]
    assert of_kind(record.rows(*package), "task")[0]["tokens_in"] == 1


def test_a_script_created_by_a_shell_heredoc_and_run_later_rejects_the_package(tmp_path):
    """Review of pull request 1942: the creating command is not the record write, and the later run is not followed."""
    def shell(call_id, command):
        return b.call(call_id, "Bash", {"command": command})

    package = p.build(tmp_path, [
        *p.turn("m1", 1, 1, shell("c1", f"cat > /tmp/w.sh <<'EOF'\necho \"{p.start(1)}\" >> {p.REC}\nEOF")),
        *p.turn("m2", 10, 1, shell("c2", "bash /tmp/w.sh")),
        *p.turn("m3", 20, 1, p.bash("c3", p.done(1))),
    ], {}, [p.start(1), p.done(1)])
    with pytest.raises(record.UnmatchedRecord):
        record.rows(*package)


def test_a_script_stored_behind_a_mixed_quoted_tag_and_run_later_rejects_the_package(tmp_path):
    """Issue 1947: a line that is only the short tag `E` must not make the storing command the record write."""
    def shell(call_id, command):
        return b.call(call_id, "Bash", {"command": command})

    package = p.build(tmp_path, [
        *p.turn("m1", 1, 1, shell("c1", f"cat > /tmp/w.sh <<'E'OF\nE\necho \"{p.start(1)}\" >> {p.REC}\nEOF")),
        *p.turn("m2", 10, 1, shell("c2", "bash /tmp/w.sh")),
        *p.turn("m3", 20, 1, p.bash("c3", p.done(1))),
    ], {}, [p.start(1), p.done(1)])
    with pytest.raises(record.UnmatchedRecord):
        record.rows(*package)


def test_a_helper_file_under_two_sessions_is_linked_whatever_the_order(tmp_path):
    """Review of pull request 1942: the copy of a helper that has its start call wins over the copy that has none."""
    helper = p.turn("x1", 15, 40)
    without = b.write_session(tmp_path, "s1", p.turn("n1", 5, 1))
    b.write_helper(tmp_path, "s1", "h", helper)
    linked = b.write_session(tmp_path, "s2", [
        *p.turn("m1", 0, 1, p.bash("c1", p.start(1))),
        *p.turn("m2", 10, 1, b.agent("a1", subagent_type="reflect-reviewer"), helpers={"a1": "h"}),
        *p.turn("m3", 30, 1, p.bash("c2", p.done(1))),
    ])
    b.write_helper(tmp_path, "s2", "h", helper)
    b.write_record(tmp_path / p.PKG, [p.start(1), p.done(1)])
    one, two = (record.rows(tmp_path / p.PKG, order) for order in ([without, linked], [linked, without]))
    assert [found["tokens_in"] for found in of_kind(one, "review")] == [40]
    assert sorted(map(json.dumps, one)) == sorted(map(json.dumps, two))


def test_totals_check_says_none_when_neither_sum_matches(tmp_path):
    rows = record.rows(*p.build(tmp_path, [
        *p.turn("m1", 0, 1, p.bash("c1", p.start(1))),
        *p.turn("m2", 10, 1, p.bash("c2", p.done(1))),
        b.total({"model-a": (7, 0, 0, 7)}),
    ], {}, [p.start(1), p.done(1)]))
    assert of_kind(rows, "totals_check")[0]["match"] == "none"


def test_totals_check_matches_main_plus_helpers(tmp_path):
    rows = record.rows(*p.build(tmp_path, [
        *p.turn("m1", 0, 1, p.bash("c1", p.start(1))),
        *p.turn("m2", 10, 1, b.agent("a1"), helpers={"a1": "h"}),
        *p.turn("m3", 20, 1, p.bash("c2", p.done(1))),
        b.total({"model-a": (13, 0, 0, 13)}),
    ], {"h": p.turn("x", 15, 10)}, [p.start(1), p.done(1)]))
    assert of_kind(rows, "totals_check")[0]["match"] == "main_plus_helpers"


def test_written_rows_parse_line_by_line_and_hold_no_marker(tmp_path):
    rows = record.rows(*big_package(tmp_path))
    out = tmp_path / "rows.jsonl"
    record.write_rows(rows, out)
    text = out.read_text()
    assert [json.loads(line) for line in text.splitlines()] == rows
    assert b.MARKER not in text
    assert [list(json.loads(line))[:4] for line in text.splitlines()[:2]] == [["kind", "task_id", "round", "review"]] * 2
