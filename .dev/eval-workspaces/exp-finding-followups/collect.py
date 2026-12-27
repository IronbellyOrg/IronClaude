"""Reply collector of the finding follow-ups experiment (issue 1674, part 5).

Reads the saved session record of one helper call, checks the call, writes its reply file; starts and sends nothing.
"""

import datetime
import json
import os
import pathlib
import re

import schema

TOKENS = {"input": "input_tokens", "cache_read": "cache_read_input_tokens",
          "cache_write": "cache_creation_input_tokens", "output": "output_tokens"}
PATTERN_KEY = {"Glob": "pattern", "Grep": "glob"}  # a Grep's own `pattern` is its search text and names no place
NO_RECORD = {"reply": "", "calls": [], "requested": "", "models": [], "tokens": dict.fromkeys(TOKENS, "missing"),
             "first_ts": "", "last_ts": ""}  # what a call that left no session record is collected from


def read_record(path):
    """Reply, served models, tokens and tool calls from the `assistant` lines of one record; times from every line."""
    lines = []
    for raw in pathlib.Path(path).read_text(encoding="utf-8", errors="replace").split("\n"):
        try:
            lines.append(json.loads(raw))
        except ValueError:
            pass  # an empty or cut-off line
    lines = [line for line in lines if isinstance(line, dict)]
    said = [line for line in lines if line.get("type") == "assistant" and isinstance(line.get("message"), dict)]
    last = said[-1]["message"].get("id") if said else None
    usage, texts, calls = {}, [], []
    for line in said:
        message = line["message"]
        if isinstance(message.get("usage"), dict):
            usage[message.get("id")] = message["usage"]  # every line of one id repeats its usage: the last one, once
        content = message.get("content")
        for block in [each for each in (content if isinstance(content, list) else []) if isinstance(each, dict)]:
            if block.get("type") == "text" and message.get("id") == last:
                texts.append(str(block.get("text", "")))
            elif block.get("type") == "tool_use":
                name = str(block.get("name", ""))
                given = block["input"] if isinstance(block.get("input"), dict) else {}
                where = given.get("file_path" if name == "Read" else "path") or ""
                calls.append((name, str(where), str(given.get(PATTERN_KEY.get(name, "")) or "")))
    stamps = [line["timestamp"] for line in lines if line.get("timestamp")]
    return {
        "reply": "\n".join(texts), "calls": calls, "requested": str(said[0].get("requestedModel") or "") if said else "",
        "models": sorted({str(line["message"]["model"]) for line in said if line["message"].get("model")}),
        "tokens": {key: sum(each.get(field) or 0 for each in usage.values()) if usage else "missing"
                   for key, field in TOKENS.items()},
        "first_ts": stamps[0] if stamps else "", "last_ts": stamps[-1] if stamps else "",
    }


def wall_seconds(first_ts, last_ts):
    """The seconds from the first time to the last, or the word `missing` when one of them is empty."""
    if not first_ts or not last_ts:
        return "missing"
    return (datetime.datetime.fromisoformat(last_ts) - datetime.datetime.fromisoformat(first_ts)).total_seconds()


def _inside(path, export):
    return path == export or path.startswith(export + os.sep)


def leak(calls, export, packet):
    """Empty text when every call is allowed, else the reason of the first call that is not."""
    export, packet = os.path.normpath(str(export)), os.path.normpath(str(packet))
    for name, path, pattern in calls:
        if name not in ("Read", "Grep", "Glob"):
            return f"tool {name}"  # the reach of any other tool cannot be checked
        if name != "Read" and not path:
            return "search with no path"
        where = os.path.normpath(path)
        if not os.path.isabs(where) or not (where == packet or _inside(where, export)):
            return "outside the export"
        absolute = pattern.startswith("/") and not _inside(os.path.normpath(pattern), export)
        if pattern.startswith("~") or ".." in pattern or absolute:
            return "outside the export"
    return ""


def collect_call(record_path, packet, export, out_dir, call_id, stage, role, model, list_key, id_key, wanted):
    """Check one call and write its reply file: (usage row, parsed reply or None). A failed call is recorded once."""
    if not re.fullmatch(r"[A-Za-z0-9._-]+", call_id) or "local" not in pathlib.PurePath(os.path.normpath(out_dir)).parts:
        raise ValueError(f"refused: call id {call_id!r} (letters, digits, . _ -) or reply folder {out_dir} (below `local`)")
    record = read_record(record_path) if record_path else NO_RECORD
    reply, parsed, reason = record["reply"], None, leak(record["calls"], export, packet)
    status = ("failed:no record" if not record_path else "failed:no reply" if not reply
              else "failed:served model" if record["models"] != [model]
              else f"failed:leak {reason}" if reason else "valid")
    if status == "valid":
        try:
            parsed = json.loads(reply)
        except ValueError:
            status = "failed:not JSON"
        else:
            entries = parsed.get(list_key) if isinstance(parsed, dict) else None
            if not isinstance(entries, list):
                status = f"failed:no {list_key} list"
            elif sorted(str(each.get(id_key)) for each in entries if isinstance(each, dict)) != sorted(map(str, wanted)):
                status = "failed:items"  # the ids of the entries that are objects are not the wanted ids, each once
    if reply:  # always from the record, never from an argument
        out = pathlib.Path(out_dir)
        out.mkdir(parents=True, exist_ok=True)
        part = out / f"{call_id}.json.part"
        try:
            part.unlink(missing_ok=True)  # a link left here would be written through
            part.write_bytes(reply.encode("utf-8"))
            part.replace(out / f"{call_id}.json")
        finally:
            part.unlink(missing_ok=True)
    row = schema.make_row(
        "usage", call_id=call_id, stage=stage, role=role, packet=pathlib.Path(packet).name, status=status,
        requested_model=record["requested"], served_model=",".join(record["models"]),
        first_ts=record["first_ts"], last_ts=record["last_ts"],
        **{f"{key}_tokens": count for key, count in record["tokens"].items()},
    )
    return row, parsed if status == "valid" else None


def load_reply(reply_path, record_path):
    """The parsed reply file; ValueError when its bytes are not the reply of that record."""
    data = pathlib.Path(reply_path).read_bytes()
    if data != read_record(record_path)["reply"].encode("utf-8"):
        raise ValueError(f"{reply_path} does not hold the reply of {record_path}")
    return json.loads(data)
