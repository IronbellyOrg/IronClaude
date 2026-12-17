"""M5: where the tokens of a coordinator session go. Prints aggregate counts only (no message text)."""

from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path


def blocks(msg):
    c = msg.get("content")
    return c if isinstance(c, list) else []


def result_chars(b):
    c = b.get("content")
    if isinstance(c, str):
        return len(c)
    return sum(len(x.get("text", "")) for x in (c or []) if isinstance(x, dict))


def first_word(cmd: str) -> str:
    parts = cmd.strip().split()
    while parts and ("=" in parts[0] and not parts[0].startswith("-")):
        parts = parts[1:]
    return " ".join(parts[:2]) if parts else "?"


def profile(path: Path) -> dict:
    tot = Counter()
    names, bash_cmd = {}, {}
    chars_by_tool, calls_by_tool = Counter(), Counter()
    chars_by_cmd, calls_by_cmd = Counter(), Counter()
    turns = 0
    for line in path.open(errors="replace"):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        m = e.get("message") or {}
        if e.get("type") == "assistant":
            u = m.get("usage") or {}
            turns += 1
            tot["output"] += u.get("output_tokens", 0)
            tot["fresh_input"] += u.get("input_tokens", 0)
            tot["cache_write"] += u.get("cache_creation_input_tokens", 0)
            tot["cache_read"] += u.get("cache_read_input_tokens", 0)
            for b in blocks(m):
                if b.get("type") == "tool_use":
                    names[b["id"]] = b.get("name", "?")
                    if b.get("name") == "Bash":
                        bash_cmd[b["id"]] = first_word((b.get("input") or {}).get("command", ""))
        elif e.get("type") == "user":
            for b in blocks(m):
                if b.get("type") == "tool_result":
                    n = names.get(b.get("tool_use_id"), "?")
                    ch = result_chars(b)
                    chars_by_tool[n] += ch
                    calls_by_tool[n] += 1
                    if n == "Bash":
                        k = bash_cmd.get(b.get("tool_use_id"), "?")
                        chars_by_cmd[k] += ch
                        calls_by_cmd[k] += 1
    total_chars = sum(chars_by_tool.values()) or 1
    return {
        "file": path.name[:8], "assistant_turns": turns, "tokens": dict(tot),
        "cache_read_share_pct": round(100 * tot["cache_read"] / max(1, sum(tot.values())), 1),
        "tool_result_chars_total": total_chars,
        "approx_tool_result_tokens": total_chars // 4,
        "by_tool_pct": {k: [round(100 * v / total_chars, 1), calls_by_tool[k]] for k, v in chars_by_tool.most_common(8)},
        "top_bash_commands_by_output_pct": {k: [round(100 * v / total_chars, 1), calls_by_cmd[k], v // max(1, calls_by_cmd[k])]
                                            for k, v in chars_by_cmd.most_common(12)},
    }


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(json.dumps(profile(Path(p))))
