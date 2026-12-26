"""Tests for the survey of session files: every count against a hand-counted value."""

import json

import builders as b
from expcost import survey


def build(tmp_path):
    """One project folder with one session file and two helper files."""
    project = tmp_path / "-home-x-IronClaude-demo"
    bash = b.call("tu1", "Bash", {"command": "echo x >> /p/pkg/progress.md"})
    edit = b.call("tu2", "Edit", {"file_path": "/p/pkg/progress.md", "old_string": b.MARKER, "new_string": b.MARKER})
    write = b.call("tu3", "Write", {"file_path": "/p/pkg/progress.md", "content": b.MARKER})
    read = b.call("tu4", "Bash", {"command": "ls /p"})
    start_a = b.agent("tu5")
    start_b = b.agent("tu6")
    no_usage = b.reply("r4", at=4)
    del no_usage["message"]["usage"]["output_tokens"]
    main = [
        b.reply("r1", at=1, tool_calls=[bash, edit]),
        b.reply("r1", at=2, tool_calls=[write, read]),
        b.reply("r2", at=3, tool_calls=[start_a, start_b]),
        no_usage,
        b.synthetic(at=5),
        b.result("tu1"),
        b.result("tu2", is_error=True),
        b.result("tu5", helper_id="h1"),
        b.result("tu6", helper_id="h-missing"),
        b.total({"model-a": (1, 2, 3, 4)}),
        {"type": "cost-state"},
        b.request_copy([bash]),
        b.other("system"),
        b.other("brand-new-type"),
    ]
    session = b.write_session(project, "s1", main)
    with session.open("a") as handle:
        handle.write("{not json\n")
    b.write_helper(project, "s1", "h1", [b.reply("r9", at=6)], depth=1)
    b.write_helper(project, "s1", "h2", [b.other("mode")], depth=0)
    other_project = tmp_path / "-home-x-OtherRepo"
    b.write_session(other_project, "s9", [b.reply("r1")])
    return tmp_path


def test_counts_match_hand_count(tmp_path):
    root = build(tmp_path)
    paths = survey.session_paths(root)
    assert sorted(p.name for p in paths) == ["agent-h1.jsonl", "agent-h2.jsonl", "s1.jsonl"]
    counts = survey.survey(paths)
    assert counts["files"] == 3
    assert counts["session_files"] == 1
    assert counts["bad_json_lines"] == 1
    assert counts["by_type"] == {
        "assistant": 6,
        "user": 4,
        "cost-state": 2,
        "api-request-blob": 1,
        "system": 1,
        "brand-new-type": 1,
        "mode": 1,
    }
    assert counts["unknown_types"] == {"brand-new-type": 1}
    assert counts["unknown_types_with_usage"] == {}
    assert counts["assistant"] == {
        "records": 6,
        "timestamp": 6,
        "requestedModel": 5,
        "cwd": 5,
        "message.id": 6,
        "usage_all_four": 4,
        "synthetic": 1,
        "non_synthetic": 5,
        "non_synthetic_complete": 4,
    }
    assert counts["user_tool_result"] == 4
    assert counts["user_tool_result_error"] == 1
    assert counts["user_with_agentId"] == 2
    assert counts["helper_ids"] == 2
    assert counts["helper_ids_with_file"] == 1
    assert counts["cost_state_with_modelUsage"] == 1
    assert counts["progress_writes"] == {
        "Bash": {"ok": 1, "error": 0, "none": 0},
        "Edit": {"ok": 0, "error": 1, "none": 0},
        "Write": {"ok": 0, "error": 0, "none": 1},
    }


def test_blank_line_counts_as_not_valid_json(tmp_path):
    session = b.write_session(tmp_path / "IronClaude", "s1", [b.other("mode")])
    with session.open("a") as handle:
        handle.write("\n")
    assert survey.survey([session])["bad_json_lines"] == 1


def test_unknown_type_with_usage_is_reported(tmp_path):
    project = tmp_path / "IronClaude"
    record = {"type": "second-reply-kind", "message": {"usage": {"input_tokens": 1}}}
    b.write_session(project, "s1", [record])
    counts = survey.survey(survey.session_paths(tmp_path))
    assert counts["unknown_types_with_usage"] == {"second-reply-kind": 1}


def test_limit_takes_newest_sessions(tmp_path):
    import os

    project = tmp_path / "IronClaude"
    old = b.write_session(project, "old", [b.reply("r1")])
    new = b.write_session(project, "new", [b.reply("r2")])
    os.utime(old, (1000, 1000))
    os.utime(new, (2000, 2000))
    assert [p.name for p in survey.session_paths(tmp_path, limit=1)] == ["new.jsonl"]


def test_output_holds_no_text_and_no_copy(tmp_path, capsys):
    root = build(tmp_path)
    before = sorted(str(p) for p in root.rglob("*"))
    assert survey.main([str(root)]) == 0
    out = capsys.readouterr().out
    assert b.MARKER not in out
    assert b.MARKER not in json.dumps(survey.survey(survey.session_paths(root)))
    assert sorted(str(p) for p in root.rglob("*")) == before


def test_no_session_file_is_an_error_exit(tmp_path, capsys):
    assert survey.main([str(tmp_path)]) == 2
    assert "no session file" in capsys.readouterr().out
