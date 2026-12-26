"""Survey of saved session files: counts only, no value of any text field.

Run from the experiment root: python -m expcost.survey <projects folder> [--limit N]
"""

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

from expcost.sessions import KNOWN_TYPES

REPO_NAME = "IronClaude"
COUNT_NAMES = ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")
PROGRESS = re.compile(r"progress\.md(?![\w.-])")


def helper_paths(session_path):
    """Every helper file under `<session>/subagents/`, at any depth."""
    folder = Path(session_path).with_suffix("") / "subagents"
    return sorted(folder.rglob("agent-*.jsonl")) if folder.is_dir() else []


def session_paths(projects_folder, limit=None, name=REPO_NAME):
    """Session files of the project folders whose name holds `name`, newest first, each followed by its helper files."""
    sessions = [
        path
        for folder in Path(projects_folder).iterdir()
        if folder.is_dir() and name in folder.name
        for path in folder.glob("*.jsonl")
    ]
    sessions.sort(key=lambda path: path.stat().st_mtime, reverse=True)
    paths = []
    for session in sessions[:limit]:
        paths.append(session)
        paths.extend(helper_paths(session))
    return paths


def _items(record, kind):
    message = record.get("message")
    content = message.get("content") if isinstance(message, dict) else None
    if not isinstance(content, list):
        return []
    return [item for item in content if isinstance(item, dict) and item.get("type") == kind]


def _names_progress(call):
    tool_input = call.get("input") if isinstance(call.get("input"), dict) else {}
    if call.get("name") == "Bash":
        return bool(PROGRESS.search(str(tool_input.get("command", ""))))
    return bool(PROGRESS.search(str(tool_input.get("file_path", ""))) and str(tool_input.get("file_path")).endswith("progress.md"))


def survey(paths):
    """Counts over the given session files and helper files."""
    paths = [Path(path) for path in paths]
    helper_files = {path.name[len("agent-"):-len(".jsonl")] for path in paths if path.name.startswith("agent-")}
    by_type = Counter()
    unknown_with_usage = Counter()
    assistant = Counter()
    counts = Counter()
    helper_ids = set()
    writes = {tool: {"ok": 0, "error": 0, "none": 0} for tool in ("Bash", "Edit", "Write")}
    for path in paths:
        calls = {}
        results = {}
        with path.open(encoding="utf-8", errors="replace") as handle:
            for line in handle:
                try:
                    record = json.loads(line)
                except ValueError:
                    counts["bad_json_lines"] += 1
                    continue
                kind = record.get("type") if isinstance(record, dict) else None
                kind = kind if isinstance(kind, str) else "(no type)"
                by_type[kind] += 1
                message = record.get("message") if isinstance(record, dict) else None
                message = message if isinstance(message, dict) else {}
                if kind not in KNOWN_TYPES and "usage" in message:
                    unknown_with_usage[kind] += 1
                if kind == "assistant":
                    usage = message.get("usage") if isinstance(message.get("usage"), dict) else {}
                    synthetic = message.get("model") == "<synthetic>"
                    has = {
                        "timestamp": "timestamp" in record,
                        "requestedModel": "requestedModel" in record,
                        "cwd": "cwd" in record,
                        "message.id": "id" in message,
                        "usage_all_four": all(name in usage for name in COUNT_NAMES),
                    }
                    assistant["records"] += 1
                    for name, present in has.items():
                        assistant[name] += present
                    assistant["synthetic"] += synthetic
                    assistant["non_synthetic"] += not synthetic
                    assistant["non_synthetic_complete"] += not synthetic and all(
                        has[name] for name in ("timestamp", "requestedModel", "message.id", "usage_all_four")
                    )
                    for call in _items(record, "tool_use"):
                        if call.get("name") in writes and _names_progress(call):
                            calls[call.get("id")] = call.get("name")
                elif kind == "user":
                    items = _items(record, "tool_result")
                    counts["user_tool_result"] += bool(items)
                    counts["user_tool_result_error"] += any(item.get("is_error") is True for item in items)
                    for item in items:
                        results[item.get("tool_use_id")] = "error" if item.get("is_error") is True else "ok"
                    helper = record.get("toolUseResult")
                    if isinstance(helper, dict) and isinstance(helper.get("agentId"), str):
                        counts["user_with_agentId"] += 1
                        helper_ids.add(helper["agentId"])
                elif kind == "cost-state":
                    counts["cost_state_with_modelUsage"] += isinstance(record.get("modelUsage"), dict)
        for call_id, tool in calls.items():
            writes[tool][results.get(call_id, "none")] += 1
    return {
        "files": len(paths),
        "session_files": sum(1 for path in paths if not path.name.startswith("agent-")),
        "bad_json_lines": counts["bad_json_lines"],
        "by_type": dict(by_type),
        "unknown_types": {kind: n for kind, n in by_type.items() if kind not in KNOWN_TYPES},
        "unknown_types_with_usage": dict(unknown_with_usage),
        "assistant": {
            name: assistant[name]
            for name in ("records", "timestamp", "requestedModel", "cwd", "message.id", "usage_all_four",
                         "synthetic", "non_synthetic", "non_synthetic_complete")
        },
        "user_tool_result": counts["user_tool_result"],
        "user_tool_result_error": counts["user_tool_result_error"],
        "user_with_agentId": counts["user_with_agentId"],
        "helper_ids": len(helper_ids),
        "helper_ids_with_file": len(helper_ids & helper_files),
        "cost_state_with_modelUsage": counts["cost_state_with_modelUsage"],
        "progress_writes": writes,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder")
    parser.add_argument("--limit", type=int, default=None)
    args = parser.parse_args(argv)
    paths = session_paths(args.folder, limit=args.limit)
    if not paths:
        print("no session file found")
        return 2
    for name, value in survey(paths).items():
        print(name + ": " + json.dumps(value, sort_keys=True))
    return 0


if __name__ == "__main__":
    sys.exit(main())
