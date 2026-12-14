"""M6: (a) what idle gap makes the prompt cache expire, (b) how many later turns re-read a token that enters the conversation
(R in the token-saving debate). Reads token counts, timestamps and sizes only; prints aggregates."""

from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

BUCKETS = [(0, 1, "<1 min"), (1, 5, "1-5 min"), (5, 10, "5-10 min"), (10, 30, "10-30 min"), (30, 60, "30-60 min"), (60, 1e9, ">60 min")]


def ts(e):
    t = e.get("timestamp")
    return datetime.fromisoformat(t.replace("Z", "+00:00")) if t else None


def blocks(m):
    c = m.get("content")
    return c if isinstance(c, list) else []


def rchars(b):
    c = b.get("content")
    return len(c) if isinstance(c, str) else sum(len(x.get("text", "")) for x in (c or []) if isinstance(x, dict))


def run(path: Path) -> dict:
    turns, tool_at = [], []  # turns: (time, create, read, output); tool_at: (turn index, tokens)
    names = {}
    for line in path.open(errors="replace"):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("isSidechain"):
            continue
        m = e.get("message") or {}
        if e.get("type") == "assistant":
            u = m.get("usage") or {}
            turns.append((ts(e), u.get("cache_creation_input_tokens", 0), u.get("cache_read_input_tokens", 0), u.get("output_tokens", 0)))
        elif e.get("type") == "user" and turns:
            for b in blocks(m):
                if b.get("type") == "tool_result":
                    tool_at.append((len(turns), rchars(b) / 4))
    # (a) gap before each turn vs a big cache write
    gap_n, gap_big = Counter(), Counter()
    big = 0
    for i in range(1, len(turns)):
        if not (turns[i][0] and turns[i - 1][0]):
            continue
        gap = (turns[i][0] - turns[i - 1][0]).total_seconds() / 60
        label = next(l for lo, hi, l in BUCKETS if lo <= gap < hi)
        gap_n[label] += 1
        if turns[i][1] > 100_000:
            gap_big[label] += 1
            big += 1
    # (b) context resets: a turn whose cache_read falls below 60 percent of the previous turn's (compaction or a new conversation)
    resets = [0]
    for i in range(1, len(turns)):
        prev = turns[i - 1][2] + turns[i - 1][1]
        if prev > 50_000 and turns[i][2] < 0.6 * prev:
            resets.append(i)
    resets.append(len(turns))
    def next_reset(i):
        for r in resets:
            if r > i:
                return r
        return len(turns)
    num = den = 0.0
    for idx, tok in tool_at:
        num += tok * (next_reset(idx) - idx)
        den += tok
    created = sum(t[1] for t in turns)
    return {
        "file": path.name[:8], "turns": len(turns),
        "gap_before_turn": {l: {"turns": gap_n[l], "turns_with_cache_write_over_100k": gap_big[l],
                                "pct": round(100 * gap_big[l] / max(1, gap_n[l]), 1)} for _, _, l in BUCKETS},
        "turns_with_big_cache_write": big,
        "cache_write_tokens_in_big_writes_share_pct": round(100 * sum(t[1] for t in turns if t[1] > 100_000) / max(1, created), 1),
        "context_resets_detected": len(resets) - 2,
        "tool_result_tokens": round(den),
        "R_mean_later_turns_per_tool_result_token": round(num / max(1, den), 1),
        "median_turns_between_resets": sorted(b - a for a, b in zip(resets, resets[1:]))[len(resets) // 2] if len(resets) > 2 else None,
    }


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(json.dumps(run(Path(p))))
