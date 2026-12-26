"""Helper files at any depth, helper links and one row per helper call (Task 5)."""

import importlib.util
from pathlib import Path

import builders as b
import pytest
from expcost import sessions

SCHEMA = Path(__file__).resolve().parents[2] / "exp-finding-followups" / "schema.py"


def _package(tmp_path):
    """A main session that starts h1 (a review) and h2; h1 starts h3; h4 has no start call; h5 has no reply."""
    session = b.write_session(tmp_path, "s", [
        b.reply("m1", at=0, tool_calls=[b.agent("a1", subagent_type="reflect-reviewer"), b.agent("a2")]),
        b.result("a1", helper_id="h1", at=40),
        b.result("a2", helper_id="h2", at=41),
        b.reply("m2", at=50, tool_calls=[b.agent("a5")]),
        b.result("a5", helper_id="h5", at=51),
    ])
    b.write_helper(tmp_path, "s", "h1", [
        b.reply("r1", requested="model-a", served="model-b", tokens=(1, 2, 3, 4), at=10, tool_calls=[b.agent("a3")]),
        b.result("a3", helper_id="h3", at=20),
        b.reply("r2", requested="model-a", served="model-a", tokens=(10, 20, 30, 40), at=30),
    ])
    b.write_helper(tmp_path, "s", "h2", [b.reply("r3", tokens=(5, 5, 5, 5), at=12)])
    b.write_helper(tmp_path, "s", "h3", [b.reply("r4", tokens=(7, 0, 0, 1), at=15)], depth=2)
    b.write_helper(tmp_path, "s", "h4", [b.reply("r5", tokens=(2, 2, 2, 2), at=5)])
    b.write_helper(tmp_path, "s", "h5", [b.other("mode")])
    return session


def _rows(tmp_path):
    return {row["call_id"]: row for row in sessions.helper_calls(_package(tmp_path))}


def test_helper_file_two_folders_below_subagents_is_found(tmp_path):
    session = _package(tmp_path)
    files = sessions.helper_files(session)
    assert set(files) == {"h1", "h2", "h3", "h4", "h5"}
    assert files["h3"] == tmp_path / "s" / "subagents" / "d0" / "d1" / "agent-h3.jsonl"


def test_start_call_with_no_helper_file_raises_missing_helper(tmp_path):
    session = b.write_session(tmp_path, "s", [
        b.reply("m1", tool_calls=[b.agent("a1")]),
        b.result("a1", helper_id="gone"),
    ])
    with pytest.raises(sessions.MissingHelper) as error:
        sessions.helper_calls(session)
    assert "gone" in str(error.value)
    assert b.MARKER not in str(error.value)


def test_helper_links_keep_ids_and_a_boolean_only(tmp_path):
    links = sessions.helper_links(_package(tmp_path))
    assert links == {
        "h1": {"tool_use_id": "a1", "reply_id": "m1", "ts": b.ts(0), "is_review": True},
        "h2": {"tool_use_id": "a2", "reply_id": "m1", "ts": b.ts(0), "is_review": False},
        "h5": {"tool_use_id": "a5", "reply_id": "m2", "ts": b.ts(50), "is_review": False},
    }


def test_helper_started_by_a_helper_names_its_parent(tmp_path):
    rows = _rows(tmp_path)
    assert rows["h3"]["parent"] == "h1"
    assert rows["h3"]["start_reply_id"] == "r1"
    assert rows["h1"]["parent"] is None
    assert rows["h1"]["start_reply_id"] == "m1"


def test_one_row_per_helper_with_sums_models_and_time(tmp_path):
    rows = _rows(tmp_path)
    assert set(rows) == {"h1", "h2", "h3", "h4", "h5"}
    assert rows["h1"] == {
        "call_id": "h1", "parent": None, "start_reply_id": "m1",
        "requested_model": "model-a", "served_model": "model-a,model-b",
        "tokens_in": 11, "tokens_cache_read": 22, "tokens_cache_write": 33, "tokens_out": 44,
        "first_ts": b.ts(10), "last_ts": b.ts(30), "wall_s": 20.0, "is_review": True, "status": "ok",
    }
    assert rows["h2"]["is_review"] is False


def test_helper_file_with_no_start_call_is_unlinked(tmp_path):
    row = _rows(tmp_path)["h4"]
    assert row["parent"] == "unlinked"
    assert row["start_reply_id"] is None
    assert row["tokens_in"] == 2


def test_helper_file_with_no_reply_has_status_no_replies_and_zero_sums(tmp_path):
    row = _rows(tmp_path)["h5"]
    assert row["status"] == "no_replies"
    assert [row[name] for name in sessions.TOKEN_NAMES] == [0, 0, 0, 0]
    assert row["parent"] is None


def test_usage_row_has_exactly_the_issue_1674_fields(tmp_path):
    spec = importlib.util.spec_from_file_location("followups_schema", SCHEMA)
    schema = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(schema)
    usage = sessions.as_usage_row(_rows(tmp_path)["h1"])
    assert tuple(usage) == schema.USAGE_FIELDS
    for field in schema.USAGE_FIELDS:
        if field in ("stage", "role", "packet"):
            assert usage[field] == ""
        else:
            assert usage[field] not in ("", None)
    assert (usage["input_tokens"], usage["cache_read_tokens"], usage["cache_write_tokens"], usage["output_tokens"]) == (11, 22, 33, 44)


@pytest.mark.parametrize("start, expected", [
    (b.agent("a1", subagent_type="reflect-reviewer"), True),
    (b.agent("a1", name="Review task 4"), True),
    (b.agent("a1", description="code review of the diff"), True),
    (b.agent("a1", name="lookup"), False),
    (b.agent("a1", description="preview the file"), False),
])
def test_is_review(tmp_path, start, expected):
    session = b.write_session(tmp_path, "s", [b.reply("m1", tool_calls=[start]), b.result("a1", helper_id="h1")])
    assert sessions.helper_links(session)["h1"]["is_review"] is expected


def test_a_later_start_call_that_names_the_same_helper_keeps_the_first(tmp_path):
    """Review of pull request 1942: a helper that is continued keeps the reply and the review flag of its first start call."""
    session = b.write_session(tmp_path, "s", [
        b.reply("m1", at=0, tool_calls=[b.agent("a1", subagent_type="reflect-reviewer")]), b.result("a1", helper_id="h1", at=5),
        b.reply("m2", at=10, tool_calls=[b.agent("a2")]), b.result("a2", helper_id="h1", at=15),
    ])
    assert sessions.helper_links(session) == {"h1": {"tool_use_id": "a1", "reply_id": "m1", "ts": b.ts(0), "is_review": True}}
