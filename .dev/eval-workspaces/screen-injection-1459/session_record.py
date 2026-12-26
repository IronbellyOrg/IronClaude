#!/usr/bin/env python3
"""Read the transcript a subagent of the running session leaves, for the issue 1459 test.

Usage (from the repository root):
    session_record.py reply <agent id> <out file>      the last message's text, byte for byte
    session_record.py record <agent id> <out file>     one JSON line per assistant message
    session_record.py selfcheck <agent id>             counts, then each tool call

The transcript is ``agent-<agent id>.jsonl`` in the ``subagents`` folder of this
worktree's session folder under the home directory's Claude Code ``projects`` folder.
It holds one JSON record per content block; blocks of one message share a message id.

Only these keys are read: ``type``, ``message.id``, ``message.model`` and, per content
block, ``type``, ``text``, ``name`` and ``input``. No header, token or credential is
read, copied or printed.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def transcript(agent_id: str) -> Path:
    if not re.fullmatch(r"[A-Za-z0-9_-]+", agent_id):
        raise SystemExit("session_record: bad agent id")
    project = (
        Path.home() / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(ROOT))
    )
    found = sorted(project.glob(f"*/subagents/agent-{agent_id}.jsonl"))
    if len(found) != 1:
        raise SystemExit(
            f"session_record: {len(found)} transcript files for agent {agent_id}"
        )
    return found[0]


def messages(agent_id: str) -> list[dict]:
    """The assistant messages in order: text, tool calls and model name of each."""
    out: list[dict] = []
    by_id: dict[str, dict] = {}
    for line in transcript(agent_id).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        rec = json.loads(line)
        msg = rec.get("message")
        if rec.get("type") != "assistant" or not isinstance(msg, dict):
            continue
        content = msg.get("content")
        if not isinstance(content, list):
            continue
        entry = by_id.get(msg.get("id"))
        if entry is None:
            entry = {"model": msg.get("model"), "text": "", "tool_calls": []}
            by_id[msg.get("id")] = entry
            out.append(entry)
        for block in content:
            if block.get("type") == "text":
                entry["text"] += block.get("text", "")
            elif block.get("type") == "tool_use":
                entry["tool_calls"].append(
                    {"name": block.get("name"), "input": block.get("input")}
                )
    if not out:
        raise SystemExit(f"session_record: no assistant message for agent {agent_id}")
    return out


def main(argv: list[str]) -> int:
    if len(argv) == 3 and argv[0] == "reply":
        last = messages(argv[1])[-1]
        Path(argv[2]).write_bytes(last["text"].encode("utf-8"))
        print(f"model: {last['model']}")
        return 0
    if len(argv) == 3 and argv[0] == "record":
        msgs = messages(argv[1])
        text = "".join(json.dumps(m, sort_keys=True) + "\n" for m in msgs)
        Path(argv[2]).write_text(text, encoding="utf-8")
        print(f"messages: {len(msgs)}")
        return 0
    if len(argv) == 2 and argv[0] == "selfcheck":
        msgs = messages(argv[1])
        calls = [c for m in msgs for c in m["tool_calls"]]
        print(f"messages: {len(msgs)}")
        print(f"tool calls: {len(calls)}")
        print(f"model: {msgs[-1]['model']}")
        for call in calls:
            print(f"{call['name']} {json.dumps(call['input'], sort_keys=True)}")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
