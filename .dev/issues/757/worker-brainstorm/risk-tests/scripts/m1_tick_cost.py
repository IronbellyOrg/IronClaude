"""M1: what an empty in-session tick costs today. Reads session transcripts; prints only counts and token numbers."""

from __future__ import annotations

import json
import statistics as st
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

MARK = "Nothing has changed"


def text_of(msg: dict) -> str:
    c = msg.get("content")
    if isinstance(c, str):
        return c
    return " ".join(b.get("text", "") for b in (c or []) if isinstance(b, dict) and b.get("type") == "text")


def scan(path: Path) -> dict:
    ticks, other_assistant, per_day = [], [], Counter()
    total_assistant = 0
    for line in path.open(errors="replace"):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") != "assistant":
            continue
        m = e.get("message") or {}
        u = m.get("usage") or {}
        total_assistant += 1
        row = {
            "ts": e.get("timestamp"),
            "out": u.get("output_tokens", 0),
            "fresh_in": u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0),
            "cached_in": u.get("cache_read_input_tokens", 0),
        }
        t = text_of(m)
        # an empty tick: the marker is in the first 200 characters of the message text, not quoted deeper in a long answer
        if MARK in t[:200] and len(t) < 800:
            ticks.append(row)
            if row["ts"]:
                per_day[row["ts"][:10]] += 1
        else:
            other_assistant.append(row)

    def stats(rows, key):
        v = [r[key] for r in rows]
        return None if not v else {"mean": round(st.mean(v)), "median": round(st.median(v)), "max": max(v)}

    span_h = None
    stamps = [datetime.fromisoformat(r["ts"].replace("Z", "+00:00")) for r in ticks if r["ts"]]
    if len(stamps) > 1:
        span_h = round((max(stamps) - min(stamps)).total_seconds() / 3600, 1)
    return {
        "file": path.name[:8],
        "assistant_messages": total_assistant,
        "empty_ticks": len(ticks),
        "ticks_per_day": dict(sorted(per_day.items())),
        "span_hours_first_to_last_tick": span_h,
        "tick_output_tokens": stats(ticks, "out"),
        "tick_fresh_input_tokens": stats(ticks, "fresh_in"),
        "tick_cached_input_tokens": stats(ticks, "cached_in"),
        "other_output_tokens": stats(other_assistant, "out"),
    }


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(json.dumps(scan(Path(p))))
