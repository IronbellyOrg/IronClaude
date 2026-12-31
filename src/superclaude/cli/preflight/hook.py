"""The hook route: the app hands a typed ``/sc:troubleshoot`` text to the preflight.

The reply only adds context. It never holds ``decision``, so it never blocks the
typed command, and it holds none of the typed text.
"""

from __future__ import annotations

import json
from collections.abc import Mapping
from typing import BinaryIO

from superclaude.cli.preflight import runner

MAX_INPUT_BYTES = 1_048_576
EVENT = "UserPromptExpansion"
MARKER = "SC:PREFLIGHT "


def _skip_reason(words: list[str]) -> str | None:
    """Why nothing is sent for this command line; the first match wins."""
    if any(word == "--type" or word.startswith("--type=") for word in words):
        return "type_given"
    if "--no-mcp" in words:
        return "no_mcp"
    if "--unattended" in words:
        return "unattended"
    return None


def _typed_text(raw: bytes) -> str | None:
    """The text after a typed ``/sc:troubleshoot``, or None for anything else."""
    try:
        event = json.loads(raw)
    except (ValueError, RecursionError):
        return None
    wanted = {
        "hook_event_name": EVENT,
        "expansion_type": "slash_command",
        "command_name": "sc:troubleshoot",
    }
    if not isinstance(event, dict) or any(
        event.get(key) != value for key, value in wanted.items()
    ):
        return None
    args = event.get("command_args")
    return args if isinstance(args, str) else None


def reply(stream: BinaryIO, *, env: Mapping[str, str], send: runner.Send) -> str | None:
    """The hook's reply line for the input on ``stream``, or None for no reply."""
    raw = stream.read(MAX_INPUT_BYTES + 1)
    if len(raw) > MAX_INPUT_BYTES:  # not parsed
        result = runner.fallback("too_long")
    else:
        args = _typed_text(raw)
        if args is None:
            return None
        reason = _skip_reason(args.split())
        if reason:
            result = runner.fallback(reason)
        else:
            try:
                result = runner.run(args.strip(), env=env, send=send)
            except Exception:  # a fault is reported, never raised into the app
                result = runner.error("internal", "unknown")
    context = MARKER + json.dumps(result, separators=(",", ":"))
    output = {"hookEventName": EVENT, "additionalContext": context}
    return json.dumps({"hookSpecificOutput": output}, separators=(",", ":"))
