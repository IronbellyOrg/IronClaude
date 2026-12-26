"""Tests for reading replies once per reply id, the known record types and the strict count rules."""

import json

import builders as b
import pytest
from expcost import sessions


def test_three_lines_and_a_copy_count_once(tmp_path):
    first = b.write_session(tmp_path, "s1", [
        b.reply("r1", tokens=(1, 10, 100, 5), at=1),
        b.reply("r1", tokens=(1, 10, 100, 7), at=2),
        b.reply("r1", tokens=(2, 10, 100, 9), at=3),
    ])
    second = b.write_session(tmp_path, "s2", [b.reply("r1", tokens=(2, 10, 100, 9), at=3)])
    merged = sessions.merge_replies([sessions.replies(first), sessions.replies(second)])
    assert merged == [{
        "call_id": "r1",
        "requested_model": "model-a",
        "served_model": "model-a",
        "tokens_in": 2,
        "tokens_cache_read": 10,
        "tokens_cache_write": 100,
        "tokens_out": 9,
        "first_ts": b.ts(1),
        "last_ts": b.ts(3),
        "file": "s1.jsonl",
    }]


def test_falling_count_raises(tmp_path):
    path = b.write_session(tmp_path, "s1", [b.reply("r1", tokens=(1, 1, 1, 9)), b.reply("r1", tokens=(1, 1, 1, 8))])
    with pytest.raises(sessions.UsageError, match=r"s1\.jsonl:2"):
        sessions.replies(path)


def test_negative_count_raises(tmp_path):
    path = b.write_session(tmp_path, "s1", [b.reply("r1", tokens=(1, -1, 1, 1))])
    with pytest.raises(sessions.UsageError, match=r"s1\.jsonl:1"):
        sessions.replies(path)


def test_malformed_record_raises(tmp_path):
    path = b.write_session(tmp_path, "s1", [b.reply("r1")])
    with path.open("a") as handle:
        handle.write("{not json " + b.MARKER + "\n")
    with pytest.raises(sessions.UsageError, match=r"s1\.jsonl:2") as caught:
        sessions.replies(path)
    assert b.MARKER not in str(caught.value)


def test_reply_line_without_usage_raises(tmp_path):
    record = b.reply("r1")
    del record["message"]["usage"]
    path = b.write_session(tmp_path, "s1", [record])
    with pytest.raises(sessions.UsageError, match=r"s1\.jsonl:1"):
        sessions.replies(path)


def _without(record, *keys):
    target = record
    for key in keys[:-1]:
        target = target[key]
    del target[keys[-1]]
    return record


@pytest.mark.parametrize("record", [
    _without(b.reply("r1"), "message", "usage", "cache_read_input_tokens"),
    _without(b.reply("r1"), "message", "id"),
    _without(b.reply("r1"), "timestamp"),
    _without(b.reply("r1"), "requestedModel"),
    b.reply("r1", tokens=(1, 1, 1, 1.5)),
    b.reply("r1", tokens=(1, 1, 1, True)),
    b.reply("r1", tokens=(1, 1, 1, "7")),
])
def test_incomplete_or_wrong_reply_line_raises(tmp_path, record):
    path = b.write_session(tmp_path, "s1", [record])
    with pytest.raises(sessions.UsageError, match=r"s1\.jsonl:1"):
        sessions.replies(path)


@pytest.mark.parametrize("second", [b.reply("r1", served="model-b"), b.reply("r1", requested="model-b")])
def test_two_lines_of_one_reply_with_different_models_raise(tmp_path, second):
    path = b.write_session(tmp_path, "s1", [b.reply("r1"), second])
    with pytest.raises(sessions.UsageError, match=r"s1\.jsonl:2"):
        sessions.replies(path)


def test_unknown_type_raises_and_names_the_type(tmp_path):
    path = b.write_session(tmp_path, "s1", [b.reply("r1"), b.other("brand-new-type")])
    with pytest.raises(sessions.UsageError, match=r"s1\.jsonl:2.*brand-new-type"):
        sessions.replies(path)
    with pytest.raises(sessions.UsageError, match="brand-new-type"):
        list(sessions.records(path))


@pytest.mark.parametrize("bad_line", [b"\n", b"   \n", b'{"type": "mode", "x": "\xff\xfe"}\n'])
def test_blank_line_and_bytes_that_are_not_utf8_raise(tmp_path, bad_line):
    path = tmp_path / "s1.jsonl"
    path.write_bytes(b'{"type": "mode"}\n' + bad_line + b'{"type": "mode"}\n')
    with pytest.raises(sessions.UsageError, match=r"s1\.jsonl:2: line is not valid JSON"):
        list(sessions.records(path))


@pytest.mark.parametrize("line", ['[1, 2]', '{"no_type": 1}', '{"type": 7}'])
def test_record_that_is_no_mapping_or_has_no_type_raises(tmp_path, line):
    path = tmp_path / "s1.jsonl"
    path.write_text(line + "\n")
    with pytest.raises(sessions.UsageError, match=r"s1\.jsonl:1"):
        list(sessions.records(path))


def test_one_record_of_every_known_type_and_one_reply(tmp_path):
    special = {"assistant": b.reply("r1"), "user": b.result("tu1"), "cost-state": b.total({"model-a": (1, 1, 1, 1)})}
    built = [special.get(name) or b.other(name) for name in sessions.KNOWN_TYPES]
    path = b.write_session(tmp_path, "s1", built)
    assert [n for n, _ in sessions.records(path)] == list(range(1, len(sessions.KNOWN_TYPES) + 1))
    assert [reply["call_id"] for reply in sessions.replies(path)] == ["r1"]


def test_known_types_hold_the_plan_list_and_the_survey_type():
    plan_list = {
        "assistant", "user", "cost-state", "api-request", "api-request-blob", "api-request-shape",
        "api-request-route", "attachment", "system", "last-prompt", "custom-title", "ai-title", "agent-name",
        "mode", "permission-mode", "file-history-snapshot", "file-history-delta", "atis-latch", "tools-used",
        "call-started", "queue-operation", "pr-link", "session-owner", "declined-call",
    }
    assert set(sessions.KNOWN_TYPES) == plan_list | set(sessions.SURVEY_TYPES)
    assert sessions.SURVEY_TYPES == ("fork-context-ref",)


def test_older_partial_copy_loses_without_error(tmp_path):
    low = sessions.replies(b.write_session(tmp_path, "s1", [b.reply("r1", tokens=(1, 5, 5, 2), at=1)]))
    high = sessions.replies(b.write_session(tmp_path, "s2", [b.reply("r1", tokens=(1, 5, 6, 9), at=1)]))
    for lists in ([low, high], [high, low]):
        merged = sessions.merge_replies(lists)
        assert len(merged) == 1
        assert (merged[0]["tokens_cache_write"], merged[0]["tokens_out"], merged[0]["file"]) == (6, 9, "s2.jsonl")


def test_crossed_counts_raise(tmp_path):
    one = sessions.replies(b.write_session(tmp_path, "s1", [b.reply("r1", tokens=(1, 5, 5, 9))]))
    two = sessions.replies(b.write_session(tmp_path, "s2", [b.reply("r1", tokens=(1, 5, 6, 2))]))
    with pytest.raises(sessions.UsageError, match=r"r1.*s1\.jsonl.*s2\.jsonl"):
        sessions.merge_replies([one, two])


def test_copies_with_different_answering_models_raise(tmp_path):
    one = sessions.replies(b.write_session(tmp_path, "s1", [b.reply("r1", served="model-a")]))
    two = sessions.replies(b.write_session(tmp_path, "s2", [b.reply("r1", served="model-b")]))
    with pytest.raises(sessions.UsageError, match=r"r1.*s1\.jsonl.*s2\.jsonl"):
        sessions.merge_replies([one, two])


def test_synthetic_record_adds_no_reply(tmp_path):
    path = b.write_session(tmp_path, "s1", [b.synthetic(at=1), b.reply("r1", at=2)])
    assert [reply["call_id"] for reply in sessions.replies(path)] == ["r1"]


def test_every_reply_id_is_in_the_merge_once(tmp_path):
    one = sessions.replies(b.write_session(tmp_path, "s1", [b.reply("r1"), b.reply("r2")]))
    two = sessions.replies(b.write_session(tmp_path, "s2", [b.reply("r2"), b.reply("r3")]))
    assert [reply["call_id"] for reply in sessions.merge_replies([one, two])] == ["r1", "r2", "r3"]


def test_no_marker_in_records_or_errors(tmp_path):
    good = b.write_session(tmp_path, "s1", [b.reply("r1"), b.result("tu1"), b.request_copy([])])
    assert b.MARKER not in json.dumps(sessions.replies(good))
    bad = b.reply("r2", tokens=(1, 1, 1, -4))
    with pytest.raises(sessions.UsageError) as caught:
        sessions.replies(b.write_session(tmp_path, "s2", [bad]))
    assert b.MARKER not in str(caught.value)


@pytest.mark.parametrize("order", [(0, 1), (1, 0)])
def test_copies_of_a_reply_keep_the_earliest_first_and_the_latest_last_timestamp(tmp_path, order):
    """Review of pull request 1942: the copy that is not kept must not narrow the reply's time, in either file order."""
    full = b.write_session(tmp_path, "full", [b.reply("r1", tokens=(1, 1, 1, 5), at=1), b.reply("r1", tokens=(1, 1, 1, 9), at=5)])
    part = b.write_session(tmp_path, "part", [b.reply("r1", tokens=(1, 1, 1, 9), at=9)])
    lists = [sessions.replies(full), sessions.replies(part)]
    before = json.dumps(lists)
    merged = sessions.merge_replies([lists[index] for index in order])
    assert (merged[0]["first_ts"], merged[0]["last_ts"], merged[0]["tokens_out"]) == (b.ts(1), b.ts(9), 9)
    assert merged[0]["file"] == ("full.jsonl", "part.jsonl")[order[0]]
    assert json.dumps(lists) == before
