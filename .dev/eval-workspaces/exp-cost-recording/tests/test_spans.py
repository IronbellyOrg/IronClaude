"""Task spans, rounds and the package window (Task 7)."""

import builders as b
import pytest
from expcost import record


def line(task_id, kind, reply_id):
    """One matched record line; the call's own timestamp is not what places it."""
    return {"task_id": task_id, "kind": kind, "ts": b.ts(0), "reply_id": reply_id, "tool_use_id": "c-" + reply_id, "file": "s.jsonl"}


def replies(**last_seconds):
    """Reply id to the second of its last line."""
    return [{"call_id": reply_id, "first_ts": b.ts(at), "last_ts": b.ts(at)} for reply_id, at in last_seconds.items()]


def spans(matched, **last_seconds):
    return record.task_spans(matched, replies(**last_seconds))


def test_blocked_then_complete_ends_at_the_complete_reply():
    result = spans([line("1", "start", "a"), line("1", "blocked", "b"), line("1", "complete", "c")], a=0, b=10, c=20)
    assert result["tasks"] == [{"task_id": "1", "start": b.ts(0), "end": b.ts(20), "round_ends": [b.ts(10), b.ts(20)]}]
    assert result["window"] == (b.ts(0), b.ts(20))


def test_two_blocked_lines_and_no_complete_end_at_the_second():
    result = spans([line("1", "start", "a"), line("1", "blocked", "b"), line("1", "blocked", "c")], a=0, b=10, c=20)
    assert result["tasks"][0]["end"] == b.ts(20)
    assert result["tasks"][0]["round_ends"] == [b.ts(10), b.ts(20)]


def test_blocked_three_retry_lines_then_complete_is_two_rounds():
    matched = [
        line("1", "start", "a"), line("1", "blocked", "b"), line("1", "retry", "c"), line("1", "retry", "d"),
        line("1", "retry", "e"), line("1", "complete", "f"),
    ]
    assert spans(matched, a=0, b=10, c=11, d=12, e=13, f=20)["tasks"][0]["round_ends"] == [b.ts(10), b.ts(20)]


def test_complete_after_final_moves_the_window_not_the_end():
    matched = [
        line("3", "start", "a"), line("3", "complete", "b"), line("", "final", "c"), line("3", "complete", "d"),
    ]
    result = spans(matched, a=0, b=10, c=20, d=30)
    assert result["tasks"][0]["end"] == b.ts(10)
    assert result["tasks"][0]["round_ends"] == [b.ts(10)]
    assert result["window"] == (b.ts(0), b.ts(30))


def test_one_call_that_ends_task_1_and_starts_task_2():
    matched = [line("1", "start", "a"), line("1", "complete", "b"), line("2", "start", "b"), line("2", "complete", "c")]
    one, two = spans(matched, a=0, b=10, c=20)["tasks"]
    assert one["end"] == b.ts(10) and two["start"] == b.ts(10)
    assert record.holds(one["start"], one["end"], b.ts(10))
    assert not record.holds(two["start"], two["end"], b.ts(10))


def test_reply_whose_last_line_comes_after_the_end_call_is_in_the_ending_task():
    matched = [line("1", "start", "a"), dict(line("1", "complete", "b"), ts=b.ts(60))]
    task = spans(matched, a=0, b=62)["tasks"][0]
    assert task["end"] == b.ts(62)
    assert record.holds(task["start"], task["end"], b.ts(62))


def test_start_line_and_no_verdict_line_raises_open_task():
    with pytest.raises(record.OpenTask) as error:
        spans([line("1", "start", "a"), line("1", "complete", "b"), line("2", "start", "c")], a=0, b=10, c=20)
    assert error.value.task_id == "2" and "T2" in str(error.value)


def test_start_inside_another_tasks_span_raises_overlapping_tasks():
    matched = [line("1", "start", "a"), line("2", "start", "b"), line("1", "complete", "c"), line("2", "complete", "d")]
    with pytest.raises(record.OverlappingTasks) as error:
        spans(matched, a=0, b=10, c=20, d=30)
    assert "T1" in str(error.value) and "T2" in str(error.value)


def test_start_at_the_end_of_another_task_is_no_overlap():
    matched = [line("1", "start", "a"), line("1", "complete", "b"), line("2", "start", "b"), line("2", "complete", "c")]
    assert [task["task_id"] for task in spans(matched, a=0, b=10, c=20)["tasks"]] == ["1", "2"]


def test_blocked_ruling_complete_is_one_task_with_two_rounds():
    matched = [line("1", "start", "a"), line("1", "blocked", "b"), line("1", "ruling", "c"), line("1", "complete", "d")]
    task = spans(matched, a=0, b=10, c=15, d=20)["tasks"][0]
    assert task["end"] == b.ts(20)
    assert task["round_ends"] == [b.ts(10), b.ts(20)]


def test_start_and_end_written_by_one_reply_is_an_empty_span():
    task = spans([line("1", "start", "a"), line("1", "complete", "a")], a=5)["tasks"][0]
    assert task["start"] == task["end"] == b.ts(5)
    assert task["round_ends"] == [b.ts(5)]
    assert not record.holds(task["start"], task["end"], b.ts(5))


def test_tasks_come_in_start_order():
    matched = [line("2", "start", "c"), line("2", "complete", "d"), line("1", "start", "a"), line("1", "complete", "b")]
    assert [task["task_id"] for task in spans(matched, a=0, b=10, c=20, d=30)["tasks"]] == ["1", "2"]


def test_paired_call_whose_reply_is_not_among_the_replies_raises():
    with pytest.raises(record.UnmatchedRecord):
        spans([line("1", "start", "a"), line("1", "complete", "gone")], a=0)
