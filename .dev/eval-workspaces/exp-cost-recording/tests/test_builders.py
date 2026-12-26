"""Tests for the builders of made-up session files."""

import json

import builders as b


def lines(path):
    return [json.loads(line) for line in path.read_text().splitlines()]


def test_write_helper_depth_two(tmp_path):
    path = b.write_helper(tmp_path, "s1", "h1", [b.reply("r1")], depth=2)
    assert path.name == "agent-h1.jsonl"
    assert path.parent.parent.parent == tmp_path / "s1" / "subagents"
    assert path.exists()


def test_every_line_of_every_built_file_is_json(tmp_path):
    call = b.call("tu1", "Bash", {"command": "ls"})
    records = [
        b.reply("r1", tool_calls=[call]),
        b.result("tu1"),
        b.total({"model-a": (1, 2, 3, 4)}),
        b.request_copy([call]),
        b.other("system"),
    ]
    session = b.write_session(tmp_path, "s1", records)
    helper = b.write_helper(tmp_path, "s1", "h1", records, depth=0)
    record = b.write_record(tmp_path / "pkg-a", ["T1: start sha=" + "0" * 40])
    assert len(lines(session)) == 5
    assert len(lines(helper)) == 5
    assert helper.parent == tmp_path / "s1" / "subagents"
    assert record.name == "progress.md"
    assert record.read_text() == "T1: start sha=" + "0" * 40 + "\n"


def test_result_error_and_helper_id():
    rec = b.result("tu1", is_error=True, helper_id="h9")
    item = rec["message"]["content"][0]
    assert rec["type"] == "user"
    assert item["type"] == "tool_result"
    assert item["tool_use_id"] == "tu1"
    assert item["is_error"] is True
    assert rec["toolUseResult"]["agentId"] == "h9"
    assert "toolUseResult" not in b.result("tu2")


def test_request_copy_type_and_marker():
    call = b.call("tu1", "Bash", {"command": "ls"})
    rec = b.request_copy([call])
    assert rec["type"] == "api-request-blob"
    assert call in rec["message"]["content"]
    assert b.MARKER == "PLANTED-TEXT-1666"
    assert b.MARKER in json.dumps(rec)


def test_reply_shape():
    rec = b.reply("r1", requested="m-req", served="m-srv", tokens=(1, 2, 3, 4), at=5, cwd="/x")
    assert rec["type"] == "assistant"
    assert rec["timestamp"] == b.ts(5)
    assert rec["requestedModel"] == "m-req"
    assert rec["cwd"] == "/x"
    assert rec["message"]["id"] == "r1"
    assert rec["message"]["model"] == "m-srv"
    assert rec["message"]["usage"] == {
        "input_tokens": 1,
        "cache_read_input_tokens": 2,
        "cache_creation_input_tokens": 3,
        "output_tokens": 4,
    }
    assert b.MARKER in json.dumps(rec)


def test_total_and_agent_start():
    rec = b.total({"model-a": (1, 2, 3, 4)})
    assert rec["type"] == "cost-state"
    assert "timestamp" not in rec
    assert rec["modelUsage"]["model-a"] == {
        "inputTokens": 1,
        "cacheReadInputTokens": 2,
        "cacheCreationInputTokens": 3,
        "outputTokens": 4,
    }
    start = b.agent("tu5", subagent_type="reflect-reviewer")
    assert start["name"] == "Agent"
    assert start["input"]["prompt"] == b.MARKER
    assert start["input"]["subagent_type"] == "reflect-reviewer"
