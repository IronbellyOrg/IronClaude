"""Transcript read cost loop (Task 1 and Task 6 of the backward-scan plan). Read only.

Replaces builtins.open with a wrapper that adds up the bytes each read() returns, calls
superclaude.cli.sweep.probes.read_transcript_tail over the transcripts of the project folders
with IronClaude in the name under ~/.claude/projects/ (set "all") and over those modified in the
last 6 hours (set "recent"), three rounds each, and prints one JSON line per set and round.
"""

import builtins
import json
import sys
import time
from pathlib import Path

from superclaude.cli.sweep import probes

home = Path.home() / ".claude" / "projects"
files = sorted(p for d in home.iterdir() if "IronClaude" in d.name for p in d.glob("*.jsonl"))
now = time.time()
sets = {"all": files, "recent": [p for p in files if now - p.stat().st_mtime < 6 * 3600]}

counter = {"bytes": 0, "opens": 0}
real_open = builtins.open


class Counting:
    def __init__(self, handle):
        self._h = handle

    def read(self, *a):
        data = self._h.read(*a)
        counter["bytes"] += len(data)
        return data

    def __getattr__(self, name):
        return getattr(self._h, name)

    def __enter__(self):
        self._h.__enter__()
        return self

    def __exit__(self, *a):
        return self._h.__exit__(*a)


def counting_open(*a, **k):
    handle = real_open(*a, **k)
    mode = a[1] if len(a) > 1 else k.get("mode", "r")
    if "b" in mode:
        counter["opens"] += 1
        return Counting(handle)
    return handle


builtins.open = counting_open
rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 3
for name, paths in sets.items():
    for r in range(1, rounds + 1):
        counter["bytes"] = counter["opens"] = 0
        unknown = cut = 0
        t0 = time.perf_counter()
        for p in paths:
            tail = probes.read_transcript_tail(p)
            unknown += bool(tail.ask_coverage_unknown)
            cut += not tail.tail_complete
        dt = time.perf_counter() - t0
        print(json.dumps({"set": name, "round": r, "files": len(paths), "bytes_read": counter["bytes"],
                          "seconds": round(dt, 2), "ask_coverage_unknown": unknown, "cut_reads": cut}))
