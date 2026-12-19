"""M7: what are the 'big cache writes' (over 100,000 tokens) that follow short idle gaps? Aggregates only."""

from __future__ import annotations

import json
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path


def ts(e):
    t = e.get("timestamp")
    return datetime.fromisoformat(t.replace("Z", "+00:00")) if t else None


def run(path: Path) -> dict:
    entries = []
    for line in path.open(errors="replace"):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        entries.append(e)
    turns, marks = [], []  # marks: indexes in turns after which a compaction-like entry was seen
    for e in entries:
        t = e.get("type")
        if t == "summary" or e.get("isCompactSummary") or (t == "system" and "compact" in json.dumps(e.get("subtype", "")).lower()):
            marks.append(len(turns))
        if t == "assistant" and not e.get("isSidechain"):
            m = e.get("message") or {}
            u = m.get("usage") or {}
            turns.append({"t": ts(e), "model": m.get("model"), "create": u.get("cache_creation_input_tokens", 0),
                          "read": u.get("cache_read_input_tokens", 0), "tools": len(m.get("content") or [])})
    kinds = Counter()
    detail = Counter()
    sizes = {"full_rewrite": [], "large_append": []}
    markset = set(marks)
    for i in range(1, len(turns)):
        cur, prev = turns[i], turns[i - 1]
        if cur["create"] <= 100_000 or not (cur["t"] and prev["t"]):
            continue
        gap = (cur["t"] - prev["t"]).total_seconds() / 60
        if gap >= 10:
            kinds["after_gap_10min_or_more"] += 1
            continue
        prev_total = prev["read"] + prev["create"]
        full = cur["read"] < 0.2 * prev_total
        kind = "full_rewrite_short_gap" if full else "large_append_short_gap"
        kinds[kind] += 1
        sizes["full_rewrite" if full else "large_append"].append(cur["create"])
        if prev["model"] != cur["model"]:
            detail[f"{kind}: model changed"] += 1
        if i in markset or (i - 1) in markset:
            detail[f"{kind}: compaction marker next to it"] += 1
        if cur["read"] == 0:
            detail[f"{kind}: cache_read exactly 0"] += 1
    return {"file": path.name[:8], "turns": len(turns), "compaction_markers_in_file": len(marks), "models": dict(Counter(t["model"] for t in turns)),
            "big_writes_by_kind": dict(kinds), "details": dict(detail),
            "mean_tokens": {k: (round(sum(v) / len(v)) if v else None) for k, v in sizes.items()}}


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(json.dumps(run(Path(p))))
