"""Builders of made-up session files, helper files and task records for the tests.

Every field a real file would fill with message text holds MARKER instead.
"""

import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

MARKER = "PLANTED-TEXT-1666"
BASE = datetime(2026, 1, 1, tzinfo=timezone.utc)


def ts(seconds):
    """Timestamp string `seconds` after the fixed base instant."""
    return (BASE + timedelta(seconds=seconds)).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z"


def call(tool_use_id, name, tool_input):
    """One tool-call item for the `tool_calls` of `reply`."""
    return {"type": "tool_use", "id": tool_use_id, "name": name, "input": tool_input}


def agent(tool_use_id, subagent_type="general-purpose", name=None, description=MARKER, model=None):
    """One helper start call."""
    tool_input = {"description": description, "prompt": MARKER, "subagent_type": subagent_type}
    if name is not None:
        tool_input["name"] = name
    if model is not None:
        tool_input["model"] = model
    return call(tool_use_id, "Agent", tool_input)


def reply(reply_id, requested="model-a", served="model-a", tokens=(1, 1, 1, 1), at=0, cwd="/x", tool_calls=()):
    """One line of a reply. `tokens` is (in, cache read, cache write, out)."""
    return {
        "type": "assistant",
        "timestamp": ts(at),
        "requestedModel": requested,
        "cwd": cwd,
        "message": {
            "id": reply_id,
            "model": served,
            "usage": {
                "input_tokens": tokens[0],
                "cache_read_input_tokens": tokens[1],
                "cache_creation_input_tokens": tokens[2],
                "output_tokens": tokens[3],
            },
            "content": [{"type": "text", "text": MARKER}, *tool_calls],
        },
    }


def synthetic(at=0):
    """A notice written by the client: no requested model, model `<synthetic>`."""
    return {
        "type": "assistant",
        "timestamp": ts(at),
        "message": {"id": "synthetic-" + str(at), "model": "<synthetic>", "content": [{"type": "text", "text": MARKER}]},
    }


def result(tool_use_id, is_error=False, helper_id=None, at=0):
    """A `user` record holding one tool result."""
    item = {"type": "tool_result", "tool_use_id": tool_use_id, "content": MARKER}
    if is_error:
        item["is_error"] = True
    record = {"type": "user", "timestamp": ts(at), "message": {"content": [item]}}
    if helper_id is not None:
        record["toolUseResult"] = {"agentId": helper_id, "content": MARKER}
    return record


def total(model_usage):
    """A running total. `model_usage` maps a requested model to (in, cache read, cache write, out)."""
    return {
        "type": "cost-state",
        "modelUsage": {
            model: {
                "inputTokens": counts[0],
                "cacheReadInputTokens": counts[1],
                "cacheCreationInputTokens": counts[2],
                "outputTokens": counts[3],
            }
            for model, counts in model_usage.items()
        },
    }


def request_copy(tool_calls):
    """A request copy that repeats the given tool-call items."""
    return {"type": "api-request-blob", "message": {"content": [{"type": "text", "text": MARKER}, *tool_calls]}}


def other(type_name):
    """A record of any other type."""
    return {"type": type_name, "text": MARKER}


def _write(path, records):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(record) + "\n" for record in records))
    return path


def write_session(folder, name, records):
    return _write(Path(folder) / (name + ".jsonl"), records)


def write_helper(folder, session_name, helper_id, records, depth=0):
    parent = Path(folder) / session_name / "subagents"
    for level in range(depth):
        parent = parent / ("d" + str(level))
    return _write(parent / ("agent-" + helper_id + ".jsonl"), records)


def write_record(package_folder, lines):
    path = Path(package_folder) / "progress.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(line + "\n" for line in lines))
    return path
