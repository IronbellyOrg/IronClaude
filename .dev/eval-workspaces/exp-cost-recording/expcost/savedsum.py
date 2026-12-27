"""The sum of a session's saved replies, computed apart from the recorder.

The recorder rule compares the recorder's sum with this one, so this module reads the files itself and imports
nothing from `expcost`. Errors name the file, the line and a reply id, never text.
"""

import json
from pathlib import Path

# (output name, name in a reply's usage)
_COUNTS = (
    ("tokens_in", "input_tokens"),
    ("tokens_cache_read", "cache_read_input_tokens"),
    ("tokens_cache_write", "cache_creation_input_tokens"),
    ("tokens_out", "output_tokens"),
)


class SavedSumError(Exception):
    """A file this sum refuses."""


def _last_lines(path):
    """Reply id -> (requested model, four counts) from the last line of each reply in one file."""
    found = {}
    with open(path, "rb") as handle:
        for number, line in enumerate(handle, 1):
            where = f"{path.name}:{number}"
            try:
                record = json.loads(line.decode("utf-8"))
            except ValueError:
                raise SavedSumError(f"{where}: line is not valid JSON") from None
            if not isinstance(record, dict):
                raise SavedSumError(f"{where}: record is not a mapping")
            if record.get("type") != "assistant":
                continue
            message = record.get("message")
            if not isinstance(message, dict):
                raise SavedSumError(f"{where}: reply line has no message")
            if message.get("model") == "<synthetic>":
                continue
            reply_id, model, usage = message.get("id"), record.get("requestedModel"), message.get("usage")
            if not (isinstance(reply_id, str) and reply_id and isinstance(model, str) and model):
                raise SavedSumError(f"{where}: reply line has no id or requested model")
            counts = [usage.get(name) if isinstance(usage, dict) else None for _, name in _COUNTS]
            if any(type(value) is not int or value < 0 for value in counts):
                raise SavedSumError(f"{where}: reply line lacks a count")
            found[reply_id] = (model, counts)
    return found


def saved_sum(session_path):
    """Requested model -> token kind -> sum over every reply id of the session and helper files, each id once."""
    session_path = Path(session_path)
    helpers = sorted((session_path.with_suffix("") / "subagents").rglob("agent-*.jsonl"))
    copies = {}
    for path in (session_path, *helpers):
        for reply_id, copy in _last_lines(path).items():
            copies.setdefault(reply_id, []).append(copy)
    sums = {}
    for reply_id, found in copies.items():
        model = found[0][0]
        counts = [max(column) for column in zip(*(c for _, c in found))]
        if any(other != model for other, _ in found) or all(c != counts for _, c in found):
            raise SavedSumError(f"reply {reply_id}: its copies name different models or have crossed counts")
        per_model = sums.setdefault(model, dict.fromkeys((name for name, _ in _COUNTS), 0))
        for (name, _), value in zip(_COUNTS, counts):
            per_model[name] += value
    return sums
